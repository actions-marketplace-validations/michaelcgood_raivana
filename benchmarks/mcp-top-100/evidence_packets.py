#!/usr/bin/env python3
"""Build the spot-check evidence packets: one reviewable row per flagged finding, with every hit behind it.

Reads a full results file (default: the locked scanner 1.2.0 run in .cache/results-full.json) and writes

    spotcheck-packets/packets.json   machine-readable rows + hits (the human columns are stamped here or in the .md)
    spotcheck-packets/packets.md     the same rows, compact, for reading next to the code
    spotcheck-packets/REVIEW.md      the review packet: counts, the suspected false positives first, how to stamp

Each hit records repo, commit SHA, file, line, matched snippet, the trigger reason (the scanner's evidence kind),
the call chain (tool registration -> handler region or cross-file dispatcher -> matched line) and a path class
(`production_handler`, `production_other_file` or `non_production:<test|demo|docs|ui|tooling>`).

Every triage note this script writes is a *proposal* and carries the marker PROPOSED_PENDING_HUMAN_REVIEW. The
human columns (`human_label`, `human_reviewer`, `human_note`) are never filled in by this script; when packets.json
already exists, stamped human columns are carried over to the regenerated rows (matched by row id) and to individual
hits (matched by row id, leg, tool, file and line). A hit-level stamp judges that one piece of evidence only: it does
not review the row's flag. Every row and hit carries `review_status`: `HUMAN_REVIEWED` once a human label is
present, otherwise `PENDING_HUMAN_REVIEW`.

    python benchmarks/mcp-top-100/evidence_packets.py                 # locked v1 results
    python benchmarks/mcp-top-100/evidence_packets.py --results v2-candidate/results-full.json --out v2-packets
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
MARK = "PROPOSED_PENDING_HUMAN_REVIEW"
HUMAN_FIELDS = ("human_label", "human_reviewer", "human_note")
MAX_HITS_PER_LEG = 4


def _scanner() -> Any:
    spec = importlib.util.spec_from_file_location("mcp_top100_run", HERE / "run_benchmark.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


RB = _scanner()


def _rid(*parts: Any) -> str:
    return hashlib.sha256("\0".join(str(p) for p in parts).encode()).hexdigest()[:12]


def _clone(repo: str, sha: str) -> Path:
    return HERE / ".cache" / f"{repo.replace('/', '__')}@{sha[:12]}"


def _context(repo: str, sha: str, file: str, line: int, radius: int = 2) -> list[str] | None:
    p = _clone(repo, sha) / file
    try:
        lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return None
    lo, hi = max(1, line - radius), min(len(lines), line + radius)
    return [f"{i:>6}  {RB.mask_secrets(RB.snippet(lines[i - 1], 160))}" for i in range(lo, hi + 1)]


def _url(repo: str, sha: str, file: str, line: int) -> str:
    return f"https://github.com/{repo}/blob/{sha}/{file}#L{line}"


# --------------------------------------------------------------------------- per-hit classification + proposal
def classify_hit(tool: dict[str, Any] | None, ev: dict[str, Any]) -> tuple[str, list[str]]:
    """(path class, call chain) for one piece of evidence."""
    pc = RB.path_class(ev["file"])
    chain = []
    if tool:
        chain.append(f"tool `{tool['name']}` registered at {tool['file']}:{tool['line']} ({tool.get('pattern', '')})")
        if ev["file"] != tool["file"]:
            chain.append(f"handler resolved in another file (cross-file dispatcher): {ev['file']}")
        else:
            chain.append("handler region of the registration (same file)")
    chain.append(f"matched {ev['file']}:{ev['line']} as `{ev['kind']}`")
    if pc == "production":
        pc = "production_handler" if not tool or ev["file"] == tool["file"] else "production_other_file"
    return pc, chain


def propose(ev: dict[str, Any], path_class: str, flag: str = "") -> tuple[str, str]:
    """(proposed verdict, reason). Verdicts: suspected_fp, needs_review, likely_tp. Never a confirmed label."""
    kind, match = ev.get("kind", ""), ev.get("match", "")
    if flag == "d:broad_oauth_scopes":  # by method, scopes documented for operators count: docs are not an FP signal
        return "needs_review", "confirm this is an OAuth scope the server asks operators to grant (not a query " \
                               "parameter or prose that happens to say 'scope')"
    if path_class.startswith("non_production"):
        return "suspected_fp", f"evidence is in a non-production path ({path_class.split(':')[1]}), not the tool's " \
                               "shipped handler"
    if "caller-supplied URL" in kind and RB.HTTP_LITERAL_ARG.search(match):
        return "suspected_fp", "HTTP call with a hardcoded string-literal URL: not a caller-supplied URL"
    if path_class == "production_other_file":
        return "needs_review", "evidence comes from a cross-file dispatcher: confirm it is this tool's handler"
    if kind.startswith("description"):
        return "needs_review", "leg inferred from description prose: confirm the handler actually does this"
    if kind.startswith("name +"):
        return "needs_review", "tool name corroborated by a parameter or import (weakest strict basis)"
    if kind.startswith("import"):
        return "needs_review", "library import only: confirm the tool's handler uses it"
    if "by name; handler outside the registration" in kind:
        return "needs_review", "execution capability inferred from the tool name; read the handler"
    if kind.startswith("code") or kind.startswith("command-execution") or kind.startswith("shell"):
        return "likely_tp", "code match inside the tool's own handler region"
    return "needs_review", "no automatic basis for a proposal"


def _hit(r: dict[str, Any], tool: dict[str, Any] | None, ev: dict[str, Any], leg: str | None = None,
         with_context: bool = True, flag: str = "") -> dict[str, Any]:
    pc, chain = classify_hit(tool, ev)
    verdict, why = propose(ev, pc, flag)
    if tool and RB.is_nonprod(tool["file"]) and verdict != "suspected_fp":
        verdict, why = "suspected_fp", f"the tool itself is registered in a non-production path " \
                                       f"({RB.path_class(tool['file']).split(':')[1]}): {tool['file']}"
    return {
        "leg": leg, "tool": tool["name"] if tool else ev.get("tool"), "file": ev["file"], "line": ev["line"],
        "url": _url(r["repo"], r["commit_sha"], ev["file"], ev["line"]),
        "snippet": ev.get("match", ""), "trigger": ev.get("kind", ""), "call_chain": chain, "path_class": pc,
        "context": _context(r["repo"], r["commit_sha"], ev["file"], ev["line"]) if with_context else None,
        "proposed": verdict, "proposed_reason": why, "marker": MARK,
    }


# --------------------------------------------------------------------------- per-flag rows
def _rows_for(r: dict[str, Any], with_context: bool) -> list[dict[str, Any]]:
    a, b, c, d, e = (r["checks"][k] for k in ("a_trifecta", "b_static_credentials", "c_remote_auth",
                                              "d_unbounded_primitives", "e_policy_hook"))
    tools = {t["name"]: t for t in r["tools"]}
    base = {"entry": r["id"], "repo": r["repo"], "subpath": r.get("subpath"), "stars": r["stars"],
            "commit_sha": r["commit_sha"], "transport": r["transport"]}
    rows = []

    def row(flag: str, hits: list[dict[str, Any]], summary: str, proposed: str, why: str) -> None:
        rows.append({"id": _rid(r["id"], flag), **base, "flag": flag, "check": flag[0], "summary": summary,
                     "hits": hits, "proposed": proposed, "proposed_reason": why, "marker": MARK,
                     **{k: "" for k in HUMAN_FIELDS}})

    for flag in r["flags"]:
        if flag in ("a:trifecta_ungated", "a:two_leg_ungated"):
            hits, unsupported = [], []
            for leg in a["strict"]["legs_present"]:
                leg_hits = [_hit(r, t, t["legs"][leg], leg, with_context) for t in r["tools"] if leg in t["legs"]]
                leg_hits.sort(key=lambda h: {"likely_tp": 0, "needs_review": 1, "suspected_fp": 2}[h["proposed"]])
                if leg_hits and all(h["proposed"] == "suspected_fp" for h in leg_hits):
                    unsupported.append(leg)
                # keep every suspected-FP hit (they are what a reviewer must see) plus the strongest others
                hits += [h for h in leg_hits if h["proposed"] != "suspected_fp"][:MAX_HITS_PER_LEG]
                hits += [h for h in leg_hits if h["proposed"] == "suspected_fp"]
            legs = "+".join(a["strict"]["legs_present"])
            if unsupported:
                prop, why = "suspected_fp", (f"leg(s) {'+'.join(unsupported)} rest only on suspected false-positive "
                                             "hits; without them the flag does not hold")
            elif any(h["proposed"] == "likely_tp" for h in hits):
                prop, why = "needs_review", "every leg has at least one hit not suspected FP; confirm one per leg"
            else:
                prop, why = "needs_review", "legs rest on description/name evidence only; confirm one hit per leg"
            row(flag, hits, f"strict legs {legs}, {a['tools_with_per_tool_gate']} gated tools", prop, why)
        elif flag == "b:static_credential_no_short_lived":
            hits = [_hit(r, None, x, None, with_context) for x in b["evidence"][:6]]
            row(flag, hits, f"{len(b['evidence'])} static-credential reads, no short-lived exchange found",
                "needs_review", "confirm a secret is read and no token exchange/TTL handling exists elsewhere")
        elif flag.startswith("c:"):
            src = [x for v in r["transport_evidence"].values() for x in v] if flag == "c:unauthenticated" else \
                c["evidence"]["auth"]
            hits = [_hit(r, None, x, None, with_context) for x in src[:4]]
            row(flag, hits, f"remote transport {r['transport']}; auth={c.get('auth_present')} "
                f"aud={c.get('aud_validated')} exp={c.get('exp_validated')} scope={c.get('per_tool_scope')}",
                "needs_review", "absence finding: confirm by reading the HTTP entrypoint and its middleware")
        elif flag.startswith("d:"):
            key = {"d:unrestricted_shell": "shell_exec_tools", "d:unbounded_filesystem": "filesystem_tools",
                   "d:raw_write_sql": "raw_sql_tools"}.get(flag)
            src = [x for x in d[key] if not x["mitigated_by"]] if key else d["broad_scope_evidence"]
            hits = [_hit(r, tools.get(x.get("tool", "")), x, None, with_context, flag) for x in src[:6]]
            prop = "suspected_fp" if hits and all(h["proposed"] == "suspected_fp" for h in hits) else "needs_review"
            why = ("every hit is suspected FP" if prop == "suspected_fp" else
                   "confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only "
                   "guard; note whether it is the tool's documented purpose")
            row(flag, hits, f"{len(src)} unmitigated hit(s)", prop, why)
        elif flag == "e:no_policy_hook":
            row(flag, [], "no PDP integration or deciding pre-execution hook found (absence finding)", "needs_review",
                "absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)")
        elif flag == "e:partial_policy_hook":
            hits = [_hit(r, None, x, None, with_context) for x in e["evidence"][:3]]
            row(flag, hits, f"hook covers {e['tools_covered']}/{e['tools_total']} tools", "needs_review",
                "confirm coverage")
    return rows


def build(results: dict[str, Any], with_context: bool = True) -> dict[str, Any]:
    rows = [x for r in results["servers"] if "error" not in r for x in _rows_for(r, with_context)]
    return {"scanner_version": results["scanner_version"], "corpus_pinned_at": results["corpus_pinned_at"],
            "marker": MARK,
            "note": "Every `proposed` value is an automatic proposal, not a human verdict. Stamp `human_label` "
                    "with TP, FP or ? (and your initials in `human_reviewer`).",
            "rows": rows}


def _hit_key(row_id: str, h: dict[str, Any]) -> tuple[Any, ...]:
    return (row_id, h.get("leg"), h.get("tool"), h.get("file"), h.get("line"))


def set_status(packets: dict[str, Any]) -> dict[str, Any]:
    """Derive `review_status` from the human columns, so an unreviewed row or hit is labelled as pending."""
    for r in packets["rows"]:
        r["review_status"] = "HUMAN_REVIEWED" if r.get("human_label") else "PENDING_HUMAN_REVIEW"
        for h in r["hits"]:
            h["review_status"] = "HUMAN_REVIEWED" if h.get("human_label") else "PENDING_HUMAN_REVIEW"
    return packets


def merge_human(new: dict[str, Any], old: dict[str, Any] | None) -> dict[str, Any]:
    """Carry stamped human columns over from a previous packets.json (rows by id, hits by row id + location)."""
    if not old:
        return set_status(new)
    prev = {r["id"]: r for r in old.get("rows", [])}
    prev_hits = {_hit_key(r["id"], h): h for r in old.get("rows", []) for h in r.get("hits", [])}
    for r in new["rows"]:
        for k in HUMAN_FIELDS:
            if prev.get(r["id"], {}).get(k):
                r[k] = prev[r["id"]][k]
        for h in r["hits"]:
            ph = prev_hits.get(_hit_key(r["id"], h), {})
            for k in HUMAN_FIELDS:
                if ph.get(k):
                    h[k] = ph[k]
    return set_status(new)


# --------------------------------------------------------------------------- rendering
def _cell(t: Any) -> str:
    return str(t).replace("|", "\\|").replace("`", "'").replace("\n", " ")


def render_md(p: dict[str, Any]) -> str:
    L = [f"# Spot-check evidence packets (scanner {p['scanner_version']})", "",
         f"> {MARK}: the `proposed` column is generated. Human TP/FP columns are blank until a reviewer stamps them.",
         ""]
    cur = None
    for r in p["rows"]:
        if r["entry"] != cur:
            cur = r["entry"]
            L += [f"## {r['entry']}", "", f"stars {r['stars']:,} · transport {r['transport']} · commit "
                  f"`{r['commit_sha']}`", ""]
        L += [f"### `{r['flag']}` (row `{r['id']}`)", "", f"- {r['summary']}",
              f"- proposed: **{r['proposed']}** ({MARK}): {r['proposed_reason']}",
              f"- review status: **{r['review_status']}** · human_label: `{r['human_label']}` · reviewer: "
              f"`{r['human_reviewer']}` · note: {r['human_note']}", ""]
        if r["hits"]:
            L += ["| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |",
                  "|---|---|---|---|---|---|---|"]
            for h in r["hits"]:
                hum = f"{h['human_label']} ({h.get('human_reviewer', '')})" if h.get("human_label") else "pending"
                L.append(f"| {h['leg'] or ''} | `{_cell(h['tool'] or '')}` | [{h['file']}:{h['line']}]({h['url']}): "
                         f"`{_cell(h['snippet'][:110])}` | {h['path_class']} | {_cell(h['trigger'])} | "
                         f"{h['proposed']}: {_cell(h['proposed_reason'])} | {hum} |")
            L.append("")
    return "\n".join(L) + "\n"


def render_review(p: dict[str, Any]) -> str:
    rows = p["rows"]
    stamped = [r for r in rows if r["human_label"]]
    stamped_hits = [(r, h) for r in rows for h in r["hits"] if h.get("human_label")]
    by_check: dict[str, int] = {}
    for r in rows:
        by_check[r["check"]] = by_check.get(r["check"], 0) + 1
    sfp = sorted((r for r in rows if r["proposed"] == "suspected_fp"), key=lambda r: -r["stars"])
    hit_fp = sorted(((r, h) for r in rows for h in r["hits"] if h["proposed"] == "suspected_fp"),
                    key=lambda x: -x[0]["stars"])
    L = [f"# Spot-check review packet (scanner {p['scanner_version']}, corpus {p['corpus_pinned_at']})", "",
         f"> {MARK}. Nothing in this packet is a human verdict. Precision is reported only from rows a human stamped.",
         "", "## What needs a human", "",
         f"- **{len(rows)} flag-level rows**: {len(stamped)} human-reviewed, {len(rows) - len(stamped)} "
         "`PENDING_HUMAN_REVIEW`.",
         f"- **{len(stamped_hits)} individual evidence hits** human-reviewed (a hit stamp judges that evidence only, "
         "not the row's flag).",
         "- By check: " + ", ".join(f"{k}: {v}" for k, v in sorted(by_check.items())),
         f"- {sum(len(r['hits']) for r in rows)} hits are attached as evidence; stamping a row means: does the flag "
         "hold at that commit?",
         "- Absence findings (`e:no_policy_hook`, `c:*`) need reading the entrypoint, not one line.", "",
         "Stamp either `packets.json` (`human_label`, `human_reviewer`, `human_note`) or the TP/FP column in "
         "`../audit-spotcheck.md`, then run `python benchmarks/mcp-top-100/precision.py`.", "",
         "Fastest path: a pre-drawn random sample (`sample.json`, 65 rows, stratified by check, committed before any "
         "review). `python benchmarks/mcp-top-100/sample_review.py review --reviewer <login>` walks through it in "
         "the terminal, and `precision.py` reports precision for the sample with a 95% interval.", "",
         f"## Highest-priority suspected false positives (flag level: {len(sfp)})", ""]
    if sfp:
        L += ["| entry | flag | why (proposed) | row |", "|---|---|---|---|"]
        L += [f"| {r['entry']} ({r['stars']:,}★) | `{r['flag']}` | {_cell(r['proposed_reason'])} | `{r['id']}` |"
              for r in sfp]
    else:
        L.append("None at flag level.")
    if stamped:
        L += ["", f"## Human-reviewed rows ({len(stamped)})", "", "| entry | flag | row | label | reviewer | note |",
              "|---|---|---|---|---|---|"]
        L += [f"| {r['entry']} | `{r['flag']}` | `{r['id']}` | {r['human_label']} | {_cell(r['human_reviewer'])} | "
              f"{_cell(r['human_note'])} |" for r in stamped]
    L += ["", f"## Suspected false-positive hits ({len(hit_fp)})", "",
          "A suspected-FP hit does not sink a flag when another hit supports the same leg.", "",
          "| entry | flag | leg | tool | evidence | why | human (this hit only) |", "|---|---|---|---|---|---|---|"]
    L += [f"| {r['entry']} | `{r['flag']}` | {h['leg'] or ''} | `{_cell(h['tool'] or '')}` | "
          f"[{h['file']}:{h['line']}]({h['url']}) `{_cell(h['snippet'][:80])}` | {_cell(h['proposed_reason'])} | "
          f"{h['human_label'] + ' (' + _cell(h.get('human_reviewer', '')) + ')' if h.get('human_label') else 'pending'} |"
          for r, h in hit_fp]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--results", default=str(HERE / ".cache" / "results-full.json"))
    ap.add_argument("--out", default=str(HERE / "spotcheck-packets"))
    ap.add_argument("--no-context", action="store_true", help="do not read cached clones for context lines")
    args = ap.parse_args(argv)
    res_path = Path(args.results)
    res_path = res_path if res_path.exists() else HERE / res_path  # relative to this directory as a fallback
    results = json.loads(res_path.read_text(encoding="utf-8"))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    old_path = out / "packets.json"
    old = json.loads(old_path.read_text(encoding="utf-8")) if old_path.exists() else None
    packets = merge_human(build(results, not args.no_context), old)
    head = json.dumps({k: v for k, v in packets.items() if k != "rows"}, ensure_ascii=False)[:-1]
    body = ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in packets["rows"])
    old_path.write_text(RB.scrub(f'{head}, "rows": [\n{body}\n]}}') + "\n", encoding="utf-8")  # one row per line
    (out / "packets.md").write_text(RB.scrub(render_md(packets)), encoding="utf-8")
    (out / "REVIEW.md").write_text(RB.scrub(render_review(packets)), encoding="utf-8")
    n_fp = sum(r["proposed"] == "suspected_fp" for r in packets["rows"])
    print(f"{len(packets['rows'])} rows, {sum(len(r['hits']) for r in packets['rows'])} hits, "
          f"{n_fp} suspected-FP rows -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
