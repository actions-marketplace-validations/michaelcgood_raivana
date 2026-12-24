"""Raivana as a LiteLLM proxy guardrail: block the lethal trifecta at the model response.

When a model response asks for a tool call, the guardrail works out what the conversation's earlier tool calls
already gave the session: private data (P), untrusted input (U) and egress (E). It blocks the response if the call
it asks for can send data out (E) while the session already holds both P and U. The client never receives a tool
call that would complete the chain. A request that only points to earlier turns (``previous_response_id``,
``conversation``) hides their tool calls, so the session counts as holding P and U. Everything is decided locally from configuration and Raivana's bundled capability
manifests: no network call, no model call, no API key.

Proxy config (LiteLLM loads it as ``guardrail: raivana``, or by class path)::

    guardrails:
      - guardrail_name: raivana-trifecta
        litellm_params:
          guardrail: raivana
          mode: post_call
          servers:              # MCP server prefix in tool names -> Raivana manifest id
            filesystem: filesystem
            fetch: fetch
          tool_legs:            # glob over tool names -> legs, checked first
            "crm_*": "P"
            "send_email": "E"
          enforcement: block    # or "log" to record findings without blocking

Needs ``pip install "raivana[litellm]"``.
"""

from __future__ import annotations

import fnmatch
from collections.abc import Iterable, Mapping
from typing import Any, Literal

from litellm._logging import verbose_proxy_logger
from litellm.integrations.custom_guardrail import CustomGuardrail
from litellm.types.guardrails import GuardrailEventHooks

from .manifests import CapabilityManifest, builtin_manifests

LEGS = ("P", "U", "E")
SEPARATORS = ("__", "-", ".", "/")
LEG_TEXT = {"P": "private data", "U": "untrusted input", "E": "egress"}


def require_guardrail() -> type[RaivanaGuardrail]:
    """Readiness marker for the LiteLLM integration: the guardrail class this package version provides."""
    return RaivanaGuardrail


def _legs(spec: str | Iterable[str]) -> frozenset[str]:
    legs = frozenset(str(x).upper() for x in (spec if not isinstance(spec, str) else spec.replace(",", "")))
    unknown = legs - set(LEGS)
    if unknown:
        raise ValueError(f"unknown legs {sorted(unknown)}: use any of P, U, E")
    return legs


def _get(obj: Any, key: str) -> Any:
    return obj.get(key) if isinstance(obj, Mapping) else getattr(obj, key, None)


def call_name(call: Any) -> str | None:
    """The tool name of one tool call in any shape LiteLLM passes: chat `function.name`, Anthropic `tool_use`
    `name`, Responses `function_call` `name`."""
    fn = _get(call, "function")
    name = _get(fn, "name") if fn is not None else _get(call, "name")
    return name if isinstance(name, str) and name else None


def history_tool_names(request_data: Mapping[str, Any]) -> list[str]:
    """Tool calls the model already made in this conversation, in order, from the request the client sent."""
    names: list[str] = []
    for msg in request_data.get("messages") or []:
        if _get(msg, "role") != "assistant":
            continue
        for call in _get(msg, "tool_calls") or []:
            if n := call_name(call):
                names.append(n)
        if (legacy := _get(msg, "function_call")) and (n := call_name({"function": legacy})):
            names.append(n)
        content = _get(msg, "content")
        if isinstance(content, list):
            names += [n for b in content if _get(b, "type") == "tool_use" and (n := call_name(b))]
    items = request_data.get("input")
    if isinstance(items, list):
        names += [n for item in items if _get(item, "type") == "function_call" and (n := call_name(item))]
    return names


def missing_history(request_data: Mapping[str, Any]) -> str | None:
    """The request field that stands for earlier turns kept by the server, so their tool calls cannot be seen here."""
    for key in ("previous_response_id", "conversation"):
        if request_data.get(key):
            return key
    items = request_data.get("input")
    if isinstance(items, list) and any(_get(item, "type") == "item_reference" for item in items):
        return "item_reference"
    return None


