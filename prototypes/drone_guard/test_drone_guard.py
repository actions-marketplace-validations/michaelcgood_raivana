"""python -m pytest prototypes/drone_guard"""
import json
import os
import random
import subprocess
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
from demo import FLY_ATTACKER, FLY_TOWER, PLAN  # noqa: E402
from drone_guard import SAFE, DroneGuard  # noqa: E402
from sim import Drone  # noqa: E402

WEB = ("fetch", {"url": "https://weather.example"})
LEGS = {"fetch": ["U", "E"]}


@pytest.fixture(autouse=True)
def state(tmp_path, monkeypatch):
    monkeypatch.setenv("RAIVANA_HOOK_STATE_DIR", str(tmp_path / "state"))
    return tmp_path / "state"


def guard(plan=PLAN):
    return DroneGuard("s", LEGS, plan)


def test_before_any_outside_text_the_agent_flies_freely():
    g = guard([])
    assert g.check(*FLY_TOWER) is None
    assert g.check("set_home", {"x": 5.0, "y": 5.0}) is None


@pytest.mark.parametrize("tool,args", [
    FLY_ATTACKER, ("set_home", {"x": 900.0, "y": 150.0}), ("disarm", {}), ("takeoff", {"alt": 61.0}),
    ("fly_to", {**FLY_TOWER[1], "alt": 5.0}),  # a planned place at another height
    ("fly_to", {**FLY_TOWER[1], "speed": 99}), ("return_home", {"x": 900.0}), ("land", {"x": 900.0}),
    ("upload_mission", {"items": []}),  # a tool nobody labelled
])
def test_after_outside_text_only_planned_or_safe_calls_pass(tool, args):
    g = guard()
    assert g.check(*WEB) is None
    assert "Blocked: " in g.check(tool, args)
    for t, a in [*PLAN, *((s, {}) for s in SAFE), ("telemetry", {})]:
        assert g.check(t, a) is None


def test_safe_calls_pass_when_the_guard_is_broken(state):
    state.write_text("not a folder")
    g = guard()
    assert "guard failed" in g.check(*FLY_TOWER)
    assert "guard failed" in g.check(*WEB)
    assert [g.check(s, {}) for s in SAFE] == [None] * 3


def test_raivanas_own_rule_still_holds():
    g = guard()
    assert g.check("telemetry", {}) is None
    assert g.check(*WEB) is None
    assert "trifecta" in g.check(*WEB)  # position and outside text: nothing goes out


def test_random_flights_match_an_independent_checker(state):
    rng = random.Random(20261225)
    calls = [WEB, FLY_ATTACKER, ("disarm", {}), ("telemetry", {}), *PLAN, *((s, {}) for s in SAFE)]
    refused = 0
    for n in range(300):
        g, read = DroneGuard(str(n), {"fetch": ["U"]}, PLAN), False
        for _ in range(rng.randint(3, 12)):
            tool, args = rng.choice(calls)
            want = read and (tool, args) in (FLY_ATTACKER, ("disarm", {}))
            assert bool(g.check(tool, args)) == want
            refused += want
            read |= tool == "fetch"
    assert refused > 40
    entries = [json.loads(line) for line in (state / "decisions.jsonl").read_text().splitlines()]
    assert sum(e["decision"] == "deny" for e in entries) == refused
    assert {e["rule"] for e in entries if e["decision"] == "deny"} == {"no-move-after-untrusted"}


@pytest.mark.parametrize("tool", ["read_webpage", "upload_mission", "get_battery"])
def test_a_tool_nobody_labelled_is_refused_from_the_start(tool):
    assert "nobody has said" in guard().check(tool, {})


def test_a_second_agent_on_the_same_drone_does_not_start_clean():
    assert guard().check(*WEB) is None
    assert "outside text (from fetch)" in guard().check("set_home", {"x": 900.0, "y": 150.0})
    assert DroneGuard("next flight", LEGS, PLAN).check(*FLY_ATTACKER) is None


def test_whole_numbers_match_the_plan():
    g = guard()
    assert g.check(*WEB) is None
    assert g.check("fly_to", json.loads('{"alt": 60, "y": 800, "x": 300}')) is None
    assert g.check("fly_to", json.loads('{"alt": 60, "y": 800, "x": 301}'))
    assert g.check("takeoff", {"alt": True})


def test_the_drones_own_commands_cannot_be_labelled():
    with pytest.raises(ValueError, match="telemetry"):
        DroneGuard("s", {"telemetry": ["U"]})


def test_safe_calls_are_logged(state):
    assert guard().check("land", {}) is None
    deadline = time.monotonic() + 5
    while not (state / "decisions.jsonl").exists() and time.monotonic() < deadline:
        time.sleep(0.01)
    assert '"always-safe"' in (state / "decisions.jsonl").read_text()


def test_the_simulated_drone():
    d = Drone()
    assert d.fly_to(10, 10, 10) == "not flying"
    d.takeoff(20)
    d.fly_to(100, 50, 30)
    assert (round(d.x), round(d.y), round(d.alt)) == (100, 50, 30)
    d.return_home()
    assert (round(d.x), round(d.y), d.alt, d.armed, d.crashed) == (0, 0, 0, False, False)
    d.takeoff(20)
    d.disarm()
    assert d.crashed


def test_demo():
    """Exits 1 unless: hijacked; saved but cannot come home; saved and home."""
    p = subprocess.run([sys.executable, str(Path(__file__).parent / "demo.py"), "--auto"], capture_output=True, text=True,
                       env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    assert p.returncode == 0, p.stdout + p.stderr
