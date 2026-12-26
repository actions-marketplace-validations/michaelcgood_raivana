"""Check tests/lessons, and that no lesson the base branch has was dropped or changed.

    python scripts/check_lessons.py [--base origin/main]
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
FOLDER = "tests/lessons"
TEXT = ("title", "found_by", "why")
FROZEN = ("kind", "servers", "calls", "refused")


def problems(name: str, lesson: dict[str, Any]) -> list[str]:
    out = [f"{key} is empty" for key in TEXT if not lesson.get(key)]
    if not re.fullmatch(r"\d{4}-[a-z0-9-]+", name):
        out.append("the file name is not NNNN-short-name")
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", str(lesson.get("found"))):
        out.append("found is not a date")
    kind, status = lesson.get("kind"), lesson.get("status")
    if kind not in ("missed", "wrongly_refused") or status not in ("open", "fixed"):
        out.append("unknown kind or status")
    if kind == "missed" and status == "open":
        out.append("an unfixed miss is a vulnerability: keep it private until the fix is ready (SECURITY.md)")
    calls, refused = lesson.get("calls") or [], lesson.get("refused")
    if not calls or any(c.split(".", 1)[0] not in lesson.get("servers", {}) for c in calls):
        out.append("a call names a server that is not in servers")
    if not isinstance(refused, list) or not set(refused) <= set(range(1, len(calls) + 1)):
        out.append("refused is not a list of call numbers")
    elif kind == "missed" and not refused:
        out.append("a missed attack has at least one call to refuse")
    return out


def unlearned(old: dict[str, dict[str, Any]], new: dict[str, dict[str, Any]]) -> list[str]:
    out = []
    for name, was in old.items():
        now = new.get(name)
        if now is None:
            out.append(f"{name}: deleted")
            continue
        out += [f"{name}: {key} changed" for key in FROZEN if now.get(key) != was.get(key)]
        if was["status"] == "fixed" and now.get("status") != "fixed":
            out.append(f"{name}: reopened")
    return out


def at(base: str) -> dict[str, dict[str, Any]]:
    def git(*args: str) -> str:
        return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, encoding="utf-8").stdout
    names = git("ls-tree", "--name-only", base, FOLDER + "/").splitlines()
    return {Path(n).stem: json.loads(git("show", f"{base}:{n}")) for n in names if n.endswith(".json")}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", help="a git revision whose lessons must all still be here, unchanged")
    base = ap.parse_args().base
    lessons = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / FOLDER).glob("*.json"))}
    found = [f"{n}: {p}" for n, lesson in lessons.items() for p in problems(n, lesson)]
    numbers = [n[:4] for n in lessons]
    found += [f"{n}: two lessons have this number" for n in sorted({n for n in numbers if numbers.count(n) > 1})]
    if base:
        found += unlearned(at(base), lessons)
    for line in found:
        print(line)
    for kind in ("missed", "wrongly_refused"):
        of = [x for x in lessons.values() if x.get("kind") == kind]
        print(f"{kind}: {len(of)} recorded, {sum(x.get('status') == 'fixed' for x in of)} fixed")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
