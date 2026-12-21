"""Claude Code `PreToolUse` hook export: a deterministic local block for the trifectas `raivana scan` finds.

The exported hook is one self-contained Python file (standard library only, so it does not need raivana at run time)
with the decision table compiled in. For each governed tool call it:

1. looks up the tool's legs (`mcp__<server>__<tool>` -> P / U / E, from the capability manifests),
2. reads this session's taint (which legs earlier allowed calls brought in) from a small state file,
3. **denies** a call that can send data out (E) when the session already holds both private data (P) and untrusted
   input (U) from earlier allowed calls (a call that itself reads private data counts its own P); otherwise allows
   it and records the taint. This is the AuthZEN PDP's rule, plus the call's own private read.

Fail-closed by construction:

* deny = exit code 2 with the reason on stderr (or, with `--decision-format json`, exit 0 and
  `hookSpecificOutput.permissionDecision: "deny"`);
* any internal error (bad input, unreadable state, a bug) also exits 2: the hook never allows by accident;
* the settings entry sets `"onFailure": "block"` so a timeout, a crash or a missing interpreter blocks the call
  too (Claude Code 2.1.295 or later; older versions ignore the key and fail open on those errors, which
  `raivana doctor --claude-code` reports).

The decision log (JSONL next to the state files) records the tool name, legs, decision and rule, never the tool's
arguments, and chains each line to the previous one with SHA-256 so edits after the fact are visible.
"""

from __future__ import annotations

import datetime as _dt
import json
import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any

from .manifests import builtin_manifests

HOOK_FILE = "raivana_pretooluse_hook.py"
HOOK_MARK = "raivana_pretooluse_hook"
MIN_ONFAILURE_VERSION = (2, 1, 295)
BUILTIN_TOOLS = {"Read": ["P"], "Grep": ["P"], "Glob": ["P"], "NotebookRead": ["P"], "WebFetch": ["U", "E"],
                 "WebSearch": ["U"]}

CAVEATS = """\
Trust domain and limits (read before relying on this hook)
- The hook runs on this machine, as you, inside Claude Code. Anyone who can edit your Claude Code settings can
  remove it, or turn every hook off with "disableAllHooks": true. So can an agent with a shell or file-write tool.
  For an organization, deploy it through managed settings and set allowManagedHooksOnly.
- It governs only the tools its matcher names: the MCP servers in the findings it was exported for. A server added
  later, or renamed, is not covered until you export again.
- Session taint lives in a state file in your temp directory. An agent that can write files there can reset it.
- It sees tool calls, not what a server does inside a call. A single tool that reads, ingests and sends in one call
  is denied only once the session is already tainted.
- Fail-closed needs Claude Code 2.1.295 or later for "onFailure": "block". Older versions let a hook that times out
  or crashes allow the call. Run: raivana doctor --claude-code
- Built-in tools (Read, WebFetch, ...) feed the taint only when exported with --include-builtins. Bash is never
  modelled: a shell can do anything.
"""

