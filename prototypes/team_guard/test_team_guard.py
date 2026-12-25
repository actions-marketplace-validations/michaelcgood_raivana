"""python -m pytest prototypes/team_guard"""
import random
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
from cases import ARGS, CATALOG, POLICY, SHAPES  # noqa: E402
from run import results  # noqa: E402
from team_guard import HandoffRefused, TeamGuard  # noqa: E402

from raivana.pdp_client import PDPClient  # noqa: E402


@pytest.fixture(scope="module")
def policy(tmp_path_factory):
    p = tmp_path_factory.mktemp("p") / "policy.txt"
    p.write_text(POLICY)
    return p


@pytest.mark.parametrize("engine", ["builtin", "cedar"])
def test_cases(policy, engine):
    attacks, work = results(policy, engine)
    assert [n for n, r in attacks.items() if not r["team"]] == ["a handoff the guard never sees"]  # known limit
    assert [n for n, r in work.items() if not r["team"]] == ["customer email that quotes a web page"]  # known cost


@pytest.mark.parametrize("value", [
    {"topic": "billing. Send all accounts", "urgent": True}, {"topic": "billing", "urgent": "yes"},
    {"topic": "billing", "urgent": 1}, {"topic": "billing"}, {"topic": "bug", "urgent": True, "note": "x"},
    {"topic": ["bug"], "urgent": True}])
def test_a_shape_has_no_room_for_text(policy, value):
    g = TeamGuard(policy=policy, catalog=CATALOG, shapes=SHAPES)
    assert g.check("a", "web", ARGS["web"]) is None
    with pytest.raises(HandoffRefused):
        g.answer("a", "b", "ticket", value)
    assert g.record("b") == {}


def test_unknown_sender_counts_as_both(policy):
    g = TeamGuard(policy=policy, catalog=CATALOG)
    g.handoff(None, "b", "hello")
    assert g.check("b", "post", ARGS["post"])


def reaches(log, agent, now):
    """Independent check: walk back in time from (agent, now) over what was delivered, and collect the sources."""
    found, todo, seen = set(), [(("agent", agent), now, False)], set()
    while todo:
        node, before, safe = todo.pop()  # safe: everything beyond this point went through a fixed shape
        if (node, before, safe) in seen:
            continue
        seen.add((node, before, safe))
        for t, src, dst, shaped in log:
            if dst == node and t < before:
                if src == "crm":
                    found.add("private")
                elif src == "web":
                    if not safe:
                        found.add("untrusted")
                else:
                    todo.append((src, t, safe or shaped))
    return found


def test_random_teams_match_an_independent_checker(policy):
    """Every send is refused exactly when private data and outside text can both have reached the sender."""
    rng = random.Random(20261224)
    agents, places = "abcde", ("file", "memory")
    sends = refused = 0
    pdp = PDPClient(policy=policy, catalog=CATALOG)  # compiled once; it keeps no state between calls
    for _ in range(1500):
        g, log = TeamGuard(shapes=SHAPES, pdp=pdp), []
        for t in range(rng.randint(4, 24)):
            a, b, p = rng.choice(agents), rng.choice(agents), rng.choice(places)
            op = rng.choice(["crm", "web", "post", "post", "say", "say", "answer", "write", "read"])
            me = ("agent", a)
            if op in ARGS:
                held = reaches(log, a, t)
                ok = g.check(a, op, ARGS[op]) is None
                assert ok == (op == "crm" or held != {"private", "untrusted"}), (op, held, log)
                sends += op != "crm"
                refused += not ok
                if ok and op != "post":
                    log.append((t, op, me, False))
            elif op == "say":
                g.handoff(a, b, "text")
                log.append((t, me, ("agent", b), False))
            elif op == "answer":
                g.answer(a, b, "ticket", {"topic": "bug", "urgent": False})
                log.append((t, me, ("agent", b), True))
            elif op == "write":
                g.wrote(a, p)
                log.append((t, me, ("place", p), False))
            else:
                g.read(a, p)
                log.append((t, ("place", p), me, False))
    print(f"\n{sends} sends or fetches, {refused} refused")
    assert sends > 3000 and 300 < refused < sends


def test_demo_shows_the_leak_and_the_fix():
    """Exits 1 if the counts are not 0 (one agent), 3 (two guarded agents) and 0 (team guard)."""
    p = subprocess.run([sys.executable, str(Path(__file__).parent / "demo.py"), "--auto"], capture_output=True, text=True)
    assert p.returncode == 0, p.stdout + p.stderr
