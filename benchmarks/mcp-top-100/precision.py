#!/usr/bin/env python3
"""Measured scanner precision, computed only from human-stamped spot-check rows.

Sources (both optional, both read):
  audit-spotcheck.md                   the `TP/FP` column of every "Flag evidence" table row
  spotcheck-packets/packets.json       `human_label` of every flag-level row

Labels: TP, FP, ? (unsure). Blank = not reviewed. precision = TP / (TP + FP) per check and overall; nothing is
estimated for unreviewed rows, and no number is printed when nothing has been stamped.

Selection bias: packet rows the tooling pre-selected as `suspected_fp` and then reviewed are a *targeted* review.
Their labels are counted and listed, but kept out of the precision ratio, which uses only rows reviewed without
that pre-selection. Hit-level stamps (one piece of evidence inside a row) are listed separately and never count as
a row verdict.

    python benchmarks/mcp-top-100/precision.py            # Markdown table
    python benchmarks/mcp-top-100/precision.py --json
"""

from __future__ import annotations

import argparse
import json
import math
import re
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
LABELS = {"TP", "FP", "?"}
ROW_RE = re.compile(r"^\|\s*(?P<check>[a-e])\s*\|.*\|\s*(?P<label>[^|]*?)\s*\|\s*$")
HEAD_RE = re.compile(r"^###\s+(?:\d+\.\d+)\s+(?P<entry>.+?)\s*$")


def _norm(label: str) -> str:
    v = label.strip().strip("`*").upper()
    return v if v in LABELS else ""


def from_spotcheck(text: str) -> list[dict[str, str]]:
    rows, entry, in_flags = [], "", False
    for line in text.splitlines():
        if m := HEAD_RE.match(line):
            entry, in_flags = m.group("entry"), False
        elif line.startswith("### Flag evidence"):
            in_flags = True
        elif line.startswith("#"):
            in_flags = False
        elif in_flags and (m := ROW_RE.match(line)):
            rows.append({"source": "audit-spotcheck.md", "entry": entry, "check": m.group("check"),
                         "label": _norm(m.group("label"))})
    return rows


def from_packets(data: dict[str, Any]) -> list[dict[str, str]]:
    return [{"source": "packets.json", "entry": r["entry"], "check": r["check"], "flag": r["flag"], "id": r["id"],
             "targeted": r.get("proposed") == "suspected_fp", "label": _norm(r.get("human_label", ""))}
            for r in data.get("rows", [])]


def hits_from_packets(data: dict[str, Any]) -> list[dict[str, Any]]:
    return [{"row": r["id"], "entry": r["entry"], "flag": r["flag"], "leg": h.get("leg"), "tool": h.get("tool"),
             "file": h.get("file"), "line": h.get("line"), "label": _norm(h.get("human_label", "")),
             "reviewer": h.get("human_reviewer", ""), "note": h.get("human_note", "")}
            for r in data.get("rows", []) for h in r.get("hits", []) if _norm(h.get("human_label", ""))]


def wilson(tp: int, n: int, z: float = 1.96) -> tuple[float, float] | None:
    """95% Wilson score interval for a proportion; None when nothing was judged."""
    if n == 0:
        return None
    p = tp / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return round(max(0.0, centre - half), 3), round(min(1.0, centre + half), 3)


def sample_summary(data: dict[str, Any], sample: dict[str, Any]) -> dict[str, Any]:
    """Precision over the pre-drawn random sample only, with a Wilson interval, per check (stratum) and overall.

    The overall figure weights each stratum by its population, since the strata were sampled at different rates.
    """
    by_id = {r["id"]: r for r in data.get("rows", [])}
    out: dict[str, Any] = {"seed": sample.get("seed"), "drawn_on": sample.get("drawn_on"), "by_check": {}}
    weighted_p, weighted_pop, judged_all = 0.0, 0, 0
    for chk, st in sorted(sample.get("strata", {}).items()):
        rows = [by_id[i] for i in sample["ids"] if i in by_id and by_id[i]["check"] == chk]
        labels = [_norm(r.get("human_label", "")) for r in rows]
        tp, fp, unsure = labels.count("TP"), labels.count("FP"), labels.count("?")
        judged = tp + fp
        ci = wilson(tp, judged)
        pop = st["population"]
        entry = {"population": pop, "sampled": len(rows), "TP": tp, "FP": fp, "unsure": unsure,
                 "unreviewed": len(rows) - tp - fp - unsure,
                 "precision": round(tp / judged, 3) if judged else None, "ci95": ci,
                 "estimated_true_flags": round(pop * tp / judged) if judged else None,
                 "estimated_true_flags_ci95": [round(pop * ci[0]), round(pop * ci[1])] if ci else None}
        out["by_check"][chk] = entry
        if judged:
            weighted_p += pop * tp / judged
            weighted_pop += pop
            judged_all += judged
    out["judged"] = judged_all
    out["precision_weighted"] = round(weighted_p / weighted_pop, 3) if weighted_pop else None
    return out