# The hook program. `__TABLE__`, `__FORMAT__` and `__BUILTINS__` are replaced at export time; nothing else varies.
HOOK_TEMPLATE = r'''#!/usr/bin/env python3
"""raivana PreToolUse hook (generated; do not edit, re-export instead).

Denies an egress tool call once the session holds private data and untrusted input. Fail-closed: deny or any
internal error exits 2. Standard library only. Findings: __FINDINGS__
"""
import datetime
import hashlib
import json
import os
import sys
import tempfile

TABLE = __TABLE__
DECISION_FORMAT = __FORMAT__
BUILTINS = __BUILTINS__
STATE_DIR = os.environ.get("RAIVANA_HOOK_STATE_DIR") or os.path.join(tempfile.gettempdir(), "raivana-hook")


def legs_for(tool):
    if tool.startswith("mcp__"):
        rest = tool[5:]
        for server in sorted(TABLE, key=len, reverse=True):
            if rest.startswith(server + "__"):
                spec = TABLE[server]
                return spec["tools"].get(rest[len(server) + 2:], spec["default"]), spec["finding"]
        return None, None
    if tool in BUILTINS:
        return BUILTINS[tool], "builtin"
    return None, None


def log(entry):
    path = os.path.join(STATE_DIR, "decisions.jsonl")
    prev = "0" * 64
    if os.path.exists(path):
        with open(path, "rb") as fh:
            lines = fh.read().splitlines()
        if lines:
            prev = json.loads(lines[-1]).get("hash", prev)
    entry["prev"] = prev
    entry["hash"] = hashlib.sha256((prev + json.dumps(entry, sort_keys=True)).encode()).hexdigest()
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, sort_keys=True) + "\n")


def main():
    data = json.loads(sys.stdin.read())
__RESOLVE__    tool = data["tool_name"]
    if not isinstance(tool, str):
        raise ValueError("tool_name is not a string")
    legs, finding = legs_for(tool)
    if legs is None:
        return 0  # not a tool this hook governs
    os.makedirs(STATE_DIR, mode=0o700, exist_ok=True)
    sid = hashlib.sha256(str(data.get("session_id") or "no-session").encode()).hexdigest()[:16]
    state_path = os.path.join(STATE_DIR, sid + ".json")
    state = {"P": [], "U": []}
    if os.path.exists(state_path):
        with open(state_path, encoding="utf-8") as fh:
            state = json.load(fh)
    # what the session held before this call, plus this call's own private read; this call's untrusted input
    # arrives in its response, after the egress decision, so it cannot have steered this call
    held = {k for k in ("P", "U") if state.get(k)} | (set(legs) & {"P"})
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    entry = {"ts": now, "session": sid, "tool": tool, "legs": sorted(legs), "finding": finding}
    if "E" in legs and {"P", "U"} <= held:
        src_p = (state.get("P") or [tool])[0]
        src_u = (state.get("U") or [tool])[0]
        reason = ("Blocked by raivana (" + str(finding) + "): this session already holds private data (from "
                  + src_p + ") and untrusted input (from " + src_u + "), and " + tool + " can send data out. "
                  "Policy: no egress once a session holds both (lethal trifecta). Start a new session for this "
                  "step, or ask the user to change the policy.")
        log(dict(entry, decision="deny", rule="no-egress-after-private-and-untrusted"))
        if DECISION_FORMAT == "json":
            sys.stdout.write(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                                                "permissionDecision": "deny",
                                                                "permissionDecisionReason": reason}}))
            return 0
        sys.stderr.write(reason + "\n")
        return 2
    for k in ("P", "U"):
        if k in legs and tool not in state.setdefault(k, []):
            state[k].append(tool)
    tmp = state_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(state, fh)
    os.replace(tmp, state_path)
    log(dict(entry, decision="allow", rule="no-trifecta-yet"))
    return 0


if __name__ == "__main__":
    try:
        code = main()
    except BaseException as exc:  # fail closed: never allow because of an error
        if isinstance(exc, SystemExit) and exc.code in (0, None):
            raise
        sys.stderr.write("raivana hook error (" + type(exc).__name__ + "): blocking this call (fail closed)\n")
        code = 2
    sys.exit(code)
'''


# --------------------------------------------------------------------------- building the table
def hook_table(findings: list[Any], servers: list[Any]) -> dict[str, Any]:
    """server name -> {"tools": {tool: legs}, "default": legs, "finding": ids} for every server in `findings`."""
    by_name = {s.name: s for s in servers}
    manifests = {m.id: m for m in builtin_manifests()}
    table: dict[str, Any] = {}
    for f in findings:
        for name in f.servers:
            s = by_name.get(name)
            if s is None:
                continue
            entry = table.setdefault(name, {"tools": {}, "default": sorted(s.leg_set), "finding": f.id})
            if f.id not in entry["finding"].split(","):
                entry["finding"] += "," + f.id
            if s.basis.startswith("manifest:"):
                m = manifests[s.basis.split(":", 1)[1]]
                entry["tools"] = {t: sorted(c.legs) for t, c in m.tools.items()}
                entry["default"] = sorted(m.unknown_tool.legs)
    return table


