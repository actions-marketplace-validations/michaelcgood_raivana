"""Check tests/lessons, and that no lesson the base branch has was dropped or changed.

    python scripts/check_lessons.py [--base REVISION]
"""

from __future__ import annotations

import argparse
import datetime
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


def call(entry: Any, servers: Any = ()) -> tuple[str, str, dict[str, Any] | None]:
    """(server, tool, arguments). A server name may contain a dot when it is one of `servers`. A call is "server.tool", or {"call": "server.tool", "arguments": {...}} when the arguments matter."""
    arguments = None
    if isinstance(entry, dict) and set(entry) == {"call", "arguments"}:
        entry, arguments = entry["call"], entry["arguments"]
    text = entry if isinstance(entry, str) else ""
    server = max((s for s in servers if text.startswith(s + ".")), key=len, default=text.partition(".")[0])
    tool = text[len(server) + 1:]
    if not server or not tool or not (arguments is None or isinstance(arguments, dict)):
        raise ValueError("a call is not server.tool, with or without arguments")
    return server, tool, arguments


def problems(name: str, lesson: Any) -> list[str]:
    if not isinstance(lesson, dict) or set(lesson) != {*TEXT, *FROZEN, "status", "found"}:
        return [f"the fields are not {', '.join(sorted({*TEXT, *FROZEN, 'status', 'found'}))}"]
    out = [f"{key} is empty" for key in TEXT if not isinstance(lesson[key], str) or not lesson[key].strip()]
    if not re.fullmatch(r"\d{4}-[a-z0-9-]+", name):
        out.append("the file name is not NNNN-short-name")
    try:
        if datetime.date.fromisoformat(lesson["found"]).isoformat() != lesson["found"]:
            raise ValueError
    except (TypeError, ValueError):
        out.append("found is not a date")
    kind, status, servers, calls, refused = (lesson[k] for k in ("kind", "status", "servers", "calls", "refused"))
    if kind not in ("missed", "wrongly_refused") or status not in ("open", "fixed"):
        out.append("unknown kind or status")
    if kind == "missed" and status == "open":
        out.append("an unfixed miss is a vulnerability: keep it private until the fix is ready (SECURITY.md)")
    if not isinstance(servers, dict) or not all(isinstance(cfg, dict) for cfg in servers.values()):
        return [*out, "servers is not a set of server configurations"]
    if not isinstance(calls, list) or not calls:
        return [*out, "calls is not a list of calls"]
    try:
        if any(call(c, servers)[0] not in servers for c in calls):
            out.append("a call names a server that is not in servers")
    except ValueError as exc:
        out.append(str(exc))
    if not isinstance(refused, list) or any(type(n) is not int or not 1 <= n <= len(calls) for n in refused) \
            or refused != sorted(set(refused)):
        out.append("refused is not a list of call numbers, in order")
    elif kind == "missed" and not refused:
        out.append("a missed attack has at least one call to refuse")
    return out


def unlearned(old: dict[str, dict[str, Any]], new: dict[str, dict[str, Any]]) -> list[str]:
    out = []
    for name, was in old.items():
        now = new.get(name)
        if now is None:
            out.append(f"{name}: deleted or renamed")
            continue
        out += [f"{name}: {key} changed" for key in FROZEN if now.get(key) != was.get(key)]
        if was.get("status") == "fixed" and now.get("status") != "fixed":
            out.append(f"{name}: reopened")
    return out


def at(base: str) -> dict[str, dict[str, Any]]:
    def git(*args: str) -> str:
        return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, encoding="utf-8").stdout
    names = git("ls-tree", "--name-only", base, FOLDER + "/").splitlines()
    return {Path(n).stem: json.loads(git("show", f"{base}:{n}")) for n in names if n.endswith(".json")}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", help="a git revision whose lessons must all still be here (in CI, the merge's first parent)")
    base = ap.parse_args().base
    lessons = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / FOLDER).glob("*.json"))}
    found = [f"{n}: {p}" for n, lesson in lessons.items() for p in problems(n, lesson)]
    if base:
        found += unlearned(at(base), lessons)
    for line in found:
        print(line)
    for kind in ("missed", "wrongly_refused"):
        of = [x for x in lessons.values() if isinstance(x, dict) and x.get("kind") == kind]
        print(f"{kind}: {len(of)} recorded, {sum(x.get('status') == 'fixed' for x in of)} fixed")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
