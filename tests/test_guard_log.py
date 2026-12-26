"""`raivana guard log` tells what really happened: it reads logs that the real guard script wrote."""
from __future__ import annotations

import json

import pytest
from click.testing import CliRunner
from test_hook_runtime import FETCH, Hook

from raivana.cli import main
from raivana.client_guard import render_guard

FILES = {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", "/w"]}
READ, SEND = "mcp__files__read_file", "mcp__web__fetch"


@pytest.fixture
def hook(tmp_path, monkeypatch):
    h = Hook(tmp_path, render_guard(), "claude", True)
    h.configure({"files": FILES, "web": FETCH})
    monkeypatch.setenv("RAIVANA_HOOK_STATE_DIR", str(h.state))
    return h


def log(*args, code=0):
    result = CliRunner().invoke(main, ["guard", "log", *args])
    assert result.exit_code == code, result.output
    return result.output


def test_a_refusal_names_what_the_session_had_read(hook):
    assert hook(READ, SEND, SEND) == [0, 0, 2]
    out = log()
    assert "3 calls in 1 sessions" in out and "1 refused" in out
    assert "refused  web.fetch" in out and "private data from files.read_file" in out
    assert "untrusted input from web.fetch" in out
    assert "allowed" not in out and log("--all").count("allowed") == 2
    entry = json.loads(log("--json"))
    assert entry["private_from"] == ["files.read_file"] and entry["untrusted_from"] == ["web.fetch"]


def test_nothing_recorded_creates_nothing(tmp_path, monkeypatch):
    monkeypatch.setenv("RAIVANA_HOOK_STATE_DIR", str(tmp_path / "none"))
    assert "recorded nothing yet" in log() and not (tmp_path / "none").exists()


def test_a_changed_removed_or_torn_line_is_reported(hook):
    hook(READ, SEND, SEND)
    path = hook.state / "decisions.jsonl"
    lines = path.read_text().splitlines()
    for broken in ([lines[0].replace("read_file", "list_all"), *lines[1:]], [lines[0], lines[2]], [*lines, '{"ts": "20']):
        path.write_text("\n".join(broken) + "\n")
        assert "1 line(s) of the log are damaged" in log(code=1)
    path.write_text("\n".join(lines) + "\n")
    log()


def test_the_chain_continues_across_a_moved_log(hook):
    hook(READ)
    (hook.state / "decisions.jsonl").rename(hook.state / "decisions.previous.jsonl")
    first = json.loads((hook.state / "decisions.previous.jsonl").read_text())["hash"]
    import hashlib
    entry = {"ts": "2026-12-26T00:00:00+00:00", "session": "x", "tool": "a\x1b[2Jb", "legs": ["U"], "decision": "allow",
             "prev": first}
    entry["hash"] = hashlib.sha256((first + json.dumps(entry, sort_keys=True)).encode()).hexdigest()
    (hook.state / "decisions.jsonl").write_text(json.dumps(entry, sort_keys=True) + "\n")
    assert "a?[2Jb" in log("--all") and "\x1b" not in log("--all")
