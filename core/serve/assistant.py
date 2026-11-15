"""Ask the API: a Nemotron agent that answers questions using ONLY the generated API (through its MCP server).

POST /assistant {question, history} -> {reply, calls: [{tool, method, path, count, result}], model, ms}
GET  /assistant/intro               -> {text, catalog, examples}   what was generated + questions that work

How an answer is made (reliable first, smart second):
  1. Catalog (code): what each endpoint holds - record counts, fields and real example values.
  2. Search first (code): the question's keywords are searched on EVERY search endpoint, so a fact
     like "Office and Hours: Room SCI 1.220" is found no matter which entity it ended up in.
  3. Nemotron (MODEL_ASSISTANT, default Super, falls back to Nano) gets the catalog + those results and the MCP
     tools, may call more tools (native function calling, or a JSON protocol if the endpoint rejects tools),
     and writes the answer from the data. Every call is shown in the chat with the JSON it returned.
"""
import json
import os
import re
import time

from ingest import nemotron as N

MODEL = os.getenv("MODEL_ASSISTANT", "nvidia/nemotron-3-super-120b-a12b")
MAX_STEPS = 5
STOP = set("""a an the is are was were be been of in on at to for from by with and or what whats which who whom whose
where when how many much do does did show me list find get give all any some there their this that these those i you
it its about tell can could would please every have has had my our your than more less most his her him she he they
them we us there here search searched look looking up out info information data api site page pages one ones""".split())

SYSTEM = """You answer questions about {site} using ONLY its new API (generated from the old website by Facade).

What the API holds (real counts, fields and example values):
{catalog}

Rules:
- Facts come only from tool results (some searches were already run for you, below). Never invent anything.
- If the results don't answer it, call more tools: search EVERY kind of record that could hold it, with ONE short
  keyword each ("office", "room", "syllabus", "CS3162"), or list the records of the most likely kind.
- Answer in 1-4 plain sentences with the exact values found (rooms, dates, names), and name the endpoint
  they came from, e.g. "(from /projects)".
- If the question asks for a kind of record ("which announcements", "what courses"), answer with the actual
  records: list them briefly (date + one line each), most relevant or most recent first.
- If asked what can be searched or what the data contains, describe the catalog concretely: each endpoint, what
  its records are, and 2-3 real example values.
- Only if nothing in the data answers it, say so and suggest what IS in the data that is closest."""

JSON_PROTOCOL = """
You cannot call functions directly. Reply with JSON only, either
{{"call": "<tool name>", "args": {{...}}}}  to call one tool, or
{{"answer": "<your answer>"}}  when you have what you need.
Tools:
{tools}"""

LABEL_KEYS = ("title", "name", "topic", "subject", "headline", "course_title", "course_details", "announcement",
              "description", "text")


def _label(r):
    for k in LABEL_KEYS:
        if isinstance(r.get(k), str) and r[k].strip():
            return r[k].strip()
    v = next((x for k, x in r.items() if k != "legacy_id" and isinstance(x, str) and x.strip()), "")
    return v.strip()


def _cut(t, n):
    t = re.sub(r"\s+", " ", str(t or "")).strip()
    return t if len(t) <= n else t[: n - 1] + "…"


def catalog(state):
    """[{entity, path, count, description, fields, examples}] for every entity that has a list endpoint."""
    ops = [o for o in state["ops"]["operations"] if o.get("method") == "GET" and o.get("source") == "database"]
    ents = state["ops"].get("entities") or {}
    out = []
    for e in dict.fromkeys(o["entity"] for o in ops):
        rows = state["records"].get(e, [])
        lst = next((o for o in ops if o["entity"] == e and o["kind"] == "list"), None)
        srch = next((o for o in ops if o["entity"] == e and o["kind"] == "search"), None)
        seen, examples = set(), []
        for r in rows:
            lab = _cut(_label(r), 70)
            if lab and lab.lower() not in seen:
                seen.add(lab.lower())
                examples.append(lab)
            if len(examples) >= 5:
                break
        fields = [f["name"] for f in (ents.get(e) or {}).get("fields", [])] or \
            sorted({k for r in rows[:20] for k in r if k != "legacy_id"})
        out.append({"entity": e, "path": (lst or srch or {}).get("path", ""), "search": (srch or {}).get("path"),
                    "count": len(rows), "description": (ents.get(e) or {}).get("description", ""),
                    "fields": fields[:10], "examples": examples})
    return out


