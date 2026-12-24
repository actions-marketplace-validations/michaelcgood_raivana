"""What the guard, the Claude Code plugin hook and the scan share: identifying a server, and keeping session state
when calls overlap or someone else can reach the files."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time

import pytest

from raivana import _hook_runtime as rt
from raivana.client_guard import render_guard
from raivana.hooks import render_plugin_hook
from raivana.manifests import find_manifest, match_server

FETCH = {"command": "uvx", "args": ["mcp-server-fetch"]}
POSIX = pytest.mark.skipif(os.name == "nt", reason="POSIX ownership and symlinks")


def files(path="/work/app"):
    return {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", path]}


@pytest.fixture(params=["guard", "plugin"])
def hook(request, tmp_path):
    return Hook(tmp_path, render_guard() if request.param == "guard" else render_plugin_hook(), "claude",
                request.param == "guard")


@pytest.fixture
def copilot(tmp_path):
    return Hook(tmp_path, render_guard(), "copilot", True)


class Hook:
    def __init__(self, tmp, source, client, flag):
        self.home, self.proj, self.script = tmp / "home", tmp / "proj", tmp / "hook.py"
        self.home.mkdir()
        self.proj.mkdir()
        self.script.write_text(source, encoding="utf-8")
        self.client, self.argv = client, ["--client", client] if flag else []
        self.env = {k: v for k, v in os.environ.items() if not k.startswith(("RAIVANA_", "COPILOT_", "CODEX_"))}
        self.env.update(HOME=str(self.home), USERPROFILE=str(self.home))
        self.state = self.home / ".raivana" / "state"

    def configure(self, servers):
        (self.home / ".claude.json").write_text(json.dumps({"mcpServers": servers}), encoding="utf-8")

    def start(self, tool, session="s", cwd=None):
        key = ("sessionId", "toolName") if self.client == "copilot" else ("session_id", "tool_name")
        data = {key[1]: tool, "cwd": str(cwd or self.proj)}
        if session:
            data[key[0]] = session
        p = subprocess.Popen([sys.executable, str(self.script), *self.argv], stdin=subprocess.PIPE, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=self.env)
        p.stdin.write(json.dumps(data))
        p.stdin.close()
        return p

    def __call__(self, *tools, **kw):
        out = []
        for t in tools:
            p = self.start(t, **kw)
            p.stdin = None
            self.out, self.err = p.communicate(timeout=60)
            denied = self.client == "copilot" and '"permissionDecision": "deny"' in self.out
            out.append("deny" if denied else p.returncode)  # copilot's structured denial exits 0
        return out


# ------------------------------------------------------------------------------------------------ which server
@pytest.mark.parametrize("blob,want", [
    ("npx -y @modelcontextprotocol/server-filesystem /work/context7 /work/exa-mcp-server", "filesystem"),
    (r"cmd /c npx -y @modelcontextprotocol/server-filesystem C:\work\context7", "filesystem"),
    ("/work/context7/node_modules/.bin/mcp-server-filesystem /data", "filesystem"),
    ("docker run -i --rm -v /work/context7:/w -e X=1 ghcr.io/github/github-mcp-server", "github"),
    ("uv --directory /src/telegram-mcp run main.py", "telegram"),
    ("uv run --directory /src/whatsapp-mcp/whatsapp-mcp-server python main.py", "whatsapp"),
    ("uvx --from git+https://github.com/taylorwilsdon/google_workspace_mcp workspace-mcp", "google-workspace"),
    ("npx --package=@playwright/mcp mcp-server", "playwright"),
    ("npx -y mcp-remote https://mcp.supabase.com/mcp", "supabase"),
    ("mise exec -- npx -y @upstash/context7-mcp", "context7"),
    ("env TOKEN=x npx tavily-mcp@latest", "tavily"),
    ("npx -y some-private-notes /work/exa-mcp-server", None),
    ("/usr/local/bin/private-db /work/exa-mcp-server", None),
])
def test_server_is_identified_by_what_is_launched(blob, want):
    found = find_manifest(blob, "srv")
    assert (found.id if found else None) == want


def test_shell_wrapped_launch_and_misleading_alias():
    shell = {"command": "bash", "args": ["-lc", "npx -y @modelcontextprotocol/server-filesystem /x"]}
    assert match_server("srv", shell).id == "filesystem"
    assert match_server("context7-local-files", files()).id == "filesystem"


@pytest.mark.parametrize("path", ["/work/context7", "/work/exa-mcp-server", "/work/chrome-devtools-mcp"])
def test_folder_name_does_not_hide_a_private_read(hook, path):
    hook.configure({"files": files(path), "fetch": FETCH})
    assert hook("mcp__files__read_text_file", "mcp__fetch__fetch", "mcp__fetch__fetch") == [0, 0, 2]


# ------------------------------------------------------------------------------------------------ overlapping calls
def test_parallel_calls_keep_both_records(hook):
    hook.configure({"files": files(), "fetch": FETCH})
    for i in range(8):
        procs = [hook.start(t, session=f"s{i}") for t in ("mcp__files__read_text_file", "mcp__fetch__fetch") * 2]
        # the second fetch may rightly be refused, depending on order; the reads and the state must survive
        assert [procs[0].wait(60), procs[2].wait(60)] == [0, 0]
        for p in (procs[1], procs[3]):
            assert p.wait(60) == 0 or "Blocked by raivana" in p.stderr.read()
        assert hook("mcp__fetch__fetch", session=f"s{i}") == [2]
    lines = [json.loads(x) for x in (hook.state / "decisions.jsonl").read_text().splitlines()]
    assert len(lines) == 40
    assert all(b["prev"] == a["hash"] for a, b in zip(lines, lines[1:], strict=False))


# ------------------------------------------------------------------------------------------------ state and log files
@POSIX
def test_state_is_private_to_the_user(hook):
    hook.configure({"fetch": FETCH})
    assert hook("mcp__fetch__fetch") == [0]
    assert hook.state.stat().st_mode & 0o077 == 0
    assert all(f.stat().st_mode & 0o077 == 0 for f in hook.state.iterdir())


@POSIX
def test_symlinked_state_folder_or_log_refuses(hook, tmp_path):
    hook.configure({"fetch": FETCH})
    victim = tmp_path / "victim"
    victim.write_text("keep me")
    hook.state.mkdir(parents=True, mode=0o700)
    (hook.state / "decisions.jsonl").symlink_to(victim)
    assert hook("mcp__fetch__fetch") == [2]
    assert victim.read_text() == "keep me"
    (hook.state / "decisions.jsonl").unlink()
    elsewhere = tmp_path / "elsewhere"
    hook.state.rename(elsewhere)
    hook.state.symlink_to(elsewhere)
    hook.env["RAIVANA_HOOK_STATE_DIR"] = str(hook.state)
    assert hook("mcp__fetch__fetch") == [2]


@POSIX
def test_folder_owned_by_someone_else_is_refused(tmp_path, monkeypatch):
    monkeypatch.setattr(os, "getuid", lambda: 12345678)
    with pytest.raises(PermissionError):
        rt.private_dir(str(tmp_path))


def test_log_rotates_and_the_chain_continues(tmp_path, monkeypatch):
    monkeypatch.setattr(rt, "LOG_MAX", 1200)
    for i in range(12):
        rt.log(str(tmp_path), {"n": i})
    old = (tmp_path / "decisions.previous.jsonl").read_text().splitlines()
    new = (tmp_path / "decisions.jsonl").read_text().splitlines()
    lines = [json.loads(x) for x in old + new]
    assert old and new and lines[-1]["n"] == 11
    assert all(b["prev"] == a["hash"] for a, b in zip(lines, lines[1:], strict=False))


def test_torn_log_line_does_not_refuse_every_later_call(hook):
    hook.configure({"fetch": FETCH})
    assert hook("mcp__fetch__fetch") == [0]
    with (hook.state / "decisions.jsonl").open("a") as fh:
        fh.write('{"half')
    assert hook("mcp__fetch__fetch", "mcp__fetch__fetch") == [2, 2]  # P + U held; torn line refuses nothing extra
    lines = (hook.state / "decisions.jsonl").read_text().splitlines()
    assert len(lines) == 4 and json.loads(lines[3])["prev"] == json.loads(lines[2])["hash"]


def test_old_session_records_are_kept(tmp_path):
    """A session can be resumed after any pause, so age alone never clears what it holds."""
    path = tmp_path / ("a" * 16 + ".json")
    path.write_text(json.dumps({"P": ["x"], "U": ["y"]}))
    os.utime(path, (0, time.time() - 400 * 86400))
    assert rt.load_state(str(path)) == {"P": ["x"], "U": ["y"]}


# ------------------------------------------------------------------------------------------------ Copilot
def test_calls_without_a_session_id_are_kept_per_folder_until_reset(copilot, tmp_path):
    copilot.configure({"files": files(), "fetch": FETCH})
    (copilot.home / ".copilot").mkdir()
    (copilot.home / ".copilot" / "mcp-config.json").write_text(json.dumps({"mcpServers": {"files": files(),
                                                                                          "fetch": FETCH}}))
    chain = ("files-read_text_file", "fetch-fetch", "fetch-fetch")
    assert copilot(*chain, session=None) == [0, 0, "deny"]
    other = tmp_path / "other"
    other.mkdir()
    assert copilot("fetch-fetch", session=None, cwd=other) == [0]
    for f in copilot.state.glob("*.json"):
        os.utime(f, (0, time.time() - 90 * 86400))
    assert copilot("fetch-fetch", session=None) == ["deny"]
    out = subprocess.run([sys.executable, str(copilot.script), "--reset"], cwd=copilot.proj, env=copilot.env,
                         capture_output=True, text=True)
    assert out.returncode == 0 and "started over" in out.stdout
    assert copilot("fetch-fetch", session=None) == [0]


def test_broken_config_of_another_client_is_skipped(copilot):
    (copilot.home / ".claude.json").write_text("{broken")
    vscode = copilot.proj / ".vscode"
    vscode.mkdir()
    (vscode / "mcp.json").write_text(json.dumps({"servers": {"files": files(), "fetch": FETCH}}))
    assert copilot("bash", "files-read_text_file", "fetch-fetch", "fetch-fetch") == [0, 0, 0, "deny"]
    (vscode / "mcp.json").write_text("{broken")  # its own config: unknown servers, so refuse
    assert copilot("bash", "files-read_text_file") == [0, "deny"]


def test_another_clients_read_only_setting_is_not_borrowed(copilot):
    copilot.configure({"github": {"command": "docker", "args": ["run", "ghcr.io/github/github-mcp-server"],
                                  "env": {"GITHUB_READ_ONLY": "1"}}})
    assert copilot("github-get_issue", "github-create_pull_request") == [0, "deny"]


@pytest.mark.parametrize("tools", [
    ("github-mcp-server-get_issue", "github-mcp-server-create_pull_request"),
    ("mcp_filesystem_read_text_file", "mcp_fetch_fetch", "mcp_fetch_fetch"),
])
def test_host_provided_servers_are_recognized_without_a_config(copilot, tools):
    codes = copilot(*tools)
    assert codes[-1] == "deny" and set(codes[:-1]) == {0}
    assert copilot("git-something-else", "fetch-and-merge", session="x") == [0, 0]


# ------------------------------------------------------------------------------------- second Copilot review
SEED = "github-mcp-server-get_file_contents"  # Copilot's own GitHub server: private data and untrusted input


def _write(base, rel, servers, key="mcpServers"):
    path = base / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({key: servers}), encoding="utf-8")


CLI = ".copilot/mcp-config.json"


@pytest.mark.parametrize("cfg,write,want", [
    ({"command": "mcp-grafana", "args": ["--disable-write=false"]}, "graf-update_dashboard", "deny"),
    ({"command": "mcp-grafana", "env": {"NOTE": "--disable-write"}}, "graf-update_dashboard", "deny"),
    ({"command": "mcp-grafana", "args": ["--disable-write"]}, "graf-update_dashboard", 0),
    ({"command": "github-mcp-server", "args": ["stdio", "--read-only=false"]}, "graf-create_issue", "deny"),
])
def test_read_only_switches_match_whole_settings(copilot, cfg, write, want):
    _write(copilot.home, CLI, {"graf": cfg})
    assert copilot(SEED, write) == [0, want]


@pytest.mark.parametrize("setup,call", [
    ({"repo/.github/mcp-config.json": {"gh": {"command": "github-mcp-server", "args": ["stdio"]}}}, "gh-create_issue"),
    ({CLI: {"web": {"command": "python3", "args": ["-m", "mcp_server_fetch"]}}}, "web-fetch"),
    ({}, "mcp_azureDevOps_repo_create_pull_request"),
    ({}, "github-mcp-server-update_pull_request"),
    ({}, "mcp_github_update_pull_request"),
    ({".cursor/mcp.json": {"github_create": {"command": "x"}}}, "mcp_github_create_issue"),
    ({".cursor/mcp.json": {"github": {"command": "npx", "args": ["@upstash/context7-mcp"]}}}, "mcp_github_create_issue"),
    ({CLI: {"github": {"command": "github-mcp-server", "args": ["stdio"]}},
      ".config/Code/User/mcp.json": {"github": {"command": "github-mcp-server", "args": ["stdio", "--read-only"]}}},
     "github-create_issue"),
])
def test_egress_after_both_legs_is_refused(copilot, setup, call):
    for rel, servers in setup.items():
        base = copilot.proj if rel.startswith("repo/") else copilot.home
        _write(base, rel.removeprefix("repo/"), servers, "servers" if "Code/User" in rel else "mcpServers")
    assert copilot(SEED, call) == [0, "deny"]


def test_a_longer_host_server_name_beats_a_shorter_configured_one(copilot):
    _write(copilot.home, CLI, {"github": {"command": "github-mcp-server", "args": ["stdio"]}})
    assert copilot(SEED, "github-mcp-server-get_me", "github-mcp-server-list_copilot_spaces",
                   "github-mcp-server-create_issue") == [0, 0, 0, "deny"]


@pytest.mark.parametrize("cfg,read", [({"command": "npx", "args": ["figma-developer-mcp"]}, "x-get_figma_data"),
                                      ({"command": "npx", "args": ["@playwright/mcp"]}, "x-browser_evaluate")])
def test_design_text_and_page_scripts_are_untrusted(copilot, cfg, read):
    _write(copilot.home, CLI, {"x": cfg})
    assert copilot(read, "github-mcp-server-create_issue") == [0, "deny"]


@POSIX
def test_an_unwritable_state_folder_refuses_instead_of_moving(copilot):
    (copilot.home / ".raivana").mkdir()
    (copilot.home / ".raivana").chmod(0o500)
    try:
        assert copilot("github-mcp-server-get_me") == ["deny"]
    finally:
        (copilot.home / ".raivana").chmod(0o700)


# -------------------------------------------------------------------------------------- third Copilot review
GH_IMAGE = "ghcr.io/github/github-mcp-server"


@pytest.mark.parametrize("cfg,want", [
    ({"command": "docker", "args": ["run", "-i", "--rm", "--read-only", GH_IMAGE]}, "deny"),  # the container's flag
    ({"command": "docker", "args": ["run", "-i", "--rm", GH_IMAGE, "stdio", "--read-only"]}, 0),  # the server's
    ({"command": "docker", "args": ["run", "-i", "-e", "GITHUB_READ_ONLY", GH_IMAGE], "env": {"GITHUB_READ_ONLY": "1"}}, 0),
    ({"command": "docker", "args": ["run", "-i", "-e", "GITHUB_READ_ONLY=1", GH_IMAGE]}, 0),
    ({"command": "docker", "args": ["run", "-i", GH_IMAGE], "env": {"GITHUB_READ_ONLY": "1"}}, "deny"),  # never passed in
    ({"command": "github-mcp-server", "args": ["stdio"], "headers": {"X-MCP-Readonly": "true"}}, "deny"),  # not sent
    ({"command": "github-mcp-server", "args": ["stdio"], "env": {"GITHUB_READ_ONLY": "1"}}, 0),
])
def test_only_read_only_settings_that_reach_the_server_count(copilot, cfg, want):
    _write(copilot.home, CLI, {"gh": cfg})
    assert copilot(SEED, "gh-add_issue_comment") == [0, want]


def test_the_reset_hint_names_the_installed_script(copilot):
    assert copilot(SEED, "github-mcp-server-create_issue", session=None) == [0, "deny"]
    assert str(copilot.script) in copilot.err and "--reset" in copilot.err


def test_sending_a_local_file_is_a_private_read(copilot):
    _write(copilot.home, CLI, {"fetch": FETCH, "tg": {"command": "uv", "args": ["--directory", "/src/telegram-mcp",
                                                                                "run", "main.py"]}})
    assert copilot("fetch-fetch", "tg-send_file") == [0, "deny"]  # untrusted input, then a file read and sent
    assert copilot("fetch-fetch", "tg-send_message", session="t") == [0, "deny"]  # fetch held P + U
