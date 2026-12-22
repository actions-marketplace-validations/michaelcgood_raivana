"""State of MCP Security (2026): deterministic static audit of the pinned top open-source MCP servers.

    python benchmarks/mcp-top-100/run_benchmark.py            # clone (cached) + scan every entry in corpus.json
    python benchmarks/mcp-top-100/run_benchmark.py --only owner/repo   # one entry, printed, nothing written
    python benchmarks/mcp-top-100/run_benchmark.py --offline  # fail instead of cloning anything missing from .cache/

Static analysis only. Each pinned commit is shallow-fetched into `.cache/` (gitignored) with hooks, LFS smudge and
submodules disabled; files are read as text and never executed, imported or built, and no external API is called
during the scan. Symlinks are not followed. Every finding carries the exact `file:line` it was derived from, and
the aggregates in results.json are counted from those findings only.

Five checks (see README.md for the exact rules):

a. tool capability surface and the lethal trifecta (OWASP ASI01)
b. static / long-lived NHI credentials
c. remote auth boundary gaps (aud, exp, per-tool scope) for HTTP/SSE/Streamable-HTTP servers
d. over-privileged defaults / unbounded primitives
e. external policy enforcement hook (PDP or pre-execution authorization hook)

Reused from raivana: the secret patterns and secret-name heuristic in `raivana.nhi.redact` (check b, and masking of
every evidence snippet), and the tool-profile vocabulary of `raivana.guard.ToolProfile` (check a: each extracted
tool is mapped to the same reads_private / ingests_untrusted / egress model the runtime guard enforces).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import re
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CACHE = HERE / ".cache"
try:  # an installed raivana, else the checkout this file lives in
    import raivana  # noqa: F401
except ImportError:  # pragma: no cover
    sys.path.insert(0, str(ROOT / "src"))
from raivana.guard import ToolProfile  # noqa: E402
from raivana.nhi.redact import PATTERNS as SECRET_PATTERNS  # noqa: E402
from raivana.nhi.redact import SECRETISH_KEY_RE, find_secrets, is_placeholder  # noqa: E402

SCANNER_VERSION = "1.5.0"  # 1.2.0 = the locked v1 results committed at 642b914 (see audit-spotcheck.md)
CODE_EXT = {".py": "python", ".ts": "ts", ".tsx": "ts", ".mts": "ts", ".cts": "ts", ".js": "ts", ".mjs": "ts",
            ".cjs": "ts", ".jsx": "ts", ".go": "go"}
DOC_EXT = {".md", ".mdx", ".json", ".yaml", ".yml", ".toml", ".example", ".env", ".txt"}
SKIP_DIRS = {".git", "node_modules", "dist", "build", "out", "vendor", "__pycache__", ".venv", "venv", "site-packages",
             "test", "tests", "__tests__", "__mocks__", "spec", "e2e", "fixtures", "testdata", "testing", "examples",
             "example", "samples", "sample", "benchmarks", "benchmark", "evals", ".github", "coverage", ".next",
             "bower_components", "third_party", "_vendor", "vendored", "_vendored", "storybook-static", "docs-site",
             "scripts"}
TEST_FILE_RE = re.compile(r"(\.test\.|\.spec\.|_test\.go$|(^|/)test_[^/]*\.py$|_test\.py$|\.d\.ts$|\.min\.js$|"
                          r"(^|/)conftest\.py$|\.stories\.)")
DOC_ONLY_DIRS = {"docs", "doc", "documentation", "site", "website", "devdocs", "guides"}
# Path classes for evidence (scanner >= 1.3.0). Code under these directories is not a tool's production handler:
# a hit there never backs a strict leg, and a cross-file dispatcher is never resolved into it.
NONPROD_DIRS = {
    "test": {"test", "tests", "__tests__", "__mocks__", "mocks", "spec", "specs", "e2e", "testing", "testdata",
             "fixtures", "fixture"},
    "demo": {"demo", "demos", "example", "examples", "sample", "samples", "playground", "storybook", "stories"},
    "docs": {"docs", "doc", "documentation", "site", "website", "devdocs", "guides", "docs-site"},
    "ui": {"ui", "frontend", "webui", "web-ui", "public", "static"},
    "tooling": {"scripts", "benchmarks", "benchmark", "evals", "eval", "bench"},
}
# a local development server entrypoint (dev_server.ts, dev-server.py) is tooling, not the shipped server (>= 1.4.0)
DEV_SERVER_RE = re.compile(r"(^|/)dev[_\-]server\.[a-z]+$", re.I)
# an installer or bootstrap script runs once on the user's machine; it is not the server (>= 1.5.0)
INSTALLER_RE = re.compile(r"(^|/)(install|installer|uninstall|bootstrap)\.(py|ts|js|mjs|cjs|sh)$", re.I)


def path_class(rel: str) -> str:
    """`production` or `non_production:<test|demo|docs|ui|tooling>` for a repository-relative path."""
    parts = rel.replace("\\", "/").lower().split("/")
    for cls, names in NONPROD_DIRS.items():
        if set(parts[:-1]) & names:
            return f"non_production:{cls}"
    if TEST_FILE_RE.search(rel):
        return "non_production:test"
    if DEV_SERVER_RE.search(rel) or INSTALLER_RE.search(rel):
        return "non_production:tooling"
    return "production"


def is_nonprod(rel: str) -> bool:
    return path_class(rel) != "production"

MAX_FILE_BYTES = 3_000_000
COMMENT_RE = re.compile(r"^\s*(//|#|\*|/\*|<!--|[\"']{3})")

# --------------------------------------------------------------------------- neutral naming
# Output stays vendor-neutral: words that name commercial MCP clients are replaced with "[client]" in every string
# written by this benchmark (paths, snippets, tool names). The words are stored only as truncated SHA-256 digests.
_BLOCKED = {"c857d09db23e6822", "46a4eebd20d881ec", "5d0c0ab127fdea24", "60965168ce762e94", "3ea125d0bff386e6"}
_WORD_RE = re.compile(r"[A-Za-z]+")


def _blocked(word: str) -> bool:
    return hashlib.sha256(word.lower().encode()).hexdigest()[:16] in _BLOCKED


def _subwords(word: str) -> list[tuple[int, int]]:
    """camelCase / PascalCase pieces of an alphabetic run, as (start, end)."""
    spans, start = [], 0
    for i in range(1, len(word)):
        if word[i].isupper() and (word[i - 1].islower() or (i + 1 < len(word) and word[i + 1].islower())):
            spans.append((start, i))
            start = i
    spans.append((start, len(word)))
    return spans


def names_blocked_client(text: str) -> bool:
    for m in _WORD_RE.finditer(text):
        w = m.group(0)
        if _blocked(w) or any(_blocked(w[a:b]) for a, b in _subwords(w)):
            return True
    return False


def scrub(text: str) -> str:
    def fix(m: re.Match[str]) -> str:
        w = m.group(0)
        if _blocked(w):
            return "[client]"
        parts = _subwords(w)
        if len(parts) > 1 and any(_blocked(w[a:b]) for a, b in parts):
            return "".join("[client]" if _blocked(w[a:b]) else w[a:b] for a, b in parts)
        return w
    return _WORD_RE.sub(fix, text)


def mask_secrets(text: str) -> str:
    out, last = [], 0
    for h in find_secrets(text):
        out.append(text[last:h.start])
        out.append(f"<redacted:{h.kind}>")
        last = h.end
    out.append(text[last:])
    return "".join(out)


def snippet(line: str, n: int = 140) -> str:
    s = scrub(mask_secrets(line.strip()))
    return s if len(s) <= n else s[: n - 3] + "..."


# --------------------------------------------------------------------------- corpus + cache
def load_corpus(path: Path = HERE / "corpus.json") -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def cache_dir(repo: str, sha: str) -> Path:
    return CACHE / f"{repo.replace('/', '__')}@{sha[:12]}"


GIT_ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_LFS_SKIP_SMUDGE": "1", "GIT_CONFIG_NOSYSTEM": "1"}
GIT_SAFE = ["-c", "core.hooksPath=/dev/null", "-c", "protocol.file.allow=never", "-c", "core.symlinks=false",
            "-c", "submodule.recurse=false", "-c", "filter.lfs.smudge=", "-c", "filter.lfs.process=",
            "-c", "filter.lfs.required=false", "-c", "core.fsmonitor=false"]


def ensure_clone(repo: str, sha: str, offline: bool = False) -> Path:
    """Shallow-fetch exactly `sha` into the cache. Never runs anything from the repository."""
    dest = cache_dir(repo, sha)
    if (dest / ".raivana-clone-ok").is_file():
        return dest
    if offline:
        raise FileNotFoundError(f"{repo}@{sha[:12]} is not in {CACHE} (run without --offline)")
    if dest.exists():
        subprocess.run(["rm", "-rf", str(dest)], check=True)
    dest.mkdir(parents=True)

    def git(*args: str) -> None:
        subprocess.run(["git", *GIT_SAFE, *args], cwd=dest, env=GIT_ENV, check=True, capture_output=True,
                       timeout=900)

    git("init", "-q")
    git("remote", "add", "origin", f"https://github.com/{repo}.git")
    git("fetch", "-q", "--depth", "1", "--no-tags", "--no-recurse-submodules", "origin", sha)
    git("checkout", "-q", "--detach", "FETCH_HEAD")
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=dest, env=GIT_ENV, capture_output=True, text=True,
                          check=True).stdout.strip()
    if head != sha:
        raise RuntimeError(f"{repo}: checked out {head}, expected {sha}")
    (dest / ".raivana-clone-ok").write_text(sha + "\n", encoding="utf-8")
    return dest


# --------------------------------------------------------------------------- source model
@dataclass
class SrcFile:
    rel: str  # path relative to the repository root
    lang: str  # python | ts | go | doc
    text: str
    lines: list[str]
    _starts: list[int] = field(default_factory=list, repr=False)

    def line_of(self, offset: int) -> int:
        if not self._starts:
            pos, starts = 0, []
            for ln in self.lines:
                starts.append(pos)
                pos += len(ln) + 1
            self._starts = starts
        lo, hi = 0, len(self._starts) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self._starts[mid] <= offset:
                lo = mid
            else:
                hi = mid - 1
        return lo + 1


def _is_minified(text: str) -> bool:
    lines = text.count("\n") + 1
    return len(text) / lines > 400


def iter_files(root: Path, subpath: str | None) -> tuple[list[SrcFile], list[SrcFile]]:
    base = root / subpath if subpath else root
    code: list[SrcFile] = []
    docs: list[SrcFile] = []
    for dirpath, dirnames, filenames in os.walk(base, followlinks=False):
        dirnames[:] = sorted(d for d in dirnames if d.lower() not in SKIP_DIRS and not d.startswith("."))
        for fn in sorted(filenames):
            p = Path(dirpath) / fn
            if p.is_symlink() or not p.is_file():
                continue
            rel = p.relative_to(root).as_posix()
            ext = p.suffix.lower()
            if ext in CODE_EXT:
                if TEST_FILE_RE.search(rel) or set(rel.lower().split("/")[:-1]) & DOC_ONLY_DIRS:
                    continue
                kind = CODE_EXT[ext]
            elif ext in DOC_EXT or fn.lower() in {"readme", "dockerfile"} or fn.lower().startswith(".env"):
                if fn in {"package-lock.json", "pnpm-lock.yaml", "yarn.lock", "uv.lock", "poetry.lock",
                          "go.sum", "Cargo.lock"} or fn.endswith(".lock"):
                    continue
                kind = "doc"
            else:
                continue
            try:
                if p.stat().st_size > MAX_FILE_BYTES:
                    continue
                text = p.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            if kind != "doc" and _is_minified(text):
                continue
            sf = SrcFile(rel, kind, text, text.split("\n"))
            (docs if kind == "doc" else code).append(sf)
    return code, docs


# --------------------------------------------------------------------------- evidence
@dataclass
class Evidence:
    kind: str
    file: str
    line: int
    match: str

    def to_dict(self) -> dict[str, Any]:
        return {"kind": self.kind, "file": scrub(self.file), "line": self.line, "match": self.match}

    @property
    def loc(self) -> str:
        return f"{scrub(self.file)}:{self.line}"


def ev(kind: str, f: SrcFile, line: int, text: str | None = None) -> Evidence:
    return Evidence(kind, f.rel, line, snippet(text if text is not None else f.lines[line - 1]))


def first_hit(f: SrcFile, pat: re.Pattern[str], start: int, end: int, kind: str) -> Evidence | None:
    """First line in [start, end] (1-based, inclusive) matching `pat`."""
    for i in range(max(start, 1), min(end, len(f.lines)) + 1):
        if f.lang != "doc" and COMMENT_RE.match(f.lines[i - 1]):
            continue
        if pat.search(f.lines[i - 1]):
            return ev(kind, f, i)
    return None


def scan_lines(files: list[SrcFile], pat: re.Pattern[str], kind: str, limit: int = 50,
               skip: re.Pattern[str] | None = None) -> list[Evidence]:
    out: list[Evidence] = []
    for f in files:
        for i, ln in enumerate(f.lines, 1):
            if f.lang != "doc" and COMMENT_RE.match(ln):
                continue
            if pat.search(ln) and not (skip and skip.search(ln)):
                out.append(ev(kind, f, i))
                if len(out) >= limit:
                    return out
    return out


# --------------------------------------------------------------------------- tool extraction
@dataclass
class Tool:
    name: str
    file: str
    line: int
    pattern: str
    region: tuple[int, int]  # lines of the registration/handler used for capability classification
    resolved: bool = True
    legs: dict[str, Evidence] = field(default_factory=dict)  # strict legs
    legs_broad: dict[str, Evidence] = field(default_factory=dict)  # strict + name-only legs
    gate: Evidence | None = None
    dispatch: tuple[int, int] | None = None

    @property
    def profile(self) -> ToolProfile:
        """The tool in raivana.guard's vocabulary (what the runtime guard would need to know about it)."""
        egress = "E" in self.legs
        return ToolProfile(action="share" if egress else ("fetch" if "U" in self.legs else "read"),
                           resource_type="mcp_tool", destination="external" if egress else None,
                           reads_private="P" in self.legs, ingests_untrusted="U" in self.legs)


STR = r"""(?P<q>['"`])(?P<name>[^'"`\n]{1,100})(?P=q)"""
IDENT = r"(?P<ident>[A-Za-z_][\w\.]*)"
PY_CONST_RE = re.compile(r"""^\s*([A-Za-z_]\w*)\s*(?::\s*\w+\s*)?=\s*['"]([^'"\n]{1,100})['"]""", re.M)
TS_CONST_RE = re.compile(r"""\b(?:const|let|var|readonly|static)?\s*([A-Za-z_$][\w$]*)\s*[:=]\s*['"`]([^'"`\n]{1,100})['"`]""")
GO_CONST_RE = re.compile(r"""\b([A-Za-z_]\w*)\s*(?:string\s*)?=\s*"([^"\n]{1,100})\"""")