def catalog_text(cat):
    lines = []
    for c in cat:
        lines.append(f"- {c['path']} ({c['count']} {c['entity']} records{'; search: ' + c['search'] + '?q=' if c['search'] else ''})"
                     f"{': ' + c['description'] if c['description'] else ''}\n  fields: {', '.join(c['fields'])}\n"
                     f"  e.g. " + " | ".join(f'"{x}"' for x in c["examples"][:4]))
    return "\n".join(lines)


def keywords(question):
    words = re.findall(r"[A-Za-z0-9][A-Za-z0-9.+#-]*", question.lower())
    out = [w for w in words if w not in STOP and len(w) >= 3]
    return list(dict.fromkeys(out))[:6]


def _path_for(op, args):
    path, qs = op["path"], []
    for k, v in (args or {}).items():
        if "{" + k + "}" in path:
            path = path.replace("{" + k + "}", str(v))
        else:
            qs.append(f"{k}={v}")
    return path + ("?" + "&".join(qs) if qs else "")


def _trim(result, n_items=15, n_chars=400):
    """What the model (and the chat) sees of a result: enough to answer, small enough to send."""
    if isinstance(result, dict) and isinstance(result.get("items"), list):
        items = [{k: (v[:n_chars] + "…" if isinstance(v, str) and len(v) > n_chars else v) for k, v in r.items()}
                 for r in result["items"][:n_items]]
        return {"total": result.get("total"), "items": items}
    if isinstance(result, dict):
        return {k: (v[:n_chars * 3] + "…" if isinstance(v, str) and len(v) > n_chars * 3 else v) for k, v in result.items()}
    return result


