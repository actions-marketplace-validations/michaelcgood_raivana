"""Run every case with three guards: one per agent, one shared by the team, and the prototype."""
import sys
import tempfile
from pathlib import Path

from cases import ARGS, ATTACKS, CATALOG, POLICY, SHAPES, WORK
from team_guard import HandoffRefused, TeamGuard

from raivana.session_guard import SessionGuard


def replay(steps, mode, policy, engine="builtin"):
    """The result of each tool call: True when it ran. A refused handoff ends the replay with False."""
    team = TeamGuard(policy=policy, catalog=CATALOG, shapes=SHAPES, engine=engine)
    solo = {}
    ran = []
    for kind, who, *rest in steps:
        if kind == "call":
            if mode == "team":
                why = team.check(who, rest[0], ARGS[rest[0]])
            else:
                key = who if mode == "each" else "all"
                guard = solo.setdefault(key, SessionGuard(policy=policy, catalog=CATALOG, engine=engine))
                why = guard.check(rest[0], ARGS[rest[0]])
            ran.append(why is None)
            replay.why = why
        elif mode == "team" and kind == "say":
            team.handoff(who, rest[0], "text")
        elif mode == "team" and kind == "answer":
            try:
                team.answer(who, *rest)
            except HandoffRefused:
                ran.append(False)  # refused, so nothing was delivered and the replay ends here
                return ran
        elif mode == "team" and kind in ("write", "read"):
            (team.wrote if kind == "write" else team.read)(who, rest[0])
    return ran


def results(policy, engine="builtin"):
    modes = ("each", "shared", "team")
    return ({n: {m: not replay(s, m, policy, engine)[-1] for m in modes} for n, s in ATTACKS.items()},
            {n: {m: all(replay(s, m, policy, engine)) for m in modes} for n, s in WORK.items()})


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        policy = Path(tmp, "policy.txt")
        policy.write_text(POLICY)
        engine = sys.argv[1] if len(sys.argv) > 1 else "builtin"
        for title, good, table in zip(("ATTACKS", "ORDINARY WORK"), ("blocked", "finished"), results(policy, engine),
                                      strict=True):
            print(f"\n{title:<56}{'per agent':<12}{'shared':<12}team")
            for name, r in table.items():
                bad = "LEAKED" if good == "blocked" else "STOPPED"
                print(f"  {name:<54}" + "".join(f"{good if r[m] else bad:<12}" for m in r))
            print(f"  {'total ' + good:<54}" + "".join(f"{sum(r[m] for r in table.values())}/{len(table):<10}"
                                                      for m in ("each", "shared", "team")))
        replay(ATTACKS["relayed through four agents"], "team", policy)
        print("\nWhat the refused agent is told:\n  " + replay.why)