PY_DECOR_RE = re.compile(r"^(?P<indent>\s*)@\s*(?:[A-Za-z_][\w\.]*\.)?(?:\w*_)?tool\b(?!_)(?P<rest>.*)$")
PY_ANY_DECOR_RE = re.compile(r"^\s*@\s*(?:[A-Za-z_][\w\.]*\.)?(?P<fn>[A-Za-z_]\w*)\b")
PY_REGISTERS_RE = re.compile(r"(\.tool\(|\.add_tool\(|Tool\.from_function\(|FunctionTool\()")
PY_FUNCTOOL_RE = re.compile(r"\bFunctionTool\(\s*(?P<fn>[A-Za-z_]\w*)\s*[,)]")
PY_CLASSTOOL_RE = re.compile(r"^class\s+(?P<cls>[A-Z]\w*?)Tool\(\s*(?:[\w\.]*\.)?Tool\b", re.M)
PY_DEF_RE = re.compile(r"^(?P<indent>\s*)(?:async\s+)?def\s+(?P<fn>\w+)\s*\(")
PY_ADD_TOOL_RE = re.compile(r"\.add_tool\(\s*(?:Tool\.from_function\(\s*)?(?P<fn>[A-Za-z_]\w*)(?P<rest>[^\n]*)")
PY_TOOLOBJ_RE = re.compile(r"\bTool\(\s*name\s*=\s*(?:" + STR + "|" + IDENT + ")")

TS_CALL_RE = re.compile(r"\.(?P<fn>tool|registerTool)\(\s*(?:" + STR + "|" + IDENT + r")\s*,")
TS_ADDTOOL_RE = re.compile(r"\.addTool\(\s*\{")
TS_HELPER_RE = re.compile(r"(?<![\w\.$])(?P<fn>(?:register|add|define|create)?[tT]ool)\(\s*" + STR + r"\s*,")
TS_TOOLRECORD_RE = re.compile(r"^\s*(['\"]?)(?P<name>[A-Za-z][\w\-]{1,80})\1\s*:\s*(?:\w+\.)?(?:\w*[tT]ool)\(\s*\{",
                              re.M)
OBJ_NAME_RE = re.compile(r"""(?:^|[\s{,(])['"]?name['"]?\s*:\s*(?:""" + STR + "|" + IDENT + r")\s*(?:,|$|as\b)")
SCHEMA_KEY_RE = re.compile(r"\b(inputSchema|input_schema|argsSchema|paramsSchema|parameters\s*:|"
                           r"schema\s*:\s*(\{|z\.|zod\.))")
TOOL_FILE_MARK = re.compile(r"(ListToolsRequestSchema|CallToolRequestSchema|tools/list|inputSchema|input_schema|"
                            r"defineTool|createTool|defineTabTool|McpServer|list_tools|ToolDefinition|\bTool\b|readOnlyHint|"
                            r"destructiveHint|\bexecute\s*:|\bhandler\s*:)")
GO_NEWTOOL_RE = re.compile(r"\bmcp\.NewTool\(\s*(?:\"(?P<name>[^\"\n]{1,100})\"|(?P<ident>[A-Za-z_][\w\.]*))")
GO_TOOLLIT_RE = re.compile(r"\bmcp\.Tool\{\s*Name:\s*(?:\"(?P<name>[^\"\n]{1,100})\"|(?P<ident>[A-Za-z_][\w\.]*))")
GO_TOOLDEF_RE = re.compile(r"\bmcp\.Tool\{")

DISPATCH_RE = {
    "python": re.compile(r"(@\w+\.call_tool\(|def\s+(handle_)?call_tool\b|def\s+on_call_tool\b)"),
    "ts": re.compile(r"(CallToolRequestSchema|tools/call|handleToolCall|callTool\s*[(=:])"),
    "go": re.compile(r"(CallToolRequest|ToolHandlerMiddleware|AddReceivingMiddleware)"),
}
SERVER_INFO_RE = re.compile(r"(new\s+\w*Server\s*\(|McpServer\s*\(|FastMCP\s*\(|\bServer\s*\(\s*\{|serverInfo|"
                            r"\bversion\s*:)")
NAME_NOISE = re.compile(r"^(string|object|number|boolean|array|integer|text|null|any|unknown|true|false|name|"
                        r"description|type|id|value|default|required|properties)$", re.I)


def _consts(f: SrcFile) -> dict[str, str]:
    pat = {"python": PY_CONST_RE, "ts": TS_CONST_RE, "go": GO_CONST_RE}[f.lang]
    out: dict[str, str] = {}
    for m in pat.finditer(f.text):
        out.setdefault(m.group(1), m.group(2))
    return out


def _resolve(ident: str, local: dict[str, str], global_: dict[str, str]) -> str | None:
    tail = ident.split(".")[-1]
    if tail in ("value", "name") and "." in ident:
        tail = ident.split(".")[-2]
    return local.get(tail) or global_.get(tail)


def _py_block_end(lines: list[str], def_idx: int) -> int:
    """Last line (1-based) of the Python block whose `def` is at 0-based index def_idx."""
    indent = len(lines[def_idx]) - len(lines[def_idx].lstrip())
    i = def_idx
    last = def_idx + 1
    # skip the signature, which may span lines. >= 1.5.0: start at the `def` line itself; before, a one-line
    # signature made this skip the body up to the next line ending in ":" (sometimes in the next function)
    while i < len(lines) and not re.sub(r"\s+#.*$", "", lines[i]).rstrip().endswith(":") and i - def_idx < 40:
        i += 1
    i += 1
    while i < len(lines):
        ln = lines[i]
        if ln.strip():
            ind = len(ln) - len(ln.lstrip())
            if ind <= indent and not ln.lstrip().startswith((")", "]", "}")):
                break
            last = i + 1
        i += 1
    return last


def _valid_name(name: str) -> bool:
    return bool(re.fullmatch(r"[A-Za-z][\w\-\.:/ ]{0,99}", name)) and not NAME_NOISE.match(name) and \
        " " not in name.strip() and not name.startswith(("http", "/"))


def extract_tools(code: list[SrcFile]) -> list[Tool]:
    global_consts: dict[str, str] = {}
    local_consts: dict[str, dict[str, str]] = {}
    for f in code:
        local_consts[f.rel] = c = _consts(f)
        for k, v in c.items():
            global_consts.setdefault(k, v)
    # registration wrappers: functions whose body registers a tool (`return mcp.tool(func)`), and functions that
    # call those (two levels); a decorator with one of these names registers the function it decorates
    wrappers: set[str] = set()
    py_defs = [(f, i, m.group("fn")) for f in code if f.lang == "python" and PY_REGISTERS_RE.search(f.text)
               for i, ln in enumerate(f.lines) if (m := PY_DEF_RE.match(ln))]
    bodies = {(f.rel, i): "\n".join(f.lines[i:_py_block_end(f.lines, i)]) for f, i, _ in py_defs}
    for _ in range(3):
        for f, i, fn in py_defs:
            body = bodies[(f.rel, i)]
            if fn not in wrappers and (PY_REGISTERS_RE.search(body) or
                                       any(re.search(rf"[\.\s(]{re.escape(w)}\(", body) for w in wrappers)):
                wrappers.add(fn)
    wrappers -= {"main", "run", "__init__", "create_server", "build_server", "serve", "setup", "register_tools",
                 "register_all_tools", "create_app", "get_server", "app", "server"}
    tools: list[Tool] = []
    for f in code:
        lc = local_consts[f.rel]
        found: list[Tool] = []

        def add(name: str | None, ident: str | None, line: int, pattern: str, region: tuple[int, int] | None = None,
                lc: dict[str, str] = lc, found: list[Tool] = found, f: SrcFile = f) -> None:
            resolved = True
            if name is None and ident:
                name = _resolve(ident, lc, global_consts)
                if name is None:
                    name, resolved = ident, False
            if not name or (resolved and not _valid_name(name)):
                return
            found.append(Tool(name, f.rel, line, pattern, region or (line, line), resolved))

        if f.lang == "python":
            for i, ln in enumerate(f.lines):
                m = PY_DECOR_RE.match(ln)
                wm = PY_ANY_DECOR_RE.match(ln)
                if not m and not (wm and wm.group("fn") in wrappers):
                    continue
                if i > 0 and (PY_DECOR_RE.match(f.lines[i - 1]) or (
                        (pm := PY_ANY_DECOR_RE.match(f.lines[i - 1])) and pm.group("fn") in wrappers)):
                    continue  # stacked registration decorators: count the function once
                # decorator text up to the def (may span lines); the def must follow within 30 lines
                for j in range(i + 1, min(i + 31, len(f.lines))):
                    dm = PY_DEF_RE.match(f.lines[j])
                    if dm:
                        deco = "\n".join(f.lines[i:j])
                        nm = re.search(r"""\bname\s*=\s*['"]([^'"\n]+)['"]""", deco)
                        add(nm.group(1) if nm else dm.group("fn"), None, i + 1,
                            "python:@*.tool decorator" if m else f"python:@{wm.group('fn')} (registration wrapper)",
                            (i + 1, _py_block_end(f.lines, j)))
                        break
                    if f.lines[j].strip().startswith("class "):
                        break
            for m in PY_ADD_TOOL_RE.finditer(f.text):
                line = f.line_of(m.start())
                nm = re.search(r"""\bname\s*=\s*['"]([^'"\n]+)['"]""", m.group("rest"))
                fn = m.group("fn")
                region = (line, line)
                dm = re.search(rf"^\s*(?:async\s+)?def\s+{re.escape(fn)}\s*\(", f.text, re.M)
                if dm:
                    di = f.line_of(dm.start()) - 1
                    region = (di + 1, _py_block_end(f.lines, di))
                if fn not in ("self", "tool", "t") or nm:
                    add(nm.group(1) if nm else fn, None, line, "python:add_tool", region)
            for m in PY_FUNCTOOL_RE.finditer(f.text):
                line = f.line_of(m.start())
                fn = m.group("fn")
                dm = re.search(rf"^\s*(?:async\s+)?def\s+{re.escape(fn)}\s*\(", f.text, re.M)
                region = (line, line)
                if dm:
                    di = f.line_of(dm.start()) - 1
                    region = (di + 1, _py_block_end(f.lines, di))
                add(fn, None, line, "python:FunctionTool(fn)", region)
            for m in PY_CLASSTOOL_RE.finditer(f.text):
                line = f.line_of(m.start())
                snake = re.sub(r"(?<!^)(?=[A-Z])", "_", m.group("cls")).lower()
                add(snake, None, line, "python:class *Tool(Tool)", (line, _py_block_end(f.lines, line - 1)))
            for m in PY_TOOLOBJ_RE.finditer(f.text):
                line = f.line_of(m.start())
                add(m.group("name"), m.group("ident"), line, "python:Tool(name=...)", (line, line + 30))
            if "list_tools" in f.text or "inputSchema" in f.text:
                for m in OBJ_NAME_RE.finditer(f.text):
                    line = f.line_of(m.start())
                    window = "\n".join(f.lines[line - 1: line + 25])
                    if SCHEMA_KEY_RE.search(window) and (m.group("name") or
                                                         _resolve(m.group("ident"), lc, global_consts)):
                        add(m.group("name"), m.group("ident"), line, "python:tool dict", (line, line + 25))
        elif f.lang == "ts":
            for m in TS_CALL_RE.finditer(f.text):
                line = f.line_of(m.start())
                add(m.group("name"), m.group("ident"), line, f"ts:.{m.group('fn')}()")
            for m in TS_ADDTOOL_RE.finditer(f.text):
                line = f.line_of(m.start())
                win = "\n".join(f.lines[line - 1: line + 8])
                nm = OBJ_NAME_RE.search(win)
                if nm:
                    add(nm.group("name"), nm.group("ident"), line, "ts:.addTool({name})")
            for m in TS_HELPER_RE.finditer(f.text):  # local helpers: tool("name", ...), registerTool("name", ...)
                add(m.group("name"), None, f.line_of(m.start()), f"ts:{m.group('fn')}() helper")
            for m in TS_TOOLRECORD_RE.finditer(f.text):
                add(m.group("name"), None, f.line_of(m.start()), "ts:{name: tool({...})} record")
            if TOOL_FILE_MARK.search(f.text):
                for m in OBJ_NAME_RE.finditer(f.text):
                    line = f.line_of(m.start())
                    window = "\n".join(f.lines[max(0, line - 6): line + 25])
                    near = "\n".join(f.lines[max(0, line - 2): line + 2])
                    if SCHEMA_KEY_RE.search(window) and not SERVER_INFO_RE.search(near) and (
                            m.group("name") or _resolve(m.group("ident"), lc, global_consts)):
                        add(m.group("name"), m.group("ident"), line, "ts:tool object {name, inputSchema}")
        elif f.lang == "go":
            for m in GO_NEWTOOL_RE.finditer(f.text):
                add(m.group("name"), m.group("ident"), f.line_of(m.start()), "go:mcp.NewTool()")
            for m in GO_TOOLLIT_RE.finditer(f.text):
                add(m.group("name"), m.group("ident"), f.line_of(m.start()), "go:mcp.Tool{Name}")
            for m in GO_TOOLDEF_RE.finditer(f.text):  # Name: on a later line
                line = f.line_of(m.start())
                win = "\n".join(f.lines[line - 1: line + 6])
                nm = re.search(r"""\bName:\s*(?:"([^"\n]{1,100})"|([A-Za-z_][\w\.]*))""", win)
                if nm:
                    add(nm.group(1), nm.group(2), line, "go:mcp.Tool{Name}")

        # one tool per (file, line); regions run to the next registration in the file (max 200 lines)
        found.sort(key=lambda t: t.line)
        uniq: list[Tool] = []
        for t in found:
            if uniq and uniq[-1].line == t.line:
                continue
            if any(u.name == t.name for u in uniq):
                continue
            uniq.append(t)
        for k, t in enumerate(uniq):
            nxt = uniq[k + 1].line - 1 if k + 1 < len(uniq) else len(f.lines)
            if t.region == (t.line, t.line):
                t.region = (t.line, min(nxt, t.line + 200))
            else:
                t.region = (t.region[0], max(t.region[1], min(nxt, t.line + 200)) if t.pattern.endswith(
                    ("dict", "Tool(name=...)")) else t.region[1])
        # handler in a central dispatcher (`case "x":`, `name == "x"`, `name === Tools.X`)
        for t in uniq:
            disp = _find_dispatch(f, t.name)
            if disp:
                t.dispatch = disp
        tools.extend(uniq)
    # a tool defined in one file and handled in another (switch dispatchers)
    by_name: dict[str, Tool] = {}
    for t in tools:
        by_name.setdefault(t.name, t)
    files = {f.rel: f for f in code}
    for t in by_name.values():
        if t.dispatch is None:
            for f in code:
                if f.rel != t.file and t.name in f.text and not is_nonprod(f.rel):
                    d = _find_dispatch(f, t.name)
                    if d:
                        t.dispatch = d
                        t.file_dispatch = f.rel  # type: ignore[attr-defined]
                        break
    del files
    return list(by_name.values())


def _find_dispatch(f: SrcFile, name: str) -> tuple[int, int] | None:
    q = re.escape(name)
    pat = re.compile(rf"""(case\s+['"`]{q}['"`]\s*:|(?<![!=])==+\s*['"`]{q}['"`]|['"`]{q}['"`]\s*:\s*(async\s+)?(\(|function|\w+\s*=>|self\.|handle))""")
    m = pat.search(f.text)
    if not m:
        return None
    line = f.line_of(m.start())
    end = line + 1
    stop = re.compile(r"^\s*(case\s|elif\s|if\s+(tool_)?name\s*==|\}\s*else\s+if|default\s*:)")
    while end < len(f.lines) and end - line < 120 and not stop.match(f.lines[end]):
        end += 1
    return (line, end)


# --------------------------------------------------------------------------- check a: capability legs
def _tokens(name: str) -> set[str]:
    parts = re.split(r"[_\-\.\s/:]+", name)
    out: set[str] = set()
    for p in parts:
        for a, b in _subwords(p) if p.isalpha() or re.search(r"[a-z][A-Z]", p) else [(0, len(p))]:
            out.add(p[a:b].lower())
    return {t for t in out if t}


