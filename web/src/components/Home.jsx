// Home page: the RESTore name with the live agent network behind it, then what RESTore is and why it matters.
// "Go to dashboard" opens the dashboard view; the RESTore logo in the dashboard comes back here.
import './home.css';

import { useEffect, useRef } from 'react';
import { startHeroFlow } from '../lib/heroFlow.js';

const AGENTS = [
  ['01', 'Explorer', 'Nemotron 3 Nano Omni',
    'Browses the old site like a person, read-only. On each new kind of page, Nemotron works out what the records are and which column means what. Code then copies every row on pages with the same layout.'],
  ['02', 'Parser', 'Nemotron Parse',
    'Runs alongside the Explorer. Picks up PDFs and scanned images (syllabi, forms, schedules) and reads them into text, so data locked in files is captured too.'],
  ['03', 'Operator', 'Nemotron',
    'Cleans up the names (Announcement, Course, Document) and designs the API: endpoints, filters and search. A code checker sends mistakes back to Nemotron to fix.'],
  ['04', 'Server', 'Deterministic code',
    'Saves everything to SpacetimeDB, builds the REST API and the MCP server from the design, and tests every endpoint on the real data before it goes live.'],
];

const OUTPUTS = [
  ['REST API', 'List, get-by-id and search endpoints for every kind of record, with interactive /docs.'],
  ['MCP server', 'The same operations as tools, so AI assistants like Claude or Nemotron can use the data directly.'],
  ['A real database', 'Every record in SpacetimeDB, queryable and reusable, instead of trapped in HTML.'],
  ['Proof it works', 'A self-test on every route, and a chat where Nemotron answers questions by calling the new API.'],
];

const UNLOCKS = [
  ['Ask for exactly what you need', 'Before: scroll through 20 tables to find a course. Now: GET /courses/search?q=CS3162 returns just those rows, instantly.'],
  ['Build new apps on top', 'A student app, a better course page or a calendar view in an afternoon, without scraping HTML that breaks.'],
  ['Connect it to other systems', 'Sync to a calendar or Canvas, export to a spreadsheet, post new announcements to Slack or Discord.'],
  ['Let AI use it safely', 'Through MCP, assistants get proper tools and answer from the real data instead of guessing.'],
  ['Search what was locked in files', 'Scanned forms and PDFs become text in /documents, searchable with everything else.'],
  ['Documented and dependable', 'Every endpoint, field and filter in /docs, stored in a real database, tested before going live.'],
];

export default function Home({ onOpen }) {
  const canvasRef = useRef(null);
  const hubRef = useRef(null);
  const rootRef = useRef(null);

  // the live agent network behind the name
  useEffect(() => startHeroFlow(canvasRef.current, hubRef.current), []);

  // fade sections in as they scroll into view
  useEffect(() => {
    const els = rootRef.current.querySelectorAll('.reveal');
    if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) {
      els.forEach((e) => e.classList.add('in'));
      return undefined;
    }
    const io = new IntersectionObserver((entries) => entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    }), { threshold: 0.15 });
    els.forEach((e) => io.observe(e));
    return () => io.disconnect();
  }, []);

  const open = (e) => { e.preventDefault(); onOpen(); };

  return (
    <div className="home" ref={rootRef}>
      <div className="dither" aria-hidden="true"></div>

      <header className="top">
        <a className="brand" href="#/" aria-label="RESTore home">RESTore</a>
        <a className="top-link" href="#/dashboard" onClick={open}>Go to dashboard →</a>
      </header>

      <section className="hero" aria-label="RESTore">
        <canvas id="flow" ref={canvasRef} aria-hidden="true"></canvas>
        <div className="vignette" aria-hidden="true"></div>
        <div className="hero-center">
          <div className="card hub" id="hub" ref={hubRef}>
            <h1 id="title"><span className="w"><span>RESTore</span></span></h1>
            <p className="hub-line">Turn any old website into a modern API and AI tools, in minutes, without touching it.</p>
            <a className="btn primary big" href="#/dashboard" onClick={open}>Go to dashboard</a>
          </div>
        </div>
      </section>

      <main className="explain">
        <section className="ex-block reveal">
          <div className="ex-eyebrow">The problem</div>
          <h2>Old software holds your data hostage. <span>RESTore sets it free.</span></h2>
          <p>
            Huge amounts of important data live in old websites that only a person can click through: university pages,
            county records, clinic portals, internal inventory screens. There is no API, so no app, spreadsheet or AI
            assistant can use the data. Rewriting those systems takes months and is risky, so they never get modernized.
          </p>
        </section>

        <section className="ex-block reveal">
          <div className="ex-eyebrow">What RESTore does</div>
          <h2>Paste a link. <span>Get an API.</span></h2>
          <p>
            A team of NVIDIA Nemotron agents explores the old site read-only, works out what data it holds, designs a
            clean REST API and an MCP server for it, loads everything into a real database, and tests it, all while you
            watch. The old system keeps running exactly as before.
          </p>
        </section>

        <section className="ex-block reveal" aria-labelledby="howTitle">
          <div className="ex-eyebrow" id="howTitle">How it works · four agents</div>
          <ol className="ex-steps">
            {AGENTS.map(([n, name, model, text]) => (
              <li key={n}><b>{n}</b><h3>{name}</h3><span className="ex-model">{model}</span><p>{text}</p></li>
            ))}
          </ol>
          <p className="ex-note">
            Nemotron makes the decisions, deterministic code does the repetitive work, and every AI decision is checked
            before it ships. That is why it is fast, cheap and doesn’t make things up.
          </p>
        </section>

        <section className="ex-block reveal">
          <div className="ex-eyebrow">What you get</div>
          <ul className="ex-grid">
            {OUTPUTS.map(([t, p]) => <li key={t}><h3>{t}</h3><p>{p}</p></li>)}
          </ul>
        </section>

        <section className="ex-block reveal">
          <div className="ex-eyebrow">Why it’s modernization</div>
          <h2>Before, only a person could read it. <span>Now apps and AI can use it.</span></h2>
          <ul className="ex-grid three">
            {UNLOCKS.map(([t, p]) => <li key={t}><h3>{t}</h3><p>{p}</p></li>)}
          </ul>
          <p className="ex-note">
            This is how companies modernize safely: put a clean interface in front of the old system first, then
            replace pieces behind it over time. That first step normally takes developers weeks per system. RESTore does
            it automatically, in minutes, and never changes a line of the old site. It only reads: no forms submitted,
            nothing deleted, credentials always entered by a person.
          </p>
        </section>

        <section className="ex-block ex-end reveal">
          <p className="ex-big">Any old system, turned into an API and AI tools in minutes, without touching it.</p>
          <a className="btn primary big" href="#/dashboard" onClick={open}>Go to dashboard</a>
        </section>

        <footer className="ex-foot">HackUTD 2026 · Built on NVIDIA Nemotron · SpacetimeDB</footer>
      </main>
    </div>
  );
}
