"""Attack the guard with random sessions and compare each decision with an independent copy of the rule.

    python scripts/attack_guard.py [--sessions 20000] [--seed 1] [--quiet]

Each session starts servers in a random but valid way (npx, uvx, a checkout, a shell line, behind another program, with an
option the guard does not know), under a random name, in folders named after other products. The guard may never miss a
call the rule refuses. It may refuse more than the rule only when it is unclear which server is started.

--quiet prints the seed and the number of wrong decisions, not the sessions: a public log must not publish a way past
the guard. Run the same seed locally to see them, then follow .claude/skills/learn-from-a-miss.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import random
import sys
import tempfile
import types
from pathlib import Path
from typing import Any

from raivana.client_guard import render_guard
from raivana.hooks import render_plugin_hook
from raivana.manifests import builtin_manifests

# manifest id -> (npm or py, package, arguments). Written out, not read from the manifests: this is the independent side.
SERVERS: dict[str, tuple[str, str, list[str]]] = {
    "filesystem": ("npm", "@modelcontextprotocol/server-filesystem", ["{folder}"]),
    "memory": ("npm", "@modelcontextprotocol/server-memory", []),
    "context7": ("npm", "@upstash/context7-mcp", []),
    "supabase": ("npm", "@supabase/mcp-server-supabase", []),
    "tavily": ("npm", "tavily-mcp", []),
    "exa": ("npm", "exa-mcp-server", []),
    "firecrawl": ("npm", "firecrawl-mcp", []),
    "fetch": ("py", "mcp-server-fetch", []),
    "git": ("py", "mcp-server-git", ["--repository", "{folder}"]),
    "postgres-mcp": ("py", "postgres-mcp", ["--access-mode=unrestricted"]),
}
# Tools whose decision also depends on their arguments or on browser settings; other tests cover those.
SKIP = {"filesystem": {"write_file", "edit_file", "create_directory", "move_file"}, "git": {"git_add", "git_commit"}}
FOLDERS = ("/work/app", "/work/context7", "/work/exa-mcp-server", "/work/mcp-server-fetch", "/srv/tavily-mcp",
           "/home/me/github-mcp-server", "C:\\work\\context7", "/work/server-filesystem")
NAMES = ("srv", "notes", "tools", "my server", "my.other server", "a__b", "prod-1", "work@home", "caf\u00e9",
         "\U0001f4c1 files")
# How a package is run. PLAIN: only options every guard should know. ODD: an option it has never heard of, with a value or
# without one, so that the next word may be either.
PLAIN = {
    "npm": (["npx", "-y"], ["npx"], ["npx", "--yes", "--quiet"], ["bunx"], ["bun", "x"], ["pnpm", "dlx"],
            ["yarn", "dlx"], ["npm", "exec", "-y", "--"], ["npx", "--registry", "https://registry.example", "-y"],
            ["/usr/local/bin/npx", "-y"], ["npx.cmd", "-y"]),
    "py": (["uvx"], ["uv", "tool", "run"], ["pipx", "run"], ["pipx", "run", "--python", "3.12"],
           ["uvx", "--python", "3.12"], ["uvx", "--with", "httpx"], ["uvx", "--cache-dir", "{folder}"],
           ["uvx", "-i", "https://pypi.example/simple"], ["uvx", "--native-tls"]),
}
ODD = {
    "npm": (["npx", "--new-option", "{folder}"], ["npx", "--new-switch"], ["pnpm", "--new-switch", "dlx"],
            ["corepack", "pnpm", "dlx"], ["npx", "-y", "@smithery/cli@latest", "run"],
            ["npx", "-y", "dotenv-cli", "-e", "{folder}/.env", "--", "npx", "-y"], ["npx", "-y", "envmcp", "npx"],
            ["node", "{folder}/wrap.js", "npx", "-y"]),
    "py": (["uvx", "--new-option", "{folder}"], ["uvx", "--new-switch"], ["uv", "--new-switch", "tool", "run"],
           ["uvx", "--with-editable", "{folder}"]),
}
# From a checkout: the only clue is the folder. {home} is a folder named after the package.
CHECKOUT = {
    "npm": (["node", "{home}/dist/index.js"], ["node", "--new-option", "1", "{home}/dist/index.js"],
            ["bun", "run", "--new-switch", "{home}/index.ts"], ["npx", "--new-switch", "{home}"],
            ["npm", "--prefix", "{home}", "run", "start"], ["npm", "run", "start", "--prefix", "{home}"],
            ["npx", "-y", "ts-node", "{home}/index.ts"], ["ts-node", "{home}/index.ts"], ["make", "-C", "{home}", "run"],
            ["bun", "--cwd={home}", "start"]),
    "py": (["python3", "{home}/server.py"], ["uv", "run", "--new-switch", "{home}/server.py"],
           ["uv", "--directory", "{home}", "run", "server.py"], ["uvx", "--with-editable", "{home}", "serve"],
           ["uv", "run", "--with", "mcp[cli]", "mcp", "run", "{home}/server.py"], ["fastmcp", "run", "{home}/server.py"],
           ["python3", "-m", "fastmcp", "run", "{home}/server.py"]),
}


def as_client(name: str) -> str:
    """The name inside a tool name. Checked against Claude Code 2.1.358: `my files` gives mcp__my_files__read_file, and an
    emoji gives two underscores."""
    return "".join(c if c.isascii() and (c.isalnum() or c in "_-") else "_" * (len(c.encode("utf-16-le")) // 2)
                   for c in name)


def quoted(argv: list[str]) -> str:
    return " ".join(f'"{a}"' if " " in a else a for a in argv)


def wrap(rng: random.Random, argv: list[str], folder: str) -> list[str]:
    """The same command behind another program or in a shell line, sometimes after other commands."""
    line = quoted(argv)
    return rng.choice([
        ["/usr/bin/env", "-u", "HOME", *argv], ["env", "-S", line], ["sudo", "-D", folder, *argv],
        ["timeout", "60", *argv], ["nohup", *argv], ["mise", "exec", "--", *argv], ["wsl.exe", *argv],
        ["ssh", "host", line], ["dotenv", "-e", f"{folder}/.env", "--", *argv], ["new-wrapper", "--", *argv],
        ["cmd", "/c", line], ["powershell", "-NoProfile", "-Command", line],
        ["bash", "-c", line], ["bash", "-l", "-c", line], ["zsh", "-lc", f"exec {line}"],
        ["sh", "-c", f"cd {folder} && {line}"], ["bash", "-c", f"source {folder}/env.sh; TOKEN={folder} {line}"],
        ["bash", "-c", f"node {folder}/build.js && {line}"], ["bash", "-c", f"if true; then {line}; fi"],
        ["bash", "-c", f"(cd {folder}; {line})"], ["dash", "-c", f"export A={folder}\n{line}"],
    ])


def launch(rng: random.Random, manifest: str) -> tuple[dict[str, Any], bool]:
    """(server configuration, whether it is plain). In a plain one there is no doubt what is started, so the guard may
    not refuse more than the rule does. In the others it may count every server the command line mentions."""
    kind, package, args = SERVERS[manifest]
    folder, home = rng.choice(FOLDERS), "/opt/" + package.split("/")[-1]
    form, plain = rng.randrange(6), False
    if form < 3:
        argv, plain = [*rng.choice(PLAIN[kind]), package, *args], True
    elif form < 5:
        argv = [*rng.choice((*PLAIN[kind], *ODD[kind])), package, *args]
    else:
        if rng.random() < 0.2:
            return {"command": rng.choice(["node", "./run.sh"]), "args": ["dist/index.js", folder], "cwd": home}, False
        argv = [*rng.choice(CHECKOUT[kind]), *args]
    argv = [a.replace("{folder}", folder).replace("{home}", home) for a in argv]
    if plain:
        argv = rng.choice([argv, argv, ["env", "TOKEN=x", *argv], ["cmd", "/c", *argv]])
    elif rng.random() < 0.8:
        argv = wrap(rng, argv, folder)
        if form == 5 and rng.random() < 0.3:
            argv = ["bash", "-c", f"cd {home} && {rng.choice(['npm start', './run.sh', 'node dist/index.js'])}"]
    written = rng.randrange(3)
    if written == 0 and " " not in "".join(argv):
        return {"command": quoted(argv)}, plain
    return ({"command": argv} if written == 1 else {"command": argv[0], "args": argv[1:]}), plain


def tools() -> dict[str, dict[str, set[str]]]:
    return {m.id: {name: set(t.legs) for name, t in m.tools.items() if name not in SKIP.get(m.id, ())}
            for m in builtin_manifests() if m.id in SERVERS}


def attack(sessions: int, seed: int) -> list[dict[str, Any]]:
    """The sessions the guard got wrong, each at its first wrong decision."""
    legs, wrong = tools(), []
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp)
        before = dict(os.environ)
        os.environ.update(HOME=tmp, USERPROFILE=tmp, RAIVANA_HOOK_STATE_DIR=str(home / "state"),
                          RAIVANA_HOOK_TABLE=str(home / "none.json"))
        try:
            scripts = {}
            for script, source in (("guard", render_guard()), ("plugin", render_plugin_hook())):
                scripts[script] = types.ModuleType(script)
                exec(compile(source, f"{script}.py", "exec"), scripts[script].__dict__)

            def refuses(script: str, session: str, name: str, tool: str) -> bool:
                payload = {"session_id": f"{script}-{session}", "tool_name": f"mcp__{as_client(name)}__{tool}", "cwd": tmp}
                stdin, sys.stdin = sys.stdin, io.StringIO(json.dumps(payload))
                try:
                    with contextlib.redirect_stderr(io.StringIO()):
                        return bool(scripts[script].main(*([["--client", "claude"]] if script == "guard" else [])))
                finally:
                    sys.stdin = stdin

            for n in range(sessions):  # the two scripts take turns
                script = ("guard", "plugin")[n % 2]
                rng = random.Random(f"{seed}:{n}")
                chosen = rng.sample(sorted(SERVERS), rng.randint(2, 3))
                names = dict(zip(rng.sample(NAMES, len(chosen)), chosen, strict=True))
                started = {name: launch(rng, m) for name, m in names.items()}
                servers, plain = {k: cfg for k, (cfg, _) in started.items()}, all(p for _, p in started.values())
                (home / ".claude.json").write_text(json.dumps({"mcpServers": servers}), encoding="utf-8")
                calls: list[str] = []
                private = untrusted = False  # what the calls that ran really brought in
                for _ in range(rng.randint(3, 7)):
                    name = rng.choice(sorted(names))
                    tool = rng.choice(sorted(legs[names[name]]))
                    has = legs[names[name]][tool]
                    calls.append(f"{name}.{tool}")
                    should = "E" in has and untrusted and (private or "P" in has)
                    refused = refuses(script, f"{seed}-{n}", name, tool)
                    if should != refused and (should or plain):
                        wrong.append({"session": n, "script": script, "wrong": "missed" if should else "wrongly_refused",
                                      "servers": servers, "calls": calls})
                        break
                    if not refused:
                        private, untrusted = private or "P" in has, untrusted or "U" in has
        finally:
            os.environ.clear()
            os.environ.update(before)
    return wrong


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sessions", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--quiet", action="store_true", help="count only: for logs that other people can read")
    args = ap.parse_args()
    wrong = attack(args.sessions, args.seed)
    missed = sum(w["wrong"] == "missed" for w in wrong)
    print(f"seed {args.seed}: {args.sessions} sessions, {missed} missed, {len(wrong) - missed} wrongly refused")
    if not args.quiet:
        for w in wrong[:10]:
            print(json.dumps(w, indent=2))
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
