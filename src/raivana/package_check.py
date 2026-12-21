"""`raivana scan --check-packages`: does the package a config launches exist on npm or PyPI?

`npx -y @scope/some-server` runs whatever the registry serves under that name. If nobody has published it, the server
does not start, and whoever publishes it later decides what runs. Opt-in, because it is the scan's only network call:
one GET per distinct package, which tells the registry the package's name and nothing else.

Skipped, because a public 404 would prove nothing: other registries, git, URL and path specs, npm names an .npmrc maps
elsewhere, and npm commands installed next to the config.
"""

from __future__ import annotations

import re
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Callable, Iterable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from .nhi.collectors.mcp import RUNNERS, npm_package_flag

FLAG = "missing_package"
NPM_RE = re.compile(r"((?:@[a-z0-9~_-][\w.~-]*/)?[a-z0-9~_-][\w.~-]*)(?:@[^/:]*)?", re.I)
PYPI_RE = re.compile(r"([a-z0-9](?:[\w.-]*[a-z0-9])?)(?:\[[^\]]*\])?\s*(?:(?:[=<>!~]=?|@)\s*[\w.*+!-]+(?:\s*,.*)?)?", re.I)
OTHER_REGISTRY = re.compile(r"--registry|--(?:default-|extra-)?index|--find-links|--pip-args|(?:npm_config_\S*registry|"
                            r"(?:uv|pip)_\w*index\w*|uv_find_links)=", re.I)
URLS = {"npm": "https://registry.npmjs.org/{}", "pypi": "https://pypi.org/simple/{}/"}


def package_name(ecosystem: str, spec: str) -> str | None:
    """The registry name in a package spec, or None when it does not come from a registry by that name."""
    if ecosystem == "npm":
        m = NPM_RE.fullmatch(spec[4:] if spec.startswith("npm:") else spec)
        return m.group(1) if m and not spec.startswith(".") else None
    m = PYPI_RE.fullmatch(spec)
    return re.sub(r"[-_.]+", "-", m.group(1)).lower() if m and not spec.endswith((".whl", ".gz", ".zip")) else None


def _npmrc_elsewhere(folder: Path, name: str) -> bool:
    for rc in (folder / ".npmrc", Path.home() / ".npmrc"):
        try:
            text = rc.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for key, url in re.findall(r"^\s*(?:(@[\w.~-]+):)?registry\s*=\s*(\S+)", text, re.M):
            if (not key or name.startswith(key + "/")) and "registry.npmjs.org" not in url:
                return True
    return False


def target(entity: Any) -> tuple[str, str] | None:
    """(ecosystem, name) to look up for one MCP server entry, or None to leave it alone."""
    md = entity.metadata
    ecosystem, spec = RUNNERS.get(md.get("runner") or ""), md.get("package")
    if ecosystem not in URLS or not spec or md.get("disabled"):
        return None
    args = [str(a) for a in md.get("args") or []]
    if OTHER_REGISTRY.search(" ".join([*args, *(f"{k}={v}" for k, v in (md.get("env") or {}).items())])):
        return None
    if ecosystem == "npm":
        if md["runner"] == "deno" and not spec.startswith("npm:"):
            return None  # a script or a jsr: package
        spec = npm_package_flag(args) or spec
    name = package_name(ecosystem, spec)
    if name and ecosystem == "npm":
        display = str(md.get("config_path") or "")
        config = Path.home() / display[2:] if display.startswith("~/") else Path(display)
        folders = [config.parent, config.parent.parent]  # .mcp.json, or .cursor/mcp.json
        if any((f / "node_modules" / ".bin" / name).exists() or (f / "node_modules" / name).exists() for f in folders):
            return None
        if any(_npmrc_elsewhere(f, name) for f in folders):
            return None
    return (ecosystem, name) if name else None


def exists(ecosystem: str, name: str) -> bool | None:
    """True or False from the registry, None when it did not give a clear answer."""
    url = URLS[ecosystem].format(urllib.parse.quote(name, safe="@"))
    request = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "raivana-scan"})
    try:
        with urllib.request.urlopen(request, timeout=10):  # noqa: S310 (fixed https hosts)
            return True
    except urllib.error.HTTPError as e:
        return False if e.code == 404 else None
    except (OSError, ValueError):
        return None


def check(entities: Iterable[Any], lookup: Callable[[str, str], bool | None] = exists) -> list[str]:
    """Flag every server whose package does not exist. Returns warnings for packages that could not be checked."""
    wanted: dict[tuple[str, str], list[Any]] = {}
    for e in entities:
        t = target(e)
        if t:
            wanted.setdefault(t, []).append(e)
    with ThreadPoolExecutor(max_workers=6) as pool:
        answers = dict(zip(wanted, pool.map(lambda t: lookup(*t), wanted), strict=True))
    for t, found in answers.items():
        if found is False:
            for e in wanted[t]:
                e.metadata["flags"] = sorted({*(e.metadata.get("flags") or []), FLAG})
                e.metadata["missing_package"] = f"{t[1]} ({'npm' if t[0] == 'npm' else 'PyPI'})"
    unknown = sorted(name for (_, name), found in answers.items() if found is None)
    return [f"--check-packages: no answer from the registry for {', '.join(unknown)}"] if unknown else []
