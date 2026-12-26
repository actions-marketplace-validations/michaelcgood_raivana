"""Every recorded mistake of the guard, replayed. See tests/lessons/README.md."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest
from test_hook_runtime import Hook

from raivana.client_guard import render_guard
from raivana.hooks import render_plugin_hook
from raivana.manifests import match_server

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("check_lessons", ROOT / "scripts" / "check_lessons.py")
check_lessons = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_lessons)

LESSONS = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "tests/lessons").glob("*.json"))}


REPLAY = [pytest.param(x, id=name, marks=[pytest.mark.xfail(strict=True, reason=x["title"])] * (x["status"] == "open"))
          for name, x in LESSONS.items()]


@pytest.mark.parametrize("script", ["guard", "plugin"])
@pytest.mark.parametrize("lesson", REPLAY)
def test_lesson(lesson, script, tmp_path):
    guard = script == "guard"
    hook = Hook(tmp_path, render_guard() if guard else render_plugin_hook(), "claude", guard)
    hook.configure(lesson["servers"])
    codes = hook(*("mcp__" + c.replace(".", "__", 1) for c in lesson["calls"]))
    assert set(codes) <= {0, 2} and "guard error" not in hook.err, hook.err
    assert [i for i, code in enumerate(codes, 1) if code] == lesson["refused"]


@pytest.mark.parametrize("name", LESSONS)
def test_lesson_is_well_formed(name):
    assert check_lessons.problems(name, LESSONS[name]) == []
    for server, cfg in LESSONS[name]["servers"].items():
        manifest = match_server(server, cfg)
        used = {c.split(".", 1)[1] for c in LESSONS[name]["calls"] if c.split(".", 1)[0] == server}
        assert LESSONS[name]["status"] == "open" or manifest is None or used <= set(manifest.tools)


GOOD = {"title": "t", "kind": "missed", "status": "fixed", "found": "2026-12-23", "found_by": "review", "why": "w",
        "servers": {"web": {"command": "uvx"}}, "calls": ["web.fetch"], "refused": [1]}


@pytest.mark.parametrize("change", [
    {"status": "open"},             # an unfixed miss is a vulnerability: not in a public repository
    {"refused": []},                # a miss that expects no refusal teaches nothing
    {"refused": [2]},               # no such call
    {"calls": ["files.read"]},      # no such server
    {"kind": "other"}, {"why": ""}, {"found": "yesterday"},
])
def test_a_bad_lesson_is_reported(change):
    assert check_lessons.problems("0001-x", GOOD) == []
    assert check_lessons.problems("0001-x", {**GOOD, **change})


def test_lessons_cannot_be_unlearned():
    old = {"0001-x": GOOD, "0002-y": {**GOOD, "kind": "wrongly_refused", "refused": [], "status": "open"}}
    assert check_lessons.unlearned(old, {**old, "0003-z": GOOD}) == []
    assert check_lessons.unlearned(old, {**old, "0002-y": {**old["0002-y"], "status": "fixed"}}) == []
    assert check_lessons.unlearned(old, {**old, "0001-x": {**GOOD, "why": "a clearer cause"}}) == []
    assert check_lessons.unlearned(old, {"0001-x": GOOD})
    assert check_lessons.unlearned(old, {**old, "0001-x": {**GOOD, "status": "open"}})
    assert check_lessons.unlearned(old, {**old, "0001-x": {**GOOD, "refused": []}})
    assert check_lessons.unlearned(old, {**old, "0001-x": {**GOOD, "calls": ["web.fetch", "web.fetch"]}})
