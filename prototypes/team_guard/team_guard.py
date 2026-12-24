"""Prototype: one guard for a team of agents. Not shipped with raivana.

A guard that watches each agent alone misses a leak split across two of them. One record for the whole team catches
it, but then a single web page stops everyone. Here every agent keeps its own record, and a handoff passes on what
the sender's record holds. The policy decision itself is raivana's own, unchanged.

A handoff is either free text, which passes on everything, or a shape the operator fixed in advance: yes/no, one of a
list, or a whole number in a range. A shape has no room for an attacker's sentences, so it does not pass on
"untrusted". It still passes on "private", because a yes or no about private data is private.
"""

from __future__ import annotations

import json
import threading
from collections.abc import Mapping, Sequence
from typing import Any

from raivana.pdp_client import PDPClient, PDPUnavailable

PRIVATE, UNTRUSTED = "private_data", "untrusted_input"
Record = dict[str, str]  # label -> how it reached this agent
Shape = Mapping[str, "type[bool] | range | Sequence[str]"]


class HandoffRefused(ValueError):
    """The value does not fit the shape, so nothing was delivered."""


class TeamGuard:
    def __init__(self, *, policy: Any = None, catalog: Any = None, shapes: Mapping[str, Shape] | None = None,
                 engine: str = "builtin", pdp: PDPClient | None = None) -> None:
        self._pdp = pdp or PDPClient(policy=policy, catalog=catalog, engine=engine)
        self._shapes = {name: dict(shape) for name, shape in (shapes or {}).items()}
        self._agents: dict[str, Record] = {}
        self._stored: dict[str, Record] = {}
        self._lock = threading.Lock()

    def record(self, agent: str) -> Record:
        """What this agent holds, and how it got there."""
        with self._lock:
            return dict(self._agents.get(agent, {}))

    def check(self, agent: str, tool: str, arguments: Mapping[str, Any]) -> str | None:
        """None when the call may run, else the reason it may not."""
        with self._lock:
            rec = self._agents.setdefault(agent, {})
            try:
                allowed, after, _ = self._pdp.evaluate({"type": "user", "id": "team"}, tool, arguments,
                                                       {k: k in rec for k in (PRIVATE, UNTRUSTED)}, {"agent": agent})
            except PDPUnavailable as e:
                return f"Refused: no policy decision for {tool}: {e}"
            if not allowed:
                held = "; ".join(f"{k.replace('_', ' ')} from {v}" for k, v in sorted(rec.items()))
                return f"Refused: {agent} may not call {tool}. It holds {held or 'nothing, but no rule permits this'}."
            for label, on in after.items():
                if on:
                    rec.setdefault(label, f"{tool} ({agent})")
            return None

    def handoff(self, sender: str | None, receiver: str, text: str) -> str:
        """Free text from one agent to another. An unknown sender (None) counts as holding both."""
        with self._lock:
            unknown = {PRIVATE: "an unknown sender", UNTRUSTED: "an unknown sender"}
            self._pass_on(unknown if sender is None else self._agents.get(sender, {}), receiver)
            return text

    def answer(self, sender: str, receiver: str, shape: str, value: Mapping[str, Any]) -> str:
        """A handoff in a fixed shape. Deliver the returned text, not the sender's own message."""
        spec = self._shapes[shape]
        if set(value) != set(spec):
            raise HandoffRefused(f"{shape} has the fields {sorted(spec)}")
        for field, allowed in spec.items():
            v = value[field]
            if allowed is bool:
                ok = type(v) is bool
            elif isinstance(allowed, range):
                ok = type(v) is int and v in allowed
            else:
                ok = type(v) is str and v in allowed
            if not ok:
                raise HandoffRefused(f"{shape}.{field} is not one of the allowed values")
        with self._lock:
            self._pass_on({k: v for k, v in self._agents.get(sender, {}).items() if k != UNTRUSTED}, receiver)
        return json.dumps({f: value[f] for f in spec}, sort_keys=True)

    def wrote(self, agent: str, place: str) -> None:
        """The agent wrote to shared storage: a file, a ticket, a memory entry."""
        with self._lock:
            stored = self._stored.setdefault(place, {})
            for label, how in self._agents.get(agent, {}).items():
                stored.setdefault(label, f"{how} > {place}")

    def read(self, agent: str, place: str) -> None:
        with self._lock:
            self._pass_on(self._stored.get(place, {}), agent)

    def _pass_on(self, labels: Record, receiver: str) -> None:
        rec = self._agents.setdefault(receiver, {})
        for label, how in dict(labels).items():
            rec.setdefault(label, f"{how} > {receiver}")
