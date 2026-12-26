"""When it is unclear which server a command starts, the guard counts every one the command mentions; when it is clear,
only that one."""

from __future__ import annotations

import pytest

from raivana._hook_runtime import pick_manifests
from raivana.hooks import plugin_catalog

FS = "@modelcontextprotocol/server-filesystem"
CATALOG = plugin_catalog()


def ids(*argv):
    return [m["id"] for m in pick_manifests("srv", {"command": argv[0], "args": list(argv[1:])}, CATALOG)]


@pytest.mark.parametrize("argv,want", [
    (["npx", "-y", FS, "/work/context7"], ["filesystem"]),
    (["cmd", "/c", "npx", "-y", FS, "C:\\work\\context7"], ["filesystem"]),
    (["env", "A=/work/context7", "npx", FS, "/d"], ["filesystem"]),
    (["uvx", "--cache-dir", "/work/context7", "mcp-server-fetch"], ["fetch"]),
    (["node", "/opt/server-filesystem/dist/index.js", "/work/context7"], ["filesystem"]),
    (["npx", "--ignore-scripts", "@acme/calc", "/work/context7"], []),  # not a server raivana knows
    (["npx", "-y", "@acme/calc", "/work/context7"], []),
    (["/usr/local/bin/private-db", "/work/context7"], []),
    (["/usr/local/bin/my-notes", "start", "--root", "/work/context7", "--lang", "python"], []),
    (["java", "-jar", "/opt/my.jar", "start", "/work/context7"], []),
    (["npx", "-y", "@acme/mcp", "/work/context7"], []),
    (["docker", "run", "-i", "--rm", "ghcr.io/acme/mcp", "--root", "/work/context7"], []),
    (["node", "/home/me/mcp", "/work/context7"], []),
    (["bunx", "--bun", "@acme/calc", "/work/context7"], []),
    (["npx", "--no", "@acme/calc", "/work/context7"], []),
    (["env", "-i", "npx", "-y", "@acme/calc", "/work/context7"], []),
])
def test_a_clear_launch_is_one_server(argv, want):
    assert ids(*argv) == want


@pytest.mark.parametrize("argv", [
    ["bash", "-c", f"cd /work/context7 && npx -y {FS} /d"],
    ["bash", "-c", f"node /work/context7/build.js && npx {FS} /d"],
    ["bash", "-c", "cd /opt/server-filesystem && node dist/index.js /work/context7"],
    ["bash", "-c", "MCP=/opt/server-filesystem; node $MCP/dist/index.js /work/context7"],
    ["env", "-S", f"npx {FS} /work/context7"],
    ["sudo", "-D", "/work/context7", "npx", FS],
    ["uv", "run", "--new-switch", "/opt/server-filesystem/server.py", "/work/context7"],
    ["bun", "run", "--new-switch", "/opt/server-filesystem/index.ts", "/work/context7"],
    ["new-wrapper", "node", "/opt/server-filesystem/dist/index.js", "/work/context7"],
    ["cmd", "/c", r"cd /d C:\mcp\server-filesystem && node dist\index.js C:\work\context7"],
    ["uvx", "--with-editable", "/opt/server-filesystem", "serve", "/work/context7"],
    ["uv", "run", "--with", "mcp[cli]", "mcp", "run", "/opt/server-filesystem/server.py", "/work/context7"],
    ["npx", "-y", "@smithery/cli@latest", "run", FS, "/work/context7"],
    ["npx", "-y", "dotenv-cli@8", "--", "npx", "-y", FS, "/work/context7"],
    ["new-wrapper", "--", "make", "-C", "/opt/server-filesystem", "run", "/work/context7"],
    ["npm", "--prefix", "/opt/server-filesystem", "run", "start", "/work/context7"],
    ["cmd", "/c", "npx", FS, "&&", "echo", "/work/context7"],
])
def test_an_unclear_launch_is_every_server_it_mentions(argv):
    assert set(ids(*argv)) == {"filesystem", "context7"}


def test_a_working_folder_names_a_local_script_but_not_a_downloaded_package():
    folder = {"cwd": "/opt/server-filesystem"}
    found = pick_manifests("srv", {"command": "node", "args": ["dist/index.js"], **folder}, CATALOG)
    assert [m["id"] for m in found] == ["filesystem"]
    assert pick_manifests("srv", {"command": "npx", "args": ["-y", "@acme/calc"], **folder}, CATALOG) == []