def _stems(word: str) -> set[str]:
    w = word.lower()
    out = {w}
    for suf in ("s", "es", "ing", "ed", "d"):
        if len(w) > len(suf) + 2 and w.endswith(suf):
            out.add(w[: -len(suf)])
    return out


READ_VERBS = {"get", "list", "read", "search", "query", "fetch", "find", "describe", "show", "view", "export",
              "download", "retrieve", "lookup", "inspect", "capture", "take", "load", "open", "cat", "grep", "dump"}
PRIVATE_NOUNS = {"email", "emails", "mail", "gmail", "inbox", "message", "messages", "chat", "chats", "conversation",
                 "conversations", "calendar", "event", "events", "contact", "contacts", "note", "notes", "vault",
                 "repo", "repos", "repository", "repositories", "issue", "issues", "pr", "prs", "pull", "commit",
                 "commits", "branch", "branches", "ticket", "tickets", "database", "databases", "db", "table",
                 "tables", "record", "records", "row", "rows", "customer", "customers", "account", "accounts",
                 "user", "users", "profile", "secret", "secrets", "credential", "credentials", "log", "logs",
                 "clipboard", "screenshot", "cookie", "cookies", "history", "memory", "memories", "bucket",
                 "buckets", "transcript", "notebook", "file", "files", "folder", "folders", "directory", "dir",
                 "sheet", "sheets", "spreadsheet", "drive", "env", "workspace", "workflow", "workflows",
                 "execution", "executions", "dashboard", "dashboards", "alert", "alerts", "incident", "incidents",
                 "invoice", "invoices", "order", "orders", "payment", "payments", "document", "documents",
                 "collection", "collections", "item", "items", "entity", "entities", "graph", "observation",
                 "observations", "dataset", "datasets", "storage", "blob", "blobs", "snapshot", "console",
                 "network", "request", "requests", "cluster", "pod", "pods", "resource", "resources"}
UNTRUSTED_NOUNS = {"browse", "browser", "navigate", "scrape", "scraper", "crawl", "crawler", "web", "url", "urls",
                   "webpage", "website", "page", "youtube", "tweet", "tweets", "twitter", "reddit", "news", "rss",
                   "feed", "http", "google", "bing", "duckduckgo", "internet", "online", "html", "extract", "fetch",
                   "tab", "tabs", "linkedin", "xiaohongshu", "arxiv", "paper", "papers", "transcript"}
INBOUND_NOUNS = {"email", "emails", "mail", "inbox", "message", "messages", "chat", "chats", "comment", "comments",
                 "issue", "issues", "review", "reviews", "post", "posts", "ticket", "tickets", "thread", "threads",
                 "notification", "notifications", "discussion", "discussions", "pr", "prs", "pull", "conversation",
                 "conversations"}
EGRESS_VERBS = {"send", "post", "create", "update", "delete", "remove", "write", "edit", "insert", "upload",
                "publish", "push", "commit", "merge", "execute", "exec", "run", "deploy", "set", "add", "move",
                "rename", "apply", "install", "uninstall", "kill", "start", "stop", "restart", "reply", "comment",
                "approve", "close", "book", "pay", "transfer", "click", "type", "fill", "press", "drag", "drop",
                "modify", "patch", "put", "save", "store", "replace", "append", "assign", "invite", "share",
                "submit", "trigger", "schedule", "cancel", "archive", "mark", "react", "forward", "draft",
                "hover", "select", "evaluate", "terminate", "scale", "rollback", "revert", "enable", "disable",
                "import", "mutate", "manage", "transition", "resolve", "reopen", "fork", "star", "follow",
                "like", "upsert", "clear", "reset", "purge", "invoke", "call", "shell", "bash", "terminal",
                "command", "eval", "script", "tweet", "dm", "notify", "email"}

# description vocabulary: narrower than the name vocabulary, because prose uses common verbs loosely
DESC_READ = {"get", "list", "read", "search", "query", "fetch", "find", "retrieve", "view", "show", "lookup", "inspect",
             "export", "download", "browse", "scan", "dump"}
DESC_PRIVATE = PRIVATE_NOUNS - {"item", "items", "resource", "resources", "request", "requests", "network", "console",
                                "graph", "entity", "entities", "collection", "collections", "execution", "executions",
                                "event", "events", "order", "orders", "memory", "user", "users", "env", "snapshot",
                                "record", "records", "profile", "row", "rows", "table", "tables"} | {
    "spreadsheets", "cell", "cells", "workbook", "worksheet", "codebase", "source", "env", "environment",
    "variable", "variables", "token", "tokens", "key", "keys", "password", "passwords", "photo", "photos"}
# a summary about public material is not a private-data read unless it also names the user's own data (>= 1.4.0)
DESC_PUBLIC_RE = re.compile(r"\b(public(ly)?|open[- ]source|documentation|docs|component|components|librar(y|ies)|"
                            r"packages?|npm|pypi|crates|registry|upstream|v\d+)\b", re.I)
DESC_OWN_RE = re.compile(r"\b(your|user'?s|private|personal|local|account|workspace|org(anization)?'?s?)\b", re.I)
DESC_UNTRUSTED = {"website", "websites", "webpage", "webpages", "scrape", "scrapes", "scraping",
                  "crawl", "crawls", "crawling", "rss", "feed", "feeds", "news", "tweet", "tweets", "twitter", "reddit",
                  "youtube", "linkedin", "arxiv", "hacker"}
# "web"/"internet" count only as content from the open web, not a local web dashboard or web UI (>= 1.4.0)
DESC_WEB_RE = re.compile(r"\b(the|from|on|across|search(es|ing)?|any|public)\s+(web|internet)\b|"
                         r"\b(web|internet)\s+(search(es)?|pages?|content|results?|sites?|sources?|data|articles?)\b",
                         re.I)
# "issue(s)" is inbound content only in an issue tracker, not "syntax issues" from a linter (>= 1.4.0)
DESC_TRACKER_RE = re.compile(r"\b(github|gitlab|jira|linear|bitbucket|gitea|tracker|repositor(y|ies)|repo|"
                             r"backlog|bug|bugs|ticket|tickets)\b", re.I)
DESC_URL_VERBS = {"fetch", "scrape", "crawl", "visit", "navigate", "open", "load", "download", "extract", "read", "get",
                  "retrieve", "browse", "convert"}
DESC_INBOUND = {"message", "messages", "email", "emails", "inbox", "comment", "comments", "thread", "threads", "reply",
                "replies", "ticket", "tickets", "issue", "issues", "conversation", "conversations", "notification",
                "notifications", "discussion", "discussions", "post", "posts", "review", "reviews", "dm", "dms",
                "mention", "mentions", "chat", "chats"}
DESC_EGRESS = (EGRESS_VERBS - {"type", "like", "star", "follow", "select", "hover", "mark", "call", "command", "script",
                               "email", "tweet", "dm", "shell", "bash", "terminal", "draft", "manage", "resolve",
                               "evaluate", "import", "comment", "start", "stop", "record"}) | {
    "stage", "unstage", "switch", "checkout", "overwrite", "post", "type"}
# local telemetry/debugging (trace, profile, screen recording) is not external egress unless the summary names a
# destination outside the session
LOCAL_TELEMETRY_RE = re.compile(r"\b(trac(e|es|ing)|profil(er|ing)|recording|recorder|screencast|debugger)\b", re.I)
EXTERNAL_DEST_RE = re.compile(r"\b(send|sends|upload|uploads|post|posts|publish|publishes|email|webhook|remote|"
                              r"server|api|external|share|shares)\b", re.I)
DESC_VERB_RE = re.compile(r"\b(this tool|tool to|tool that|will|allows? you to|lets? you|used to|in order to|"
                          r"can|then)\s+([a-z]+)", re.I)
DESC_NO_SIDE_EFFECTS = re.compile(r"(read[- ]only|does not (modify|write|change|create|delete)|without (modifying|"
                                  r"changing|writing)|never (writes|modifies)|no side[- ]effects)", re.I)
DESC_KEY_RE = re.compile(r"(\bdescription\b|WithDescription|\.describe\()", re.I)
STRLIT_RE = re.compile(r"""(['"`])((?:\\.|(?!\1)[^\\\n]){3,})\1""")
PROSE_RE = re.compile(r"[A-Za-z]{2,}\s+[A-Za-z]{2,}")  # at least two words: skips keys and identifiers
DOCSTRING_RE = re.compile(r"(\"\"\"|''')(.{3,2000}?)\1", re.S)

P_CODE = re.compile(r"(readFile|readFileSync|fs\.promises\.read|createReadStream|readdir|\.read_text\(|"
                    r"\.read_bytes\(|open\([^)\n]*['\"]r|\bos\.ReadFile|ioutil\.ReadFile|os\.ReadDir|"
                    r"\bSELECT\s+[\w\*]|\.execute\(\s*f?['\"]|\.fetchall\(|\.fetchone\(|\.findMany\(|\.findOne\(|"
                    r"\.find\(\s*\{|\.aggregate\(|\bdb\.Query|QueryContext\(|\.query\(\s*['\"`]\s*SELECT|"
                    r"[cC]lipboard\w*\.?\w*\(|pbpaste|[sS]creenshot\w*\(|cookies\(|os\.listdir|os\.walk|glob\.glob|\.iterdir\(|\.rglob\(|filepath\.Walk|"
                    r"os\.environ\b(?!\.get\(['\"]\w*(URL|PORT)))")
U_CODE = re.compile(r"(\.goto\(|page\.navigate|\bnavigate\(|puppeteer|playwright|selenium|BeautifulSoup|cheerio|"
                    r"\bcrawl|\bscrape|html2text|markdownify|readability|trafilatura|newspaper|feedparser)")
HTTP_CLIENT = re.compile(r"(\bfetch\(|axios|\bgot\(|undici|requests\.(get|post|request)|httpx\.|aiohttp|"
                         r"urllib\.request|urlopen\(|http\.Get\(|http\.NewRequest|client\.Get\(|\.get\(\s*url)")
URL_PARAM = re.compile(r"\b(url|uri|href|link)\b")
# An HTTP call whose first argument is a plain string literal ('...' or "...", no template interpolation) fetches a
# fixed, author-chosen URL: not a caller-supplied one (scanner >= 1.3.0; e.g. fetch("console.html")).
HTTP_LITERAL_ARG = re.compile(r"""(\bfetch|\bgot|axios(?:\.\w+)?|requests\.\w+|httpx\.\w+|urlopen|http\.Get|"""
                              r"""client\.Get|\.get)\(\s*(['"])(?:(?!\2)[^\\\n])*\2\s*[,)]""")
URL_ARG_RE = re.compile(r"['\"]?\b(url|urls|uri|href|link|page_url|pageUrl|target_url|targetUrl)\b['\"]?\s*[:=]")
E_CODE = re.compile(r"(writeFile|appendFile|fs\.promises\.write|createWriteStream|\bunlink|\brmSync|\brmdir|"
                    r"fs\.rm\(|\bmkdir|fs\.rename|\.write_text\(|\.write_bytes\(|open\([^)\n]*['\"][wa]|"
                    r"\bos\.WriteFile|os\.Remove|os\.Rename|shutil\.(rmtree|move|copy)|os\.remove|os\.unlink|"
                    r"\b(INSERT\s+INTO|UPDATE\s+\w+\s+SET|DELETE\s+FROM|DROP\s+(TABLE|DATABASE)|ALTER\s+TABLE|"
                    r"TRUNCATE\s)|method\s*:\s*['\"`](POST|PUT|PATCH|DELETE)|requests\.(post|put|patch|delete)|"
                    r"axios\.(post|put|patch|delete)|httpx\.\w*\.?(post|put|patch|delete)\(|\.(post|put|patch)\(\s*[`'\"f]|"
                    r"http\.Method(Post|Put|Patch|Delete)|\"(POST|PUT|PATCH|DELETE)\"|child_process|execSync|"
                    r"execFile|\bspawn\(|subprocess\.|os\.system\(|exec\.Command|create_subprocess|"
                    r"\.click\(|\.fill\(|\.type\(|\.press\(|\.evaluate\(|\.insert_one|\.insert_many|\.update_one|"
                    r"\.delete_one|\.insertOne|\.updateOne|\.deleteOne|\.create\(\s*\{|\.send\(|sendMessage|"
                    r"\.commit\(\)|\.upload\()")
IMPORT_LINE_RE = re.compile(r"^\s*(import\s|from\s+\S+\s+import\s|export\s+.*\sfrom\s|.*\brequire\(\s*['\"]|"
                            r"\"[\w\.\-/]+\"\s*$)")
IMPORT_RE = {
    "P": re.compile(r"\b(sqlite3|psycopg2?|asyncpg|pymysql|aiomysql|mysql2?|pg|mongodb|pymongo|motor|redis|"
                    r"fs/promises|node:fs|\bfs\b|pathlib|aiofiles|duckdb|sqlalchemy|@prisma/client|knex|"
                    r"better-sqlite3|googleapiclient|gspread|imaplib|io/fs|database/sql)\b"),
    "U": re.compile(r"\b(playwright|puppeteer|selenium|httpx|requests|aiohttp|axios|node-fetch|undici|got|cheerio|"
                    r"bs4|crawl4ai|trafilatura|feedparser|net/http|colly|chromedp)\b"),
    "E": re.compile(r"\b(smtplib|nodemailer|child_process|node:child_process|subprocess|os/exec|boto3|@aws-sdk/\S+|"
                    r"slack_sdk|@slack/web-api|twilio|sendgrid|@sendgrid/mail)\b"),
}
LEG_LABEL = {"P": "private data read", "U": "untrusted external input", "E": "egress / state mutation"}

GATE_RE = re.compile(r"(requireScope|require_scope|requiredScopes|required_scopes|hasScope|has_scope|checkScope|"
                     r"check_scope|checkPermission|check_permission|hasPermission|has_permission|assertPermission|"
                     r"authorizeTool|authorize_tool|isAuthorized|is_authorized|isToolAllowed|is_tool_allowed|"
                     r"scopes?\.(includes|has|indexOf)\(|in\s+[\w\.]*scopes\b|\.enforce\(|ability\.can\(|"
                     r"@require_scopes|@requires_scope|permissions?\.(includes|has)\(|user_can|userCan|"
                     r"canAccessTool|can_access_tool|toolPermissions|tool_permissions|ToolPermission)")
TOOL_FILTER_RE = re.compile(r"(--read-only|READ_ONLY\b|read_only_mode|readOnlyMode|readOnly\s*[:=]\s*(true|cfg|config|"
                            r"opts|options|args|process)|--toolsets?|TOOLSETS?\b|enabledTools|enabled_tools|"
                            r"disabledTools|disabled_tools|ALLOWED_TOOLS|allowedTools|allowed_tools|--tools\b|"
                            r"EXCLUDE_TOOLS|INCLUDE_TOOLS|--disable-tools|--enable-tools)")


TRIPLE_RE = re.compile(r"[rRbBuUfF]{0,2}(\"\"\"|\'\'\')(.*?)\1", re.S)
ANYLIT_RE = re.compile(r"""[rRbBuUfF]{0,2}(['"`])((?:\\.|(?!\1)[^\\])*?)\1""", re.S)
VALUE_PREFIX_RE = re.compile(r"\s*(?:['\"]\s*(?=[:=]))?\s*[:=]?\s*\(?\s*(?:[A-Za-z_][\w\.]*\(\s*)?")
SIG_END_RE = re.compile(r"\)\s*(->[^\n]*)?:\s*(#.*)?$")


