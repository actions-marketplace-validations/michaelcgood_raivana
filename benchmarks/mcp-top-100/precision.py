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
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("\n".join(render(k, v) for k, v in result.items()))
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