def render_hook(table: dict[str, Any], decision_format: str = "exit2", include_builtins: bool = False) -> str:
    if decision_format not in ("exit2", "json"):
        raise ValueError("decision_format: exit2 or json")
    findings = sorted({f for v in table.values() for f in v["finding"].split(",")})
    return (HOOK_TEMPLATE.replace("__RESOLVE__", "")
            .replace("__TABLE__", json.dumps(table, indent=1, sort_keys=True))
            .replace("__FORMAT__", json.dumps(decision_format))
            .replace("__BUILTINS__", json.dumps(BUILTIN_TOOLS if include_builtins else {}, sort_keys=True))
            .replace("__FINDINGS__", ", ".join(findings) or "none"))


def python_command() -> str:
    """A stable interpreter for the hook (not a throwaway uvx environment)."""
    for name in ("python3", "python"):
        p = shutil.which(name)
        if p:
            return p
    return sys.executable


def matcher(table: dict[str, Any], include_builtins: bool = False) -> str:
    parts = [f"mcp__{re.escape(s)}__.*" for s in sorted(table)]
    if include_builtins:
        parts += sorted(BUILTIN_TOOLS)
    return "|".join(parts)


def settings_entry(script: Path, table: dict[str, Any], include_builtins: bool = False,
                   timeout: int = 10) -> dict[str, Any]:
    cmd = f'"{python_command()}" "{script}"'
    return {"matcher": matcher(table, include_builtins),
            "hooks": [{"type": "command", "command": cmd, "timeout": timeout, "onFailure": "block"}]}


# --------------------------------------------------------------------------- writing / installing
def export(findings: list[Any], servers: list[Any], outdir: str | Path, decision_format: str = "exit2",
           include_builtins: bool = False) -> dict[str, Path]:
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    table = hook_table(findings, servers)
    script = out / HOOK_FILE
    script.write_text(render_hook(table, decision_format, include_builtins), encoding="utf-8")
    os.chmod(script, 0o755)
    snippet = {"hooks": {"PreToolUse": [settings_entry(script.resolve(), table, include_builtins)]}}
    (out / "settings.snippet.json").write_text(json.dumps(snippet, indent=2) + "\n", encoding="utf-8")
    ids = ", ".join(f.id for f in findings)
    (out / "README.md").write_text(
        f"# raivana PreToolUse hook\n\nFindings: {ids}\n\nGoverned tools: `{matcher(table, include_builtins)}`\n\n"
        "Merge `settings.snippet.json` into `.claude/settings.local.json` (this project) or `~/.claude/settings.json`"
        " (every project), or run `raivana hook export --finding <id> --install`.\n\n" + CAVEATS, encoding="utf-8")
    return {"script": script, "snippet": out / "settings.snippet.json", "readme": out / "README.md"}


def settings_path(scope: str, project_dir: str | Path | None = None, home: str | Path | None = None) -> Path:
    if scope == "user":
        return Path(home or Path.home()) / ".claude" / "settings.json"
    return Path(project_dir or Path.cwd()) / ".claude" / "settings.local.json"


def _strip_raivana(settings: dict[str, Any]) -> int:
    pre = settings.get("hooks", {}).get("PreToolUse", [])
    keep = [m for m in pre if not any(HOOK_MARK in str(h.get("command", "")) for h in m.get("hooks", []))]
    removed = len(pre) - len(keep)
    if "hooks" in settings:
        if keep:
            settings["hooks"]["PreToolUse"] = keep
        else:
            settings["hooks"].pop("PreToolUse", None)
            if not settings["hooks"]:
                settings.pop("hooks")
    return removed