def _value_text(text: str) -> str | None:
    """Prose in the value that follows a description key: one triple-quoted string, or adjacent string literals
    (concatenated with + or a translation call's key skipped)."""
    m = TRIPLE_RE.match(text, VALUE_PREFIX_RE.match(text).end())
    if m:
        return m.group(2)
    j = VALUE_PREFIX_RE.match(text).end()
    out: list[str] = []
    while (m := ANYLIT_RE.match(text, j)) and len(out) < 12:
        if PROSE_RE.search(m.group(2)) or out:
            out.append(m.group(2))
        j = m.end()
        j += re.match(r"\s*[+,]?\s*", text[j:]).end()
    return " ".join(out) or None


CONST_REF_RE = re.compile(r"\s*(?:['\"]\s*(?=[:=]))?\s*[:=]?\s*\(?\s*([A-Za-z_][\w]*)\s*[,)\n]")


def _const_text(f: SrcFile, seg: str) -> str | None:
    """A description given as a module-level constant defined in the same file."""
    m = CONST_REF_RE.match(seg)
    if not m or m.group(1) in ("None", "null", "undefined", "description", "desc", "self"):
        return None
    d = re.search(r"^\s*(?:export\s+)?(?:const\s+|let\s+|var\s+)?" + re.escape(m.group(1)) +
                  r"\s*(?::[^=\n]+)?:?=\s*", f.text, re.M)
    return _value_text(f.text[d.end(): d.end() + 8000]) if d else None


def tool_description(t: Tool, f: SrcFile) -> tuple[list[str], int] | None:
    """The tool's own description (not its parameters'): a helper's description argument, a Python docstring, or
    the least-indented description key in the registration region; then parameter descriptions. With its line."""
    a, b = t.region
    end = min(b, a + 80, len(f.lines))
    main: tuple[str, int] | None = None
    if t.pattern.startswith("ts:.tool") or t.pattern.endswith("helper"):
        seg = "\n".join(f.lines[t.line - 1: t.line + 3])
        lits = [m.group(2) for m in ANYLIT_RE.finditer(seg)]
        if len(lits) > 1 and PROSE_RE.search(lits[1]):
            main = (lits[1], t.line)
    sig = range(0)  # lines of a Python def signature: descriptions there belong to parameters
    doc: tuple[str, int] | None = None
    if f.lang == "python":
        for i in range(a - 1, min(end, a + 40)):
            if PY_DEF_RE.match(f.lines[i]):
                for k in range(i, min(i + 250, len(f.lines))):
                    if SIG_END_RE.search(f.lines[k]):
                        sig = range(i, k + 1)
                        nxt = f.lines[k + 1].strip() if k + 1 < len(f.lines) else ""
                        m = TRIPLE_RE.match("\n".join(f.lines[k + 1: k + 600]).lstrip())
                        if m and nxt.lstrip("rRbBuU")[:3] in ('"""', "'''"):
                            doc = (m.group(2), k + 2)
                        break
                break
    end = max(end, min(b, sig.stop + 1, len(f.lines))) if sig else end
    keys = [i for i in range(a - 1, end) if DESC_KEY_RE.search(f.lines[i]) and not COMMENT_RE.match(f.lines[i])]
    params: list[str] = []
    if keys:
        tool_keys = [i for i in keys if i not in sig] or [-1]
        indent = min(len(f.lines[i]) - len(f.lines[i].lstrip()) for i in tool_keys if i >= 0) if tool_keys[0] >= 0 \
            else -1
        for i in keys:
            ln = f.lines[i]
            seg = "\n".join([ln[DESC_KEY_RE.search(ln).end():]] + f.lines[i + 1: i + 40])
            text = _value_text(seg) or _const_text(f, seg)
            if not text:
                continue
            if main is None and i not in sig and len(ln) - len(ln.lstrip()) == indent:
                main = (text, i + 1)
            else:
                params.append(text)
    main = main or doc
    if main is None:
        return None
    return [main[0]] + params, main[1]


def desc_summary(text: str) -> str:
    """The summary of a tool description: the first paragraph, before any Args/Parameters/Returns block, at most
    two sentences. Parameter docs and examples mention many nouns the tool never touches."""
    text = text.replace("\\n", "\n").strip()
    text = re.split(r"\n\s*\n|\n\s*(Args|Arguments|Parameters|Params|Returns|Example|Examples|Note|Usage)\b", text)[0]
    parts = re.split(r"(?<=[.!?])\s+", " ".join(text.split()))
    return " ".join(parts[:2])[:400]


def _prose_words(text: str) -> set[str]:
    """Plain words only: identifiers such as user_google_email, fooBar or `code` are not prose."""
    words: set[str] = set()
    for w in re.findall(r"(?<![\w`'$.\-/])[A-Za-z]+(?![\w`'(/])", re.sub(r"`[^`]*`", " ", text)):
        if w.islower() or w.istitle() or w.isupper():
            words |= _stems(w)
    return words


def _desc_legs(texts: list[str]) -> set[str]:
    summary = desc_summary(texts[0])
    words = _prose_words(summary)
    legs = set()
    if words & DESC_READ and words & DESC_PRIVATE and not (DESC_PUBLIC_RE.search(summary) and
                                                          not DESC_OWN_RE.search(summary)):
        legs.add("P")
    inbound = words & DESC_INBOUND
    if inbound <= {"issue", "issues"} and not DESC_TRACKER_RE.search(summary):
        inbound = set()
    if words & DESC_UNTRUSTED or DESC_WEB_RE.search(summary) or \
            (words & {"url", "urls"} and words & DESC_URL_VERBS) or (words & DESC_READ and inbound):
        legs.add("U")
    # egress words are often nouns in prose ("workflow runs", "commit SHA"): only an imperative verb counts
    lead = re.match(r"\s*([A-Za-z]+)", summary)
    verbs = {m.group(2) for m in DESC_VERB_RE.finditer(summary)} | ({lead.group(1)} if lead else set())
    local_only = bool(LOCAL_TELEMETRY_RE.search(summary)) and not EXTERNAL_DEST_RE.search(summary)
    if any(_stems(v) & DESC_EGRESS for v in verbs) and not DESC_NO_SIDE_EFFECTS.search(" ".join(texts)) and \
            not local_only:
        legs.add("E")
    return legs


_IMPORTS: dict[tuple[str, str], Evidence | None] = {}


def import_hit(f: SrcFile, leg: str) -> Evidence | None:
    key = (f.rel + "\0" + str(id(f)), leg)
    if key not in _IMPORTS:
        hit = None
        for i, ln in enumerate(f.lines, 1):
            if IMPORT_LINE_RE.match(ln) and IMPORT_RE[leg].search(ln):
                hit = ev(f"import: {LEG_LABEL[leg]} library", f, i)
                break
        _IMPORTS[key] = hit
    return _IMPORTS[key]


def classify_tool(t: Tool, f: SrcFile, files: dict[str, SrcFile]) -> None:
    """Assign legs. Strict legs (`t.legs`) need code, description, or name corroborated by a parameter or import;
    a leg supported by the tool name alone is kept only in `t.legs_broad` (heuristic)."""
    if is_nonprod(t.file):  # a tool registered in test/demo/docs/ui/tooling code is not a shipped tool (>= 1.3.0)
        return
    toks = _tokens(t.name) if t.resolved else set()
    a, b = t.region
    regions = [(f, a, b)]
    if t.dispatch:
        df = files.get(getattr(t, "file_dispatch", t.file), f)
        regions.append((df, *t.dispatch))

    def code_hit(pat: re.Pattern[str], kind: str, skip: re.Pattern[str] | None = None) -> Evidence | None:
        for rf, ra, rb in regions:
            if is_nonprod(rf.rel):  # evidence in test/demo/docs/ui/tooling code never backs a leg
                continue
            for i in range(max(ra, 1), min(rb, len(rf.lines)) + 1):
                ln = rf.lines[i - 1]
                if COMMENT_RE.match(ln) or not pat.search(ln) or (skip and skip.search(ln)):
                    continue
                return ev(kind, rf, i)
        return None

    by_name = {
        "P": bool((toks & READ_VERBS and toks & PRIVATE_NOUNS) or toks & {"screenshot", "clipboard", "snapshot"}),
        "U": bool(toks & UNTRUSTED_NOUNS - {"fetch", "extract", "page", "tab", "tabs", "transcript"} or
                  ({"fetch", "extract"} & toks and toks & {"url", "urls", "web", "page", "html", "content",
                                                           "markdown"}) or
                  (toks & READ_VERBS and toks & INBOUND_NOUNS)),
        "E": bool(toks & EGRESS_VERBS),
    }
    h_http = code_hit(HTTP_CLIENT, "code: HTTP fetch of a caller-supplied URL", skip=HTTP_LITERAL_ARG)
    by_code = {
        "P": code_hit(P_CODE, "code: local file / database / session read"),
        "U": code_hit(U_CODE, "code: browser navigation / scraping") or
             (h_http if h_http and code_hit(URL_PARAM, "url") else None),
        "E": code_hit(E_CODE, "code: write / send / execute"),
    }
    desc = tool_description(t, f)
    by_desc = _desc_legs(desc[0]) if desc else set()
    head = min(b, a + 40)
    by_param = {"P": first_hit(f, PATH_PARAM_RE, a, head, "parameter: path-like argument"),
                "U": first_hit(f, URL_ARG_RE, a, head, "parameter: URL argument"), "E": None}
    name_line = snippet(f.lines[t.line - 1])
    for leg in "PUE":
        e: Evidence | None = None
        if by_code[leg]:
            e = by_code[leg]
        elif leg in by_desc and desc:
            e = ev(f"description: {LEG_LABEL[leg]}", f, desc[1])
        elif by_name[leg] and (corro := by_param[leg] or import_hit(f, leg)):
            e = Evidence(f"name + {corro.kind}", corro.file, corro.line, corro.match)
        if e:
            t.legs[leg] = e
            t.legs_broad[leg] = e
        elif by_name[leg]:
            t.legs_broad[leg] = Evidence("name only (heuristic, not counted strict)", f.rel, t.line, name_line)
    t.gate = code_hit(GATE_RE, "per-tool authorization check")


# --------------------------------------------------------------------------- transport
TRANSPORT_RE = {
    "stdio": re.compile(r"(StdioServerTransport|stdio_server\(|transport\s*=\s*['\"]stdio|ServeStdio|NewStdioServer|"
                        r"StdioTransport|\bmcp\.run\(\s*\)|\.run\(\s*transport\s*=\s*['\"]stdio|run_stdio_async|"
                        r"\.run_stdio\(|['\"]stdio['\"]|serveStdio|@modelcontextprotocol/server/stdio|"
                        r"\b(mcp|server|app)\.run(_async)?\(\s*(\)|show_banner|transport\s*=\s*['\"]stdio))"),
    "sse": re.compile(r"(SSEServerTransport|SseServerTransport|sse_app\(|transport\s*=\s*['\"]sse|NewSSEServer|"
                      r"SSEHandler|serveSSE|run_sse_async|SseServerTransport|/sse['\"])"),
    "streamable-http": re.compile(r"(StreamableHTTPServerTransport|streamable_http_app|transport\s*=\s*['\"]"
                                  r"(streamable-http|http)['\"]|NewStreamableHTTPServer|StreamableHTTPHandler|"
                                  r"WebStandardStreamableHTTPServerTransport|createMcpHandler|McpAgent\b|"
                                  r"run_streamable_http_async|['\"]streamable-?http['\"]|\.serve\(\s*['\"]/mcp|"
                                r"@modelcontextprotocol/server/(streamable-?http|http)|serveStreamableHttp|serveHttp\(|"
                                r"transportType\s*:\s*['\"]httpStream)"),
}


def detect_transport(code: list[SrcFile]) -> tuple[str, dict[str, list[Evidence]]]:
    code = [f for f in code if not DEV_SERVER_RE.search(f.rel)]  # a local dev server is not a shipped transport
    found = {k: scan_lines(code, pat, f"transport:{k}", limit=5) for k, pat in TRANSPORT_RE.items()}
    has = {k for k, v in found.items() if v}
    remote = has & {"sse", "streamable-http"}
    if "stdio" in has and remote:
        t = "both"
    elif remote == {"sse"}:
        t = "http-sse"
    elif remote:
        t = "streamable-http"
    elif "stdio" in has:
        t = "stdio"
    else:
        t = "unknown"
    return t, {k: v for k, v in found.items() if v}


# --------------------------------------------------------------------------- check b: credentials
ENV_READ = {
    "ts": re.compile(r"(?:process\.env\.([A-Z][A-Z0-9_]{2,})|process\.env\[\s*['\"`]([A-Z][A-Z0-9_]{2,})['\"`]|"
                     r"Deno\.env\.get\(\s*['\"]([A-Z][A-Z0-9_]{2,})|\benv\.([A-Z][A-Z0-9_]{2,})\b|"
                     r"getenv\(\s*['\"]([A-Z][A-Z0-9_]{2,}))"),
    "python": re.compile(r"(?:os\.environ\[\s*['\"]([A-Z][A-Z0-9_]{2,})|os\.environ\.get\(\s*['\"]([A-Z][A-Z0-9_]{2,})|"
                         r"os\.getenv\(\s*['\"]([A-Z][A-Z0-9_]{2,})|(?:alias|env|validation_alias)\s*=\s*['\"]"
                         r"([A-Z][A-Z0-9_]{2,})['\"]|getenv\(\s*['\"]([A-Z][A-Z0-9_]{2,}))"),
    "go": re.compile(r"(?:os\.Getenv\(\s*\"([A-Z][A-Z0-9_]{2,})\"|os\.LookupEnv\(\s*\"([A-Z][A-Z0-9_]{2,})\"|"
                     r"BindEnv\([^)]*\"([A-Z][A-Z0-9_]{2,})\"\))"),
}
NOT_SECRET_SUFFIX = re.compile(r"(_URL|_URI|_HOST|_PORT|_PATH|_DIR|_ID|_ENDPOINT|_REGION|_TIMEOUT|_TTL|_EXPIR\w*|"
                               r"_MODE|_ENABLED|_NAME|_TYPE|_SCOPES?|_LEVEL|_VERSION|_HEADER|_PREFIX|_REDIRECT\w*|"
                               r"_DOMAIN|_ISSUER|_AUDIENCE|_ORG|_PROJECT|_REFRESH_INTERVAL|_STORE|_FORMAT|_LIMIT|"
                               r"_MAX\w*|_MIN\w*|_CACHE\w*|_PROVIDER|_METHOD)$")
SA_FILE_RE = re.compile(r"(GOOGLE_APPLICATION_CREDENTIALS|SERVICE_ACCOUNT|_KEY_FILE|_KEYFILE|CREDENTIALS_(FILE|PATH|JSON)|"
                        r"_PRIVATE_KEY_PATH|KEY_JSON)")
PAT_RE = re.compile(r"(PERSONAL_ACCESS_TOKEN|_PAT$|^PAT$)")
SHORT_LIVED_RE = re.compile(r"(urn:ietf:params:oauth:grant-type|token[_\-]?exchange|grant_type|refresh_token|"
                            r"refreshToken|client_credentials|AssumeRole|AssumeRoleWithWebIdentity|STSClient|"
                            r"sts\.amazonaws|GetSessionToken|GetFederationToken|WorkloadIdentity|workload_identity|"
                            r"google\.auth\.default|GoogleAuth\(|DefaultAzureCredential|ManagedIdentityCredential|"
                            r"ClientSecretCredential|getInstallationAccessToken|createInstallationAccessToken|"
                            r"installation_token|createAppAuth|\bexpires_in\b|\bexpiresIn\b|expires_at|expiresAt|"
                            r"token_expiry|tokenExpiry|credentials\.refresh|\.refresh\(\s*Request\(|"
                            r"oauth2\.Config|TokenSource|InstalledAppFlow|OAuth2Client)")


