"""Which built-in manifests are behind the MCP server they describe? Report only: it changes nothing.

    python scripts/check_manifest_upstream.py                 # every manifest
    python scripts/check_manifest_upstream.py --only github

For each manifest, reads the server's source at the commit in `reviewed_against` and at the default branch today, with
the same static tool extractor the MCP top-100 benchmark uses (no upstream code is run), and lists:

* new tools: registered today, not at the reviewed commit, and missing from the manifest. The guard treats them as
  `unknown_tool` until someone reviews them;
* unlisted tools: registered at the reviewed commit and today, but missing from the manifest: overlooked, or left out on
  purpose;
* gone tools: in the manifest, registered at the reviewed commit, not registered today.

Comparing two extractions cancels most extractor mistakes: a tool it cannot read is missing from both. It can still miss
a new tool, so "no change" is not proof. A person decides what a new tool can do; see CONTRIBUTING.md.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import sys
import tempfile
import urllib.request
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from raivana.manifests import CapabilityManifest, builtin_manifests

ROOT = Path(__file__).resolve().parents[1]
SOURCE_RE = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+?)(?:\.git)?(?:/tree/[^/]+/(.+?))?/?$")


@dataclass
class Result:
    id: str
    repo: str
    reviewed: str | None = None
    head: str | None = None
    tools_found: int = 0
    new: list[str] = field(default_factory=list)
    unlisted: list[str] = field(default_factory=list)
    gone: list[str] = field(default_factory=list)
    error: str | None = None

    @property
    def status(self) -> str:
        if self.error:
            return "error"
        if not self.tools_found:
            return "not readable"  # the extractor finds no tools: nothing can be concluded
        if self.new or self.gone:
            return "changed"
        if self.unlisted:
            return "incomplete"
        return "same commit" if self.reviewed == self.head else "no change found"


def pin(m: CapabilityManifest) -> tuple[str, str | None, str | None]:
    """(repository, subdirectory, reviewed commit) of a manifest; the commit is None when none was recorded."""
    found = SOURCE_RE.match(m.source)
    if not found:
        raise ValueError(f"{m.id}: source is not a GitHub repository: {m.source}")
    repo, sub = found.groups()
    sha = re.search(re.escape(repo) + r"@([0-9a-f]{7,40})\b", m.reviewed_against, re.I)
    return repo, sub, sha.group(1) if sha else None


def commit(repo: str, ref: str) -> str:
    """The full SHA of a ref, from the GitHub API (GITHUB_TOKEN raises the rate limit; it is optional)."""
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/commits/{ref}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "raivana-scripts"},
    )
    if token := os.environ.get("GITHUB_TOKEN"):
        req.add_unredirected_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)["sha"]


def extractor(cache: Path) -> Callable[[str, str, str | None], set[str]]:
    path = ROOT / "benchmarks" / "mcp-top-100" / "run_benchmark.py"
    spec = importlib.util.spec_from_file_location("raivana_top100_scanner", path)
    assert spec and spec.loader
    bench: Any = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = bench
    spec.loader.exec_module(bench)
    bench.CACHE = cache

    def tools(repo: str, sha: str, sub: str | None) -> set[str]:
        code, _ = bench.iter_files(bench.ensure_clone(repo, sha), sub)
        found = bench.extract_tools([f for f in code if not bench.is_nonprod(f.rel)])
        return {t.name for t in found if "." not in t.name}  # `def.name`: an expression, not a name

    return tools


def compare(
    m: CapabilityManifest, resolve: Callable[[str, str], str], tools: Callable[[str, str, str | None], set[str]]
) -> Result:
    repo, sub, reviewed = pin(m)
    r = Result(m.id, repo)
    try:
        r.head = resolve(repo, "HEAD")
        r.reviewed = resolve(repo, reviewed) if reviewed else None
        today = tools(repo, r.head, sub)
        before = tools(repo, r.reviewed, sub) if r.reviewed else set()
    except Exception as e:  # noqa: BLE001 - one unreachable repository must not hide the others
        r.error = f"{type(e).__name__}: {e}"
        return r
    r.tools_found = len(today)
    r.new = sorted(today - before - set(m.tools))
    # a server mounted under a namespace registers `add`, and its client (and the manifest) sees `git_add`
    r.unlisted = sorted(t for t in (today & before) - set(m.tools) if not any(k.endswith(f"_{t}") for k in m.tools))
    r.gone = sorted((before & set(m.tools)) - today)
    return r


def markdown(results: list[Result]) -> str:
    order = {"changed": 0, "incomplete": 1, "error": 2, "not readable": 3, "no change found": 4, "same commit": 5}
    out = [
        "# Manifests and their upstream servers",
        "",
        "The guard treats new and unlisted tools as unknown until someone reviews them. Static extraction can miss tools.",
        "",
        "| Manifest | Status | Reviewed -> today | New tools | Unlisted tools | Gone tools |",
        "|---|---|---|---|---|---|",
    ]

    def names(tools: list[str]) -> str:
        shown = ", ".join(f"`{re.sub(r'[^A-Za-z0-9_./:-]', '?', t)}`" for t in tools[:15])
        return shown + (f" and {len(tools) - 15} more" if len(tools) > 15 else "")

    for r in sorted(results, key=lambda r: (order[r.status], r.id)):
        span = f"{(r.reviewed or 'none recorded')[:13]} -> {(r.head or '?')[:12]}"
        detail = re.sub(r"[|\n]", " ", r.error)[:150] if r.error else names(r.new)
        out.append(
            f"| [{r.id}](https://github.com/{r.repo}) | {r.status} | {span} | {detail} | {names(r.unlisted)} | {names(r.gone)} |"
        )
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    ap.add_argument("--only", action="append", help="manifest id (repeatable)")
    ap.add_argument("--cache", type=Path, help="keep the fetched sources here (default: a temporary directory)")
    ap.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    args = ap.parse_args(argv)
    manifests = [m for m in builtin_manifests() if not args.only or m.id in args.only]
    if missing := set(args.only or ()) - {m.id for m in manifests}:
        ap.error(f"no such manifest: {', '.join(sorted(missing))}")
    with tempfile.TemporaryDirectory(prefix="raivana-upstream-") as tmp:
        tools = extractor(args.cache.resolve() if args.cache else Path(tmp))
        by_repo: dict[str, list[CapabilityManifest]] = {}
        for m in manifests:  # manifests that share a repository run in turn, so they never clone it twice at once
            by_repo.setdefault(pin(m)[0], []).append(m)
        with ThreadPoolExecutor(max_workers=6) as pool:
            groups = pool.map(lambda ms: [compare(m, commit, tools) for m in ms], by_repo.values())
            results = [r for g in groups for r in g]
    print(
        json.dumps([{**vars(r), "status": r.status} for r in results], indent=2) if args.json else markdown(results),
        end="",
    )
    return 1 if results and all(r.error for r in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
