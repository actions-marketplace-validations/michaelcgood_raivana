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
            self.err = p.communicate(timeout=60)[1]
            out.append(p.returncode)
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
    assert hook("mcp__fetch__fetch", "mcp__fetch__fetch") == [0, 0]
    lines = (hook.state / "decisions.jsonl").read_text().splitlines()
    assert len(lines) == 4 and json.loads(lines[3])["prev"] == json.loads(lines[2])["hash"]


def test_old_session_files_are_removed(tmp_path):
    old, recent = tmp_path / ("a" * 16 + ".json"), tmp_path / ("b" * 16 + ".json")
    old.write_text("{}")
    recent.write_text("{}")
    os.utime(old, (0, time.time() - 31 * 86400))
    rt.load_state(str(tmp_path), str(tmp_path / ("c" * 16 + ".json")), 0)
    assert recent.exists() and not old.exists()


# ------------------------------------------------------------------------------------------------ Copilot
def test_calls_without_a_session_id_are_kept_per_folder_and_expire(copilot, tmp_path):
    copilot.configure({"files": files(), "fetch": FETCH})
    chain = ("files-read_text_file", "fetch-fetch", "fetch-fetch")
    assert copilot(*chain, session=None) == [0, 0, 2]
    other = tmp_path / "other"
    other.mkdir()
    assert copilot("fetch-fetch", session=None, cwd=other) == [0]
    for f in copilot.state.glob("*.json"):
        os.utime(f, (0, time.time() - 9 * 3600))
    assert copilot("fetch-fetch", session=None) == [0]


def test_broken_config_of_another_client_is_skipped(copilot):
    (copilot.home / ".claude.json").write_text("{broken")
    vscode = copilot.proj / ".vscode"
    vscode.mkdir()
    (vscode / "mcp.json").write_text(json.dumps({"servers": {"files": files(), "fetch": FETCH}}))
    assert copilot("bash", "files-read_text_file", "fetch-fetch", "fetch-fetch") == [0, 0, 0, 2]
    (vscode / "mcp.json").write_text("{broken")  # its own config: unknown servers, so refuse
    assert copilot("bash", "files-read_text_file") == [0, 2]


def test_another_clients_read_only_setting_is_not_borrowed(copilot):
    copilot.configure({"github": {"command": "docker", "args": ["run", "ghcr.io/github/github-mcp-server"],
                                  "env": {"GITHUB_READ_ONLY": "1"}}})
    assert copilot("github-get_issue", "github-create_pull_request") == [0, 2]


@pytest.mark.parametrize("tools", [
    ("github-mcp-server-get_issue", "github-mcp-server-create_pull_request"),
    ("mcp_filesystem_read_text_file", "mcp_fetch_fetch", "mcp_fetch_fetch"),
])
def test_host_provided_servers_are_recognized_without_a_config(copilot, tools):
    codes = copilot(*tools)
    assert codes[-1] == 2 and set(codes[:-1]) == {0}
    assert copilot("git-something-else", "fetch-and-merge", session="x") == [0, 0]