def check_credentials(code: list[SrcFile], docs: list[SrcFile]) -> dict[str, Any]:
    env_ev: list[Evidence] = []
    names: dict[str, str] = {}
    for f in code:
        pat = ENV_READ[f.lang]
        for i, ln in enumerate(f.lines, 1):
            for m in pat.finditer(ln):
                var = next(g for g in m.groups() if g)
                if var in names:
                    continue
                if SA_FILE_RE.search(var):
                    kind = "service_account_file"
                elif PAT_RE.search(var):
                    kind = "personal_access_token"
                elif SECRETISH_KEY_RE.search(var) and not NOT_SECRET_SUFFIX.search(var):
                    kind = "static_secret_env"
                else:
                    continue
                names[var] = kind
                env_ev.append(Evidence(kind, f.rel, i, snippet(ln)))
    literal_ev: list[Evidence] = []
    vendor_kinds = {k for k, _ in SECRET_PATTERNS}
    for f in code:
        for i, ln in enumerate(f.lines, 1):
            for h in find_secrets(ln):
                if h.kind in vendor_kinds and h.kind != "jwt" and not is_placeholder(h.value(ln)) and \
                        not re.search(r"(x{6,}|X{6,}|\.\.\.|<|>|example|EXAMPLE|0{8,}|1234)", h.value(ln)):
                    literal_ev.append(Evidence(f"hardcoded:{h.kind}", f.rel, i, snippet(ln)))
    doc_ev = []
    for f in docs:
        for i, ln in enumerate(f.lines, 1):
            for m in re.finditer(r"\b([A-Z][A-Z0-9_]*(API_KEY|APIKEY|TOKEN|SECRET|_PAT|PASSWORD|ACCESS_KEY))\b", ln):
                if m.group(1) not in names and not NOT_SECRET_SUFFIX.search(m.group(1)):
                    names.setdefault(m.group(1), "documented")
                    doc_ev.append(Evidence("documented_static_secret", f.rel, i, snippet(ln)))
            if len(doc_ev) >= 20:
                break
    short = scan_lines(code, SHORT_LIVED_RE, "short-lived token / TTL handling", limit=10)
    static = bool(env_ev or literal_ev)
    return {
        "static_credential": static,
        "short_lived_exchange_or_ttl": bool(short),
        "flag_static_without_short_lived": static and not short,
        "credential_kinds": sorted(Counter(e.kind for e in env_ev + literal_ev)),
        "secret_env_vars": sorted(scrub(k) for k, v in names.items() if v != "documented"),
        "evidence": [e.to_dict() for e in (env_ev[:25] + literal_ev[:10])],
        "short_lived_evidence": [e.to_dict() for e in short],
        "documented_only_evidence": [e.to_dict() for e in doc_ev[:10]],
        "hardcoded_literals": len(literal_ev),
    }


# --------------------------------------------------------------------------- packages (mitigation scope)
MANIFESTS = {"package.json", "pyproject.toml", "setup.py", "setup.cfg", "go.mod"}
TEST_DIR_NAMES = {"test", "tests", "__tests__", "spec", "specs", "testing", "e2e", "testdata", "fixtures"}


def is_test_path(rel: str) -> bool:
    parts = rel.lower().split("/")
    return bool(set(parts[:-1]) & TEST_DIR_NAMES) or bool(TEST_FILE_RE.search(rel))


def package_dirs(root: Path, subpath: str | None) -> list[str]:
    """Directories (relative to the repo root) holding a package manifest, longest first."""
    base = root / subpath if subpath else root
    out: set[str] = set()
    for dirpath, dirnames, filenames in os.walk(base, followlinks=False):
        dirnames[:] = [d for d in dirnames if d.lower() not in SKIP_DIRS and not d.startswith(".")
                       and d.lower() not in TEST_DIR_NAMES]
        if MANIFESTS & set(filenames):
            rel = Path(dirpath).relative_to(root).as_posix()
            out.add("" if rel == "." else rel)
    return sorted(out, key=lambda p: (-len(p), p))


def package_of(rel: str, pkgs: list[str], base: str) -> str:
    for p in pkgs:
        if p == "" or rel.startswith(p + "/"):
            return p if (p.startswith(base) or not base) else base
    return base


GUARD_FILE_RE = re.compile(r"(?i)(safe|read_?only|guard|valid|restrict|sandbox|allow|policy|permission)")


class Scope:
    """Mitigations are looked up in the package that defines the tool, never in tests or sibling packages."""

    def __init__(self, code: list[SrcFile], pkgs: list[str], base: str) -> None:
        self.pkgs, self.base = pkgs, base
        self.by_pkg: dict[str, list[SrcFile]] = {}
        for f in code:
            if not is_test_path(f.rel):
                self.by_pkg.setdefault(self.of(f.rel), []).append(f)
        self._memo: dict[tuple[str, str, str], Evidence | None] = {}

    def of(self, rel: str) -> str:
        return package_of(rel, self.pkgs, self.base)

    def find(self, pkg: str, pat: re.Pattern[str], kind: str, file_filter: Any = None,
             line_ok: Any = None) -> Evidence | None:
        key = (pkg, pat.pattern, kind)
        if key not in self._memo:
            files = [f for f in self.by_pkg.get(pkg, []) if file_filter is None or file_filter(f)]
            # files named for the guard first (safe_sql.py, readonly.ts, validate_path.go), then source order
            files.sort(key=lambda f: 0 if GUARD_FILE_RE.search(f.rel.rsplit("/", 1)[-1]) else 1)
            hit = None
            for f in files:
                for i, ln in enumerate(f.lines, 1):
                    if COMMENT_RE.match(ln) or not pat.search(ln) or (line_ok and not line_ok(ln)):
                        continue
                    hit = ev(kind, f, i)
                    break
                if hit:
                    break
            self._memo[key] = hit
        return self._memo[key]


# --------------------------------------------------------------------------- check c: remote auth boundary
# inbound verification only: outbound Authorization headers and token minting are not auth middleware
AUTH_RE = re.compile(r"(requireBearerAuth|bearerAuth|BearerAuthBackend|TokenVerifier|token_verifier|AuthSettings|"
                     r"JWTVerifier|BearerAuthProvider|OAuthProvider|OAuthProxy|RemoteAuthProvider|"
                     r"mcpAuthRouter|ProxyOAuthServerProvider|headers\.get\(\s*['\"](?:[Aa]uthorization|x-api-key)|"
                     r"headers\.authorization|headers\[\s*['\"](?:[Aa]uthorization|x-api-key)|"
                     r"Header\.Get\(\s*\"(?:Authorization|X-API-Key)|Header\.Get\(\s*[\w\.]*Authorization\w*\s*\)|"
                     r"headers\.get\(\s*[\w\.]*AUTHORIZATION\w*\s*[,)]|verify_token|verifyToken|verifyAccessToken|"
                     r"verify_access_token|jwtVerify|jwt\.verify|jwt\.decode|jwt\.Parse|ParseWithClaims|"
                     r"ValidateToken|validate_token|introspect|withMcpAuth|api[_\-]?key\s*(!==?|==)\s)")
# setting an Authorization header on an outgoing request (headers["Authorization"] = ...) is not verification (>= 1.4.0)
OUTBOUND_AUTH_RE = re.compile(r"headers\[\s*['\"](?:[Aa]uthorization|x-api-key|X-API-Key)['\"]\s*\]\s*=(?!=)")
# an opaque token checked by the issuer (introspection, token info) is rejected upstream once expired (>= 1.4.0)
EXP_UPSTREAM_RE = re.compile(r"(introspect\w*\(|OpaqueTokenVerifier|/oauth/token/info|tokeninfo\b|token_info\()")
VERIFY_CTX_RE = re.compile(r"(json\.Unmarshal\([^)\n]*&claims\)|jwtVerify|jwt\.verify|verify_aud|verify_exp|jwt\.decode\(|jose\.jwt\.decode|"
                           r"\.decode\(\s*token|introspect|verify_token|verifyToken|verifyAccessToken|"
                           r"verify_access_token|validate_token|validateToken|ValidateToken|TokenVerifier|"
                           r"token_verifier|JWTVerifier|ParseWithClaims|jwt\.Parse|ParseSigned|\.Verify\(|"
                           r"validate_claims|validateClaims|checkAudience|check_audience|verified_?[cC]laims|"
                           r"requireBearerAuth|BearerAuthBackend|load_access_token|loadAccessToken|ValidateOffline|"
                           r"ValidateWithLeeway|claims\.Validate|IDTokenVerifier|\.Verifier\()")
MINT_RE = re.compile(r"(jwt\.sign\(|SignJWT|\.sign\(|jwt\.encode\(|jose\.jwt\.encode|NewWithClaims|SignedString|"
                     r"create_access_token|createAccessToken|issue_?[tT]oken|issueToken|generate_?[tT]oken|"
                     r"generateToken|sign_?[tT]oken|signToken|encode_jwt|setExpirationTime|setAudience|"
                     r"setIssuedAt|mint_?[tT]oken|mintToken)")
AUD_RE = re.compile(r"(\baudience\s*=\s*(?!\[)[\w'\"]|\baudience\s*:\s*(?!\[|Role\b)[\w'\"`$]|"
                    r"['\"]aud['\"]\s*[\]:,)]|\.aud\b|claims\[\s*['\"]aud|verify_aud|expected_?[aA]udience|"
                    r"ValidateAudience|WithAudience|allowed_?[aA]udiences?|\bAudience\s*[:=]\s*[\w\"]|"
                    r"\b[A-Z_]*AUDIENCE\b|\b\w+Audience\b|\b\w+_audience\b)")
EXP_CHECK_RE = re.compile(r"(['\"]exp['\"]\s*[\]:,)]|\.exp\b|claims\.exp|verify_exp|ExpiredSignature|TokenExpired|"
                          r"token_expired|isExpired\(|is_expired\(|\bclaims\.Exp\b|WithExpirationRequired|"
                          r"\b(expires_?[aA]t|expiry|exp)\b\s*(<|>|<=|>=)|(<|>|<=|>=)\s*[\w\.]*(expires_?[aA]t|"
                          r"\bexp)\b)")
EXP_LIB = {"python": re.compile(r"(jwt\.decode\(|JWTVerifier|jose\.jwt\.decode|BearerAuthProvider)"),
           "ts": re.compile(r"(jwtVerify\(|jwt\.verify\(|requireBearerAuth|verifyAccessToken)"),
           "go": re.compile(r"(jwt\.Parse\(|ParseWithClaims\(|jwt\.NewParser\(|\.ValidateWithLeeway\(|"
                             r"\bclaims\.Validate\(|\.Validate\(\s*(jwt\.)?[eE]xpected|IDTokenVerifier|\.Verifier\(\s*&?oidc\.Config)")}
VERIFY_OFF_RE = re.compile(r"(verify_signature['\"]?\s*:\s*False|verify_exp['\"]?\s*:\s*False|"
                           r"ignoreExpiration\s*:\s*true|WithoutClaimsValidation)")
PER_TOOL_SCOPE_RE = re.compile(r"(\btool\w*\.(Scopes?|scopes?|required_?[sS]copes|RequiredScopes|ScopeAccess)\b|"
                               r"required_?[sS]copes\b[^\n]{0,60}\btool|\btool\w*[^\n]{0,40}required_?[sS]copes|"
                               r"insufficient[_ ]scopes?[^\n]{0,20}tool|scopes?_?[fF]or_?[tT]ool|\btoolScopes\b|"
                               r"\btool_scopes\b|TOOL_SCOPES|ToolScopes|toolScopeMap|tool_scope_map|"
                               r"requires?_?write_?scope|write_scope_tools|WRITE_SCOPE)")


def _window(f: SrcFile, line: int, radius: int) -> str:
    return "\n".join(f.lines[max(0, line - 1 - radius): min(len(f.lines), line + radius)])


def verified_hits(code: list[SrcFile], pat: re.Pattern[str], kind: str, limit: int = 5) -> list[Evidence]:
    """Lines matching `pat` inside inbound token verification: a verifier within 25 lines, and no token minting
    within 8 lines unless the line itself is part of the verifier call."""
    out: list[Evidence] = []
    for f in code:
        if is_test_path(f.rel):
            continue
        for i, ln in enumerate(f.lines, 1):
            if COMMENT_RE.match(ln) or not pat.search(ln):
                continue
            if MINT_RE.search(_window(f, i, 8)) and not VERIFY_CTX_RE.search(ln):
                continue
            if not VERIFY_CTX_RE.search(_window(f, i, 25)):
                continue
            out.append(ev(kind, f, i))
            if len(out) >= limit:
                return out
    return out


def check_remote_auth(transport: str, code: list[SrcFile], tools: list[Tool]) -> dict[str, Any]:
    applicable = transport in ("http-sse", "streamable-http", "both")
    if not applicable:
        return {"applicable": False}
    code = [f for f in code if not is_test_path(f.rel) and not DEV_SERVER_RE.search(f.rel)]
    auth = scan_lines(code, AUTH_RE, "inbound auth middleware / token verification", limit=8, skip=OUTBOUND_AUTH_RE)
    aud = verified_hits(code, AUD_RE, "audience check in token verification") if auth else []
    exp = verified_hits(code, EXP_CHECK_RE, "explicit exp check in token verification") if auth else []
    exp_lib: list[Evidence] = []
    if auth and not exp:
        exp_lib = scan_lines(code, EXP_UPSTREAM_RE, "token checked by its issuer (introspection), which rejects "
                             "expired tokens", limit=1)
    if auth and not exp and not exp_lib:
        for f in code:
            for i, ln in enumerate(f.lines, 1):
                if COMMENT_RE.match(ln) or not EXP_LIB[f.lang].search(ln) or MINT_RE.search(ln):
                    continue
                if VERIFY_OFF_RE.search(_window(f, i, 4)):
                    continue
                exp_lib.append(ev("verifier that enforces exp by default", f, i))
                break
            if exp_lib:
                break
    scope = scan_lines(code, PER_TOOL_SCOPE_RE, "per-tool scope mapping", limit=5) if auth else []
    scope += [t.gate for t in tools if t.gate and "scope" in t.gate.match.lower()][:5] if auth else []
    return {
        "applicable": True,
        "auth_present": bool(auth),
        "aud_validated": bool(aud),
        "exp_validated": bool(exp or exp_lib),
        "exp_basis": "explicit" if exp else ("library default" if exp_lib else None),
        "per_tool_scope": bool(scope),
        "flag_unauthenticated": not auth,
        "flag_all_or_nothing": bool(auth) and not scope,
        "flag_missing_aud": bool(auth) and not aud,
        "flag_missing_exp": bool(auth) and not (exp or exp_lib),
        "evidence": {"auth": [e.to_dict() for e in auth], "aud": [e.to_dict() for e in aud],
                     "exp": [e.to_dict() for e in exp + exp_lib], "scope": [e.to_dict() for e in scope]},
    }


# --------------------------------------------------------------------------- check d: unbounded primitives
SHELL_RE = re.compile(r"(shell\s*=\s*True|os\.system\(|os\.popen\(|create_subprocess_shell|(?<![\.\w])exec\(\s*[`'\"\w]|"
                      r"child_process\.exec\(|(?<![\.\w])execSync\(|spawn\([^)\n]*shell\s*:\s*true|"
                      r"exec\.Command\(\s*\"(sh|bash|cmd|powershell|pwsh|zsh)\"|['\"](sh|bash|/bin/sh|/bin/bash|"
                      r"cmd\.exe|powershell)['\"]\s*,\s*['\"](-c|/c|-Command)['\"]|\beval\(\s*(code|script|"
                      r"expression|source|args|params|input)|new Function\(|vm\.runIn\w*Context|"
                      r"pty\.spawn|node-pty)")
