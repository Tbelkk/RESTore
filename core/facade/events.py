"""In-process event bus: the agents report what they do; whoever is listening (the API's /runs, the dashboard)
gets the same events the dashboard's run driver understands (see web/src/lib/runDriver.js for the contract).

    from facade.events import emit, listen
    stop = listen(lambda evt: print(evt))
    emit({"stage": "explore", "kind": "page", ...})
Emitting never raises and costs nothing when nobody listens.
"""
import threading

_listeners = []
_lock = threading.Lock()


def listen(fn):
    with _lock:
        _listeners.append(fn)

    def stop():
        with _lock:
            if fn in _listeners:
                _listeners.remove(fn)
    return stop


def emit(evt):
    with _lock:
        fns = list(_listeners)
    for fn in fns:
        try:
            fn(evt)
        except Exception:
            pass


# ---- Stop: the dashboard's Stop button asks the running agents to stop (checked between pages and steps) ----
_stop = threading.Event()
_stop_hooks = []


def request_stop():
    _stop.set()
    for fn in list(_stop_hooks):
        try:
            fn()
        except Exception:
            pass


def stop_requested():
    return _stop.is_set()


def clear_stop():
    _stop.clear()
    _stop_hooks.clear()


def on_stop(fn):
    """fn() runs when Stop is pressed (e.g. shut the generated API server down)."""
    _stop_hooks.append(fn)
