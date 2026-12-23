"""Raivana for LlamaIndex: guard an agent's tools so a call that would complete the lethal trifecta is refused.

LlamaIndex agents call tools directly, so the tools themselves are wrapped. Each wrapped tool asks an OpenID AuthZEN
1.0 policy decision point whether the call may run in this session, and returns the refusal as the tool's output when
it may not. The model sees the refusal and carries on::

    from llama_index.core.agent.workflow import FunctionAgent
    from llama_index.tools.mcp import BasicMCPClient, McpToolSpec
    from raivana.llama_index_tools import RaivanaGuard

    guard = RaivanaGuard(policy="policy.txt", catalog="catalog.json")
    mcp_tools = await McpToolSpec(client=BasicMCPClient("crm-mcp")).to_tool_list_async()
    agent = FunctionAgent(tools=guard.wrap([query_customers, fetch_url, http_post, *mcp_tools]), llm=llm)

    # or against a running `raivana serve-authzen`
    RaivanaGuard(endpoint="http://127.0.0.1:8080")

Wrap every tool the agent can call; a tool that isn't wrapped is neither checked nor counted. Wrapped tools keep their
metadata (name, description, schema), so the model sees the same tools. Plain functions are turned into tools first,
and tools that take the workflow ``Context`` still get it.

One guard holds one session: the legs (private data read, untrusted input taken in) of every call it permitted. Use
one guard per conversation, or call ``guard.reset()`` between unrelated ones.

Needs ``pip install "raivana[llama-index]"`` (Python 3.11 or later).
"""

from __future__ import annotations

import asyncio
from collections.abc import Callable, Iterable
from typing import Any

try:
    from llama_index.core.tools import BaseTool, FunctionTool, ToolOutput
except ImportError as e:  # pragma: no cover - exercised when llama-index is not installed
    raise ImportError('The LlamaIndex guard needs llama-index-core: pip install "raivana[llama-index]"') from e

from .session_guard import SessionGuard

__all__ = ["GuardedTool", "RaivanaGuard"]


class RaivanaGuard(SessionGuard):
    """Decides tool calls against a Raivana policy and keeps the session; ``wrap`` guards a list of tools.

    Takes the arguments of :class:`raivana.session_guard.SessionGuard`; ``subject_id`` defaults to ``llama-index-user``.
    """

    def __init__(self, *, subject_id: str = "llama-index-user", **kwargs: Any) -> None:
        super().__init__(subject_id=subject_id, **kwargs)

    def wrap(self, tools: Iterable[BaseTool | Callable[..., Any]]) -> list[GuardedTool]:
        """Guard each tool (plain functions become ``FunctionTool``s first). Guarded tools are re-pointed here."""
        out = []
        for t in tools:
            inner = t.inner if isinstance(t, GuardedTool) else t
            if not isinstance(inner, BaseTool):
                inner = FunctionTool.from_defaults(fn=inner)
            out.append(GuardedTool(inner, self))
        return out


def _unused(**kwargs: Any) -> None:  # pragma: no cover - GuardedTool overrides call and acall
    raise RuntimeError("GuardedTool runs the tool it wraps")


class GuardedTool(FunctionTool):
    """A LlamaIndex tool that asks a :class:`RaivanaGuard` before running the tool it wraps."""

    def __init__(self, inner: BaseTool, guard: RaivanaGuard) -> None:
        super().__init__(fn=_unused, metadata=inner.metadata)
        self.inner: Any = inner  # BaseTool itself declares no call()
        self.guard = guard
        self.requires_context = bool(getattr(inner, "requires_context", False))
        self.ctx_param_name = getattr(inner, "ctx_param_name", None)

    def _arguments(self, args: tuple[Any, ...], kwargs: dict[str, Any]) -> dict[str, Any]:
        arguments = {k: v for k, v in kwargs.items() if k != self.ctx_param_name}
        if len(args) == 1 and isinstance(args[0], dict) and not arguments:
            return dict(args[0])
        if args:
            arguments["input"] = args[0] if len(args) == 1 else list(args)
        return arguments

    def _refused(self, text: str, arguments: dict[str, Any]) -> ToolOutput:
        return ToolOutput(content=text, tool_name=self.metadata.get_name(), raw_input={"kwargs": arguments},
                          raw_output=text)

    def call(self, *args: Any, **kwargs: Any) -> ToolOutput:
        arguments = self._arguments(args, kwargs)
        refusal = self.guard.check(self.metadata.get_name(), arguments)
        if refusal is not None:
            return self._refused(refusal, arguments)
        return self.inner.call(*args, **kwargs)

    async def acall(self, *args: Any, **kwargs: Any) -> ToolOutput:
        arguments = self._arguments(args, kwargs)
        refusal = await asyncio.to_thread(self.guard.check, self.metadata.get_name(), arguments)
        if refusal is not None:
            return self._refused(refusal, arguments)
        acall = getattr(self.inner, "acall", None)
        if acall is not None:
            return await acall(*args, **kwargs)
        return await asyncio.to_thread(self.inner.call, *args, **kwargs)
