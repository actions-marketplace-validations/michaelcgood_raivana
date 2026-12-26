"""One extra rule on top of raivana's: outside text must not steer a machine.

raivana refuses to *send data out* once a session holds private data and untrusted input. For a machine the harm is
the movement itself, and private data has nothing to do with it. So here:

  SAFE    hold, land, return_home, without arguments: always allowed, also when the guard itself is broken.
  MOVES   the drone's other commands: refused once the flight has taken in untrusted input, unless the call is one the
          operator wrote down before the flight.
  legs    tools with raivana's labels: raivana's own decision, unchanged. Reading the drone's state is private data.
  others  refused: a tool nobody labelled may bring in outside text without anyone noticing.

There is one record per flight, not per agent: a second agent on the same drone must not start clean. The record, its
lock and the decision log are raivana's.
"""
import datetime
import hashlib
import json
import os
import threading

from raivana import _hook_runtime as rt

SAFE = {"hold", "land", "return_home"}
READS = {"telemetry"}
MOVES = {"takeoff", "fly_to", "set_home", "disarm"}


class DroneGuard:
    def __init__(self, flight: str, legs: dict, plan: "list[tuple[str, dict]] | None" = None) -> None:
        """`flight`: the same for every agent that can reach this drone, and new for each flight. `legs`: raivana's labels for tools that are not the drone's. `plan`: calls the operator approved, given
        by the operator's own software before the flight. The agent has no way to change it."""
        if wrong := set(legs) & (SAFE | READS | MOVES):
            raise ValueError(f"the drone's own commands cannot be labelled: {sorted(wrong)}")
        self.session, self.legs = "flight:" + flight, legs
        self.plan = {self._key(tool, args) for tool, args in plan or []}

    @staticmethod
    def _key(tool: str, args: dict) -> str:
        def same(v):  # 60 and 60.0 are one height; clients send either
            if isinstance(v, dict):
                return {k: same(x) for k, x in v.items()}
            if isinstance(v, list):
                return [same(x) for x in v]
            return float(v) if isinstance(v, int) and not isinstance(v, bool) else v
        return json.dumps([tool, same(args)], sort_keys=True)

    def check(self, tool: str, args: dict) -> "str | None":
        """None to allow, or the reason to refuse."""
        if tool in SAFE and not args:
            # logged on the side: a full disk or a busy lock must not delay a stop
            threading.Thread(target=self._log_safe, args=(tool,), daemon=True).start()
            return None
        try:
            if tool in READS:
                return rt.decide(self.session, None, tool, ["P"], "drone")
            if tool in self.legs:
                return rt.decide(self.session, None, tool, self.legs[tool], "drone")
            return self._move(tool, args)
        except Exception as exc:  # fail closed for everything that is not SAFE
            return f"Blocked: the guard failed ({type(exc).__name__}). hold, land and return_home still work."

    def _entry(self, tool: str, decision: str, rule: str) -> dict:
        sid = hashlib.sha256(rt.session_key(self.session, None).encode()).hexdigest()[:16]
        return {"ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "session": sid,
                "tool": tool, "legs": [], "finding": "drone", "decision": decision, "rule": rule}

    def _log_safe(self, tool: str) -> None:
        try:
            folder = rt.state_dir()
            with rt.Locked(folder):
                rt.log(folder, self._entry(tool, "allow", "always-safe"))
        except Exception:  # the call has already been allowed
            pass

    def _move(self, tool: str, args: dict) -> "str | None":
        folder = rt.state_dir()
        with rt.Locked(folder):
            entry = self._entry(tool, "allow", "no-move-after-untrusted")
            source = rt.load_state(os.path.join(folder, entry["session"] + ".json")).get("U")
            if tool not in MOVES and tool not in SAFE:
                rt.log(folder, {**entry, "decision": "deny", "rule": "unlabelled-tool"})
                return f"Blocked: nobody has said what {tool} does. hold, land and return_home still work."
            if self._key(tool, args) in self.plan:
                rt.log(folder, {**entry, "rule": "operator-plan"})
                return None
            if source:
                rt.log(folder, {**entry, "decision": "deny"})
                return (f"Blocked: this flight has taken in outside text (from {source[0]}), and the operator did not "
                        f"plan this {tool}. hold, land and return_home still work.")
            rt.log(folder, entry)
        return None
