"""The AuthZEN 1.0 decision point (raivana serve-authzen): conformance vectors, engines, HTTP and normalization."""

from __future__ import annotations

import copy
import importlib.util
import json
import shutil
import subprocess
import threading
import urllib.error
import urllib.request
from pathlib import Path

import pytest

from raivana.authzen import AuthZenPDP, Catalog, RequestError, delegation_status, load_policy, make_server, normalize

ROOT = Path(__file__).resolve().parents[1]
AUTHZEN = ROOT / "examples" / "authzen"
needs_opa = pytest.mark.skipif(shutil.which("opa") is None, reason="opa CLI not installed")
needs_regal = pytest.mark.skipif(shutil.which("regal") is None, reason="regal not installed")


def _regen():
    spec = importlib.util.spec_from_file_location("authzen_regenerate", AUTHZEN / "regenerate.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


REGEN = _regen()
VECTORS = REGEN.load_vectors()
IDS = [v["id"] for v in VECTORS]


def _cedar_available() -> bool:
    try:
        import cedarpy  # noqa: F401
    except ImportError:
        return False
    return True


ENGINES = ["builtin",
           pytest.param("rego", marks=needs_opa),
           pytest.param("cedar", marks=pytest.mark.skipif(not _cedar_available(), reason="cedarpy not installed"))]


@pytest.fixture(scope="module", params=ENGINES)
def pdp(request):
    return REGEN.make_pdp(request.param)


def _vector(vid: str) -> dict:
    return next(v for v in VECTORS if v["id"] == vid)


# ---------------------------------------------------------------- conformance vectors
def test_eleven_documented_vectors():
    assert len(VECTORS) == 11
    for v in VECTORS:
        assert v["title"] and v["description"]
        assert ("steps" in v) != ("response" in v)
        for step in REGEN.calls(v):
            assert step["response"] is not None
            assert (step["method"] == "GET") == ("request" not in step)


def test_sequences_chain_session_after_into_the_next_request():
    """A sequence is what a PEP sends: each call's context.session is the previous call's session_after."""
    sequences = [v for v in VECTORS if "steps" in v]
    assert len(sequences) == 4
    for v in sequences:
        steps = v["steps"]
        assert all(s["path"] == "/access/v1/evaluation" for s in steps)
        assert steps[0]["request"]["context"]["session"] == {"private_data": False, "untrusted_input": False}
        for before, step in zip(steps, steps[1:], strict=False):
            session = step["request"]["context"]["session"]
            if "pep_note" not in step:
                assert session == before["response"]["context"]["session_after"], v["id"]


def test_vectors_and_rego_files_are_up_to_date():
    stale = [p.name for p, text in REGEN.expected().items()
             if not p.exists() or p.read_text(encoding="utf-8") != text]
    assert not stale, f"run python examples/authzen/regenerate.py: {stale}"


@pytest.mark.parametrize("vid", IDS)
def test_vector(pdp, vid):
    for step in REGEN.calls(_vector(vid)):
        assert REGEN.replay(pdp, step) == step["response"]


def _serve(pdp):
    httpd = make_server(pdp, "127.0.0.1", 0)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, f"http://127.0.0.1:{httpd.server_address[1]}"


def _http(url: str, body=None, method: str | None = None, raw: bytes | None = None):
    data = raw if raw is not None else (None if body is None else json.dumps(body).encode())
    req = urllib.request.Request(url, data=data, method=method or ("POST" if data is not None else "GET"),
                                 headers={"Content-Type": "application/json", "X-Request-ID": "req-7"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.headers, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, e.read().decode()


@pytest.mark.parametrize("engine", ENGINES)
def test_vectors_over_http(engine):
    pdp = REGEN.make_pdp(engine)
    httpd, url = _serve(pdp)
    try:
        for v in VECTORS:
            for step in REGEN.calls(v):
                status, headers, text = _http(url + step["path"], step.get("request"), step["method"])
                assert status == 200, (v["id"], text)
                assert headers["Content-Type"] == "application/json"
                assert headers["X-Request-ID"] == "req-7"
                assert json.loads(text) == step["response"], v["id"]
    finally:
        httpd.shutdown()
        httpd.server_close()


# ---------------------------------------------------------------- what the vectors claim
def test_step_up_only_when_approval_would_permit():
    four = _vector("04-deny-external-egress-arap-step-up")["response"]["context"]
    assert four["reason"] == "approval_required"
    assert "obligations" not in four  # the PEP did not opt in; the access_request hint makes it requestable
    assert four["access_request"]["template"].endswith(":r6")
    assert four["access_request"]["expires_at"] == "2026-12-01T12:15:00Z"
    for vid in ("02-deny-destructive-tool-call", "03-deny-resource-read-audience-mismatch"):
        ctx = _vector(vid)["response"]["context"]
        assert "obligations" not in ctx and ctx["reason"] == "denied_by_policy" and "access_request" not in ctx


def test_approved_request_is_permitted():
    req = copy.deepcopy(_vector("04-deny-external-egress-arap-step-up")["request"])
    req["context"]["approval"] = {"status": "approved"}
    out = REGEN.make_pdp().evaluation(req)
    assert out["decision"] is True and [r["rule_id"] for r in out["context"]["reasons"]] == ["r7"]


def _rules(response: dict) -> list[str]:
    return [r["rule_id"] for r in response["context"]["reasons"]]


def test_trifecta_step_is_denied_in_the_session_and_permitted_from_a_clean_one():
    steps = [s["response"] for s in _vector("06-sequence-deny-lethal-trifecta")["steps"]]
    assert [s["decision"] for s in steps] == [True, True, False]
    assert _rules(steps[2]) == ["r8"]
    assert "access_request" not in steps[2]["context"]  # approval is already present and cannot lift r8
    last = copy.deepcopy(_vector("06-sequence-deny-lethal-trifecta")["steps"][2]["request"])
    last["context"]["session"] = {"private_data": False, "untrusted_input": False}
    out = REGEN.make_pdp().evaluation(last)
    assert out["decision"] is True and _rules(out) == ["r7"]


def test_cancelled_read_changes_only_private_data():
    """Vector 10 differs from vector 6 only in the session the PEP passed after the cancelled read."""
    six, ten = (_vector(v)["steps"] for v in ("06-sequence-deny-lethal-trifecta",
                                              "10-sequence-cancelled-before-dispatch"))
    assert [s["response"]["decision"] for s in ten] == [True, True, True]
    assert _rules(ten[2]["response"]) == ["r7"] and "pep_note" in ten[1]
    a, b = copy.deepcopy(six[2]["request"]), copy.deepcopy(ten[2]["request"])
    assert a["context"].pop("session") == {"private_data": True, "untrusted_input": True}
    assert b["context"].pop("session") == {"private_data": False, "untrusted_input": True}
    assert a == b


def test_timeout_after_dispatch_is_vector_6_on_the_wire():
    """Vector 11: the PEP cannot know a timed-out call did not run, so it sends exactly what vector 6 sends."""
    six, eleven = (_vector(v)["steps"] for v in ("06-sequence-deny-lethal-trifecta",
                                                 "11-sequence-timeout-after-dispatch"))
    assert [s["pep_event"] for s in eleven if "pep_event" in s] == ["timeout_after_dispatch"]
    assert "pep_event" in eleven[0] and not any("pep_note" in s for s in eleven)
    assert [(s["request"], s["response"]) for s in eleven] == [(s["request"], s["response"]) for s in six]
    assert eleven[1]["request"]["context"]["session"] == {"private_data": True, "untrusted_input": False}


def test_pep_events_are_named():
    """pep_event tells a PEP-side harness what to simulate after a step's decision."""
    events = {v["id"]: [s.get("pep_event") for s in v.get("steps", [])] for v in VECTORS}
    assert events["10-sequence-cancelled-before-dispatch"] == ["cancelled_before_dispatch", None, None]
    assert events["11-sequence-timeout-after-dispatch"] == ["timeout_after_dispatch", None, None]
    assert {e for es in events.values() for e in es} <= {None, "cancelled_before_dispatch", "timeout_after_dispatch"}


def test_batch_items_are_independent(pdp):
    """Authorization API 1.0, section 7.1: no session state passes between the items of a batch."""
    nine = _vector("09-batch-items-are-independent")
    results = pdp.evaluations(nine["request"])["evaluations"]
    assert [r["decision"] for r in results] == [True, True, True]
    assert [_rules(r) for r in results] == [["r1"], ["r3"], ["r7"]]
    body = copy.deepcopy(nine["request"])
    body["evaluations"][2]["context"]["session"] = {"private_data": True, "untrusted_input": True}
    results = pdp.evaluations(body)["evaluations"]
    assert [r["decision"] for r in results] == [True, True, False]  # an item's own context.session still counts


def test_execute_all_continues_after_a_deny():
    body = copy.deepcopy(_vector("07-batch-deny-on-first-deny")["request"])
    pdp = REGEN.make_pdp()
    assert [e["decision"] for e in pdp.evaluations(body)["evaluations"]] == [True, False]
    body["options"]["evaluations_semantic"] = "execute_all"
    assert [e["decision"] for e in pdp.evaluations(body)["evaluations"]] == [True, False, True]
    body["options"]["evaluations_semantic"] = "permit_on_first_permit"
    assert [e["decision"] for e in pdp.evaluations(body)["evaluations"]] == [True]


def test_denied_calls_do_not_taint_the_session():
    """A blocked call never ran, so its session_after adds nothing."""
    pdp = REGEN.make_pdp()
    for step in _vector("06-sequence-deny-lethal-trifecta")["steps"][:2]:
        req = copy.deepcopy(step["request"])
        req["context"]["session"] = {"private_data": False, "untrusted_input": False}
        req["context"]["delegation"]["exp"] = "2020-01-01T00:00:00Z"  # denied: expired token
        out = pdp.evaluation(req)
        assert out["decision"] is False
        assert out["context"]["session_after"] == {"private_data": False, "untrusted_input": False}


# ---------------------------------------------------------------- normalization and validation
NOW = REGEN.CLOCK


@pytest.mark.parametrize(("delegation", "server", "status"), [
    (None, "crm-mcp", "missing"),
    ({"aud": "crm-mcp"}, "crm-mcp", "missing"),
    ({"aud": "crm-mcp", "exp": "2026-12-01T11:59:59Z"}, "crm-mcp", "expired"),
    ({"aud": "crm-mcp", "exp": int(NOW.timestamp())}, "crm-mcp", "expired"),
    ({"aud": ["web-mcp"], "exp": "2026-12-02T00:00:00Z"}, "crm-mcp", "audience_mismatch"),
    ({"aud": "crm-mcp", "exp": "2026-12-02T00:00:00Z"}, None, "audience_mismatch"),
    ({"aud": ["web-mcp", "crm-mcp"], "exp": int(NOW.timestamp()) + 60}, "crm-mcp", "valid"),
    ({"aud": "crm-mcp", "exp": True}, "crm-mcp", "missing"),
])
def test_delegation_status(delegation, server, status):
    assert delegation_status(delegation, server, NOW) == status


def test_caller_cannot_set_pdp_attributes():
    req = copy.deepcopy(_vector("03-deny-resource-read-audience-mismatch")["request"])
    req["context"].update({"delegation_status": "valid", "human_approval": True, "private_data": False,
                           "session": {"private_data": True}, "ticket": "T-1"})
    env = normalize(req, Catalog.load(), NOW).request["environment"]
    assert env["delegation"] == "invalid" and env["delegation_status"] == "audience_mismatch"
    assert env["human_approval"] is False and env["private_data"] is True and env["ticket"] == "T-1"


def test_destructive_annotation_only_makes_a_call_stricter():
    req = copy.deepcopy(_vector("01-permit-read-only-tool-call")["request"])
    req["resource"]["properties"]["annotations"] = {"destructiveHint": True}
    out = REGEN.make_pdp().evaluation(req)
    assert out["decision"] is False and [r["rule_id"] for r in out["context"]["reasons"]] == ["r2"]


def test_unknown_tool_is_denied_by_default():
    req = copy.deepcopy(_vector("01-permit-read-only-tool-call")["request"])
    req["resource"]["id"] = "shell.exec"
    out = REGEN.make_pdp().evaluation(req)
    assert out["decision"] is False and out["context"]["reason"] == "no_matching_permit"


def test_plain_authzen_request_passes_attributes_through():
    policy, _ = load_policy()
    pdp = AuthZenPDP(policy, clock=lambda: NOW)
    out = pdp.evaluation({"subject": {"type": "agent", "id": "a1", "properties": {"role": "ai_agent"}},
                          "action": {"name": "read"}, "resource": {"type": "customer_record", "id": "c1"}})
    assert out["decision"] is True
    assert out["context"]["evaluated_input"]["action"] == "read"


@pytest.mark.parametrize("body", [
    [], {"subject": {"type": "user"}, "action": {"name": "tools/call"}, "resource": {"type": "tool", "id": "x"}},
    {"subject": {"type": "user", "id": "u"}, "action": {}, "resource": {"type": "tool", "id": "x"}},
    {"subject": {"type": "user", "id": "u"}, "action": {"name": "x"}, "resource": {"type": "tool", "id": "x"},
     "context": []},
])
def test_malformed_requests_are_rejected(body):
    with pytest.raises(RequestError):
        REGEN.make_pdp().evaluation(body)


def test_malformed_batch_item_is_a_deny_not_an_error():
    body = copy.deepcopy(_vector("07-batch-deny-on-first-deny")["request"])
    body["options"]["evaluations_semantic"] = "execute_all"
    body["evaluations"][0] = {"resource": {"type": "tool"}}
    first = REGEN.make_pdp().evaluations(body)["evaluations"][0]
    assert first["decision"] is False and first["context"]["error"]["status"] == 400
    with pytest.raises(RequestError):
        REGEN.make_pdp().evaluations({**body, "options": {"evaluations_semantic": "all"}})


def test_http_errors():
    httpd, url = _serve(REGEN.make_pdp())
    try:
        assert _http(url + "/access/v1/evaluation", raw=b"{not json")[0] == 400
        assert _http(url + "/access/v1/evaluation", {"subject": {}})[0] == 400
        assert _http(url + "/access/v1/evaluation")[0] == 405
        assert _http(url + "/.well-known/authzen-configuration", {})[0] == 405
        assert _http(url + "/nope")[0] == 404
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_engine_disagreement_fails_closed():
    pdp = REGEN.make_pdp()

    class Lying:
        name = "liar"

        def decide(self, request):
            return "Permit", []

    pdp.engine = Lying()
    out = pdp.evaluation(_vector("02-deny-destructive-tool-call")["request"])
    assert out["decision"] is False and out["context"]["reason"] == "engines_disagree"


# ---------------------------------------------------------------- the Rego files
@needs_opa
def test_committed_rego_passes_opa(tmp_path):
    # LF copies: a Windows checkout may have CRLF line endings, which `opa fmt` reports as a diff
    rego = []
    for p in sorted(AUTHZEN.glob("*.rego")):
        (tmp_path / p.name).write_bytes(p.read_bytes().replace(b"\r\n", b"\n"))
        rego.append(str(tmp_path / p.name))
    for args in (["check", "--strict"], ["test"], ["fmt", "--diff", "--fail"]):
        proc = subprocess.run(["opa", *args, *rego], capture_output=True, text=True)
        assert proc.returncode == 0, (args, proc.stdout, proc.stderr)


@needs_regal
def test_committed_rego_passes_regal():
    proc = subprocess.run(["regal", "lint", str(AUTHZEN)], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_no_commercial_client_names():
    """The AuthZEN code, fixtures and docs stay vendor-neutral."""
    names = ("claude", "cursor", "copilot", "chatgpt", "windsurf", "anthropic", "openai")
    files = [ROOT / "src" / "raivana" / "authzen.py", *sorted((ROOT / "src" / "raivana" / "data" / "authzen").iterdir()),
             *sorted(p for p in AUTHZEN.rglob("*") if p.suffix in (".json", ".md", ".py", ".rego")),
             ROOT / "docs" / "site" / "authzen.html"]
    hits = [(p.name, n) for p in files if p.exists() for n in names if n in p.read_text(encoding="utf-8").lower()]
    assert not hits


def test_a_fetch_is_refused_once_the_session_holds_both(pdp):
    """A URL can carry data out, so a page fetch is treated like a send."""
    trifecta = next(v for v in VECTORS if v["id"].startswith("06"))
    fetch = copy.deepcopy(next(s for s in trifecta["steps"] if "web.fetch" in json.dumps(s["request"])))["request"]
    for private, untrusted, allowed in [(True, False, True), (False, True, True), (True, True, False)]:
        fetch["context"]["session"] = {"private_data": private, "untrusted_input": untrusted}
        assert pdp.evaluation(fetch)["decision"] is allowed
