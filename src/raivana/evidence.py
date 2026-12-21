"""`--export-evidence`: one local folder that is both the developer fix and the audit artifact.

    raivana-evidence/
      hooks/      Claude Code PreToolUse hook + settings snippet (fail-closed)          <- the fix, for developers
      policy/     the same rule as Cedar and Rego (compiled from plain English) + an
                  AuthZEN tool catalog, for a gateway or PDP you already run            <- the fix, for platform teams
      summary.md  redacted executive and compliance summary                              <- the audit artifact
      summary.json
      MANIFEST.json  sha256 of every file in the bundle

Every finding and mitigation maps to OWASP ASI02:2026, ASI03:2026, NHI1:2025 and NHI2:2025. The summary says what
was checked and what was not. Nothing here makes a network call. Every file is re-scanned for secrets before it is
written, and the bundle is refused (nothing written) if anything still looks like a credential.
"""

from __future__ import annotations

import datetime as _dt
import hashlib
import json
from pathlib import Path
from typing import Any

from . import __version__
from .nhi.frameworks import AGENTIC_TOP10, NHI_TOP10
from .nhi.redact import MARKER_RE, SecretLeakError, assert_clean, find_secrets

MAPPED = ("ASI02:2026", "ASI03:2026", "NHI1:2025", "NHI2:2025")
CHECKED = [
    "Local MCP client configs: Claude Code (user and per-project), Claude Desktop, Cursor, VS Code, Copilot CLI, "
    "Windsurf, Gemini CLI, Codex, plus .mcp.json / .cursor/mcp.json / .vscode/mcp.json / .gemini/settings.json in "
    "the scanned project directories",
    "Which enabled servers combine into a lethal trifecta (private data + untrusted input + egress) in one client "
    "session, from capability manifests or, when none matches, a labelled heuristic",
    "Plaintext secrets in server env, args, headers and URLs (detected, redacted, counted; never stored)",
    "Disabled servers that still carry credentials (likely stale: an offboarding gap)",
]
NOT_CHECKED = [
    "What a server's code actually does: legs come from manifests and names, not from running or reading the server",
    "Credential age, last use and scope at the provider (use raivana scan --github / --aws / --okta / --entra)",
    "Servers loaded by other means (plugins, extensions, managed configs not on this machine, remote agent runtimes)",
    "Built-in client tools (shell, file edit, web fetch) as trifecta legs",
    "Whether an installed hook is enforced at run time: run raivana doctor --claude-code",
]


def _titles() -> dict[str, str]:
    return {**NHI_TOP10, **AGENTIC_TOP10}


def map_findings(analysis: dict[str, Any], entities: list[Any]) -> list[dict[str, Any]]:
    """Every reportable item with its OWASP mapping and mitigation."""
    items: list[dict[str, Any]] = []
    for f in analysis["findings"]:
        items.append({
            "id": f.id, "kind": f"trifecta:{f.kind}", "severity": "high",
            "subject": f"{f.client}: {', '.join(f.servers)}", "detail": f.reason, "confidence": f.confidence,
            "owasp": ["ASI02:2026", "ASI03:2026"],
            "why_mapped": {"ASI02:2026": "the agent's tools can be chained into a data exfiltration",
                           "ASI03:2026": "one agent session holds the combined privileges of every server's "
                                         "credentials"},
            "mitigation": "Deny egress once a session holds private data and untrusted input: hooks/ for Claude "
                          "Code, policy/ (Cedar, Rego, AuthZEN catalog) for a gateway or PDP.",
        })
    for e in entities:
        md = e.metadata
        if e.has_plaintext_secret:
            items.append({
                "id": f"SECRET-{hashlib.sha256(e.id.encode()).hexdigest()[:8].upper()}", "kind": "plaintext_secret",
                "severity": "high", "subject": f"{md.get('client')}: {e.name}",
                "detail": f"{len(e.secrets)} plaintext secret(s) in the config ({', '.join(sorted({s.kind for s in e.secrets}))}); "
                          f"values redacted, fingerprints only", "confidence": "detected",
                "owasp": ["NHI2:2025"], "why_mapped": {"NHI2:2025": "a credential sits in plaintext in a config file"},
                "mitigation": "Move the value to the OS keychain or an env var resolved at launch, then rotate it.",
            })
            if md.get("disabled"):
                items.append({
                    "id": f"STALE-{hashlib.sha256(e.id.encode()).hexdigest()[:8].upper()}", "kind": "stale_credential",
                    "severity": "medium", "subject": f"{md.get('client')}: {e.name}",
                    "detail": "server is disabled but its config still carries a credential", "confidence": "detected",
                    "owasp": ["NHI1:2025"], "why_mapped": {"NHI1:2025": "a retired integration was not offboarded"},
                    "mitigation": "Delete the server entry and revoke its credential at the provider.",
                })
    return items


