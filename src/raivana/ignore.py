"""`.raivana-ignore.yml`: findings a team has reviewed and accepted.

    ignore:
      - rule: RVN001                 # RVN001 .. RVN006
        servers: [playwright]        # trifecta: exactly the servers of the finding; other rules: the one server
        client: claude_code          # optional: claude_code, cursor, vscode, gemini_cli, ...
        reason: Browser automation for e2e tests; the guard hook blocks egress at runtime.
        expires: 2027-06-30          # optional: the entry stops applying after this date

A matched finding no longer counts for --fail-on and is left out of the text output. In SARIF it stays, with a
`suppressions` entry (kind external, status accepted, the reason as justification), so code scanning shows it as
accepted rather than losing it. Entries are matched on rule, servers and client, not on the finding id, because the
id includes the config's path and differs between machines.
"""

from __future__ import annotations

import datetime
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

DEFAULT_FILE = ".raivana-ignore.yml"
RULE_IDS = ("RVN001", "RVN002", "RVN003", "RVN004", "RVN005", "RVN006")
TRIFECTA_RULES = ("RVN001", "RVN002")
KEYS = {"rule", "servers", "client", "reason", "expires"}


class IgnoreFileError(ValueError):
    pass


@dataclass(frozen=True)
class Entry:
    index: int
    rule: str
    servers: frozenset[str]
    client: str | None
    reason: str
    expires: datetime.date | None

    def expired(self, today: datetime.date) -> bool:
        return self.expires is not None and today > self.expires

    def label(self) -> str:
        where = f" ({self.client})" if self.client else ""
        return f"{self.rule} {' + '.join(sorted(self.servers))}{where}"


def load(path: str | Path) -> list[Entry]:
    p = Path(path)
    try:
        data = yaml.safe_load(p.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        raise IgnoreFileError(f"{p}: not valid YAML ({e})") from e
    if data is None:
        return []
    if not isinstance(data, dict) or not isinstance(data.get("ignore", []), list) or set(data) - {"ignore"}:
        raise IgnoreFileError(f"{p}: expected a mapping with one key, `ignore`, holding a list")
    entries = []
    for i, raw in enumerate(data.get("ignore") or [], start=1):
        where = f"{p}: entry {i}"
        if not isinstance(raw, dict):
            raise IgnoreFileError(f"{where}: expected a mapping")
        unknown = set(raw) - KEYS
        if unknown:
            raise IgnoreFileError(f"{where}: unknown key(s) {', '.join(sorted(map(str, unknown)))}")
        rule = str(raw.get("rule") or "").upper()
        if rule not in RULE_IDS:
            raise IgnoreFileError(f"{where}: `rule` must be one of {', '.join(RULE_IDS)}")
        servers = raw.get("servers")
        if isinstance(servers, str):
            servers = [servers]
        if not isinstance(servers, list) or not servers or not all(isinstance(s, str) and s for s in servers):
            raise IgnoreFileError(f"{where}: `servers` must list the server name(s) of the finding")
        if rule not in TRIFECTA_RULES and len(servers) != 1:
            raise IgnoreFileError(f"{where}: {rule} is about one server: list exactly one")
        reason = raw.get("reason")
        if not isinstance(reason, str) or not reason.strip():
            raise IgnoreFileError(f"{where}: `reason` is required: say why this finding is accepted")
        expires = raw.get("expires")
        if expires is not None:
            if isinstance(expires, str):
                try:
                    expires = datetime.date.fromisoformat(expires)
                except ValueError as e:
                    raise IgnoreFileError(f"{where}: `expires` must be a date (YYYY-MM-DD)") from e
            if isinstance(expires, datetime.datetime) or not isinstance(expires, datetime.date):
                raise IgnoreFileError(f"{where}: `expires` must be a date (YYYY-MM-DD)")
        client = raw.get("client")
        if client is not None and (not isinstance(client, str) or not client):
            raise IgnoreFileError(f"{where}: `client` must be a client name such as claude_code")
        entries.append(Entry(i, rule, frozenset(servers), client, reason.strip(), expires))
    return entries


def _key_of_result(result: dict[str, Any]) -> tuple[str, frozenset[str], str | None]:
    props = result.get("properties") or {}
    if result["ruleId"] in TRIFECTA_RULES:
        servers = frozenset(props.get("servers") or [])
    else:
        servers = frozenset([props["server"]]) if props.get("server") else frozenset()
    return result["ruleId"], servers, props.get("client")


def _key_of_finding(finding: Any) -> tuple[str, frozenset[str], str | None]:
    return ("RVN001" if finding.confidence == "manifest" else "RVN002"), frozenset(finding.servers), finding.client


def _match(entries: list[Entry], key: tuple[str, frozenset[str], str | None],
           today: datetime.date) -> Entry | None:
    rule, servers, client = key
    for e in entries:
        if e.rule == rule and e.servers == servers and e.client in (None, client) and not e.expired(today):
            return e
    return None


@dataclass
class Outcome:
    suppressed: list[tuple[Entry, str]]  # (entry, what it matched)
    unused: list[Entry]
    expired: list[Entry]

    def warnings(self, path: str) -> list[str]:
        out = [f"{path}: entry {e.index} ({e.label()}) expired on {e.expires}; the finding counts again"
               for e in self.expired]
        out += [f"{path}: entry {e.index} ({e.label()}) matches no finding; remove it if the config changed"
                for e in self.unused]
        return out


def apply(entries: list[Entry], analysis: dict[str, Any], log: dict[str, Any] | None,
          today: datetime.date | None = None) -> tuple[dict[str, Any], Outcome]:
    """Return the analysis without the suppressed trifectas, mark the suppressed SARIF results (in place), and say
    which entries applied, matched nothing, or have expired."""
    today = today or datetime.date.today()
    used: set[int] = set()
    suppressed: list[tuple[Entry, str]] = []
    kept = []
    for f in analysis["findings"]:
        e = _match(entries, _key_of_finding(f), today)
        if e is None:
            kept.append(f)
        else:
            used.add(e.index)
            suppressed.append((e, f"{f.id} {' + '.join(f.servers)}"))
    if log is not None:
        for r in log["runs"][0]["results"]:
            e = _match(entries, _key_of_result(r), today)
            if e is None:
                continue
            used.add(e.index)
            r["suppressions"] = [{"kind": "external", "status": "accepted", "justification": e.reason}]
            if r["ruleId"] not in TRIFECTA_RULES:
                suppressed.append((e, f"{r['ruleId']} {r['properties'].get('server')}"))
    expired = [e for e in entries if e.expired(today)]
    unused = [e for e in entries if e.index not in used and not e.expired(today)]
    return dict(analysis, findings=kept), Outcome(suppressed, unused, expired)


def active_results(log: dict[str, Any]) -> list[dict[str, Any]]:
    return [r for run in log["runs"] for r in run["results"] if not r.get("suppressions")]
