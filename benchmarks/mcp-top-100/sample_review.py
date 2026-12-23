#!/usr/bin/env python3
"""Random-sample review of the spot-check rows, so precision can be measured without stamping all 331.

1. Draw the sample once and commit it before reviewing, so the rows cannot be picked after seeing them:

       python benchmarks/mcp-top-100/sample_review.py draw            # seed and sizes below are the defaults
       git add benchmarks/mcp-top-100/spotcheck-packets/sample.json && git commit -m "Draw the spot-check sample"

2. Review in the terminal. Each sampled row shows the flag, the scanner's summary and every evidence hit with its
   surrounding lines and a link to the pinned commit. Answer t (the flag holds at that commit), f (it does not),
   ? (unsure), s (skip for now) or q (quit). Labels are written to packets.json after every answer:

       python benchmarks/mcp-top-100/sample_review.py review --reviewer <github-login>

3. ``python benchmarks/mcp-top-100/precision.py`` then reports precision for the sample with a 95% Wilson
   interval, per check and overall.

The draw is stratified by check (a-e) with a fixed seed. Rows the tooling pre-selected as suspected false positives
are excluded from the draw, so the sample is not steered by the scanner's own guesses.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import sys
import tempfile
from datetime import date
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
PACKETS = HERE / "spotcheck-packets" / "packets.json"
SAMPLE = HERE / "spotcheck-packets" / "sample.json"
DEFAULT_SIZES = {"a": 25, "b": 10, "c": 10, "d": 10, "e": 10}
DEFAULT_SEED = 20261220
WHAT_HOLDS = {
    "a": "The listed tools really give the server these legs (P private data, U untrusted input, E egress) "
         "and no per-tool gate stops the combination.",
    "b": "The server takes a long-lived static credential and has no short-lived token path.",
    "c": "The remote transport has the stated auth gap (check the entrypoint, not one line).",
    "d": "The tool really grants the stated over-broad capability.",
    "e": "No policy or authorization hook is applied before tool calls (read the entrypoint).",
}


def load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def save(path: Path, data: dict[str, Any]) -> None:
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=path.name, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        if "rows" in data:  # packets.json is one row per line, as evidence_packets.py writes it, so diffs stay small
            head = json.dumps({k: v for k, v in data.items() if k != "rows"}, ensure_ascii=False)[:-1]
            rows = ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in data["rows"])
            f.write(f'{head}, "rows": [\n{rows}\n]}}\n')
        else:
            json.dump(data, f, indent=1, ensure_ascii=False)
            f.write("\n")
    os.replace(tmp, path)


def draw(packets: dict[str, Any], sizes: dict[str, int], seed: int) -> dict[str, Any]:
    pool: dict[str, list[str]] = {}
    for r in packets["rows"]:
        if r.get("proposed") == "suspected_fp":
            continue
        pool.setdefault(r["check"], []).append(r["id"])
    rng = random.Random(seed)
    ids: list[str] = []
    strata = {}
    for chk in sorted(pool):
        population = sorted(pool[chk])
        k = min(sizes.get(chk, 0), len(population))
        picked = rng.sample(population, k)
        ids += picked
        strata[chk] = {"population": len(population), "sampled": k}
    digest = hashlib.sha256(PACKETS.read_bytes()).hexdigest()
    return {"method": "stratified simple random sample by check, without replacement; suspected_fp rows excluded",
            "seed": seed, "drawn_on": date.today().isoformat(), "packets_sha256": digest,
            "strata": strata, "ids": ids}


def show(row: dict[str, Any], i: int, n: int) -> None:
    print("\n" + "=" * 100)
    print(f"[{i}/{n}] {row['entry']}  ({row.get('stars', '?')} stars)  row {row['id']}")
    print(f"flag {row['flag']}: {row.get('summary', '')}")
    print(f"holds if: {WHAT_HOLDS.get(row['check'], '')}")
    print(f"commit: https://github.com/{row['repo']}/tree/{row['commit_sha']}"
          + (f"/{row['subpath']}" if row.get("subpath") else ""))
    for h in row.get("hits", [])[:8]:
        print("-" * 100)
        print(f"  leg {h.get('leg')}  tool `{h.get('tool')}`  {h.get('trigger', '')}  [{h.get('path_class', '')}]")
        print(f"  {h.get('url', '')}")
        for line in h.get("context") or [h.get("snippet", "")]:
            print(f"    {line}")
    extra = len(row.get("hits", [])) - 8
    if extra > 0:
        print(f"  ... {extra} more hits in packets.json")


def review(reviewer: str, only: str | None) -> int:
    if not SAMPLE.exists():
        print("No sample yet. Run `sample_review.py draw` and commit sample.json first.", file=sys.stderr)
        return 2
    sample = load(SAMPLE)
    data = load(PACKETS)
    by_id = {r["id"]: r for r in data["rows"]}
    todo = [i for i in sample["ids"] if not by_id[i].get("human_label") and (not only or by_id[i]["check"] == only)]
    done = len(sample["ids"]) - len([i for i in sample["ids"] if not by_id[i].get("human_label")])
    print(f"{done} of {len(sample['ids'])} sampled rows already stamped; {len(todo)} to go.")
    for n, rid in enumerate(todo, 1):
        row = by_id[rid]
        show(row, n, len(todo))
        while True:
            ans = input("\n[t] holds  [f] false positive  [?] unsure  [s] skip  [q] quit > ").strip().lower()
            if ans in {"t", "f", "?", "s", "q"}:
                break
        if ans == "q":
            break
        if ans == "s":
            continue
        note = input("note (optional, Enter to skip) > ").strip()
        row["human_label"] = {"t": "TP", "f": "FP", "?": "?"}[ans]
        row["human_reviewer"] = reviewer
        row["human_note"] = f"{date.today().isoformat()}: {note}" if note else date.today().isoformat()
        row["review_status"] = "HUMAN_REVIEWED"
        save(PACKETS, data)
    left = len([i for i in sample["ids"] if not by_id[i].get("human_label")])
    print(f"\n{len(sample['ids']) - left} of {len(sample['ids'])} sampled rows stamped. "
          "Run precision.py for the numbers.")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("draw", help="draw the sample (once) and write sample.json")
    d.add_argument("--seed", type=int, default=DEFAULT_SEED)
    for chk, k in DEFAULT_SIZES.items():
        d.add_argument(f"--{chk}", type=int, default=k, help=f"rows to sample from check {chk} (default {k})")
    d.add_argument("--force", action="store_true", help="overwrite an existing sample.json")
    r = sub.add_parser("review", help="stamp the sampled rows in the terminal")
    r.add_argument("--reviewer", required=True, help="your GitHub login, recorded with each label")
    r.add_argument("--check", choices=sorted(DEFAULT_SIZES), help="only review rows of one check")
    args = ap.parse_args(argv)
    if args.cmd == "draw":
        if SAMPLE.exists() and not args.force:
            print(f"{SAMPLE} exists; the sample is drawn once. Use --force only before any review.", file=sys.stderr)
            return 2
        sizes = {chk: getattr(args, chk) for chk in DEFAULT_SIZES}
        result = draw(load(PACKETS), sizes, args.seed)
        save(SAMPLE, result)
        print(json.dumps(result["strata"], indent=1))
        print(f"{len(result['ids'])} rows written to {SAMPLE.relative_to(HERE.parent.parent)}")
        return 0
    return review(args.reviewer, args.check)


if __name__ == "__main__":
    raise SystemExit(main())
