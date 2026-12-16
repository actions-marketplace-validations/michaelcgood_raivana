"""Build the pinned corpus for the MCP top-100 study (corpus.json).

    python benchmarks/mcp-top-100/build_corpus.py            # search, select, pin SHAs, detect transports
    python benchmarks/mcp-top-100/build_corpus.py --reuse-candidates   # skip the search, reuse candidates.json

Needs an authenticated `gh` CLI (read-only GitHub API calls). Steps:

1. Search GitHub with every query in curation.json (qualifiers: not a fork, not archived, > 300 stars), sorted by
   stars, and keep the union as candidates.json (name, stars, language, default branch, and whether the name or
   description identifies the repository as an MCP server; descriptions themselves are not stored).
2. Select in star order: language in curation.json `languages`; the repository name contains "mcp" or its
   description calls it an MCP server (or it is in `force_include`); not in `exclude` (each with a reason); and not a
   single-IDE / client-specific plugin or companion, which includes any repository whose identifier names a specific
   client (curation.json `scope_rules`: the corpus targets general-purpose MCP servers). The reference monorepo expands into one
   entry per reference server. Stop at `max_entries`.
3. Pin `commit_sha` = the head of the default branch right now, then shallow-fetch that commit into .cache/ and
   detect the transport statically (run_benchmark.detect_transport). Nothing from the repositories is executed.

Every candidate above the last included star count that was not selected is listed in corpus.json `excluded`
with the rule or reason that removed it.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_benchmark as rb  # noqa: E402

MCP_DESC_RE = re.compile(r"\bmcp[\s\-]server\b|model context protocol\)?\s*(\(mcp\)\s*)?server|\bmcp-server\b", re.I)


def gh_json(*args: str) -> Any:
    out = subprocess.run(["gh", "api", *args], capture_output=True, text=True, check=True, timeout=120).stdout
    return json.loads(out)


def search(cur: dict[str, Any]) -> list[dict[str, Any]]:
    seen: dict[str, dict[str, Any]] = {}
    for q in cur["search_queries"]:
        for page in (1, 2, 3):
            data = gh_json("-X", "GET", "search/repositories", "-f", f"q={q} {cur['search_qualifiers']}",
                           "-f", "sort=stars", "-f", "order=desc", "-f", "per_page=100", "-f", f"page={page}")
            for it in data.get("items", []):
                desc = it.get("description") or ""
                seen.setdefault(it["full_name"], {
                    "repo": it["full_name"], "stars": it["stargazers_count"], "language": it.get("language"),
                    "default_branch": it["default_branch"], "fork": it["fork"], "archived": it["archived"],
                    "name_has_mcp": "mcp" in it["name"].lower(),
                    "description_says_mcp_server": bool(MCP_DESC_RE.search(desc)),
                    "found_by": q})
            if len(data.get("items", [])) < 100:
                break
    return sorted(seen.values(), key=lambda c: (-c["stars"], c["repo"].lower()))


def select(cands: list[dict[str, Any]], cur: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    ref = cur["reference_monorepo"]
    chosen: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    n = 0
    for c in cands:
        if n >= cur["max_entries"]:
            break
        why = None
        if c["fork"] or c["archived"]:
            why = "rule: fork or archived"
        elif c["language"] not in cur["languages"]:
            why = f"rule: language {c['language'] or 'none'} not in {'/'.join(cur['languages'])}"
        elif c["repo"] in cur["exclude"]:
            why = "curated: " + cur["exclude"][c["repo"]]
        elif rb.names_blocked_client(c["repo"]) or "[client]" in c["repo"]:
            why = ("scope: single-IDE / client-specific plugin or companion (repository identifier names a specific "
                   "client); corpus targets general-purpose MCP servers")
        elif not (c["repo"] in cur["force_include"] or c["name_has_mcp"] or c["description_says_mcp_server"]):
            why = "rule: not identified as an MCP server by name or description"
        if why:
            excluded.append({"repo": c["repo"], "stars": c["stars"], "reason": why})
            continue
        if c["repo"] == ref["repo"]:
            for s in ref["servers"]:
                if n < cur["max_entries"]:
                    chosen.append({**c, "id": f"{c['repo']}#{s}", "subpath": ref["path_template"].format(name=s),
                                   "reference_server": True})
                    n += 1
        else:
            chosen.append({**c, "id": c["repo"], "subpath": None})
            n += 1
    # keep only exclusions that rank above the last included entry (the rest were never reached)
    floor = min(c["stars"] for c in chosen)
    excluded = [x for x in excluded if x["stars"] >= floor]
    return chosen, excluded


def pin(entries: list[dict[str, Any]], keep: dict[str, str] | None = None) -> None:
    shas: dict[str, str] = dict(keep or {})

    def one(e: dict[str, Any]) -> None:
        if e["repo"] not in shas:
            d = gh_json(f"repos/{e['repo']}/commits/{e['default_branch']}")
            shas[e["repo"]] = d["sha"]

    with ThreadPoolExecutor(max_workers=8) as ex:
        list(ex.map(one, entries))
    for e in entries:
        e["commit_sha"] = shas[e["repo"]]


def transports(entries: list[dict[str, Any]], workers: int) -> None:
    pins = sorted({(e["repo"], e["commit_sha"]) for e in entries})
    with ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(lambda p: rb.ensure_clone(*p), pins))
    for e in entries:
        code, _ = rb.iter_files(rb.cache_dir(e["repo"], e["commit_sha"]), e.get("subpath"))
        t, evid = rb.detect_transport(code)
        e["transport"] = t
        e["transport_evidence"] = {k: [f"{x.loc}" for x in v[:2]] for k, v in evid.items()}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--reuse-candidates", action="store_true")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--repin", action="store_true", help="re-resolve commit SHAs even if corpus.json pins them")
    args = ap.parse_args(argv)
    cur = json.loads((HERE / "curation.json").read_text(encoding="utf-8"))
    cpath = HERE / "candidates.json"
    if args.reuse_candidates and cpath.exists():
        cand_doc = json.loads(cpath.read_text(encoding="utf-8"))
    else:
        cand_doc = {"searched_at": _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat(),
                    "queries": cur["search_queries"], "qualifiers": cur["search_qualifiers"],
                    "candidates": search(cur)}
        cpath.write_text(rb.scrub(json.dumps(cand_doc, indent=1)) + "\n", encoding="utf-8")
    chosen, excluded = select(cand_doc["candidates"], cur)
    keep: dict[str, str] = {}
    prev: dict[str, Any] = {}
    old = HERE / "corpus.json"
    if old.exists() and not args.repin:
        prev = json.loads(old.read_text(encoding="utf-8"))
        keep = {e["repo"]: e["commit_sha"] for e in prev["entries"]}
    pin(chosen, keep)
    transports(chosen, args.workers)
    keys = ["id", "repo", "subpath", "stars", "language", "transport", "default_branch", "commit_sha",
            "reference_server", "transport_evidence"]
    entries = [{k: e.get(k, False if k == "reference_server" else None) for k in keys} for e in chosen]
    doc = {
        "study": "State of MCP Security (2026): Auditing the Top Open-Source MCP Servers with Deterministic Policies",
        "pinned_at": prev["pinned_at"] if keep else _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat(),
        "candidates_searched_at": cand_doc["searched_at"],
        "selection": {
            "queries": cur["search_queries"], "qualifiers": cur["search_qualifiers"],
            "languages": cur["languages"], "max_entries": cur["max_entries"],
            "rules": [
                "public, not a fork, not archived, > 300 stars (search qualifiers)",
                "primary language TypeScript, JavaScript, Python or Go (static tool extraction supports these)",
                "identified as an MCP server by repository name or description, or force-included",
                "not an SDK/framework, client, gateway/proxy, directory/awesome-list, docs/tutorial, or an "
                "application where MCP is a secondary surface (curation.json, one reason per repo)",
                cur["scope_rules"][0] + " (a repository whose identifier names a specific client is treated as client-specific)",
                "the reference monorepo modelcontextprotocol/servers expands to one entry per reference server; "
                "those entries share the monorepo's star count",
            ],
            "transport_values": "stdio | http-sse | streamable-http | both (stdio + a remote transport) | unknown",
        },
        "counts": {"entries": len(entries), "repositories": len({e["repo"] for e in entries}),
                   "by_language": {}, "by_transport": {}},
        "entries": entries,
        "excluded": excluded,
    }
    for e in entries:
        doc["counts"]["by_language"][e["language"]] = doc["counts"]["by_language"].get(e["language"], 0) + 1
        doc["counts"]["by_transport"][e["transport"]] = doc["counts"]["by_transport"].get(e["transport"], 0) + 1
    (HERE / "corpus.json").write_text(rb.scrub(json.dumps(doc, indent=2, ensure_ascii=False)) + "\n",
                                      encoding="utf-8")
    print(json.dumps(doc["counts"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