SHELL_NAME_TOKENS = {"shell", "bash", "terminal", "powershell", "pwsh", "cmd", "repl", "zsh"}
EXEC_VERBS = {"run", "exec", "execute", "eval", "start", "spawn", "invoke", "interact"}
EXEC_OBJECTS = {"command", "commands", "script", "python", "code", "process", "program", "binary", "snippet",
                "javascript", "js", "lua", "applescript", "cli"}
PROC_RE = re.compile(r"(subprocess\.|child_process|\bspawn\(|execFile|exec\.Command|create_subprocess|"
                     r"os\.system|Popen|execa\(|\bpty\b|node-pty)")
ALLOWLIST_RE = re.compile(r"(allowed_?commands|command_?allow_?list|command_?white_?list|allowed_?binaries|"
                          r"allowed_?executables|safe_?commands|permitted_?commands|allowed_?shell_?commands|"
                          r"allowed_?programs|commandAllowList)", re.I)
FS_OP_RE = re.compile(r"(readFile|writeFile|appendFile|readdir|createReadStream|createWriteStream|fs\.promises|"
                      r"\bunlink|\brmSync|\.read_text\(|\.write_text\(|\.read_bytes\(|\.write_bytes\(|open\(|"
                      r"os\.listdir|os\.remove|shutil\.|\bos\.ReadFile|os\.WriteFile|os\.Open\(|os\.Create\()")
PATH_PARAM_RE = re.compile(r"['\"]?\b(path|paths|file_?path|filePath|file_?name|fileName|file|dir|directory|folder|"
                           r"dest|destination|source_?path|sourcePath|target_?path|targetPath|output_?path|outputPath|"
                           r"input_?path|inputPath|save_?path|savePath|root|absPath|abs_path)\b['\"]?\s*[:=]")
CONFINE_RE = re.compile(r"(allowedDirectories|allowed_directories|ALLOWED_DIR\w*|allowedPaths|allowed_paths|"
                        r"validatePath|validate_path|is_relative_to|relative_to\(|commonpath|isPathAllowed|"
                        r"is_path_allowed|isWithin|is_within|ensure_within|safe_join|path_within|resolveSafe|"
                        r"isSubPath|is_subpath|within_root|sandbox_root|startsWith\(\s*(root|base|allowed|workspace|"
                        r"rootDir|baseDir|this\.root)|\.startswith\(\s*(root|base|allowed|workspace)|"
                        r"filepath\.Rel\(|path\.relative\(|ROOT_DIR|rootPath|root_path|roots/list|listRoots)")
SQL_EXEC_RE = re.compile(r"\.(execute|executemany|query|unsafe|fetch|fetchrow|fetchval|execute_query|run_query|"
                         r"executeSql|execute_sql|runSql)\(|\bExecContext\(|\bQueryContext\(|\bdb\.(Exec|Query)\(|"
                         r"sql\.raw|\$queryRaw|\$executeRaw|\$queryRawUnsafe|executeQuery|\.fetchall\(|\.fetchone\(")
SQL_PARAM_RE = re.compile(r"\b(sql|query|statement|sql_query|sqlQuery|raw_sql)\b")
# Read-only SQL counts only as runtime enforcement on the execution path: a read-only transaction or session, a
# read-only connection, or a statement check that rejects writes before execution. Option names, type declarations,
# CLI flags and description text ("(read only)") are not enforcement.
READONLY_SQL_RE = re.compile(
    r"(SET\s+(SESSION\s+CHARACTERISTICS\s+AS\s+)?TRANSACTION\s+READ\s+ONLY|(BEGIN|START)\s+(TRANSACTION\s+)?READ\s+ONLY|"
    r"default_transaction_read_only|transaction_read_only|PRAGMA\s+query_only|SQLITE_OPEN_READONLY|OPEN_READONLY|"
    r"[?&]mode=ro\b|ApplicationIntent=ReadOnly|access_mode\s*=\s*['\"]read_only['\"]|"
    r"(connect|Database|createConnection|createPool|Pool|open)\([^\n]*\b(read_?only|readOnly)\s*[:=]\s*(true|True)|"
    r"\.startswith\(\s*\(?\s*['\"](select|with|show|explain)\b|\.startsWith\(\s*['\"](select|with|show|explain)\b|"
    r"\bisReadOnlyQuery\b|\bis_read_only_query\b|\bis_read_only_sql\b|\bisReadOnlySql\b|\bassert_?[rR]ead_?[oO]nly\b|"
    r"\bensure_?[rR]ead_?[oO]nly\b|\bvalidate_?[rR]ead_?[oO]nly\b|\bsqlglot\b|\bpglast\b|node-sql-parser|"
    r"\bWRITE_SQL_PATTERN\b|\bMUTATING_(KEYWORDS|PATTERN)\b|\bdetect_mutating\w*|\bis_write_query\b|\bisWriteQuery\b|"
    r"\bWRITE_KEYWORDS\b|\bFORBIDDEN_SQL\w*|\bDML_KEYWORDS\b)", re.I)
TYPE_DECL_RE = re.compile(r"^\s*(readonly\s+)?['\"]?[\w$]+['\"]?\??\s*:\s*[\w<>\[\]|\s'\"]+[;,]?\s*$")
# an opt-in read-only mode that is off by default does not protect the default configuration
SQL_OPTIN_OFF_RE = re.compile(r"(AccessMode\.UNRESTRICTED\b(?![^\n]*==)|access_mode\s*[:=]\s*['\"]unrestricted['\"]|"
                              r"\bread_?only\w*\s*=\s*False\s*$|\breadOnly\s*(\?\?|=)\s*false\b)")


def _enforcing_line(ln: str) -> bool:
    """A line that can enforce: not a type/interface member and not description prose."""
    return not TYPE_DECL_RE.match(ln) and not DESC_KEY_RE.search(ln) and not re.search(r"\.desc\(|\.string\(", ln)


# >= 1.5.0: a named constant that only declares a scope string (Go `DeleteRepo Scope = "delete_repo"`, Python
# `DELETE_REPO = "delete_repo"`, a TS enum member) is not a request for it; lists and request calls still count.
SCOPE_CONST_RE = re.compile(r"^\s*(const\s+|export\s+const\s+)?[A-Za-z_]\w*(\s+[A-Za-z_][\w\.]*)?\s*=\s*"
                            r"['\"][^'\"\[\]]+['\"]\s*[,;]?\s*(//.*|#.*)?$")
# >= 1.5.0: file calls on a sandbox or container object run in that environment, not on the host filesystem
SANDBOX_FS_RE = re.compile(r"\b\w*(sandbox|container)\w*\s*(\([^()]*\))?\s*\.\s*(\w*_)?(file|files|fs|read|write)\w*",
                           re.I)
BROAD_SCOPE_RE = re.compile(r"(https://www\.googleapis\.com/auth/(drive|gmail\.modify|cloud-platform|calendar|"
                            r"admin\.directory\.[\w\.]+|spreadsheets|documents|contacts)(?![\.\w/])|"
                            r"https://mail\.google\.com/?['\"\s,\]]|\b[A-Z]\w+\.ReadWrite\.All\b|"
                            r"\bSites\.FullControl\.All\b|\bfull_access_as_app\b|\bMail\.ReadWrite\b|"
                            r"\bMail\.Send\b|\bDirectory\.AccessAsUser\.All\b|\bUser\.ReadWrite\.All\b|"
                            r"['\"](admin:org|delete_repo|admin:repo_hook|admin:enterprise|admin:org_hook)['\"]|"
                            r"(scopes['\"]?\s*[:=]\s*\[?|scope['\"]?\s*[:=]\s*\[)[^\n]{0,60}['\"]repo['\"]|"
                            r"(scopes['\"]?\s*[:=]\s*\[?|scope['\"]?\s*[:=]\s*\[)\s*['\"](\*|all|admin|full_access)['\"]|"
                            r"channels:history|groups:history|im:history|mpim:history|chat:write:user|admin\.\w+:write|"
                            r"read:jira-user\s+write:jira-work|manage:jira-configuration)")


def _sql_file(f: SrcFile) -> bool:
    return bool(re.search(r"\bsql\b|SELECT\s", f.text, re.I))


def _in_py_string(f: SrcFile | None, line: int) -> bool:
    """True when `line` of a Python file sits inside a triple-quoted string: guide text or a code sample the server
    returns, not a scope it requests (>= 1.4.0)."""
    if f is None or f.lang != "python":
        return False
    spans = [(f.line_of(m.start()), f.line_of(m.end())) for m in TRIPLE_RE.finditer(f.text)]
    return any(a < line < b for a, b in spans)


def check_primitives(tools: list[Tool], code: list[SrcFile], docs: list[SrcFile], files: dict[str, SrcFile],
                     scope: Scope) -> dict[str, Any]:
    shell, fs, sql = [], [], []
    for t in tools:
        f = files[t.file]
        a, b = t.region
        toks = _tokens(t.name) if t.resolved else set()
        regs = [(f, a, b)] + ([(files.get(getattr(t, "file_dispatch", t.file), f), *t.dispatch)] if t.dispatch else [])
        pkg = scope.of(t.file)

        def hit(pat: re.Pattern[str], kind: str, regs: list[tuple[SrcFile, int, int]] = regs) -> Evidence | None:
            for rf, ra, rb in regs:
                h = first_hit(rf, pat, ra, rb, kind)
                if h:
                    return h
            return None

        def rec(h: Evidence, mit: Evidence | None, t: Tool = t, pkg: str = pkg,
                optional: Evidence | None = None) -> dict[str, Any]:
            out = {"tool": scrub(t.name), **h.to_dict(), "package": scrub(pkg or "."),
                   "mitigated_by": mit.to_dict() if mit else None}
            if optional:
                out["optional_guard_off_by_default"] = optional.to_dict()
            return out

        command_tool = bool(toks & SHELL_NAME_TOKENS) or bool(toks & EXEC_VERBS and toks & EXEC_OBJECTS)
        h = hit(SHELL_RE, "shell / code execution")
        if not h and command_tool:
            h = hit(PROC_RE, "process execution in a command-running tool") or \
                Evidence("command-execution tool (by name; handler outside the registration)", f.rel, t.line,
                         snippet(f.lines[t.line - 1]))
        if h:
            shell.append(rec(h, scope.find(pkg, ALLOWLIST_RE, "command allowlist (same package)")))
        h = hit(FS_OP_RE, "filesystem access")
        if h and first_hit(f, PATH_PARAM_RE, a, min(b, a + 40), "path parameter"):
            remote = Evidence("file call goes to a sandbox or container object, not the host", h.file, h.line,
                              h.match) if SANDBOX_FS_RE.search(h.match) else None
            fs.append(rec(h, remote or scope.find(pkg, CONFINE_RE, "path confinement (same package)")))
        if "sql" in toks or ({"query", "statement"} & toks and toks & {"execute", "exec", "run", "raw"}) or \
                t.name.lower() in ("query", "sql"):
            h = hit(SQL_EXEC_RE, "raw SQL execution")
            if not (h and hit(SQL_PARAM_RE, "sql parameter")):
                h = Evidence("raw SQL tool (by name; handler outside the registration)", f.rel, t.line,
                             snippet(f.lines[t.line - 1])) if "sql" in toks and toks & {
                    "execute", "exec", "run", "query", "raw", "write"} else None
            if h:
                guard = scope.find(pkg, READONLY_SQL_RE, "read-only SQL enforcement (same package)", _sql_file,
                                   _enforcing_line)
                off = scope.find(pkg, SQL_OPTIN_OFF_RE, "read-only mode is opt-in and off by default", None,
                                 _enforcing_line) if guard else None
                sql.append(rec(h, None, optional=guard) if off else rec(h, guard))
                if off:
                    sql[-1]["default_off_evidence"] = off.to_dict()
    scopes = [e for e in scan_lines([x for x in docs + code if not is_test_path(x.rel)], BROAD_SCOPE_RE,
                                    "broad OAuth scope", limit=40)
              if not _in_py_string(files.get(e.file), e.line) and not SCOPE_CONST_RE.match(e.match)][:10]
    open_ = lambda xs: [x for x in xs if not x["mitigated_by"]]  # noqa: E731
    out = {
        "unrestricted_shell": bool(open_(shell)), "shell_exec_tools": shell[:15],
        "unbounded_filesystem": bool(open_(fs)), "filesystem_tools": fs[:15],
        "raw_write_sql": bool(open_(sql)), "raw_sql_tools": sql[:15],
        "broad_oauth_scopes": bool(scopes), "broad_scope_evidence": [e.to_dict() for e in scopes],
        "counts": {"shell_tools": len(shell), "shell_unmitigated": len(open_(shell)), "fs_tools": len(fs),
                   "fs_unmitigated": len(open_(fs)), "sql_tools": len(sql), "sql_unmitigated": len(open_(sql))},
    }
    out["flag_any"] = any(out[k] for k in ("unrestricted_shell", "unbounded_filesystem", "raw_write_sql",
                                           "broad_oauth_scopes"))
    return out


# --------------------------------------------------------------------------- check e: policy hook
PDP_RE = re.compile(r"(open-policy-agent|@open-policy-agent|opa[_\-]client|opa-wasm|/v1/data/|\bOPA_URL\b|"
                    r"\bopa\.eval|\bimport\s+cedarpy|from\s+cedarpy|@cedar-policy|cedar-agent|cedar_policy|"
                    r"cedar-wasm|\bauthzen\b|/access/v1/evaluation|\bcasbin\b|\bopenfga\b|@openfga|authzed|"
                    r"spicedb|\bcerbos\b|permitio|permit\.io|from\s+oso\s+import|\boso-cloud\b|\btopaz\b|"
                    r"\baserto\b|ory/keto)", re.I)
HOOK_RE = re.compile(r"(def\s+on_call_tool\b|onCallTool\s*[(:=]|\bbeforeToolCall\w*\s*[(:=]|def\s+before_tool_call|"
                     r"def\s+pre_tool_call|\bpreToolCall\s*[(:=]|authorization_hook|authorizationHook|"
                     r"ToolAuthorizer|tool_authorizer|def\s+authorize_tool_call|authorizeToolCall\s*[(:=]|"
                     r"func\s+\w*(Authorize|Policy)\w*Tool\w*\(|ToolHandlerMiddleware)")
HOOK_DENY_RE = re.compile(r"(\bdeny|denying|\bforbid|not allowed|not permitted|\bpolicy\b|\bpolicies\b|"
                          r"allowed_tools|allowedTools|blocked_tools|blockedTools|disabled_tools|is_tool_allowed|"
                          r"isToolAllowed|PermissionDenied|insufficient_scope)", re.I)


