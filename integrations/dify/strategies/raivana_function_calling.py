"""Function calling, with every tool call decided by Raivana before it runs.

This is Dify's official FunctionCalling strategy (vendored unchanged in ``function_calling.py``) with one change: the
plugin session's tool invoker is replaced by one that asks an AuthZEN decision point first. A refused call never runs;
the model gets the refusal as the tool's result and carries on.
"""

from __future__ import annotations

import json
from collections.abc import Generator, Mapping
from typing import Any

from dify_plugin.entities.agent import AgentInvokeMessage
from dify_plugin.entities.model.message import AssistantPromptMessage
from dify_plugin.interfaces.agent import AgentModelConfig
# Import the module, not the class: Dify's loader takes the one AgentStrategy subclass bound in this module's namespace,
# and binding FunctionCallingAgentStrategy here too would make two.
from strategies import function_calling
from strategies.raivana_guard import AuthZenClient, Guard, GuardedSession, GuardedTools

TRUE = {"true", "1", "yes", "on"}


def as_bool(value: Any) -> bool:
    return value is True or (isinstance(value, (int, float)) and value == 1) or (
        isinstance(value, str) and value.strip().lower() in TRUE)


def as_float(value: Any, default: float) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    return number if number > 0 else default


def history_tool_calls(model: Any) -> list[tuple[str, dict[str, Any]]]:
    """Tool calls the model made earlier in this conversation, in order, from the history Dify passes in."""
    if isinstance(model, Mapping):
        model = AgentModelConfig.model_validate(model)
    calls: list[tuple[str, dict[str, Any]]] = []
    for message in getattr(model, "history_prompt_messages", None) or []:
        if not isinstance(message, AssistantPromptMessage):
            continue
        for call in message.tool_calls or []:
            try:
                args = json.loads(call.function.arguments or "{}")
            except ValueError:
                args = {}
            calls.append((call.function.name, args if isinstance(args, dict) else {}))
    return calls


class RaivanaFunctionCallingStrategy(function_calling.FunctionCallingAgentStrategy):
    def guard_from(self, parameters: Mapping[str, Any]) -> Guard:
        client = AuthZenClient(
            endpoint=str(parameters.get("raivana_endpoint") or "").strip(),
            token=str(parameters.get("raivana_token") or "").strip() or None,
            subject_id=str(parameters.get("raivana_subject_id") or "").strip() or "dify-user",
            timeout=as_float(parameters.get("raivana_timeout"), 3.0),
        )
        return Guard(client, fail_open=as_bool(parameters.get("raivana_fail_open")))

    def _invoke(self, parameters: dict[str, Any]) -> Generator[AgentInvokeMessage, None, None]:
        guard = self.guard_from(parameters)
        guard.take_history(history_tool_calls(parameters.get("model")))
        self.session = GuardedSession(self.session, GuardedTools(self.session.tool, guard))
        yield from super()._invoke(parameters)
