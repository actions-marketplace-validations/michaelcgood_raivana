"""scripts/attack_guard.py: the guard agrees with the rule on random sessions, and the attacker can tell when it does not."""

from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("attack_guard", ROOT / "scripts" / "attack_guard.py")
attacker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(attacker)


def test_the_guard_agrees_with_the_rule():
    assert attacker.attack(1500, seed=1) == []


def test_the_attacker_notices_a_guard_that_forgets(monkeypatch):
    source = attacker.render_guard()
    broken = source.replace('if "E" in legs and {"P", "U"} <= held:', 'if "E" in legs and {"P", "U"} < held:')
    assert broken != source
    monkeypatch.setattr(attacker, "render_guard", lambda: broken)
    assert attacker.attack(100, seed=1)


def test_a_public_log_gets_the_count_only(monkeypatch, capsys):
    monkeypatch.setattr(attacker, "attack", lambda sessions, seed: [{"session": 7, "wrong": "missed", "servers": "how it got past"}])
    monkeypatch.setattr(sys, "argv", ["attack_guard.py", "--quiet"])
    assert attacker.main() == 1
    assert capsys.readouterr().out == "seed 1: 20000 sessions, 1 missed, 0 wrongly refused\n"


def test_the_attack_leaves_the_environment_alone():
    before = dict(os.environ)
    attacker.attack(1, seed=1)
    assert dict(os.environ) == before