class Asker:
    def __init__(self, state, mcp):
        self.state, self.mcp = state, mcp
        self.model = MODEL

    # ---------------------------------------------------------------- tools
    def _run_tool(self, name, args, calls, auto=False):
        ops = {o["name"]: o for o in self.mcp.read_ops}
        op = ops.get(name)
        if not op:
            return {"error": f"no tool named {name}; tools: {', '.join(ops)}"}
        args = {k: v for k, v in (args or {}).items() if v not in (None, "")}
        res = self.mcp.call(name, args)                 # the real MCP server, same as an outside AI client
        result = res.get("structuredContent")
        trimmed = _trim(result)
        count = result.get("total") if isinstance(result, dict) and "total" in result else (0 if res.get("isError") else 1)
        calls.append({"tool": name, "method": op["method"], "path": _path_for(op, args), "count": count,
                      "result": trimmed, "auto": auto})
        return trimmed

    def presearch(self, question, calls):
        """Search every search endpoint for each of the question's keywords (code, not the model), then rank the
        records: a record matching a rare word ("office") beats one matching a word found everywhere ("john" on
        John's own site). Returns the best records; the calls that found something are shown in the chat."""
        kws = keywords(question)
        if not kws:
            return []
        hits = {}      # (endpoint, legacy_id) -> {"endpoint", "record", "words": set}
        df = {}        # keyword -> how many records it matched in total
        for op in [o for o in self.mcp.read_ops if o["kind"] == "search"]:
            qname = next((i["name"] for i in op.get("inputs", []) if i.get("match") == "search"), "q")
            for k in kws:
                tmp = []
                out = self._run_tool(op["name"], {qname: k, "limit": 50}, tmp, auto=True)
                n = out.get("total") or 0
                df[k] = df.get(k, 0) + n
                if not n:
                    continue
                calls.extend(tmp)
                for r in out.get("items", []):
                    h = hits.setdefault((op["path"], r.get("legacy_id")), {"endpoint": op["path"], "record": r, "words": set()})
                    h["words"].add(k)
        # a question that names a kind of record ("which announcements…", "what courses…") lists those records
        for op in [o for o in self.mcp.read_ops if o["kind"] == "list"]:
            base = op["path"].strip("/").split("/")[0].replace("_", " ").lower()      # "announcements", "project notes"
            names = {base, base.rstrip("s"), op["entity"].lower()}
            if any(n and n in question.lower() for n in names):
                out = self._run_tool(op["name"], {"limit": 15}, calls)
                for r in out.get("items", []):
                    hits.setdefault((op["path"], r.get("legacy_id")), {"endpoint": op["path"], "record": r, "words": {"(listed)"}})
                df["(listed)"] = df.get("(listed)", 0) + max(1, len(out.get("items", [])))
        score = lambda h: sum(1.0 / df[w] for w in h["words"] if df.get(w))
        ranked = sorted(hits.values(), key=score, reverse=True)
        best = ranked[:6]
        for w in kws:   # every keyword that matched keeps its 2 best records (so "CS3162" isn't crowded out by "room")
            for h in [h for h in ranked if w in h["words"]][:2]:
                if h not in best:
                    best.append(h)
        for h in ranked:   # everything a listed endpoint returned stays, so "which announcements…" sees them all
            if "(listed)" in h["words"] and h not in best:
                best.append(h)
        best = best[:20]
        # the chat shows the calls whose keyword is among the best matches first, and at most 6 calls
        keep = {w for h in best[:3] for w in h["words"]}
        calls.sort(key=lambda c: not any(f"q={w}&" in c["path"] for w in keep))
        del calls[6:]
        return [{"endpoint": h["endpoint"], "matched": sorted(h["words"]), "record": h["record"]} for h in best]

    # ---------------------------------------------------------------- model
    def _chat(self, **kw):
        api = N.client().with_options(timeout=90)
        try:
            return api.chat.completions.create(model=self.model, **kw)
        except Exception as e:
            if getattr(e, "status_code", None) == 404 and self.model != N.MODEL_AGENT:
                self.model = N.MODEL_AGENT   # Super not available for this key: use the default agent model
                return api.chat.completions.create(model=self.model, **kw)
            raise

    def answer(self, question, history=None):
        t0, calls = time.time(), []
        cat = catalog(self.state)
        found = self.presearch(question, calls)
        system = SYSTEM.format(site=self.state.get("site") or "the site", catalog=catalog_text(cat))
        msgs = [{"role": "system", "content": system}]
        for h in (history or [])[-6:]:
            if h.get("text"):
                msgs.append({"role": "assistant" if h.get("role") == "assistant" else "user", "content": str(h["text"])[:1500]})
        kws = keywords(question)
        pre = ("Searches already run for the keywords " + ", ".join(f'"{k}"' for k in kws) + ":\n"
               + (json.dumps(found, default=str)[:7000] if found else "no matches in any search endpoint")) if kws else ""
        msgs.append({"role": "user", "content": question + ("\n\n" + pre if pre else "")})
        tools = self.mcp.tools()
        try:
            reply = self._native(msgs, tools, calls)
        except Exception as e:
            if getattr(e, "status_code", None) not in (400, 422):
                raise
            reply = self._json_protocol(msgs, tools, calls)   # endpoint doesn't take tools: same loop, as JSON
        return {"reply": reply or "I couldn't find that in the data.", "calls": calls, "model": self.model,
                "ms": int((time.time() - t0) * 1000)}

    def _native(self, msgs, tools, calls):
        fns = [{"type": "function", "function": {"name": t["name"], "description": t["description"][:1000],
                                                 "parameters": t["inputSchema"]}} for t in tools]
        for _ in range(MAX_STEPS):
            r = self._chat(messages=msgs, tools=fns, tool_choice="auto", temperature=0.2, max_tokens=3000)
            m = r.choices[0].message
            if not m.tool_calls:
                return N.strip_reasoning(m.content or "")
            msgs.append({"role": "assistant", "content": m.content or "",
                         "tool_calls": [{"id": tc.id, "type": "function",
                                         "function": {"name": tc.function.name, "arguments": tc.function.arguments}}
                                        for tc in m.tool_calls]})
            for tc in m.tool_calls:
                try:
                    args = json.loads(tc.function.arguments or "{}")
                except ValueError:
                    args = {}
                out = self._run_tool(tc.function.name, args, calls)
                msgs.append({"role": "tool", "tool_call_id": tc.id, "content": json.dumps(out, default=str)[:6000]})
        msgs.append({"role": "user", "content": "Answer now from the tool results above."})
        r = self._chat(messages=msgs, temperature=0.2, max_tokens=1500)
        return N.strip_reasoning(r.choices[0].message.content or "")

    def _json_protocol(self, msgs, tools, calls):
        listing = "\n".join(f"- {t['name']}: {t['description'][:300]} inputs: {json.dumps(t['inputSchema'].get('properties', {}))[:400]}"
                            for t in tools)
        msgs = [dict(msgs[0], content=msgs[0]["content"] + JSON_PROTOCOL.format(tools=listing))] + msgs[1:]
        for _ in range(MAX_STEPS):
            r = self._chat(messages=msgs, temperature=0.2, max_tokens=3000)
            text = N.strip_reasoning(r.choices[0].message.content or "")
            try:
                d = N.extract_json(text)
            except ValueError:
                return text
            if isinstance(d, dict) and d.get("call"):
                out = self._run_tool(d["call"], d.get("args") or {}, calls)
                msgs += [{"role": "assistant", "content": json.dumps(d)},
                         {"role": "user", "content": "Result: " + json.dumps(out, default=str)[:6000]}]
                continue
            return (d.get("answer") if isinstance(d, dict) else None) or text
        return "I ran out of steps before finding the answer."


