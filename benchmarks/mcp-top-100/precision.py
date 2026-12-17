#!/usr/bin/env python3
"""Measured scanner precision, computed only from human-stamped spot-check rows.

Sources (both optional, both read):
  audit-spotcheck.md                   the `TP/FP` column of every "Flag evidence" table row
  spotcheck-packets/packets.json       `human_label` of every flag-level row

Labels: TP, FP, ? (unsure). Blank = not reviewed. precision = TP / (TP + FP) per check and overall; nothing is
estimated for unreviewed rows, and no number is printed when nothing has been stamped.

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
    return [{"source": "packets.json", "entry": r["entry"], "check": r["check"], "flag": r["flag"],
             "label": _norm(r.get("human_label", ""))} for r in data.get("rows", [])]


def summarize(rows: list[dict[str, str]]) -> dict[str, Any]:
    out: dict[str, Any] = {"by_check": {}, "rows": len(rows)}
    for chk in sorted({r["check"] for r in rows}) + ["all"]:
        sel = [r for r in rows if chk == "all" or r["check"] == chk]
        tp, fp, unsure = (sum(r["label"] == x for r in sel) for x in ("TP", "FP", "?"))
        out["by_check"][chk] = {"rows": len(sel), "TP": tp, "FP": fp, "unsure": unsure,
                                "unreviewed": len(sel) - tp - fp - unsure,
                                "precision": round(tp / (tp + fp), 3) if tp + fp else None}
    out["stamped"] = sum(bool(r["label"]) for r in rows)
    out["confirmed_fp"] = [r for r in rows if r["label"] == "FP"]
    return out


def render(name: str, s: dict[str, Any]) -> str:
    L = [f"### {name}", ""]
    if not s["stamped"]:
        return "\n".join(L + [f"Precision not measured: 0 of {s['rows']} rows stamped.", ""])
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
    if Path(args.packets).exists():
        result["packets.json"] = summarize(from_packets(json.loads(Path(args.packets).read_text(encoding="utf-8"))))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("\n".join(render(k, v) for k, v in result.items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
