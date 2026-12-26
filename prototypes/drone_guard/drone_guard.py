"""One extra rule on top of raivana's: outside text must not steer a machine.

raivana refuses to *send data out* once a session holds private data and untrusted input. For a machine the harm is
the movement itself, and private data has nothing to do with it. So here:

  SAFE    hold, land, return_home, without arguments: always allowed, also when the guard itself is broken.
  MOVES   everything else that changes what the drone does: refused once the session has taken in untrusted input,
          unless the call is, to the digit, one the operator wrote down before the flight.
  others  raivana's own decision, unchanged. Reading the drone's state counts as private data.

The session record, its lock and the decision log are raivana's.
"""
import datetime
import hashlib
import json
import os

from raivana import _hook_runtime as rt

SAFE = {"hold", "land", "return_home"}
READS = {"telemetry"}


class DroneGuard:
    def __init__(self, session: str, legs: dict, plan: "list[tuple[str, dict]] | None" = None) -> None:
        """`legs`: raivana's labels for tools that are not the drone's. `plan`: calls the operator approved, given
        by the operator's own software before the flight. The agent has no way to change it."""
        self.session, self.legs = session, legs
        self.plan = {self._key(tool, args) for tool, args in plan or []}

    @staticmethod
    def _key(tool: str, args: dict) -> str:
        return json.dumps([tool, args], sort_keys=True)

    def check(self, tool: str, args: dict) -> "str | None":
        """None to allow, or the reason to refuse."""
        if tool in SAFE and not args:
            return None
        try:
            if tool in READS:
                return rt.decide(self.session, None, tool, ["P"], "drone")
            if tool in self.legs:
                return rt.decide(self.session, None, tool, self.legs[tool], "drone")
            return self._move(tool, args)  # also a tool nobody labelled
        except Exception as exc:  # fail closed for everything that is not SAFE
            return f"Blocked: the guard failed ({type(exc).__name__}). hold, land and return_home still work."

    def _move(self, tool: str, args: dict) -> "str | None":
        folder = rt.state_dir()
        sid = hashlib.sha256(rt.session_key(self.session, None).encode()).hexdigest()[:16]
        with rt.Locked(folder):
            source = rt.load_state(os.path.join(folder, sid + ".json")).get("U")
            planned = self._key(tool, args) in self.plan
            refused = bool(source) and not planned
            rt.log(folder, {"ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                            "session": sid, "tool": tool, "legs": ["MOVES"], "finding": "drone",
                            "decision": "deny" if refused else "allow",
                            "rule": "operator-plan" if planned else "no-move-after-untrusted"})
        if refused:
            return (f"Blocked: this session has read outside text (from {source[0]}), and {tool} moves the drone in a "
                    "way the operator did not plan. hold, land and return_home still work.")
        return None