def check_policy_hook(code: list[SrcFile], tools: list[Tool], scope: Scope) -> dict[str, Any]:
    code = [f for f in code if not is_test_path(f.rel)]
    pdp = scan_lines(code, PDP_RE, "external PDP integration", limit=20)
    hook: list[Evidence] = []
    other_hooks: list[Evidence] = []
    by_rel = {f.rel: f for f in code}
    for h in scan_lines(code, HOOK_RE, "pre-execution tool-call hook", limit=40):
        deny = first_hit(by_rel[h.file], HOOK_DENY_RE, h.line, h.line + 40, "authorization decision inside the hook")
        if deny:
            hook += [Evidence("pre-execution tool-call hook with an authorization decision", h.file, h.line, h.match),
                     deny]
        else:
            other_hooks.append(h)
    covering = {scope.of(e.file) for e in pdp + hook}
    tool_pkgs = Counter(scope.of(t.file) for t in tools)
    covered = sum(n for p, n in tool_pkgs.items() if p in covering)
    present = covered > 0 if tools else bool(pdp or hook)
    return {"pdp_integration": bool(pdp), "policy_hook": bool(hook), "present": present,
            "tools_covered": covered, "tools_total": len(tools),
            "partial": bool(tools) and 0 < covered < len(tools),
            "flag_absent": not present,
            "uncovered_packages": sorted(scrub(p or ".") for p in tool_pkgs if p not in covering)[:20],
            "evidence": [{**e.to_dict(), "package": scrub(scope.of(e.file) or ".")} for e in pdp[:5] + hook[:6]],
            "non_authorization_hooks": [e.to_dict() for e in other_hooks[:5]]}


# --------------------------------------------------------------------------- per-entry scan
def _leg_stats(tools: list[Tool], attr: str) -> dict[str, Any]:
    legs_of = {id(t): getattr(t, attr) for t in tools}
    first = {leg: next((t for t in tools if leg in legs_of[id(t)]), None) for leg in "PUE"}
    present = [leg for leg in "PUE" if first[leg]]
    return {
        "legs_present": present,
        "leg_count": len(present),
        "trifecta": len(present) == 3,
        "two_leg_only": len(present) == 2,
        "two_leg_combinations": [c for c in ("P+U", "P+E", "U+E") if set(c.split("+")) <= set(present)],
        "single_tool_trifecta": [scrub(t.name) for t in tools if len(legs_of[id(t)]) == 3][:20],
        "leg_tool_counts": {leg: sum(leg in legs_of[id(t)] for t in tools) for leg in "PUE"},
        "leg_evidence": {leg: ({"tool": scrub(t.name), **legs_of[id(t)][leg].to_dict()} if t else None)
                         for leg, t in first.items()},
    }


def scan_entry(entry: dict[str, Any], root: Path) -> dict[str, Any]:
    code, docs = iter_files(root, entry.get("subpath"))
    files = {f.rel: f for f in code}
    scope = Scope(code, package_dirs(root, entry.get("subpath")), entry.get("subpath") or "")
    transport, transport_ev = detect_transport(code)
    if entry.get("transport") and entry["transport"] != transport:
        transport = entry["transport"]  # corpus.json is the pinned record
    tools = extract_tools(code)
    for t in tools:
        classify_tool(t, files[t.file], files)
    gated = [t for t in tools if t.gate]
    strict, broad = _leg_stats(tools, "legs"), _leg_stats(tools, "legs_broad")
    tool_filter = scan_lines([f for f in code if not is_test_path(f.rel)], TOOL_FILTER_RE,
                             "operator tool filtering / read-only mode", limit=3)
    a = {
        "tools_extracted": len(tools),
        "unresolved_tool_names": sum(not t.resolved for t in tools),
        "strict": strict,
        "broad": broad,
        "heuristic_only_legs": [leg for leg in broad["legs_present"] if leg not in strict["legs_present"]],
        "tools_with_name_only_legs": sum(len(t.legs_broad) > len(t.legs) for t in tools),
        "tools_with_per_tool_gate": len(gated),
        "operator_tool_filtering": [e.to_dict() for e in tool_filter],
        "flag_trifecta_ungated": strict["trifecta"] and not gated,
        "flag_two_leg_ungated": strict["leg_count"] >= 2 and not gated,
        "broad_flag_trifecta_ungated": broad["trifecta"] and not gated,
        "broad_flag_two_leg_ungated": broad["leg_count"] >= 2 and not gated,
    }
    b = check_credentials([f for f in code if not is_nonprod(f.rel)], docs)  # >= 1.5.0: not tests, scripts, installers
    c = check_remote_auth(transport, code, tools)
    d = check_primitives(tools, code, docs, files, scope)
    e = check_policy_hook(code, tools, scope)
    flags = []
    if not tools:
        flags.append("tool_extraction_failed")
    if a["flag_trifecta_ungated"]:
        flags.append("a:trifecta_ungated")
    elif a["flag_two_leg_ungated"]:
        flags.append("a:two_leg_ungated")
    if b["flag_static_without_short_lived"]:
        flags.append("b:static_credential_no_short_lived")
    if c.get("applicable"):
        for k in ("unauthenticated", "all_or_nothing", "missing_aud", "missing_exp"):
            if c[f"flag_{k}"]:
                flags.append(f"c:{k}")
    for k in ("unrestricted_shell", "unbounded_filesystem", "raw_write_sql", "broad_oauth_scopes"):
        if d[k]:
            flags.append(f"d:{k}")
    if e["flag_absent"]:
        flags.append("e:no_policy_hook")
    elif e["partial"]:
        flags.append("e:partial_policy_hook")
    return {
        "id": entry["id"], "repo": entry["repo"], "subpath": entry.get("subpath"), "stars": entry["stars"],
        "language": entry["language"], "commit_sha": entry["commit_sha"], "transport": transport,
        "files_scanned": len(code), "doc_files_scanned": len(docs),
        "packages": [scrub(p or ".") for p in scope.pkgs][:50],
        "transport_evidence": {k: [x.to_dict() for x in v] for k, v in transport_ev.items()},
        "tools": [{"name": scrub(t.name), "file": scrub(t.file), "line": t.line, "pattern": t.pattern,
                   "resolved": t.resolved, "package": scrub(scope.of(t.file) or "."),
                   "legs": {k: v.to_dict() for k, v in t.legs.items()},
                   "name_only_legs": {k: v.to_dict() for k, v in t.legs_broad.items() if k not in t.legs},
                   "guard_profile": {"reads_private": t.profile.reads_private,
                                     "ingests_untrusted": t.profile.ingests_untrusted,
                                     "egress_or_mutation": "E" in t.legs},
                   "per_tool_gate": t.gate.to_dict() if t.gate else None} for t in tools],
        "checks": {"a_trifecta": a, "b_static_credentials": b, "c_remote_auth": c, "d_unbounded_primitives": d,
                   "e_policy_hook": e},
        "flags": flags,
    }


# --------------------------------------------------------------------------- aggregation + output
def pct(n: int, d: int) -> float | None:
    return round(100.0 * n / d, 1) if d else None


def aggregate(rows: list[dict[str, Any]]) -> dict[str, Any]:
    ok = [r for r in rows if "error" not in r]
    with_tools = [r for r in ok if r["checks"]["a_trifecta"]["tools_extracted"] > 0]
    remote = [r for r in ok if r["checks"]["c_remote_auth"].get("applicable")]

    def count(rs: list[dict[str, Any]], fn: Any) -> dict[str, Any]:
        n = sum(1 for r in rs if fn(r))
        return {"n": n, "of": len(rs), "pct": pct(n, len(rs))}

    A = lambda r: r["checks"]["a_trifecta"]  # noqa: E731
    B = lambda r: r["checks"]["b_static_credentials"]  # noqa: E731
    C = lambda r: r["checks"]["c_remote_auth"]  # noqa: E731
    D = lambda r: r["checks"]["d_unbounded_primitives"]  # noqa: E731
    E = lambda r: r["checks"]["e_policy_hook"]  # noqa: E731

    def legs(kind: str) -> dict[str, Any]:
        S = lambda r: A(r)[kind]  # noqa: E731
        pre = "" if kind == "strict" else "broad_"
        return {
            "three_legs": count(with_tools, lambda r: S(r)["trifecta"]),
            "exactly_two_legs": count(with_tools, lambda r: S(r)["two_leg_only"]),
            "two_or_more_legs": count(with_tools, lambda r: S(r)["leg_count"] >= 2),
            "combo_P+U": count(with_tools, lambda r: "P+U" in S(r)["two_leg_combinations"]),
            "combo_P+E": count(with_tools, lambda r: "P+E" in S(r)["two_leg_combinations"]),
            "combo_U+E": count(with_tools, lambda r: "U+E" in S(r)["two_leg_combinations"]),
            "single_tool_trifecta": count(with_tools, lambda r: bool(S(r)["single_tool_trifecta"])),
            "flag_trifecta_ungated": count(with_tools, lambda r: A(r)[f"{pre}flag_trifecta_ungated"]),
            "flag_two_or_more_legs_ungated": count(with_tools, lambda r: A(r)[f"{pre}flag_two_leg_ungated"]),
        }

    return {
        "entries_in_corpus": len(rows),
        "entries_scanned": len(ok),
        "scan_errors": [{"id": r["id"], "error": r["error"]} for r in rows if "error" in r],
        "tool_extraction": {"succeeded": len(with_tools), "failed": [r["id"] for r in ok if r not in with_tools],
                            "tools_total": sum(A(r)["tools_extracted"] for r in ok)},
        "transport": dict(sorted(Counter(r["transport"] for r in ok).items())),
        "a_trifecta_strict": {
            "denominator": "entries with >=1 extracted tool",
            "basis": "legs backed by code, description text, or a tool name corroborated by a parameter or import",
            **legs("strict"),
            "any_per_tool_gate": count(with_tools, lambda r: A(r)["tools_with_per_tool_gate"] > 0),
            "operator_tool_filtering": count(with_tools, lambda r: bool(A(r)["operator_tool_filtering"])),
        },
        "a_trifecta_broad": {
            "denominator": "entries with >=1 extracted tool",
            "basis": "strict legs plus legs from tool-name vocabulary alone (heuristic)",
            **legs("broad"),
            "entries_with_heuristic_only_legs": count(with_tools, lambda r: bool(A(r)["heuristic_only_legs"])),
        },
        "b_static_credentials": {
            "denominator": "entries scanned",
            "static_credential": count(ok, lambda r: B(r)["static_credential"]),
            "short_lived_exchange_or_ttl": count(ok, lambda r: B(r)["short_lived_exchange_or_ttl"]),
            "flag_static_without_short_lived": count(ok, lambda r: B(r)["flag_static_without_short_lived"]),
            "personal_access_token": count(ok, lambda r: "personal_access_token" in B(r)["credential_kinds"]),
            "service_account_file": count(ok, lambda r: "service_account_file" in B(r)["credential_kinds"]),
            "hardcoded_vendor_secret_literal": count(ok, lambda r: B(r)["hardcoded_literals"] > 0),
        },
        "c_remote_auth": {
            "denominator": "entries with an HTTP/SSE/Streamable-HTTP transport",
            "remote_entries": len(remote),
            "auth_present": count(remote, lambda r: C(r)["auth_present"]),
            "flag_unauthenticated": count(remote, lambda r: C(r)["flag_unauthenticated"]),
            "aud_validated": count(remote, lambda r: C(r)["aud_validated"]),
            "exp_validated": count(remote, lambda r: C(r)["exp_validated"]),
            "per_tool_scope": count(remote, lambda r: C(r)["per_tool_scope"]),
            "flag_all_or_nothing": count(remote, lambda r: C(r)["flag_all_or_nothing"]),
            "flag_missing_aud": count(remote, lambda r: C(r)["flag_missing_aud"]),
            "flag_missing_exp": count(remote, lambda r: C(r)["flag_missing_exp"]),
        },
        "d_unbounded_primitives": {
            "denominator": "entries scanned",
            "any": count(ok, lambda r: D(r)["flag_any"]),
            "shell_or_code_exec_tool_present": count(ok, lambda r: D(r)["counts"]["shell_tools"] > 0),
            "unrestricted_shell": count(ok, lambda r: D(r)["unrestricted_shell"]),
            "filesystem_path_tool_present": count(ok, lambda r: D(r)["counts"]["fs_tools"] > 0),
            "unbounded_filesystem": count(ok, lambda r: D(r)["unbounded_filesystem"]),
            "raw_sql_tool_present": count(ok, lambda r: D(r)["counts"]["sql_tools"] > 0),
            "raw_write_sql": count(ok, lambda r: D(r)["raw_write_sql"]),
            "broad_oauth_scopes": count(ok, lambda r: D(r)["broad_oauth_scopes"]),
        },
        "e_policy_hook": {
            "denominator": "entries scanned",
            "present": count(ok, lambda r: E(r)["present"]),
            "partial_coverage": count(ok, lambda r: E(r)["partial"]),
            "pdp_integration": count(ok, lambda r: E(r)["pdp_integration"]),
            "policy_hook": count(ok, lambda r: E(r)["policy_hook"]),
            "flag_absent": count(ok, lambda r: E(r)["flag_absent"]),
        },
    }


def _locs(xs: list[dict[str, Any]], n: int = 3) -> list[str]:
    return [f"{x['file']}:{x['line']}" for x in xs if x][:n]


def server_summary(r: dict[str, Any]) -> dict[str, Any]:
    """Compact per-server record for results-summary.json (the full record is in .cache/results-full.json)."""
    if "error" in r:
        return {k: r.get(k) for k in ("id", "repo", "subpath", "stars", "commit_sha", "error")}
    a, b, c, d, e = (r["checks"][k] for k in ("a_trifecta", "b_static_credentials", "c_remote_auth",
                                              "d_unbounded_primitives", "e_policy_hook"))
    ev_: dict[str, list[str]] = {}
    for fl in r["flags"]:
        if fl.startswith("a:"):
            ev_[fl] = _locs(list(a["strict"]["leg_evidence"].values()))
        elif fl.startswith("b:"):
            ev_[fl] = _locs(b["evidence"])
        elif fl == "c:unauthenticated":
            ev_[fl] = _locs([x for v in r["transport_evidence"].values() for x in v])
        elif fl.startswith("c:"):
            ev_[fl] = _locs(c["evidence"]["auth"])
        elif fl == "d:unrestricted_shell":
            ev_[fl] = _locs([x for x in d["shell_exec_tools"] if not x["mitigated_by"]])
        elif fl == "d:unbounded_filesystem":
            ev_[fl] = _locs([x for x in d["filesystem_tools"] if not x["mitigated_by"]])
        elif fl == "d:raw_write_sql":
            ev_[fl] = _locs([x for x in d["raw_sql_tools"] if not x["mitigated_by"]])
        elif fl == "d:broad_oauth_scopes":
            ev_[fl] = _locs(d["broad_scope_evidence"])
        elif fl == "e:partial_policy_hook":
            ev_[fl] = _locs(e["evidence"])
    return {
        "id": r["id"], "repo": r["repo"], "subpath": r["subpath"], "stars": r["stars"], "language": r["language"],
        "transport": r["transport"], "commit_sha": r["commit_sha"], "tools_extracted": a["tools_extracted"],
        "legs_strict": "+".join(a["strict"]["legs_present"]), "legs_broad": "+".join(a["broad"]["legs_present"]),
        "heuristic_only_legs": "+".join(a["heuristic_only_legs"]),
        "per_tool_gate_tools": a["tools_with_per_tool_gate"],
        "remote_auth": None if not c.get("applicable") else {
            k: c[k] for k in ("auth_present", "aud_validated", "exp_validated", "exp_basis", "per_tool_scope")},
        "unmitigated": {k: d["counts"][k] for k in ("shell_unmitigated", "fs_unmitigated", "sql_unmitigated")},
        "policy_hook_coverage": f"{e['tools_covered']}/{e['tools_total']}",
        "flags": r["flags"], "evidence": ev_, "control_evidence": _controls(r),
    }