class RaivanaGuardrail(CustomGuardrail):
    """Blocks a model response whose tool call would complete the lethal trifecta for the session."""

    def __init__(self, servers: Mapping[str, str] | None = None, tool_legs: Mapping[str, Any] | None = None,
                 unknown_tool_legs: str = "", enforcement: Literal["block", "log"] = "block",
                 manifests: tuple[CapabilityManifest, ...] | None = None, **kwargs: Any) -> None:
        if enforcement not in ("block", "log"):
            raise ValueError("enforcement must be 'block' or 'log'")
        catalog = {m.id: m for m in (manifests if manifests is not None else builtin_manifests())}
        missing = sorted(set((servers or {}).values()) - set(catalog))
        if missing:
            raise ValueError(f"unknown Raivana manifest ids {missing}; available: {sorted(catalog)}")
        self.servers = {prefix: catalog[mid] for prefix, mid in (servers or {}).items()}
        self.tool_legs = {pattern: _legs(spec) for pattern, spec in (tool_legs or {}).items()}
        self.unknown_tool_legs = _legs(unknown_tool_legs)
        self.enforcement = enforcement
        self._warned: set[str] = set()
        kwargs.setdefault("supported_event_hooks", [GuardrailEventHooks.post_call])
        super().__init__(**kwargs)
        # Streamed responses: the decision needs complete tool calls, so check once when the stream ends,
        # and hold tool-call chunks until that check passes. Text before a tool call still streams live,
        # and a blocked tool call never reaches the client. The proxy reads these attributes.
        self.streaming_end_of_stream_only = True
        self.streaming_hold_tool_calls = True

    @classmethod
    def get_supported_event_hooks(cls) -> list[GuardrailEventHooks]:
        return [GuardrailEventHooks.post_call]

    def legs_for(self, tool: str) -> frozenset[str]:
        for pattern, legs in self.tool_legs.items():
            if fnmatch.fnmatchcase(tool, pattern):
                return legs
        for prefix in sorted(self.servers, key=len, reverse=True):
            for sep in SEPARATORS:
                if tool.startswith(prefix + sep):
                    manifest = self.servers[prefix]
                    cap = manifest.tools.get(tool[len(prefix) + len(sep):], manifest.unknown_tool)
                    return frozenset(cap.legs)
        if not self.unknown_tool_legs and tool not in self._warned and len(self._warned) < 1000:
            self._warned.add(tool)
            verbose_proxy_logger.warning("Raivana guardrail: tool %r matches no entry in servers or tool_legs, so its "
                                         "calls are not checked. Add it, or set unknown_tool_legs.", tool)
        return self.unknown_tool_legs

    def violations(self, history: Iterable[str], calls: Iterable[str],
                   unseen: str | None = None) -> list[dict[str, Any]]:
        """Each requested call that sends data out once the session already holds private data and untrusted
        input. Calls are taken in order, so an earlier call in the same response counts toward the session.
        `unseen` names the request field that hides earlier turns: they may have held both."""
        session: dict[str, str] = {}
        for tool in history:
            for leg in self.legs_for(tool):
                session.setdefault(leg, tool)
        if unseen:
            for leg in ("P", "U"):
                session.setdefault(leg, f"earlier turns not in this request ({unseen})")
        found = []
        for tool in calls:
            legs = self.legs_for(tool)
            if "E" in legs and "P" in session and "U" in session:
                found.append({"tool": tool, "private_data_from": session["P"], "untrusted_input_from": session["U"]})
            for leg in legs:
                session.setdefault(leg, tool)
        return found

    async def apply_guardrail(self, inputs: Any, request_data: dict[str, Any], input_type: str,
                              logging_obj: Any = None) -> Any:
        if input_type != "response":
            return inputs
        calls = [n for c in (inputs.get("tool_calls") or []) if (n := call_name(c))]
        if not calls:
            return inputs
        found = self.violations(history_tool_names(request_data), calls, missing_history(request_data))
        if not found:
            return inputs
        first = found[0]
        message = (f"Blocked by Raivana: {first['tool']} can send data out, and this conversation already holds "
                   f"private data (from {first['private_data_from']}) and untrusted input (from "
                   f"{first['untrusted_input_from']}). Start a new conversation for this step.")
        if self.enforcement == "log":
            verbose_proxy_logger.warning("Raivana guardrail (log only): %s", message)
            return inputs
        from fastapi import HTTPException

        raise HTTPException(status_code=400, detail={"error": "Violated guardrail policy",
                                                     "guardrail": "raivana", "violations": found, "message": message})
