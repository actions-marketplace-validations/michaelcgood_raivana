"""Raivana for smolagents: guard an agent's tools so a call that would complete the lethal trifecta is refused.

smolagents has no hook that runs before a tool call, so the tools themselves are wrapped. Each wrapped tool asks an
OpenID AuthZEN 1.0 policy decision point whether the call may run in this session, and returns the refusal in place
of the tool's output when it may not. The model sees the refusal and carries on::

    from smolagents import CodeAgent, ToolCallingAgent, ToolCollection
    from raivana.smolagents_tools import RaivanaGuard

    guard = RaivanaGuard(policy="policy.txt", catalog="catalog.json")
    agent = ToolCallingAgent(tools=guard.wrap([query_customers, fetch_url, http_post]), model=model)

    with ToolCollection.from_mcp(server_parameters, trust_remote_code=True) as mcp:
        agent = CodeAgent(tools=guard.wrap(mcp.tools), model=model)

    # or against a running `raivana serve-authzen`
    RaivanaGuard(endpoint="http://127.0.0.1:8080")

Wrap every tool the agent can call; a tool that isn't wrapped is neither checked nor counted. Wrapped tools keep their
name, description and inputs, so the model sees the same tools, and they work in both ``ToolCallingAgent`` and
``CodeAgent``.

One guard holds one session: the legs (private data read, untrusted input taken in) of every call it permitted. Use
one guard per conversation, or call ``guard.reset()`` between unrelated ones. Decisions are made one at a time, so
tool calls smolagents runs in parallel can't slip past each other.

Needs ``pip install "raivana[smolagents]"``.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

try:
    from smolagents import Tool
except ImportError as e:  # pragma: no cover - exercised when smolagents is not installed
    raise ImportError('The smolagents guard needs smolagents: pip install "raivana[smolagents]"') from e

from .session_guard import SessionGuard

__all__ = ["GuardedTool", "RaivanaGuard"]


class RaivanaGuard(SessionGuard):
    """Decides tool calls against a Raivana policy and keeps the session; ``wrap`` guards a list of tools.

    Takes the arguments of :class:`raivana.session_guard.SessionGuard`; ``subject_id`` defaults to ``smolagents-user``.
    """

    def __init__(self, *, subject_id: str = "smolagents-user", **kwargs: Any) -> None:
        super().__init__(subject_id=subject_id, **kwargs)

    def wrap(self, tools: Iterable[Tool]) -> list[GuardedTool]:
        """Guard each tool. Tools that are already guarded are re-pointed at this guard."""
        return [GuardedTool(t.inner if isinstance(t, GuardedTool) else t, self) for t in tools]


class GuardedTool(Tool):
    """A smolagents tool that asks a :class:`RaivanaGuard` before running the tool it wraps."""

    skip_forward_signature_validation = True

    def __init__(self, inner: Tool, guard: RaivanaGuard) -> None:
        self.inner = inner
        self.guard = guard
        self.name = inner.name
        self.description = inner.description
        self.inputs = inner.inputs
        self.output_type = inner.output_type
        super().__init__()

    def forward(self, *args: Any, **kwargs: Any) -> Any:
        arguments = dict(kwargs)
        if args:
            if len(args) == 1 and isinstance(args[0], dict) and not kwargs:
                arguments = dict(args[0])
            else:
                arguments.update(zip(self.inputs, args, strict=False))
        refusal = self.guard.check(self.name, arguments)
        if refusal is not None:
            return refusal
        return self.inner(*args, **kwargs)