def _load_settings(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8") or "{}")
    if not isinstance(data, dict):
        raise ValueError(f"{path} is not a JSON object")
    return data


def _backup(path: Path) -> Path | None:
    if not path.exists():
        return None
    stamp = _dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    bak = path.with_name(path.name + f".raivana-backup-{stamp}")
    shutil.copy2(path, bak)
    return bak


def install(findings: list[Any], servers: list[Any], scope: str = "project", project_dir: str | Path | None = None,
            decision_format: str = "exit2", include_builtins: bool = False,
            home: str | Path | None = None) -> dict[str, Any]:
    """Write the hook under .claude/hooks/ and merge one PreToolUse entry into the settings file (backed up first).
    Earlier raivana entries are replaced, other hooks are left alone."""
    path = settings_path(scope, project_dir, home)
    files = export(findings, servers, path.parent / "hooks", decision_format, include_builtins)
    settings = _load_settings(path)
    bak = _backup(path)
    replaced = _strip_raivana(settings)
    table = hook_table(findings, servers)
    settings.setdefault("hooks", {}).setdefault("PreToolUse", []).append(
        settings_entry(files["script"].resolve(), table, include_builtins))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")
    return {"settings": path, "backup": bak, "replaced": replaced, **files}


def uninstall(scope: str = "project", project_dir: str | Path | None = None,
              home: str | Path | None = None) -> dict[str, Any]:
    path = settings_path(scope, project_dir, home)
    settings = _load_settings(path)
    removed = _strip_raivana(settings)
    bak = None
    if removed:
        bak = _backup(path)
        path.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")
    script = path.parent / "hooks" / HOOK_FILE
    if script.exists():
        script.unlink()
    return {"settings": path, "removed": removed, "backup": bak}


# --------------------------------------------------------------------------- the Claude Code plugin's hook
# The plugin ships one fixed script, so its table cannot be compiled from a scan in advance. It builds the table
# on each call instead, from the MCP servers Claude Code loads for the call's working directory, matched against
# the bundled capability manifests, plus the servers `raivana hook sync` classified (heuristics included).
SYNCED_TABLE = Path("~/.raivana/claude-code-hook-table.json")
PLUGIN_MATCHER = "mcp__.*"

PLUGIN_DISCOVERY = r'''CATALOG = __CATALOG__
SYNCED_TABLE = os.environ.get("RAIVANA_HOOK_TABLE") or os.path.join(os.path.expanduser("~"),
                                                                    ".raivana", "claude-code-hook-table.json")
TABLE = {}


def read_json(path):
    """Claude Code rewrites ~/.claude.json often: retry a torn read before failing closed."""
    import time
    for attempt in range(3):
        try:
            with open(path, encoding="utf-8") as fh:
                return json.load(fh)
        except ValueError:
            if attempt == 2:
                raise
            time.sleep(0.05)


def configured_servers(cwd):
    """name -> config for the MCP servers Claude Code loads in cwd: user scope and local scope from ~/.claude.json,
    project scope from the nearest .mcp.json. Later scopes win, as in Claude Code (local > project > user)."""
    user, project, local = {}, {}, {}
    claude_json = os.path.join(os.path.expanduser("~"), ".claude.json")
    data = read_json(claude_json) if os.path.exists(claude_json) else {}
    user = data.get("mcpServers") or {}
    projects = data.get("projects") or {}
    d = os.path.abspath(cwd)
    found_project = found_local = False
    while True:
        if not found_local and isinstance(projects.get(d), dict):
            local, found_local = projects[d].get("mcpServers") or {}, True
        mcp_json = os.path.join(d, ".mcp.json")
        if not found_project and os.path.exists(mcp_json):
            project, found_project = read_json(mcp_json).get("mcpServers") or {}, True
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    out = {}
    for scope in (user, project, local):
        out.update({k: v for k, v in scope.items() if isinstance(v, dict)})
    return out


def manifest_for(name, cfg):
    blob = " ".join([name, str(cfg.get("command") or ""), *map(str, cfg.get("args") or []), str(cfg.get("url") or ""),
                     str(cfg.get("package") or "")])
    for m in CATALOG:
        if any(re.search(p, blob, re.I) for p in m["match"]):
            return m
    for m in CATALOG:
        if name.lower() in m["names"]:
            return m
    return None


def resolve_table(data):
    table = {}
    if os.path.exists(SYNCED_TABLE):
        synced = read_json(SYNCED_TABLE)
        if not isinstance(synced, dict):
            raise ValueError("synced table is not a JSON object")
        table.update(synced)
    for name, cfg in configured_servers(data.get("cwd") or os.getcwd()).items():
        m = manifest_for(name, cfg)
        if m is None:
            continue
        switches = " ".join([*map(str, cfg.get("args") or []),
                             *(str(k) + "=" + str(v) for k, v in (cfg.get("env") or {}).items()),
                             str(cfg.get("url") or cfg.get("serverUrl") or "")])
        read_only = any(re.search(p, switches, re.I) for p in m["read_only_switches"])
        table[name] = {"tools": m["ro_tools"] if read_only else m["tools"], "default": m["default"],
                       "finding": "manifest:" + m["id"]}
    return table
'''


def plugin_catalog() -> list[dict[str, Any]]:
    """The bundled manifests in the plugin hook's form. With a read-only switch on, write tools supply no legs."""
    return [{"id": m.id, "match": m.match, "names": m.names, "read_only_switches": m.read_only_switches,
             "tools": {t: sorted(c.legs) for t, c in sorted(m.tools.items())},
             "ro_tools": {t: sorted(c.legs_for(True)) for t, c in sorted(m.tools.items())},
             "default": sorted(m.unknown_tool.legs)} for m in builtin_manifests()]


def render_plugin_hook() -> str:
    """The plugin's fixed hook script: the exported hook's decision logic, with the table resolved per call."""
    discovery = PLUGIN_DISCOVERY.replace("__CATALOG__", json.dumps(plugin_catalog(), indent=1, sort_keys=True))
    out = (HOOK_TEMPLATE.replace("TABLE = __TABLE__\n", discovery)
           .replace("__RESOLVE__", "    global TABLE\n    TABLE = resolve_table(data)\n")
           .replace("__FORMAT__", json.dumps("exit2"))
           .replace("__BUILTINS__", "{}")
           .replace("__FINDINGS__", "any MCP server the bundled manifests or `raivana hook sync` classify")
           .replace("import os\nimport sys", "import os\nimport re\nimport sys"))
    return out.replace("(generated; do not edit, re-export instead)",
                       "(Claude Code plugin; generated by scripts/build_claude_plugin.py, do not edit)")


def server_table(servers: list[Any]) -> dict[str, Any]:
    """`raivana hook sync`: every Claude Code server the scan could classify, by manifest or by heuristic."""
    manifests = {m.id: m for m in builtin_manifests()}
    table: dict[str, Any] = {}
    for s in servers:
        if s.client != "claude_code" or s.disabled or not s.leg_set:
            continue
        entry = {"tools": {}, "default": sorted(s.leg_set), "finding": s.basis}
        if s.basis.startswith("manifest:"):
            m = manifests[s.basis.split(":", 1)[1]]
            entry["tools"] = {t: sorted(c.legs_for(s.read_only)) for t, c in m.tools.items()}
            entry["default"] = sorted(m.unknown_tool.legs)
        table[s.name] = entry
    return table


def write_synced_table(servers: list[Any], path: str | Path | None = None) -> tuple[Path, dict[str, Any]]:
    target = Path(path).expanduser() if path else SYNCED_TABLE.expanduser()
    table = server_table(servers)
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(target.name + ".tmp")
    tmp.write_text(json.dumps(table, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, target)
    return target, table