def _md(summary: dict[str, Any], branding: bool) -> str:
    t = _titles()
    L = ["# MCP agent access: evidence summary", "",
         f"Generated {summary['generated_at']} by raivana {summary['raivana_version']}, offline (no network calls, "
         "no API key). Secret values are redacted; nothing in this bundle is a credential.", "",
         "## Executive summary", ""]
    c = summary["counts"]
    L += [f"- {c['servers']} MCP server configs read, {c['trifecta_findings']} lethal-trifecta combination(s), "
          f"{c['plaintext_secrets']} config entr(ies) with plaintext secrets, {c['stale_credentials']} disabled "
          "server(s) still holding credentials.",
          "- Fix for developers: `hooks/` (Claude Code PreToolUse, fail-closed). Fix for platform teams: "
          "`policy/` (Cedar, Rego and an AuthZEN tool catalog for an existing gateway or PDP).", "",
          "## Findings", "", "| id | finding | subject | OWASP | mitigation |", "|---|---|---|---|---|"]
    for i in summary["findings"]:
        refs = ", ".join(f"{r} {t.get(r, '')}" for r in i["owasp"])
        L.append(f"| {i['id']} | {i['kind']} ({i['severity']}, {i['confidence']}) | {i['subject']} | {refs} | "
                 f"{i['mitigation']} |")
    if not summary["findings"]:
        L.append("| - | none | | | |")
    L += ["", "## Coverage of the mapped OWASP risks", "", "| risk | covered by | findings |", "|---|---|---|"]
    for r in MAPPED:
        n = sum(r in i["owasp"] for i in summary["findings"])
        L.append(f"| {r} {t.get(r, '')} | {summary['coverage'][r]} | {n} |")
    L += ["", "## Checked", ""] + [f"- {x}" for x in summary["checked"]]
    L += ["", "## Not checked (limitations)", ""] + [f"- {x}" for x in summary["not_checked"]]
    L += ["", "---", "", "Generated by raivana, open source (Apache-2.0): https://github.com/michaelcgood/raivana" +
          ("" if not branding else ". Implementation support: Vector Access Group, https://vectoraccessgroup.com"),
          ""]
    return "\n".join(L)


def _guard_policy(outdir: Path) -> list[Path]:
    from .guard import Guard

    g = Guard(cross_check=False)
    pol = outdir / "policy"
    pol.mkdir(parents=True, exist_ok=True)
    files = {"policy.txt": g.policy_text, "guard.cedar": g.cedar,
             "guard.cedarschema": g.artifacts["cedarschema"].content, "guard.rego": g.rego}
    for name, text in files.items():
        (pol / name).write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")
    return [pol / n for n in files]


def _catalog(analysis: dict[str, Any]) -> dict[str, Any]:
    from .manifests import builtin_manifests

    ms = {m.id: m for m in builtin_manifests()}
    flagged = {n for f in analysis["findings"] for n in f.servers}
    tools: dict[str, Any] = {}
    unlisted: list[str] = []
    for s in analysis["servers"]:
        if s.name not in flagged:
            continue
        if s.basis.startswith("manifest:"):
            tools.update(ms[s.basis.split(":", 1)[1]].to_catalog(s.name, s.read_only))
        else:
            unlisted.append(s.name)
    return {"internal_domains": ["localhost", "127.0.0.1"], "tools": dict(sorted(tools.items())), "resources": [],
            "_note": "Tool ids follow the MCP client convention mcp__<server>__<tool>. Servers without a manifest are "
                     "not listed (their tools are unknown, so the PDP denies them by default): "
                     + (", ".join(sorted(unlisted)) or "none")}


def export_evidence(outdir: str | Path, entities: list[Any], analysis: dict[str, Any], branding: bool = True,
                    include_builtins: bool = False, now: _dt.datetime | None = None) -> dict[str, Any]:
    from .hooks import CAVEATS, export

    out = Path(outdir)
    items = map_findings(analysis, entities)
    summary = {
        "generated_at": (now or _dt.datetime.now(_dt.timezone.utc)).replace(microsecond=0).isoformat(),
        "raivana_version": __version__, "network": "none (offline; no data egress, no API key)",
        "counts": {"servers": len(analysis["servers"]), "trifecta_findings": len(analysis["findings"]),
                   "plaintext_secrets": sum(e.has_plaintext_secret for e in entities),
                   "stale_credentials": sum(i["kind"] == "stale_credential" for i in items)},
        "findings": items,
        "servers": [{"name": s.name, "client": s.client, "session": s.session, "config_path": s.config_path,
                     "basis": s.basis, "legs": sorted(s.leg_set), "read_only": s.read_only, "disabled": s.disabled}
                    for s in analysis["servers"]],
        "coverage": {"ASI02:2026": "trifecta analysis + hooks/ and policy/ enforcement",
                     "ASI03:2026": "trifecta analysis (combined privileges per session)",
                     "NHI1:2025": "disabled servers still holding credentials (config only)",
                     "NHI2:2025": "plaintext secret detection in MCP configs"},
        "checked": CHECKED, "not_checked": NOT_CHECKED, "hook_caveats": CAVEATS.splitlines()[1:],
    }
    md = _md(summary, branding)
    # refuse before writing anything if a secret survived
    assert_clean(summary, "evidence summary")
    if find_secrets(MARKER_RE.sub("", md)):
        raise SecretLeakError("Refusing to write the evidence bundle: the summary appears to contain an unredacted "
                              "secret. Nothing was written. Please report this as a Raivana bug.")
    out.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (out / "summary.md").write_text(md, encoding="utf-8")
    written += [out / "summary.json", out / "summary.md"]
    if analysis["findings"]:
        files = export(analysis["findings"], analysis["servers"], out / "hooks", include_builtins=include_builtins)
        written += list(files.values())
        written += _guard_policy(out)
        cat = out / "policy" / "authzen-catalog.json"
        cat.write_text(json.dumps(_catalog(analysis), indent=2) + "\n", encoding="utf-8")
        written.append(cat)
    for p in written:
        if find_secrets(MARKER_RE.sub("", p.read_text(encoding="utf-8"))):
            for q in written:
                q.unlink(missing_ok=True)
            raise SecretLeakError(f"Refusing to keep the evidence bundle: {p.name} appears to contain a secret. "
                                  "The bundle was removed. Please report this as a Raivana bug.")
    manifest = {p.relative_to(out).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(written)}
    (out / "MANIFEST.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return {"dir": out, "files": written + [out / "MANIFEST.json"], "summary": summary}
