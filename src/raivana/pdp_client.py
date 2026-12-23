"""Ask an AuthZEN 1.0 decision point about one MCP tool call, for the framework integrations.

The PDP is Raivana's own, either in-process (``policy=``) or a running ``raivana serve-authzen`` (``endpoint=``).
Any failure to get a usable answer raises ``PDPUnavailable``; callers refuse the call unless told to fail open.
Standard library only.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from .authzen import EVALUATION, AuthZenPDP, Catalog, load_policy

Session = dict[str, bool]
CLEAN: Session = {"private_data": False, "untrusted_input": False}


class PDPUnavailable(RuntimeError):
    """The PDP could not be reached or gave no usable answer."""


class PDPClient:
    """One AuthZEN evaluation per tool call: (permitted, session after the call, the policy's reasons)."""

    def __init__(self, *, policy: str | Path | None = None, catalog: str | Path | Mapping[str, Any] | None = None,
                 endpoint: str | None = None, headers: Mapping[str, str] | None = None, timeout: float = 3.0,
                 engine: str = "builtin") -> None:
        if (policy is None) == (endpoint is None):
            raise ValueError("give either policy (in-process PDP) or endpoint (a running AuthZEN PDP)")
        self.timeout = timeout
        self.headers = {"Content-Type": "application/json", **(headers or {})}
        self.url = endpoint.rstrip("/") + EVALUATION if endpoint else None
        self.pdp: AuthZenPDP | None = None
        if policy is not None:
            compiled, dictionary = load_policy(policy)
            cat = Catalog.from_dict(dict(catalog)) if isinstance(catalog, Mapping) else Catalog.load(catalog)
            self.pdp = AuthZenPDP(compiled, engine, cat, dictionary)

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

    def evaluate(self, subject: Mapping[str, Any], tool: str, arguments: Mapping[str, Any] | None,
                 session: Session, context: Mapping[str, Any] | None = None) -> tuple[bool, Session, list[str]]:
        body = {"subject": dict(subject), "action": {"name": "tools/call"},
                "resource": {"type": "tool", "id": tool},
                "context": {**(context or {}), "session": dict(session), "arguments": dict(arguments or {})}}
        try:
            resp = self.pdp.evaluation(body) if self.pdp is not None else self._post(body)
        except PDPUnavailable:
            raise
        except Exception as e:  # noqa: BLE001 - an in-process failure is treated like an unreachable PDP
            raise PDPUnavailable(f"the PDP failed: {e}") from e
        if not isinstance(resp, Mapping):
            raise PDPUnavailable("the PDP response is not a JSON object")
        ctx: Any = resp.get("context")
        after = ctx.get("session_after") if isinstance(ctx, Mapping) else None
        if (not isinstance(resp.get("decision"), bool) or not isinstance(after, Mapping)
                or not all(isinstance(after.get(k), bool) for k in CLEAN)):
            raise PDPUnavailable("the PDP response has no boolean decision and context.session_after")
        reasons = [r["text"] for r in ctx.get("reasons") or []
                   if isinstance(r, Mapping) and isinstance(r.get("text"), str)]
        return resp["decision"], {k: after[k] for k in CLEAN}, reasons
