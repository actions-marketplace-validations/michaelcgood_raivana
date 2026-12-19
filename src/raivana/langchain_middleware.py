"""Raivana as LangChain agent middleware: refuse a tool call that would complete the lethal trifecta.

Before each tool runs, the middleware asks an OpenID AuthZEN 1.0 policy decision point whether the call may run in
this session. The session (has the agent read private data, has it taken in untrusted input) is rebuilt from the tool
calls the agent already made, by replaying them through the PDP and passing each ``context.session_after`` on. A
refused call never runs: the agent gets a ``ToolMessage`` with ``status="error"`` that says why, and carries on.

The PDP is Raivana's own, either in-process or over HTTP. Both are deterministic: no model call, no API key::

    from langchain.agents import create_agent
    from raivana.langchain_middleware import RaivanaMiddleware

    agent = create_agent(model, tools=[query_customers, fetch_url, http_post],
                         middleware=[RaivanaMiddleware(policy="policy.txt", catalog="catalog.json")])

    # or against a running `raivana serve-authzen`
    RaivanaMiddleware(endpoint="http://127.0.0.1:8080")

The catalog maps your tool names onto the policy's vocabulary and marks the tools that read private data
(``reads_private``) or take in untrusted input (``ingests_untrusted``). See ``raivana serve-authzen --help``.

Needs ``pip install "raivana[langchain]"``.
"""

from __future__ import annotations

import asyncio
import json
import logging
import urllib.error
import urllib.request
from collections.abc import Awaitable, Callable, Mapping, Sequence
from pathlib import Path
from typing import Any

try:
    from langchain.agents.middleware import AgentMiddleware, ToolCallRequest
    from langchain_core.messages import AIMessage, ToolMessage
except ImportError as e:  # pragma: no cover - exercised by the import test with langchain hidden
    raise ImportError('The LangChain middleware needs LangChain 1.x: pip install "raivana[langchain]"') from e

from .authzen import EVALUATION, AuthZenPDP, Catalog, load_policy

log = logging.getLogger(__name__)

Session = dict[str, bool]
CLEAN: Session = {"private_data": False, "untrusted_input": False}


class PDPUnavailable(RuntimeError):
    """The PDP could not be reached or gave no usable answer."""


def executed_calls(messages: Sequence[Any], current_id: str | None) -> list[dict[str, Any]]:
    """Tool calls the agent already made, in order, from the agent state's messages.

    The message that asks for the current call is left out with all its calls: calls in one model response run
    side by side, so none of them can carry what another one returns. Every earlier call counts as having run,
    including one whose result is missing, because it may have run. A call Raivana refused is replayed like any
    other and is refused again, so it adds nothing to the session."""
    calls: list[dict[str, Any]] = []
    for msg in messages:
        if not isinstance(msg, AIMessage):
            continue
        if current_id is not None and any(c.get("id") == current_id for c in msg.tool_calls):
            break
        calls.extend(msg.tool_calls)
    return calls