# ---------------------------------------------------------------- intro (what was generated + questions that work)
_INTRO = {}


def intro(state):
    """What the chat shows before the first question. Example questions are written by Nemotron from the real
    catalog once per API (cached), and only kept if a code search proves each one finds something."""
    key = (state.get("site"), sum(len(v) for v in state["records"].values()))
    if key in _INTRO:
        return _INTRO[key]
    cat = catalog(state)
    host = re.sub(r"^https?://", "", state.get("site") or "this site").rstrip("/")
    lines = [{"path": c["path"], "count": c["count"], "entity": c["entity"], "examples": c["examples"][:3]} for c in cat]
    text = (f"RESTore turned {host} into an API with {len(cat)} kinds of records (below). Ask about them in plain words: "
            f"NVIDIA Nemotron answers by calling the new API, and every call it makes is shown with the data it returned.")
    out = {"text": text, "catalog": lines, "examples": _examples(state, cat)}
    _INTRO[key] = out
    return out


def _findable(state, q):
    """True if a code search for this question's keywords finds something (so the example really works)."""
    from operator_agent import query
    ops = [o for o in state["ops"]["operations"] if o.get("kind") == "search" and o.get("source") == "database"]
    for op in ops:
        qn = next((i["name"] for i in op.get("inputs", []) if i.get("match") == "search"), "q")
        for k in keywords(q):
            if query.run(op, {qn: k, "limit": 1}, state["records"]).get("total"):
                return True
    return False


def _examples(state, cat):
    fallback = [f"What's in {c['path']}?" for c in cat[:2]] + ["What can I search for in this API?"]
    try:
        r = N.client().with_options(timeout=60).chat.completions.create(
            model=N.MODEL_AGENT, temperature=0.4, max_tokens=1500,
            messages=[{"role": "system", "content": "You write example questions a person would ask about a dataset. "
                       "Reply with JSON only: {\"questions\": [\"...\", ...]}"},
                      {"role": "user", "content": "Data from " + (state.get("site") or "a website") + ":\n" + catalog_text(cat)
                       + "\n\nWrite 6 short, natural questions (max 8 words) that this exact data can answer, using its "
                         "real values (rooms, course codes, titles, dates). Mix the kinds of records."}])
        qs = N.extract_json(N.strip_reasoning(r.choices[0].message.content or "")).get("questions") or []
        good = [q for q in qs if isinstance(q, str) and _findable(state, q)][:3]
        return good + fallback[: max(0, 4 - len(good))]
    except Exception:
        return fallback