def render_sample(s: dict[str, Any]) -> str:
    L = [f"### Random sample (seed {s['seed']}, drawn {s['drawn_on']})", ""]
    if not s["judged"]:
        return "\n".join(L + ["No sampled row judged TP or FP yet.", ""])
    L += ["| check | flagged rows | sampled | TP | FP | ? | unreviewed | precision | 95% CI | est. true flags |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for k, v in s["by_check"].items():
        p = "n/a" if v["precision"] is None else f"{v['precision']:.1%}"
        ci = "n/a" if not v["ci95"] else f"{v['ci95'][0]:.0%}-{v['ci95'][1]:.0%}"
        est = ("n/a" if v["estimated_true_flags"] is None else
               f"{v['estimated_true_flags']} ({v['estimated_true_flags_ci95'][0]}-{v['estimated_true_flags_ci95'][1]})")
        L.append(f"| {k} | {v['population']} | {v['sampled']} | {v['TP']} | {v['FP']} | {v['unsure']} | "
                 f"{v['unreviewed']} | {p} | {ci} | {est} |")
    if s["precision_weighted"] is not None:
        L += ["", f"Overall precision, weighted by flagged rows per check: {s['precision_weighted']:.1%} "
                  f"({s['judged']} rows judged)."]
    return "\n".join(L + [""])


def summarize(rows: list[dict[str, str]]) -> dict[str, Any]:
    targeted = [r for r in rows if r.get("targeted") and r["label"]]
    out: dict[str, Any] = {"by_check": {}, "rows": len(rows),
                           "targeted_reviews": [{k: r[k] for k in ("entry", "flag", "id", "label")} for r in targeted]}
    sample = [r for r in rows if not (r.get("targeted") and r["label"])]
    for chk in sorted({r["check"] for r in rows}) + ["all"]:
        sel = [r for r in sample if chk == "all" or r["check"] == chk]
        tp, fp, unsure = (sum(r["label"] == x for r in sel) for x in ("TP", "FP", "?"))
        out["by_check"][chk] = {"rows": len(sel), "TP": tp, "FP": fp, "unsure": unsure,
                                "unreviewed": len(sel) - tp - fp - unsure,
                                "precision": round(tp / (tp + fp), 3) if tp + fp else None}
    out["stamped"] = sum(bool(r["label"]) for r in rows)
    out["stamped_unselected"] = sum(bool(r["label"]) for r in sample)
    out["confirmed_fp"] = [r for r in rows if r["label"] == "FP"]
    return out


def render(name: str, s: dict[str, Any]) -> str:
    L = [f"### {name}", ""]
    for t in s.get("targeted_reviews", []):
        L.append(f"- targeted review (pre-selected suspected FP, excluded from precision): {t['entry']} "
                 f"`{t['flag']}` row `{t['id']}` -> {t['label']}")
    if s.get("targeted_reviews"):
        L.append("")
    if not s.get("stamped_unselected", s["stamped"]):
        pending = s["rows"] - s["stamped"]
        return "\n".join(L + [f"Precision not measured: 0 of {s['rows'] - len(s.get('targeted_reviews', []))} "
                               f"unselected rows stamped ({pending} rows PENDING_HUMAN_REVIEW).", ""])
    L += ["| check | rows | TP | FP | ? | unreviewed | precision TP/(TP+FP) |", "|---|---|---|---|---|---|---|"]
    for k, v in s["by_check"].items():
        p = "n/a" if v["precision"] is None else f"{v['precision']:.1%}"
        L.append(f"| {k} | {v['rows']} | {v['TP']} | {v['FP']} | {v['unsure']} | {v['unreviewed']} | {p} |")
    return "\n".join(L + [""])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--spotcheck", default=str(HERE / "audit-spotcheck.md"))
    ap.add_argument("--packets", default=str(HERE / "spotcheck-packets" / "packets.json"))
    ap.add_argument("--sample", default=str(HERE / "spotcheck-packets" / "sample.json"))
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    result: dict[str, Any] = {}
    if Path(args.spotcheck).exists():
        result["audit-spotcheck.md"] = summarize(from_spotcheck(Path(args.spotcheck).read_text(encoding="utf-8")))
    hits: list[dict[str, Any]] = []
    if Path(args.packets).exists():
        data = json.loads(Path(args.packets).read_text(encoding="utf-8"))
        result["packets.json"] = summarize(from_packets(data))
        hits = hits_from_packets(data)
        result["packets.json"]["hit_reviews"] = hits
        if Path(args.sample).exists():
            result["random_sample"] = sample_summary(data, json.loads(Path(args.sample).read_text(encoding="utf-8")))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("\n".join(render_sample(v) if k == "random_sample" else render(k, v) for k, v in result.items()))
        if hits:
            print(f"### Human-reviewed evidence hits ({len(hits)}; each judges one piece of evidence, not a row's "
                  "flag)\n")
            for h in hits:
                print(f"- {h['label']}  {h['entry']} `{h['flag']}` {h['leg']} `{h['tool']}` {h['file']}:{h['line']}"
                      + (f" ({h['reviewer']})" if h["reviewer"] else ""))
            print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
