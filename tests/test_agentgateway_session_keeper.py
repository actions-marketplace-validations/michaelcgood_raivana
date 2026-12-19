"""integrations/agentgateway/session_keeper.py: session taint between agentgateway and serve-authzen, fail-closed."""

from __future__ import annotations

import importlib.util
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
KEEPER = ROOT / "integrations/agentgateway/session_keeper.py"
if not KEEPER.is_file():  # the sdist ships tests/ but not integrations/
    pytest.skip("integrations/agentgateway is not in this checkout", allow_module_level=True)
spec = importlib.util.spec_from_file_location("session_keeper", KEEPER)
sk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sk)


class FakePDP:
    """Answers each evaluation with `reply(request)`; records what it received."""

    def __init__(self, reply):
        self.reply, self.seen = reply, []
        outer = self

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_POST(self):  # noqa: N802
                req = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                outer.seen.append(req)
                status, body = outer.reply(req)
                data = body if isinstance(body, bytes) else json.dumps(body).encode()
                self.send_response(status)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self):
        self.server.shutdown()


def trifecta(req):
    """The demo policy in miniature: crm reads private data, web.fetch ingests untrusted input, http.post is egress."""
    s = req["context"]["session"]
    tool = req["resource"]["id"]
    if tool == "http.post" and s["private_data"] and s["untrusted_input"]:
        return 200, {"decision": False, "context": {"reason": "trifecta"}}
    after = dict(s)
    after["private_data"] |= tool == "crm.query_customers"
    after["untrusted_input"] |= tool == "web.fetch"
    return 200, {"decision": True, "context": {"session_after": after}}


def ev(tool, subject="agent-1", key="sess-1"):
    return {"subject": {"type": "agent", "id": subject}, "resource": {"type": "tool", "id": tool},
            "action": {"name": "tools/call"}, "context": {"session_key": key, "arguments": {}}}


@pytest.fixture
def pdp():
    p = FakePDP(trifecta)
    yield p
    p.close()


def store():
    return sk.SessionStore(ttl=60, max_entries=10)


def test_trifecta_sequence_denies_the_egress_call(pdp):
    st = store()
    assert sk.decide(ev("crm.query_customers"), st, pdp.url, "session", 2)["decision"] is True
    assert sk.decide(ev("web.fetch"), st, pdp.url, "session", 2)["decision"] is True
    assert sk.decide(ev("http.post"), st, pdp.url, "session", 2)["decision"] is False


def test_session_is_sent_from_the_store_never_from_the_client(pdp):
    st = store()
    forged = ev("http.post")
    forged["context"]["session"] = {"private_data": False, "untrusted_input": False}
    sk.decide(ev("crm.query_customers"), st, pdp.url, "session", 2)
    sk.decide(ev("web.fetch"), st, pdp.url, "session", 2)
    assert sk.decide(forged, st, pdp.url, "session", 2)["decision"] is False
    assert "session_key" not in pdp.seen[-1]["context"]
    assert pdp.seen[-1]["context"]["session"] == {"private_data": True, "untrusted_input": True}


def test_sessions_are_isolated_by_session_key_and_by_subject(pdp):
    st = store()
    sk.decide(ev("crm.query_customers"), st, pdp.url, "session", 2)
    sk.decide(ev("web.fetch"), st, pdp.url, "session", 2)
    assert sk.decide(ev("http.post", key="sess-2"), st, pdp.url, "session", 2)["decision"] is True
    # Same session key, other subject: a caller cannot read or reset another caller's session.
    assert sk.decide(ev("http.post", subject="agent-2"), st, pdp.url, "session", 2)["decision"] is True


def test_subject_scope_ignores_the_session_key(pdp):
    st = store()
    sk.decide(ev("crm.query_customers", key="a"), st, pdp.url, "subject", 2)
    sk.decide(ev("web.fetch", key="b"), st, pdp.url, "subject", 2)
    assert sk.decide(ev("http.post", key=""), st, pdp.url, "subject", 2)["decision"] is False


@pytest.mark.parametrize("request_body", [
    None, [], "x",
    {"subject": {"type": "agent"}, "resource": {"type": "tool", "id": "web.fetch"}, "context": {"session_key": "s"}},
    ev("web.fetch", key=""),
])
def test_missing_subject_or_session_key_is_denied(pdp, request_body):
    assert sk.decide(request_body, store(), pdp.url, "session", 2)["decision"] is False
    assert pdp.seen == []


@pytest.mark.parametrize("reply", [
    lambda r: (500, {"error": "boom"}),
    lambda r: (200, b"not json"),
    lambda r: (200, {"decision": "true", "context": {"session_after": {}}}),
    lambda r: (200, {"decision": True}),  # permit without session_after
    lambda r: (200, ["decision", True]),
])
def test_malformed_or_failed_pdp_answers_are_denied(reply):
    p = FakePDP(reply)
    try:
        assert sk.decide(ev("web.fetch"), store(), p.url, "session", 2)["decision"] is False
    finally:
        p.close()


def test_unreachable_pdp_is_denied():
    assert sk.decide(ev("web.fetch"), store(), "http://127.0.0.1:9", "session", 0.5)["decision"] is False


def test_taint_only_accumulates():
    st = store()
    st.add("k", {"private_data": True, "untrusted_input": False})
    st.add("k", {"private_data": False, "untrusted_input": True})
    assert st.get("k") == {"private_data": True, "untrusted_input": True}


def test_full_store_denies_a_new_session(pdp):
    st = sk.SessionStore(ttl=60, max_entries=1)
    assert sk.decide(ev("web.fetch", key="a"), st, pdp.url, "session", 2)["decision"] is True
    assert sk.decide(ev("web.fetch", key="b"), st, pdp.url, "session", 2) == {
        "decision": False, "context": {"reason": "session store full"}}


def test_expired_taint_is_dropped():
    st = sk.SessionStore(ttl=-1, max_entries=10)
    st.add("k", {"private_data": True, "untrusted_input": True})
    assert st.get("k") == {"private_data": False, "untrusted_input": False}


def test_config_wires_the_keeper_and_fails_closed():
    cfg = (ROOT / "integrations/agentgateway/config.yaml").read_text()
    assert "host: 127.0.0.1:8282" in cfg
    assert "'!has(mcp.tool) || extauthz.decision == true'" in cfg
    assert '"arguments": mcp.tool.arguments' in cfg
