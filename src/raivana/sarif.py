"""SARIF 2.1.0 output for `raivana scan`, for GitHub code scanning and other SARIF viewers.

One result per finding:

* RVN001 / RVN002 - a lethal trifecta: MCP servers that one client loads together give an agent private data,
  untrusted input and egress. RVN001 when every server's capabilities come from a capability manifest, RVN002 when
  at least one comes from the heuristic (lower confidence).
* RVN003 - a plaintext secret in an MCP config (the value is never read into the report).
* RVN004 - a remote MCP server reached over unencrypted http://.
* RVN005 - an MCP server package run without a pinned version.
* RVN006 - an MCP server package that does not exist in npm or PyPI (only with --check-packages).
* RVN007 - an MCP config file that exists but cannot be parsed, so its servers were not checked.

Locations point at the server's entry in its config file, relative to the scan root when the file is inside it, so
GitHub can annotate the line. Rule ids are stable; each result's partial fingerprint is too, so GitHub tracks a
finding across runs. Deterministic and offline, like the scan itself.
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from . import __version__

SCHEMA = "https://json.schemastore.org/sarif-2.1.0.json"
INFO_URI = "https://github.com/michaelcgood/raivana"
HELP_URI = INFO_URI + "#running-in-ci"
SEVERITIES = ("none", "low", "medium", "high", "critical")


@dataclass(frozen=True)
class Rule:
    id: str
    name: str
    short: str
    full: str
    help: str
    score: float  # security-severity: GitHub buckets 9.0+ critical, 7.0+ high, 4.0+ medium, else low
    precision: str
    tags: tuple[str, ...]

    @property
    def severity(self) -> str:
        return severity_for(self.score)

    @property
    def level(self) -> str:
        return {"critical": "error", "high": "error", "medium": "warning"}.get(self.severity, "note")


_TRIFECTA_HELP = (
    "These MCP servers are loaded into one agent session, and together they let the agent read private data, take "
    "in content an outsider can write, and send data out or change state. A prompt injection that arrives through "
    "the untrusted input can then make the agent exfiltrate the private data. Fix it by not loading the servers "
    "together, making one of them read-only, or blocking the egress step once the session holds private data and "
    "untrusted input: `raivana hook export --finding <id> --install` adds a fail-closed Claude Code hook, and "
    "`raivana serve-authzen` decides each call as an AuthZEN policy decision point for a gateway.")

RULES = (
    Rule("RVN001", "LethalTrifecta", "Lethal trifecta: private data, untrusted input and egress in one session",
         "MCP servers loaded together in one agent session give it private data, untrusted input and egress. Every "
         "server's capabilities come from a capability manifest.", _TRIFECTA_HELP, 9.1, "high",
         ("security", "mcp", "lethal-trifecta", "prompt-injection", "exfiltration")),
    Rule("RVN002", "LethalTrifectaHeuristic", "Likely lethal trifecta: capabilities inferred by heuristic",
         "MCP servers loaded together in one agent session appear to give it private data, untrusted input and "
         "egress. At least one server has no capability manifest, so its capabilities were inferred from its "
         "package, command or URL.", _TRIFECTA_HELP, 7.5, "medium",
         ("security", "mcp", "lethal-trifecta", "prompt-injection", "exfiltration")),
    Rule("RVN003", "PlaintextSecretInMcpConfig", "Plaintext secret in an MCP config",
         "An MCP server entry holds a credential in plain text (in env, headers, args or the URL). Anyone who can "
         "read the config file can use it.",
         "Move the value out of the config: reference an environment variable or a secret store, and rotate the "
         "credential if the file was ever committed or shared. Raivana reports the location and kind of the "
         "secret only; the value is never stored or printed.", 7.5, "high",
         ("security", "mcp", "secrets", "credentials")),
    Rule("RVN004", "UnencryptedRemoteMcpServer", "Remote MCP server over unencrypted HTTP",
         "A remote MCP server is reached over http:// on a non-loopback host, so tool calls, results and any "
         "credentials cross the network in clear text.",
         "Use an https:// URL for the server.", 5.9, "high", ("security", "mcp", "transport")),
    Rule("RVN005", "UnpinnedMcpServerPackage", "MCP server package without a pinned version",
         "An MCP server is launched from a package registry (npx, uvx, pipx and similar) without a version, so each "
         "start can run whatever the registry serves at that moment.",
         "Pin the package to a version you have reviewed, for example `@scope/server@1.2.3` or `server==1.2.3`.",
         3.7, "high", ("security", "mcp", "supply-chain")),
    Rule("RVN006", "MissingMcpServerPackage", "MCP server package does not exist in the public registry",
         "An MCP server is launched from npm or PyPI under a name nobody has published there. The server cannot "
         "start, and if someone else can publish that name, their code runs. Only reported with --check-packages.",
         "Check the server's own documentation for the right package name, or remove the entry. If the package is "
         "private, launch it with its registry set, so the public one is never asked.",
         7.0, "medium", ("security", "mcp", "supply-chain")),
    Rule("RVN007", "UnreadableMcpConfig", "MCP config cannot be parsed",
         "An MCP config file exists but is not valid JSON, JSONC, YAML or TOML, so none of its servers were checked. "
         "The client that reads it may also fail to load it, or read it differently.",
         "Fix the syntax error at the reported line and run the scan again.", 5.0, "very-high",
         ("security", "mcp", "configuration")),
)
RULE_INDEX = {r.id: i for i, r in enumerate(RULES)}
BY_ID = {r.id: r for r in RULES}
FLAG_RULES = {"plaintext_secret": "RVN003", "unencrypted_remote": "RVN004", "unpinned_package": "RVN005",
              "missing_package": "RVN006"}


def severity_for(score: float) -> str:
    return "critical" if score >= 9.0 else "high" if score >= 7.0 else "medium" if score >= 4.0 else "low"


def meets(severity: str, threshold: str) -> bool:
    """True when a finding of `severity` should fail a run with --fail-on `threshold` (never for "none")."""
    return threshold != "none" and SEVERITIES.index(severity) >= SEVERITIES.index(threshold)


# --------------------------------------------------------------------------- locations
def _real_path(display: str) -> Path:
    """The collector stores home-relative paths (~/...); turn one back into a real path on this machine."""
    return Path.home() / display[2:] if display.startswith("~/") else Path(display)


class _Locator:
    """Finds a server's line (and a key's line inside it) in its config file. Read once per file."""

    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self._text: dict[Path, str | None] = {}

    def _read(self, path: Path) -> str | None:
        if path not in self._text:
            try:
                self._text[path] = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                self._text[path] = None
        return self._text[path]

    def uri(self, path: Path) -> dict[str, str]:
        try:
            return {"uri": path.resolve().relative_to(self.root).as_posix(), "uriBaseId": "%SRCROOT%"}
        except ValueError:  # outside the scan root (a user-level config): an absolute file URI
            return {"uri": path.resolve().as_uri()}

    def line(self, path: Path, server: str, key: str | None = None) -> int | None:
        text = self._read(path)
        if text is None:
            return None
        start = re.search(r'"(?:mcpServers|servers)"\s*:', text)
        m = re.search(r'"' + re.escape(server) + r'"\s*:', text[start.end() if start else 0:])
        if not m:
            return None
        pos = (start.end() if start else 0) + m.start()
        if key:
            k = re.search(r'"' + re.escape(key) + r'"\s*:', text[pos:])
            if k:
                pos += k.start()
        return text.count("\n", 0, pos) + 1

    def location(self, display_path: str, server: str, key: str | None = None,
                 message: str | None = None) -> dict[str, Any]:
        path = _real_path(display_path)
        phys: dict[str, Any] = {"artifactLocation": self.uri(path)}
        line = self.line(path, server, key)
        if line:
            phys["region"] = {"startLine": line}
        loc: dict[str, Any] = {"physicalLocation": phys}
        if message:
            loc["message"] = {"text": message}
        return loc


def _secret_key(location: str) -> str | None:
    """`env.API_KEY` -> API_KEY, `headers.Authorization` -> Authorization, `args[2]` -> args, `url` -> url."""
    if "." in location:
        return location.split(".", 1)[1]
    return location.split("[", 1)[0] or None


def _fingerprint(*parts: str) -> str:
    return hashlib.sha256("\0".join(parts).encode()).hexdigest()[:32]


# --------------------------------------------------------------------------- report
def results(entities: list[Any], analysis: dict[str, Any], root: Path) -> list[dict[str, Any]]:
    from .mcp_risk import CLIENT_LABEL

    loc = _Locator(root)
    out: list[dict[str, Any]] = []
    servers = analysis["servers"]
    for f in analysis["findings"]:
        rule = BY_ID["RVN001" if f.confidence == "manifest" else "RVN002"]
        members = [s for s in servers if s.client == f.client and s.name in f.servers
                   and s.session in (f.session, "user")]
        places = [loc.location(s.config_path, s.name, message=s.name) for s in members]
        inside = [p for p in places if "uriBaseId" in p["physicalLocation"]["artifactLocation"]]
        primary = (inside or places)[:1]
        label = CLIENT_LABEL.get(f.client, f.client)
        kind = "one server" if f.kind == "single_server" else " + ".join(f.servers)
        text = (f"Lethal trifecta ({f.id}): {kind} loaded together in one {label} session give an agent private data, "
                f"untrusted input and egress.")
        if f.kind == "single_server":
            text = (f"Lethal trifecta ({f.id}): {f.servers[0]} alone gives an agent in a {label} session private "
                    "data, untrusted input and egress.")
        result = _result(rule, text, [{k: v for k, v in p.items() if k != "message"} for p in primary],
                         {"raivanaFinding/v1": _fingerprint(f.id)},
                         {"finding_id": f.id, "kind": f.kind, "client": f.client, "servers": f.servers,
                          "legs": f.legs, "confidence": f.confidence, "fix_command": f.fix_command, "owasp": f.owasp})
        if len(places) > 1:  # every server of the combination, each labelled with its name
            result["relatedLocations"] = [{"id": i, **p} for i, p in enumerate(places)]
        out.append(result)
    for e in entities:
        md = e.metadata
        label = CLIENT_LABEL.get(md.get("client", ""), md.get("client", ""))
        for flag in md.get("flags") or []:
            rid = FLAG_RULES.get(flag)
            if not rid:
                continue
            rule, key = BY_ID[rid], None
            if rid == "RVN003":
                kinds = sorted({f"{s.kind} in {s.location}" for s in e.secrets})
                key = _secret_key(e.secrets[0].location) if e.secrets else None
                text = f"Plaintext secret in MCP server '{e.name}' ({label}): {'; '.join(kinds)}."
            elif rid == "RVN004":
                text = f"MCP server '{e.name}' ({label}) is reached over unencrypted http://."
                key = "url"
            elif rid == "RVN006":
                text = f"MCP server '{e.name}' ({label}) launches {md['missing_package']}, which does not exist there."
                key = "args"
            else:
                text = f"MCP server '{e.name}' ({label}) runs {md.get('package') or 'a package'} without a pinned version."
                key = "args"
            out.append(_result(rule, text, [loc.location(md.get("config_path", ""), e.name, key)],
                               {"raivanaFinding/v1": _fingerprint(rid, e.id)},
                               {"server": e.name, "client": md.get("client")}))
    return out


def unreadable_results(unreadable: list[dict[str, Any]], root: Path) -> list[dict[str, Any]]:
    """RVN007, one per config file that exists but cannot be parsed."""
    loc, rule, out = _Locator(root), BY_ID["RVN007"], []
    for u in unreadable:
        path = _real_path(u["path"])
        phys: dict[str, Any] = {"artifactLocation": loc.uri(path)}
        if u.get("line"):
            phys["region"] = {"startLine": u["line"]}
        where = f" (line {u['line']})" if u.get("line") else ""
        name = phys["artifactLocation"]["uri"] if "uriBaseId" in phys["artifactLocation"] else u["path"]
        out.append(_result(rule, f"{name} cannot be parsed{where}: {u['error']}. Its MCP servers were not checked.",
                           [{"physicalLocation": phys}], {"raivanaFinding/v1": _fingerprint("RVN007", u["path"])},
                           {"config": u["path"], "error": u["error"]}))
    return out


def _result(rule: Rule, text: str, locations: list[dict[str, Any]], fingerprints: dict[str, str],
            props: dict[str, Any]) -> dict[str, Any]:
    return {"ruleId": rule.id, "ruleIndex": RULE_INDEX[rule.id], "level": rule.level, "message": {"text": text},
            "locations": locations, "partialFingerprints": fingerprints,
            "properties": {"severity": rule.severity, **props}}


def report(entities: list[Any], analysis: dict[str, Any], root: Path | None = None,
           warnings: list[str] | None = None, unreadable: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """A SARIF 2.1.0 log for one scan. `root` is the folder result paths are relative to (default: cwd)."""
    rules = [{
        "id": r.id, "name": r.name,
        "shortDescription": {"text": r.short}, "fullDescription": {"text": r.full},
        "help": {"text": r.help, "markdown": r.help}, "helpUri": HELP_URI,
        "defaultConfiguration": {"level": r.level},
        "properties": {"security-severity": f"{r.score:.1f}", "precision": r.precision, "tags": list(r.tags)},
    } for r in RULES]
    invocation: dict[str, Any] = {"executionSuccessful": True}
    if warnings:
        invocation["toolExecutionNotifications"] = [{"level": "warning", "message": {"text": w}} for w in warnings]
    return {
        "$schema": SCHEMA, "version": "2.1.0",
        "runs": [{
            "tool": {"driver": {"name": "Raivana", "version": __version__, "semanticVersion": __version__,
                                "informationUri": INFO_URI, "rules": rules}},
            "invocations": [invocation],
            "results": results(entities, analysis, root or Path.cwd()) +
                       unreadable_results(unreadable or [], root or Path.cwd()),
        }],
    }


def highest(log: dict[str, Any]) -> str:
    """The highest severity among a log's results that are not suppressed ("none" when there are none)."""
    found = [r["properties"]["severity"] for run in log["runs"] for r in run["results"] if not r.get("suppressions")]
    return max(found, key=SEVERITIES.index, default="none")