class RaivanaMiddleware(AgentMiddleware):
    """Asks an AuthZEN PDP about each tool call before it runs, and refuses the calls the PDP denies."""

    def __init__(self, *, policy: str | Path | None = None, catalog: str | Path | Mapping[str, Any] | None = None,
                 endpoint: str | None = None, headers: Mapping[str, str] | None = None,
                 subject_id: str = "langchain-user", agent_id: str | None = None,
                 context: Mapping[str, Any] | None = None, fail_open: bool = False, timeout: float = 3.0,
                 engine: str = "builtin") -> None:
        """
        Args:
            policy: plain-English policy file for the in-process PDP.
            catalog: tool catalog (a JSON file or a dict) for the in-process PDP. Default: Raivana's bundled one.
            endpoint: base URL of a running AuthZEN PDP, such as ``raivana serve-authzen``. Give this or ``policy``.
            headers: extra HTTP headers for ``endpoint``, for example an ``Authorization`` header.
            subject_id: the user the agent acts for (``subject.id``).
            agent_id: sent as ``context.agent``.
            context: extra ``context`` members for every request, for example ``delegation`` or ``approval``.
            fail_open: run the tool when the PDP is unavailable. By default the call is refused.
            timeout: seconds for each call to ``endpoint``.
            engine: decision engine for the in-process PDP: ``builtin``, ``rego`` or ``cedar``.
        """
        super().__init__()
        if (policy is None) == (endpoint is None):
            raise ValueError("give either policy (in-process PDP) or endpoint (a running AuthZEN PDP)")
        reserved = {"session", "arguments", "agent"} & set(context or {})
        if reserved:
            raise ValueError(f"context may not set {sorted(reserved)}: the middleware sets them")
        self.subject = {"type": "user", "id": subject_id}
        self.agent_id = agent_id
        self.context = dict(context or {})
        self.fail_open = fail_open
        self.timeout = timeout
        self.headers = {"Content-Type": "application/json", **(headers or {})}
        self.url = endpoint.rstrip("/") + EVALUATION if endpoint else None
        self.pdp: AuthZenPDP | None = None
        if policy is not None:
            compiled, dictionary = load_policy(policy)
            cat = Catalog.from_dict(dict(catalog)) if isinstance(catalog, Mapping) else Catalog.load(catalog)
            self.pdp = AuthZenPDP(compiled, engine, cat, dictionary)

    # ------------------------------------------------------------------ asking the PDP
    def _request(self, call: Mapping[str, Any], session: Session) -> dict[str, Any]:
        args = call.get("args")
        context: dict[str, Any] = {**self.context, "session": session,
                                   "arguments": dict(args) if isinstance(args, Mapping) else {}}
        if self.agent_id:
            context["agent"] = self.agent_id
        return {"subject": self.subject, "action": {"name": "tools/call"},
                "resource": {"type": "tool", "id": str(call.get("name"))}, "context": context}

    def _post(self, body: dict[str, Any]) -> Any:
        assert self.url is not None
        req = urllib.request.Request(self.url, json.dumps(body).encode(), self.headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:  # noqa: S310 - the configured PDP URL
                return json.loads(resp.read())
        except urllib.error.HTTPError as e:
            raise PDPUnavailable(f"the PDP answered HTTP {e.code}") from e
        except (urllib.error.URLError, OSError, ValueError) as e:
            raise PDPUnavailable(f"the PDP could not be reached: {e}") from e

    def evaluate(self, call: Mapping[str, Any], session: Session) -> tuple[bool, Session, list[str]]:
        """One decision: (permitted, session after the call, the policy's reasons)."""
        body = self._request(call, session)
        try:
            resp = self.pdp.evaluation(body) if self.pdp is not None else self._post(body)
        except PDPUnavailable:
            raise
        except Exception as e:  # noqa: BLE001 - an in-process failure is treated like an unreachable PDP
            raise PDPUnavailable(f"the PDP failed: {e}") from e
        if not isinstance(resp, Mapping):
            raise PDPUnavailable("the PDP response is not a JSON object")
        ctx = resp.get("context")
        after = ctx.get("session_after") if isinstance(ctx, Mapping) else None
        if (not isinstance(resp.get("decision"), bool) or not isinstance(after, Mapping)
                or not all(isinstance(after.get(k), bool) for k in CLEAN)):
            raise PDPUnavailable("the PDP response has no boolean decision and context.session_after")
        reasons = [r["text"] for r in ctx.get("reasons") or [] if isinstance(r, Mapping) and isinstance(r.get("text"), str)]
        return resp["decision"], {k: after[k] for k in CLEAN}, reasons

    def decide(self, call: Mapping[str, Any], messages: Sequence[Any]) -> tuple[bool, Session, list[str]]:
        """Rebuild the session from the calls already made, then decide the current call on it."""
        session = dict(CLEAN)
        for earlier in executed_calls(messages, call.get("id")):
            _, session, _ = self.evaluate(earlier, session)
        return self.evaluate(call, session)

    # ------------------------------------------------------------------ the middleware hooks
    def _verdict(self, request: ToolCallRequest) -> ToolMessage | None:
        """None to run the tool, or the ToolMessage that refuses it."""
        call = request.tool_call
        messages = (request.state or {}).get("messages", []) if isinstance(request.state, Mapping) else []
        try:
            allowed, session, reasons = self.decide(call, messages)
        except PDPUnavailable as e:
            if self.fail_open:
                log.warning("Raivana PDP unavailable, running %s anyway (fail_open): %s", call.get("name"), e)
                return None
            return self._refusal(call, f"Raivana PDP unavailable, so {call.get('name')} was not run: {e}",
                                 {"decision": None, "error": str(e)})
        if allowed:
            return None
        why = " ".join(reasons) or "No rule permits it."
        return self._refusal(call, f"Blocked by Raivana: {call.get('name')} was not run. {why}",
                             {"decision": False, "session": session, "reasons": reasons})

    @staticmethod
    def _refusal(call: Mapping[str, Any], text: str, detail: dict[str, Any]) -> ToolMessage:
        return ToolMessage(content=text, tool_call_id=call.get("id") or "", name=call.get("name"), status="error",
                           artifact={"raivana": detail})

    def wrap_tool_call(self, request: ToolCallRequest,
                       handler: Callable[[ToolCallRequest], Any]) -> Any:
        refusal = self._verdict(request)
        return refusal if refusal is not None else handler(request)

    async def awrap_tool_call(self, request: ToolCallRequest,
                              handler: Callable[[ToolCallRequest], Awaitable[Any]]) -> Any:
        refusal = await asyncio.to_thread(self._verdict, request)
        return refusal if refusal is not None else await handler(request)