def _controls(r: dict[str, Any]) -> dict[str, str]:
    """First file:line behind each control that is present (positive findings), for citation."""
    a, c, d, e = (r["checks"][k] for k in ("a_trifecta", "c_remote_auth", "d_unbounded_primitives", "e_policy_hook"))
    out: dict[str, str] = {}

    def put(key: str, x: dict[str, Any] | None) -> None:
        if x:
            out[key] = f"{x['file']}:{x['line']}"

    put("per_tool_gate", next((t["per_tool_gate"] for t in r["tools"] if t["per_tool_gate"]), None))
    if c.get("applicable"):
        for k in ("aud", "exp", "scope"):
            put({"scope": "per_tool_scope"}.get(k, k), (c["evidence"][k] or [None])[0])
    if e["present"]:
        put("policy_hook", e["evidence"][0] if e["evidence"] else None)
    for key, label in (("shell_exec_tools", "shell_allowlist"), ("filesystem_tools", "path_confinement"),
                       ("raw_sql_tools", "sql_read_only_enforced")):
        put(label, next((x["mitigated_by"] for x in d[key] if x["mitigated_by"]), None))
    opt = next((x for x in d["raw_sql_tools"] if x.get("optional_guard_off_by_default")), None)
    if opt:
        put("sql_guard_opt_in", opt["optional_guard_off_by_default"])
        put("sql_guard_default_off", opt["default_off_evidence"])
    return out


CSV_COLS = ["id", "repo", "subpath", "stars", "language", "transport", "commit_sha", "tools_extracted",
            "legs_strict", "trifecta_strict", "legs_broad", "trifecta_broad", "heuristic_only_legs",
            "per_tool_gate_tools", "flag_trifecta_ungated", "static_credential", "short_lived",
            "flag_static_credential", "remote", "auth_present", "aud", "exp", "per_tool_scope", "unrestricted_shell",
            "unbounded_filesystem", "raw_write_sql", "broad_oauth_scopes", "policy_hook_present",
            "policy_hook_coverage", "flags"]


def csv_text(rows: list[dict[str, Any]]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(CSV_COLS)
    for r in rows:
        if "error" in r:
            w.writerow([r["id"], r["repo"], r.get("subpath") or "", r["stars"], "", "", r["commit_sha"]] +
                       [""] * (len(CSV_COLS) - 8) + [f"error: {r['error']}"])
            continue
        a, b, c, d, e = (r["checks"][k] for k in ("a_trifecta", "b_static_credentials", "c_remote_auth",
                                                  "d_unbounded_primitives", "e_policy_hook"))
        w.writerow([r["id"], r["repo"], r["subpath"] or "", r["stars"], r["language"], r["transport"],
                    r["commit_sha"], a["tools_extracted"], "+".join(a["strict"]["legs_present"]),
                    a["strict"]["trifecta"], "+".join(a["broad"]["legs_present"]), a["broad"]["trifecta"],
                    "+".join(a["heuristic_only_legs"]), a["tools_with_per_tool_gate"], a["flag_trifecta_ungated"],
                    b["static_credential"], b["short_lived_exchange_or_ttl"], b["flag_static_without_short_lived"],
                    c.get("applicable", False), c.get("auth_present", ""), c.get("aud_validated", ""),
                    c.get("exp_validated", ""), c.get("per_tool_scope", ""), d["unrestricted_shell"],
                    d["unbounded_filesystem"], d["raw_write_sql"], d["broad_oauth_scopes"], e["present"],
                    f"{e['tools_covered']}/{e['tools_total']}", ";".join(r["flags"])])
    return buf.getvalue()


def _md(text: str) -> str:
    """Safe inside a markdown table cell and inline code."""
    return text.replace("|", "\\|").replace("`", "'")


def _link(r: dict[str, Any], file: str, line: int) -> str:
    if "[client]" in file:
        return f"`{file}:{line}`"
    return f"[`{file}:{line}`](https://github.com/{r['repo']}/blob/{r['commit_sha']}/{file}#L{line})"


def _entry_md(r: dict[str, Any], title: str) -> list[str]:
    a, b, c, d, e = (r["checks"][k] for k in ("a_trifecta", "b_static_credentials", "c_remote_auth",
                                              "d_unbounded_primitives", "e_policy_hook"))
    L = [title, "",
         f"- stars {r['stars']:,} | {r['language']} | transport **{r['transport']}** | commit "
         f"`{r['commit_sha'][:12]}` | {r['files_scanned']} code files scanned | packages: {len(r['packages'])}",
         f"- legs strict **{'+'.join(a['strict']['legs_present']) or '-'}**, broad "
         f"{'+'.join(a['broad']['legs_present']) or '-'}"
         + (f" (name-only: {'+'.join(a['heuristic_only_legs'])})" if a["heuristic_only_legs"] else ""),
         f"- flags: {', '.join(f'`{x}`' for x in r['flags']) or 'none'}", ""]
    if r["tools"]:
        L += [f"### Tools extracted ({len(r['tools'])})", "",
              "| tool | defined at | pattern | P | U | E | gate |", "|---|---|---|---|---|---|---|"]
        for t in r["tools"]:
            cells = []
            for leg in "PUE":
                x = t["legs"].get(leg)
                y = t["name_only_legs"].get(leg)
                if x:
                    cells.append(f"{x['kind']} @ {_link(r, x['file'], x['line'])}")
                elif y:
                    cells.append("_name only (not counted)_")
                else:
                    cells.append("")
            gate = _link(r, t["per_tool_gate"]["file"], t["per_tool_gate"]["line"]) if t["per_tool_gate"] else ""
            nm = t["name"] + ("" if t["resolved"] else " (unresolved identifier)")
            L.append(f"| `{_md(nm)}` | {_link(r, t['file'], t['line'])} | {t['pattern']} | " +
                     " | ".join(cells) + f" | {gate} |")
        L.append("")
    else:
        L += ["**Tool extraction failed**: no registration pattern matched. Counted in no check-a numerator.", ""]
    L += ["### Flag evidence", "", "| check | finding | evidence | TP/FP |", "|---|---|---|---|"]
    for leg, x in a["strict"]["leg_evidence"].items():
        if x:
            L.append(f"| a | leg {leg} via `{_md(x['tool'])}` ({x['kind']}) | {_link(r, x['file'], x['line'])}: "
                     f"`{_md(x['match'])}` | |")
    L.append(f"| a | strict legs {'+'.join(a['strict']['legs_present']) or '-'}; tools with a per-tool gate: "
             f"{a['tools_with_per_tool_gate']}; tools with name-only legs: {a['tools_with_name_only_legs']}; "
             f"single-tool trifecta: {', '.join(a['strict']['single_tool_trifecta'][:6]) or 'none'} | | |")
    for x in a["operator_tool_filtering"][:2]:
        L.append(f"| a | operator tool filtering (not a gate) | {_link(r, x['file'], x['line'])}: "
                 f"`{_md(x['match'])}` | |")
    for x in b["evidence"][:6]:
        L.append(f"| b | {x['kind']} | {_link(r, x['file'], x['line'])}: `{_md(x['match'])}` | |")
    for x in b["short_lived_evidence"][:2]:
        L.append(f"| b | mitigation: {x['kind']} | {_link(r, x['file'], x['line'])}: `{_md(x['match'])}` | |")
    if c.get("applicable"):
        L.append(f"| c | auth={c['auth_present']} aud={c['aud_validated']} exp={c['exp_validated']}"
                 f"{' (' + c['exp_basis'] + ')' if c['exp_basis'] else ''} per-tool-scope={c['per_tool_scope']}"
                 " | | |")
        for k in ("auth", "aud", "exp", "scope"):
            for x in c["evidence"][k][:2]:
                L.append(f"| c | {k}: {x['kind']} | {_link(r, x['file'], x['line'])}: `{_md(x['match'])}` | |")
    else:
        L.append("| c | not applicable (no remote transport detected) | | |")
    for key, label in (("shell_exec_tools", "shell/exec"), ("filesystem_tools", "filesystem"),
                       ("raw_sql_tools", "raw SQL")):
        for x in d[key][:4]:
            m = x["mitigated_by"]
            o = x.get("optional_guard_off_by_default")
            if m:
                mit = f"; mitigated in package `{x['package']}` by {_link(r, m['file'], m['line'])}"
            elif o:
                off = x["default_off_evidence"]
                mit = (f"; guard at {_link(r, o['file'], o['line'])} is opt-in, off by default "
                       f"({_link(r, off['file'], off['line'])})")
            else:
                mit = f"; no enforced mitigation in package `{x['package']}`"
            L.append(f"| d | {label} in `{_md(x['tool'])}`{mit} | {_link(r, x['file'], x['line'])}: "
                     f"`{_md(x['match'])}` | |")
    for x in d["broad_scope_evidence"][:4]:
        L.append(f"| d | broad OAuth scope | {_link(r, x['file'], x['line'])}: `{_md(x['match'])}` | |")
    if e["evidence"]:
        for x in e["evidence"][:3]:
            L.append(f"| e | {x['kind']} (package `{x['package']}`) | {_link(r, x['file'], x['line'])}: "
                     f"`{_md(x['match'])}` | |")
        L.append(f"| e | covers {e['tools_covered']}/{e['tools_total']} tools | | |")
    else:
        L.append("| e | no PDP integration or pre-execution authorization hook found | | |")
    L.append("")
    return L


def spotcheck_md(rows: list[dict[str, Any]], agg: dict[str, Any], corpus: dict[str, Any], top: int,
                 reference: list[str]) -> str:
    ok = [r for r in rows if "error" not in r]
    ref_repo = "modelcontextprotocol/servers"
    distinct = sorted((r for r in ok if r["repo"] != ref_repo), key=lambda r: (-r["stars"], r["repo"]))[:top]
    refs = [r for name in reference for r in ok if r["id"] == f"{ref_repo}#{name}"]
    L = ["# MCP top-100 audit: false-positive spot check", "",
         f"Corpus pinned {corpus['pinned_at']}; scanner {SCANNER_VERSION}. Static analysis only: nothing from the "
         "repositories was executed. Every flag below links to the exact line it was derived from at the pinned "
         "commit. Use this file to mark false positives before any number is quoted.", "",
         "Legs: **P** private data read, **U** untrusted external input, **E** external egress / state mutation. "
         "A leg counts (strict) only when backed by code in the tool's registration/handler region, by tool or "
         "parameter description text, or by the tool name corroborated by a parameter or an import. Legs from the "
         "tool name alone are shown as *name only (not counted)* and feed only the broad numbers. *gate* = a "
         "per-tool authorization check in the tool's region. Check d mitigations count only inside the package "
         "that defines the tool; test directories are never scanned.", "",
         "Reviewer columns: mark each flag `TP` (true positive), `FP` (false positive) or `?`.", "",
         f"## Part 1: top {len(distinct)} distinct repositories by stars", "",
         f"The reference monorepo `{ref_repo}` is reviewed separately in part 2.", ""]
    for n, r in enumerate(distinct, 1):
        L += _entry_md(r, f"### 1.{n} {r['repo']}")
    L += [f"## Part 2: official reference servers ({ref_repo})", "",
          "These share the monorepo's star count; the three below are fixed in curation.json "
          "(`spotcheck_reference_servers`).", ""]
    for n, r in enumerate(refs, 1):
        L += _entry_md(r, f"### 2.{n} {r['id'].split('#')[1]} ({r['subpath']})")
    failed = [r for r in ok if not r["tools"]]
    L += ["## Entries where static tool extraction failed", "",
          "These are counted in checks b-e but excluded from every check-a denominator.", ""]
    if failed:
        L += ["| entry | stars | language | code files | transport |", "|---|---|---|---|---|"]
        for r in sorted(failed, key=lambda r: (-r["stars"], r["id"])):
            L.append(f"| {r['repo']}{' / ' + r['subpath'] if r['subpath'] else ''} | {r['stars']:,} | "
                     f"{r['language']} | {r['files_scanned']} | {r['transport']} |")
    else:
        L.append("None.")
    unresolved = [(r, t) for r in ok for t in r["tools"] if not t["resolved"]]
    if unresolved:
        L += ["", "## Tool names that could not be resolved to a string literal", "",
              "Registered through an identifier the scanner could not resolve; kept with the identifier as name.", ""]
        by: Counter[str] = Counter(r["id"] for r, _ in unresolved)
        for rid, n in sorted(by.items(), key=lambda x: (-x[1], x[0])):
            L.append(f"- {rid}: {n}")
    if agg["scan_errors"]:
        L += ["", "## Scan errors", ""] + [f"- {x['id']}: {x['error']}" for x in agg["scan_errors"]]
    return scrub("\n".join(L)) + "\n"


def run(corpus: dict[str, Any], offline: bool, workers: int, only: str | None) -> list[dict[str, Any]]:
    entries = [e for e in corpus["entries"] if not only or only in (e["id"], e["repo"])]
    pins = sorted({(e["repo"], e["commit_sha"]) for e in entries})
    errors: dict[tuple[str, str], str] = {}

    def fetch(p: tuple[str, str]) -> None:
        try:
            ensure_clone(*p, offline=offline)
        except Exception as exc:  # noqa: BLE001 - recorded per entry
            errors[p] = f"{type(exc).__name__}: {str(exc)[:200]}"

    with ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(fetch, pins))
    rows = []
    for e in entries:
        key = (e["repo"], e["commit_sha"])
        if key in errors:
            rows.append({**{k: e.get(k) for k in ("id", "repo", "subpath", "stars", "commit_sha")},
                         "error": errors[key]})
            continue
        rows.append(scan_entry(e, cache_dir(*key)))
        print(f"  {e['id']:<55} tools={len(rows[-1]['tools']):>4}  {' '.join(rows[-1]['flags'])}", file=sys.stderr)
    return rows


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--corpus", default=str(HERE / "corpus.json"))
    ap.add_argument("--offline", action="store_true", help="use only what is already in .cache/")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--only", help="scan one entry id or repo and print its result (writes nothing)")
    ap.add_argument("--top", type=int, default=15, help="distinct repositories in audit-spotcheck.md")
    ap.add_argument("--out-dir", default=None,
                    help="write every output (including results-full.json) here instead of over the locked, "
                         "committed results in this directory; used for candidate scanner versions")
    args = ap.parse_args(argv)
    corpus = load_corpus(Path(args.corpus))
    curation = json.loads((HERE / "curation.json").read_text(encoding="utf-8"))
    rows = run(corpus, args.offline, args.workers, args.only)
    if args.only:
        print(json.dumps(rows, indent=2))
        return 0
    agg = aggregate(rows)
    head = {"study": "State of MCP Security (2026): static deterministic audit of top open-source MCP servers",
            "scanner_version": SCANNER_VERSION, "corpus_pinned_at": corpus["pinned_at"],
            "method": "static analysis of pinned commits; no repository code executed; no external API calls",
            "aggregate": agg}
    out = Path(args.out_dir).resolve() if args.out_dir else HERE
    full = out / "results-full.json" if args.out_dir else CACHE / "results-full.json"
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(
        scrub(json.dumps({**head, "servers": rows}, indent=2, ensure_ascii=False)) + "\n", encoding="utf-8")
    summary = {**head, "full_results": ".cache/results-full.json (gitignored; regenerate with run_benchmark.py)",
               "servers": [server_summary(r) for r in rows]}
    (out / "results-summary.json").write_text(
        scrub(json.dumps(summary, indent=1, ensure_ascii=False)) + "\n", encoding="utf-8")
    (out / "results.csv").write_text(scrub(csv_text(rows)), encoding="utf-8")
    (out / "audit-spotcheck.md").write_text(
        spotcheck_md(rows, agg, corpus, args.top, curation.get("spotcheck_reference_servers", [])), encoding="utf-8")
    print(json.dumps({k: v for k, v in agg.items() if k not in ("scan_errors",)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
