#!/usr/bin/env python3
"""Render REPORT.md from report_template.md and the locked results-summary.json.

Every number, percentage, repository list, pinned commit and evidence location in the report is a placeholder
filled from results-summary.json, so the report cannot drift from the data. tests/test_mcp_top100_scanner.py fails
if the committed REPORT.md differs from a fresh rendering.

Placeholders:
  {{a_trifecta_strict.three_legs}}       "49/94 (52.1%)" for a count object; add .n, .of or .pct for one part
  {{meta.tools_total}}                   scanner_version, corpus_pinned_at, entries, tools_total, remote_entries,
                                         extraction_ok, extraction_failed_count
  {{flag:d:raw_write_sql}}               the entries carrying that flag, in corpus order, as `owner/repo`
  {{flagcount:d:raw_write_sql}}          how many entries carry that flag
  {{sha:owner/repo}}                     the pinned commit (12 characters)
  {{ev:owner/repo:d:raw_write_sql}}      the first file:line recorded for that flag (or for a control such as
                                         policy_hook, aud, exp, per_tool_scope), linked at the pinned commit
  {{list:tool_extraction.failed}}        a list from the aggregate, as `owner/repo`
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
PLACEHOLDER = re.compile(r"\{\{([^{}]+)\}\}")


def _count(v: dict[str, Any]) -> str:
    pct = "n/a" if v["pct"] is None else f"{v['pct']:.1f}%"
    return f"{v['n']}/{v['of']} ({pct})"


def _server(summary: dict[str, Any], key: str) -> dict[str, Any]:
    for s in summary["servers"]:
        if s["id"] == key or (s["repo"] == key and not s.get("subpath")):
            return s
    matches = [s for s in summary["servers"] if s["repo"] == key]
    if len(matches) == 1:
        return matches[0]
    raise KeyError(f"no single corpus entry for {key!r}")


def _link(s: dict[str, Any], loc: str) -> str:
    file, line = loc.rsplit(":", 1)
    return f"[`{loc}`](https://github.com/{s['repo']}/blob/{s['commit_sha']}/{file}#L{line})"


def resolve(expr: str, summary: dict[str, Any]) -> str:
    agg = summary["aggregate"]
    if expr.startswith("flag:") or expr.startswith("flagcount:"):
        kind, flag = expr.split(":", 1)
        ids = [s["id"] for s in summary["servers"] if flag in s.get("flags", [])]
        if not ids and kind == "flag":
            raise KeyError(f"no entry carries flag {flag!r}")
        return str(len(ids)) if kind == "flagcount" else ", ".join(f"`{i}`" for i in ids)
    if expr.startswith("sha:"):
        return _server(summary, expr[4:])["commit_sha"][:12]
    if expr.startswith("ev:"):
        _, rest = expr.split(":", 1)
        repo, flag = rest.split(":", 1)
        s = _server(summary, repo)
        locs = s["evidence"].get(flag) or ([s["control_evidence"][flag]] if flag in s["control_evidence"] else None)
        if not locs:
            raise KeyError(f"{repo} has no recorded evidence for {flag!r}")
        return _link(s, locs[0])
    if expr.startswith("list:"):
        node: Any = agg
        for part in expr[5:].split("."):
            node = node[part]
        return ", ".join(f"`{x}`" for x in node)
    if expr.startswith("meta."):
        key = expr[5:]
        meta = {
            "scanner_version": summary["scanner_version"],
            "corpus_pinned_at": summary["corpus_pinned_at"][:10],
            "entries": agg["entries_in_corpus"],
            "tools_total": f"{agg['tool_extraction']['tools_total']:,}",
            "remote_entries": agg["c_remote_auth"]["remote_entries"],
            "extraction_ok": agg["tool_extraction"]["succeeded"],
            "extraction_failed_count": len(agg["tool_extraction"]["failed"]),
            "repositories": len({s["repo"] for s in summary["servers"]}),
            "reference_servers": sum(1 for s in summary["servers"] if s["repo"] == "modelcontextprotocol/servers"),
            "reference_unauthenticated": sum(1 for s in summary["servers"] if s["repo"] == "modelcontextprotocol/servers"
                                             and "c:unauthenticated" in s.get("flags", [])),
            "sql_enforced": agg["d_unbounded_primitives"]["raw_sql_tool_present"]["n"]
            - agg["d_unbounded_primitives"]["raw_write_sql"]["n"],
            "policy_hook_ids": ", ".join(f"`{s['id']}`" for s in summary["servers"] if "policy_hook" in s.get("control_evidence", {})),
        }
        if key.startswith("coverage:"):
            return str(_server(summary, key.split(":", 1)[1])["policy_hook_coverage"])
        if key.startswith("transport."):
            return str(agg["transport"].get(key.split(".", 1)[1], 0))
        return str(meta[key])
    parts = expr.split(".")
    node = agg
    for part in parts:
        if part in ("n", "of", "pct") and isinstance(node, dict) and "n" in node:
            return str(node[part])
        node = node[part]
    if isinstance(node, dict) and {"n", "of", "pct"} <= set(node):
        return _count(node)
    return str(node)


def render(template: str, summary: dict[str, Any]) -> str:
    return PLACEHOLDER.sub(lambda m: resolve(m.group(1).strip(), summary), template)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="exit 1 if REPORT.md differs from a fresh rendering")
    args = ap.parse_args(argv)
    summary = json.loads((HERE / "results-summary.json").read_text(encoding="utf-8"))
    text = render((HERE / "report_template.md").read_text(encoding="utf-8"), summary)
    out = HERE / "REPORT.md"
    if args.check:
        same = out.exists() and out.read_text(encoding="utf-8") == text
        print("REPORT.md is up to date" if same else "REPORT.md differs from report_template.md + results-summary.json")
        return 0 if same else 1
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out.relative_to(HERE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
