"""Session taint for agentgateway's AuthZEN PEP.

agentgateway's `extAuthz` policy can call an AuthZEN 1.0 PDP for every MCP `tools/call`, but its CEL runs per request
and keeps nothing between calls. `raivana serve-authzen` keeps no state either: the PEP must send the session's taint
flags as `context.session` and record `context.session_after` from a permit. This process sits between the two and
does that bookkeeping, as the Kong plugin does inside Kong.

agentgateway  --POST /access/v1/evaluation-->  session_keeper  --context.session added-->  raivana serve-authzen

Session key: the AuthZEN subject id plus `context.session_key` (agentgateway sends the `mcp-session-id` header there).
With `--scope subject`, the key is the subject alone, for stateless MCP transports with no session header. The
subject must come from an authenticated source in agentgateway (for example `jwt.sub`), never from a client header.

Fail-closed: a PDP error, timeout, malformed answer, or missing session key (with `--scope session`) answers
`{"decision": false}`. Taint is recorded on permit, before the upstream tool runs, so a call that times out after
dispatch still taints the session.

Standard library only. Run: python session_keeper.py --pdp http://127.0.0.1:8181 --port 8282
"""

from __future__ import annotations

import argparse
import json
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

FLAGS = ("private_data", "untrusted_input")
EVALUATION_PATH = "/access/v1/evaluation"


def clean_session() -> dict[str, bool]:
    return {flag: False for flag in FLAGS}


class SessionStore:
    """In-memory taint per session key, with a TTL refreshed on each write and a size cap."""

    def __init__(self, ttl: float, max_entries: int) -> None:
        self.ttl, self.max_entries = ttl, max_entries
        self._data: dict[str, tuple[float, dict[str, bool]]] = {}
        self._lock = threading.Lock()

    def get(self, key: str) -> dict[str, bool]:
        with self._lock:
            entry = self._data.get(key)
            if entry is None or entry[0] < time.monotonic():
                self._data.pop(key, None)
                return clean_session()
            return dict(entry[1])

    def add(self, key: str, after: dict) -> bool:
        """Merge `after` into the stored taint. Taint is only ever added, never cleared. False if the store is full."""
        with self._lock:
            now = time.monotonic()
            if key not in self._data and len(self._data) >= self.max_entries:
                for k in [k for k, (exp, _) in self._data.items() if exp < now]:
                    del self._data[k]
                if len(self._data) >= self.max_entries:
                    return False
            old = self._data.get(key, (0.0, clean_session()))[1]
            merged = {flag: old.get(flag, False) or after.get(flag) is True for flag in FLAGS}
            self._data[key] = (now + self.ttl, merged)
            return True


def session_key(request: dict, scope: str) -> str | None:
    subject = request.get("subject") or {}
    sid = subject.get("id")
    if not isinstance(sid, str) or not sid:
        return None
    if scope == "subject":
        return "s:" + sid
    key = (request.get("context") or {}).get("session_key")
    if not isinstance(key, str) or not key:
        return None
    return "h:" + sid + "\0" + key


def decide(request: dict, store: SessionStore, pdp: str, scope: str, timeout: float) -> dict:
    """One evaluation. Returns the body to send back to agentgateway; any failure is a deny."""
    if not isinstance(request, dict):
        return {"decision": False, "context": {"reason": "request is not a JSON object"}}
    key = session_key(request, scope)
    if key is None:
        return {"decision": False, "context": {"reason": "no subject id or session key"}}
    outbound = dict(request)
    context = dict(outbound.get("context") or {})
    context.pop("session_key", None)
    context["session"] = store.get(key)  # never from the client
    outbound["context"] = context
    try:
        req = urllib.request.Request(pdp.rstrip("/") + EVALUATION_PATH, data=json.dumps(outbound).encode(),
                                     headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            answer = json.loads(resp.read())
    except (urllib.error.URLError, TimeoutError, ValueError, OSError) as exc:
        return {"decision": False, "context": {"reason": f"PDP unavailable: {type(exc).__name__}"}}
    if not isinstance(answer, dict) or answer.get("decision") is not True:
        reason = (answer.get("context") or {}).get("reason") if isinstance(answer, dict) else None
        return {"decision": False, "context": {"reason": reason or "denied by PDP"}}
    after = (answer.get("context") or {}).get("session_after")
    if not isinstance(after, dict):
        return {"decision": False, "context": {"reason": "PDP permit without session_after"}}
    if not store.add(key, after):
        return {"decision": False, "context": {"reason": "session store full"}}
    return {"decision": True}


def make_handler(store: SessionStore, pdp: str, scope: str, timeout: float, verbose: bool):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):
            if verbose:
                super().log_message(fmt, *args)

        def _send(self, status: int, body: dict) -> None:
            data = json.dumps(body).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_POST(self):  # noqa: N802
            if self.path != EVALUATION_PATH:
                self._send(404, {"error": "not found"})
                return
            try:
                request = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"null")
            except ValueError:
                request = None
            try:
                body = decide(request, store, pdp, scope, timeout)
            except Exception as exc:  # fail closed on anything unexpected
                body = {"decision": False, "context": {"reason": f"internal error: {type(exc).__name__}"}}
            if verbose:
                print(json.dumps({"resource": (request or {}).get("resource") if isinstance(request, dict) else None,
                                  "decision": body["decision"]}), flush=True)
            self._send(200, body)

    return Handler


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--pdp", default="http://127.0.0.1:8181", help="raivana serve-authzen base URL")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8282)
    ap.add_argument("--scope", choices=["session", "subject"], default="session",
                    help="session: subject + context.session_key; subject: subject only (stateless transports)")
    ap.add_argument("--ttl", type=float, default=3600, help="seconds a session's taint is kept after its last call")
    ap.add_argument("--max-entries", type=int, default=100_000)
    ap.add_argument("--timeout", type=float, default=2.0, help="PDP timeout in seconds")
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args(argv)
    store = SessionStore(args.ttl, args.max_entries)
    server = ThreadingHTTPServer((args.host, args.port),
                                 make_handler(store, args.pdp, args.scope, args.timeout, args.verbose))
    print(f"session_keeper on http://{args.host}:{server.server_port} -> {args.pdp} (scope={args.scope})", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
