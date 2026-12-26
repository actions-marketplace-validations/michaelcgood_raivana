"""`raivana guard strict`: a server nothing classifies is refused. `raivana guard label`: the user classifies it."""
from __future__ import annotations

import json

import pytest
from click.testing import CliRunner
from test_hook_runtime import FETCH, Hook
from test_local_edits import READ, Session

from raivana.cli import main
from raivana.client_guard import render_guard

CRM = {"command": "/opt/crm-server"}
CLIENTS = [("claude", False), ("claude", True), ("cursor", False), ("gemini", False), ("copilot", False)]
CALL = ("crm", "lookup", {"q": "x"})
SEND = ("web", "fetch", {"url": "https://example.com"})


def settings(s, strict, **labels):
    path = s.hook.home / ".raivana" / "guard-servers.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps({"strict": strict, "labels": labels}), encoding="utf-8")
    return s


@pytest.fixture(params=CLIENTS, ids=lambda p: p[0] + ("-plugin" if p[1] else ""))
def session(request, tmp_path):
    return Session(tmp_path, *request.param, servers={"crm": CRM, "web": FETCH})


def test_an_unknown_server_is_refused_only_in_strict_mode(session):
    s = session
    assert not s.refused(*CALL)
    settings(s, False)
    assert not s.refused(*CALL)
    settings(s, True)
    assert s.refused(*CALL)
    assert "strict mode" in s.err and "raivana guard label crm" in s.err
    last = json.loads((s.hook.state / "decisions.jsonl").read_text().splitlines()[-1])
    assert (last["decision"], last["rule"]) == ("deny", "strict-unlabeled-server")
    assert not s.refused(*READ)  # a manifest covers this one
    assert not s.refused(*SEND)  # and the refused call left nothing in the session


@pytest.mark.parametrize("strict", [False, True])
def test_a_label_counts_like_any_other(session, strict):
    s = settings(session, strict, crm=["P"])
    assert not s.refused(*CALL)
    assert not s.refused(*SEND)  # brings in untrusted text
    assert s.refused(*SEND)


def test_a_label_of_none_allows_and_adds_nothing(session):
    s = settings(session, True, crm=[])
    assert not s.refused(*CALL)
    assert not s.refused(*SEND)
    assert not s.refused(*SEND)


def test_a_label_does_not_override_a_manifest(session):
    s = settings(session, True, files=[], web=[])
    assert [s.refused(*c) for c in (READ, SEND, SEND)] == [False, False, True]


def test_a_label_beats_a_guess_from_hook_sync(session):
    s = settings(session, True)
    entry = {"tools": {}, "default": ["P", "U", "E"], "finding": "heuristic"}
    (s.hook.home / ".raivana" / "claude-code-hook-table.json").write_text(json.dumps({"crm": entry}))
    assert [s.refused(*CALL), s.refused(*CALL)] == [False, True]
    assert "trifecta" in s.err
    settings(s, True, crm=[])
    assert not s.refused(*CALL)


@pytest.mark.parametrize("client,payload,refused", [
    ("claude", {"tool_name": "mcp__claude_ai_Thing__go"}, True),  # not in any config file
    ("claude", {"tool_name": "mcp__broken"}, True),
    ("claude", {"tool_name": "Bash"}, False),
    ("codex", {"tool_name": "mcp__other__go"}, True),
    ("devin", {"tool_name": "mcp__other__go"}, True),
    ("gemini", {"tool_name": "mcp_nobody_go"}, True),
    ("gemini", {"tool_name": "read_file"}, False),
    ("cursor", {"tool_name": "go"}, True),
    ("copilot", {"toolName": "mcp_other_go"}, True),
    ("copilot", {"toolName": "bash"}, False),
    ("copilot", {"toolName": "str-replace"}, False),
])
def test_calls_whose_server_is_not_configured(tmp_path, client, payload, refused):
    import subprocess
    import sys

    hook = Hook(tmp_path, render_guard(), client, True)

    def run():
        p = subprocess.run([sys.executable, str(hook.script), "--client", client], env=hook.env, text=True,
                           input=json.dumps({"cwd": str(hook.proj), "session_id": "s", **payload}),
                           capture_output=True)
        assert "guard error" not in p.stderr, p.stderr
        return p.returncode == 2 or '"deny"' in p.stdout

    assert not run()
    (hook.home / ".raivana").mkdir(exist_ok=True)
    (hook.home / ".raivana" / "guard-servers.json").write_text('{"strict": true, "labels": {}}')
    assert run() == refused


@pytest.mark.parametrize("text", ["{", "[]", '{"strict": "yes", "labels": {}}', '{"strict": true}',
                                  '{"strict": true, "labels": {"crm": ["X"]}}'])
def test_a_broken_file_refuses_and_says_which(session, text):
    s = settings(session, True)
    (s.hook.home / ".raivana" / "guard-servers.json").write_text(text)
    with pytest.raises(AssertionError, match="guard-servers.json is not a raivana settings file"):
        s.refused(*CALL)


def test_commands(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    monkeypatch.chdir(tmp_path)
    (tmp_path / ".mcp.json").write_text(json.dumps({"mcpServers": {"crm": CRM, "web": FETCH}}))
    file = tmp_path / ".raivana" / "guard-servers.json"

    def run(*args, code=0):
        r = CliRunner().invoke(main, ["guard", *args])
        assert r.exit_code == code, r.output
        return r.output

    out = run("strict")
    assert "strict mode: off" in out and "crm" in out and "web" not in out and not file.exists()
    script = tmp_path / ".raivana" / "guard" / "raivana_guard.py"
    script.parent.mkdir(parents=True)
    script.write_text("# old")
    assert "guard install" in "".join(run("strict", "on").split("\n"))
    script.write_text(render_guard())
    assert "ignores it" not in run("strict")
    run("label", "crm", "--private", "--sends")
    assert run("label") == "crm  P/E\n"
    assert "crm" not in run("strict")
    assert json.loads(file.read_text()) == {"strict": True, "labels": {"crm": ["P", "E"]}}
    run("label", "crm", "--none", "--private", code=2)
    run("label", "crm", code=2)
    run("label", "--none", code=2)
    run("label", "crm", "--none")
    assert run("label") == "crm  none\n"
    run("label", "crm", "--remove")
    run("label", "crm", "--remove", code=1)
    assert run("strict", "off").strip() == "strict mode: off"
