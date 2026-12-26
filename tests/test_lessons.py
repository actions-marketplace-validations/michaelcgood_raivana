"""Every recorded mistake of the guard, replayed. See tests/lessons/README.md."""

from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
from test_hook_runtime import Hook

from raivana.client_guard import render_guard
from raivana.hooks import render_plugin_hook

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("check_lessons", ROOT / "scripts" / "check_lessons.py")
check_lessons = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_lessons)

LESSONS = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "tests/lessons").glob("*.json"))}


def as_client(server):
    """Claude Code replaces what a tool name cannot hold: the server `my files` has the tool mcp__my_files__read_file."""
    return re.sub("[^a-zA-Z0-9_-]", lambda m: "_" * (len(m.group().encode("utf-16-le")) // 2), server)


def replay(lesson, script, tmp_path):
    """The calls this guard script refused. An error also refuses a call, but it is not the right answer."""
    folder = tmp_path / script
    folder.mkdir()
    hook = Hook(folder, render_guard() if script == "guard" else render_plugin_hook(), "claude", script == "guard")
    hook.configure(lesson["servers"])
    refused = []
    for i, entry in enumerate(lesson["calls"], 1):
        server, tool, arguments = check_lessons.call(entry, lesson["servers"])
        payload = {"session_id": "s", "cwd": str(hook.proj), "tool_name": f"mcp__{as_client(server)}__{tool}"}
        if arguments is not None:
            payload["tool_input"] = arguments
        p = subprocess.run([sys.executable, str(hook.script), *hook.argv], input=json.dumps(payload), env=hook.env,
                           capture_output=True, encoding="utf-8", timeout=60)
        assert p.returncode in (0, 2) and "guard error" not in p.stderr and "hook error" not in p.stderr, p.stderr
        if p.returncode:
            refused.append(i)
    return refused


def check(lesson, tmp_path):
    got = {script: replay(lesson, script, tmp_path) for script in ("guard", "plugin")}
    right = {script for script, refused in got.items() if refused == lesson["refused"]}
    if lesson["status"] == "open":
        assert right != set(got), "this lesson is learned: set its status to fixed"
    else:
        assert right == set(got), got


@pytest.mark.parametrize("name", LESSONS)
def test_lesson(name, tmp_path):
    assert check_lessons.problems(name, LESSONS[name]) == []
    check(LESSONS[name], tmp_path)


def test_a_replay_passes_arguments_on(tmp_path):
    """The mistake fixed in 0.3.13: the guard has to see the path to know that a write stays on this machine."""
    lesson = {"servers": {"docs": {"command": "npx", "args": ["-y", "@upstash/context7-mcp"]},
                          "files": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", "/w"]}},
              "calls": ["docs.query-docs", "files.read_text_file", "files.write_file"]}
    assert replay(lesson, "guard", tmp_path) == [3]
    path = "/work/app/notes.md" if os.name != "nt" else "D:\\work\\app\\notes.md"
    lesson["calls"][2] = {"call": "files.write_file", "arguments": {"path": path, "content": "x"}}
    assert replay(lesson, "plugin", tmp_path) == []


@pytest.mark.parametrize("script", ["guard", "plugin"])
def test_a_crash_is_not_a_refusal(script, tmp_path, monkeypatch):
    for name in ("render_guard", "render_plugin_hook"):
        source = globals()[name]()
        broken = source.replace('return ("Blocked by raivana', 'raise RuntimeError("bug")\n            return ("Blocked by raivana')
        assert broken != source
        monkeypatch.setitem(globals(), name, lambda broken=broken: broken)
    with pytest.raises(AssertionError, match="error"):
        replay(LESSONS["0001-folder-name-hid-a-private-read"], script, tmp_path)


def test_an_open_lesson_fails_once_it_is_learned(tmp_path):
    learned = LESSONS["0002-second-web-fetch-refused"]
    with pytest.raises(AssertionError, match="set its status to fixed"):
        check({**learned, "status": "open"}, tmp_path)


@pytest.mark.parametrize("wrong", ["guard", "plugin"])
def test_one_wrong_script_keeps_a_lesson_open(wrong, tmp_path, monkeypatch):
    lesson = {**LESSONS["0002-second-web-fetch-refused"], "status": "open"}
    monkeypatch.setitem(globals(), "replay", lambda _lesson, script, _tmp: [2] if script == wrong else [])
    check(lesson, tmp_path)
    with pytest.raises(AssertionError):
        check({**lesson, "status": "fixed"}, tmp_path)


GOOD = {"title": "t", "kind": "missed", "status": "fixed", "found": "2026-12-23", "found_by": "review", "why": "w",
        "servers": {"web": {"command": "uvx"}}, "calls": ["web.fetch"], "refused": [1]}


@pytest.mark.parametrize("change", [
    {"status": "open"},             # an unfixed miss is a vulnerability: not in a public repository
    {"refused": []},                # a miss that expects no refusal teaches nothing
    {"refused": [2]},               # no such call
    {"calls": ["files.read"]},      # no such server
    {"refused": [1, 1]}, {"refused": [True]}, {"refused": [[1]]},
    {"calls": ["web"]}, {"calls": ["web."]}, {"calls": [1]}, {"calls": []}, {"calls": [{"call": "web.fetch"}]},
    {"servers": None}, {"servers": {"web": "uvx"}},
    {"kind": "other"}, {"why": ""}, {"found": "yesterday"}, {"found": "2026-99-99"}, {"found": "20261223"}, {"extra": 1},
])
def test_a_bad_lesson_is_reported(change):
    assert check_lessons.problems("0001-x", GOOD) == []
    assert check_lessons.problems("0001-x", {**GOOD, **change})


def test_lessons_cannot_be_unlearned():
    old = {"0001-x": GOOD, "0002-y": {**GOOD, "kind": "wrongly_refused", "refused": [], "status": "open"}}
    assert check_lessons.unlearned(old, {**old, "0003-z": GOOD}) == []
    assert check_lessons.unlearned(old, {**old, "0002-y": {**old["0002-y"], "status": "fixed"}}) == []
    assert check_lessons.unlearned(old, {**old, "0001-x": {**GOOD, "why": "a clearer cause"}}) == []
    assert check_lessons.unlearned(old, {**old, "0002-same-number": GOOD}) == []  # two pull requests can meet
    assert check_lessons.unlearned(old, {"0001-x": GOOD})
    assert check_lessons.unlearned(old, {**old, "0001-x": {**GOOD, "status": "open"}})
    assert check_lessons.unlearned(old, {**old, "0001-x": {**GOOD, "refused": []}})
    assert check_lessons.unlearned(old, {**old, "0001-x": {**GOOD, "calls": ["web.fetch", "web.fetch"]}})
