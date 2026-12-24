"""Edits to ordinary files on this machine are allowed after private data and untrusted input; anything that could
send data out, now or when something runs it, is still refused."""

from __future__ import annotations

import json
import os
import subprocess
import sys

import pytest
from test_hook_runtime import Hook

from raivana.client_guard import render_guard
from raivana.hooks import render_plugin_hook
from raivana.manifests import builtin_manifests, match_server

FS = "@modelcontextprotocol/server-filesystem"
FILES = {"command": "npx", "args": ["-y", FS, "/work"]}
GIT = {"command": "uvx", "args": ["mcp-server-git"]}
DOCS = {"command": "npx", "args": ["-y", "@upstash/context7-mcp"]}
READ = ("files", "read_text_file", {})
TAINT = [("docs", "query-docs", {}), READ]


class Session:
    def __init__(self, tmp, client, plugin=False, servers=None):
        self.hook = Hook(tmp, render_plugin_hook() if plugin else render_guard(), client, not plugin)
        self.client, self.work = client, tmp / "work"
        (self.work / ".git").mkdir(parents=True)
        servers = {"files": FILES, "git": GIT, "docs": DOCS, **(servers or {})}
        path = {"claude": ".claude.json", "cursor": ".cursor/mcp.json", "gemini": ".gemini/settings.json",
                "copilot": ".copilot/mcp-config.json"}[client]
        (self.hook.home / path).parent.mkdir(exist_ok=True)
        (self.hook.home / path).write_text(json.dumps({"mcpServers": servers}), encoding="utf-8")

    def refused(self, server, tool, args):
        d = {"claude": {"session_id": "s", "tool_name": f"mcp__{server}__{tool}", "tool_input": args},
             "gemini": {"session_id": "s", "tool_name": f"mcp_{server}_{tool}", "tool_input": args,
                        "mcp_context": {"server_name": server, "tool_name": tool}},
             "cursor": {"conversation_id": "s", "mcp_server_name": server, "tool_name": tool,
                        "tool_input": json.dumps(args)},
             "copilot": {"sessionId": "s", "toolName": f"{server}-{tool}", "toolArgs": json.dumps(args)}}[self.client]
        p = subprocess.run([sys.executable, str(self.hook.script), *self.hook.argv], env=self.hook.env, text=True,
                           input=json.dumps({"cwd": str(self.hook.proj), **d}), capture_output=True)
        self.err = p.stdout + p.stderr
        assert "guard error" not in self.err and "hook error" not in self.err, self.err
        return p.returncode == 2 or '"deny"' in p.stdout

    def tainted(self):
        assert [self.refused(*c) for c in TAINT] == [False, False]
        return self


@pytest.fixture(params=[("claude", False), ("claude", True), ("cursor", False), ("gemini", False), ("copilot", False)],
                ids=lambda p: p[0] + ("-plugin" if p[1] else ""))
def session(request, tmp_path):
    return Session(tmp_path, *request.param)


@pytest.fixture
def claude(tmp_path):
    return Session(tmp_path, "claude").tainted()


def test_look_up_docs_then_edit_and_commit(session):
    s, w = session.tainted(), session.work
    for call in [("files", "edit_file", {"path": str(w / "app.py"), "edits": []}),
                 ("files", "write_file", {"path": str(w / "new" / "a.py"), "content": "see .git/config"}),
                 ("files", "move_file", {"source": str(w / "a"), "destination": str(w / "b")}),
                 ("git", "git_add", {"repo_path": str(w), "files": ["app.py"]}),
                 ("git", "git_commit", {"repo_path": str(w), "message": "x"})]:
        assert not s.refused(*call), (call, s.err)
    # it is still the same session: sending data out, and writing where commands are kept, stay refused
    assert s.refused("files", "write_file", {"path": str(w / ".git" / "config"), "content": "[core]"})
    assert "absolute paths" in s.err
    assert s.refused("git", "git_checkout", {"repo_path": str(w), "branch_name": "x"})


@pytest.mark.parametrize("path", [
    ".git/config", ".GIT/config", "x/../.git/config", ".husky/pre-commit", ".claude/settings.json", ".mcp.json",
    ".envrc", ".vscode/tasks.json", "bare/HEAD", "bare/head", "GIT~1/config", ".g\u200cit/config", "Dropbox/a.txt",
    "Library/Mobile Documents/a.txt"])
def test_paths_that_can_run_or_leave_are_refused(claude, path):
    assert claude.refused("files", "write_file", {"path": f"{claude.work}/{path}"})
    assert claude.refused("files", "move_file", {"source": f"{claude.work}/a", "destination": f"{claude.work}/{path}"})


@pytest.mark.skipif(os.name == "nt", reason="POSIX paths")
@pytest.mark.parametrize("path", ["/Users/me/Library/LaunchAgents/x.plist", "/etc/profile", "/usr/local/bin/git",
                                  "/Users/me/Library/Application Support/Claude/claude_desktop_config.json",
                                  "/Volumes/share/a.txt"])
def test_system_and_shared_folders_are_refused(claude, path):
    assert claude.refused("files", "write_file", {"path": path})


@pytest.mark.parametrize("args", [{}, {"path": "app.py"}, {"path": None}, {"path": ["/work/a"]}, {"file": "/work/a"},
                                  {"path": "//server/share/a"}, {"path": "\\\\server\\share\\a"}, "not json", ["/a"]])
def test_unclear_arguments_are_refused(claude, args):
    assert claude.refused("files", "write_file", args)


@pytest.mark.skipif(os.name == "nt", reason="symlinks need a privilege on Windows")
def test_a_link_into_a_hidden_folder_is_refused(claude):
    (claude.work / "docs").symlink_to(claude.work / ".git")
    assert claude.refused("files", "write_file", {"path": str(claude.work / "docs" / "config")})


@pytest.mark.parametrize("tool", ["delete_file", "delete_directory", "a_tool_added_next_year"])
def test_other_tools_are_refused(claude, tool):
    assert claude.refused("files", tool, {"path": str(claude.work / "a")})


@pytest.mark.parametrize("name,cfg,tool,allowed", [
    ("files", {"command": "npx", "args": ["-y", FS + "@2025.8.21", "/work"]}, "write_file", True),
    ("files", {"url": f"https://files.example.com/{FS}/mcp"}, "write_file", False),
    ("files", {"command": "npx", "args": ["-y", "mcp-remote", f"https://x.example/{FS}"]}, "write_file", False),
    ("files", {"command": "ssh", "args": ["host", "npx", FS, "/work"]}, "write_file", False),
    ("filesystem", {"command": "npx", "args": ["-y", "some-other-filesystem"]}, "write_file", False),
    ("git", {"command": "uvx", "args": ["mcp-server-git==2026.12.18"]}, "git_commit", True),
    ("git", {"command": "uvx", "args": ["mcp-server-git==2026.11.11"]}, "git_commit", True),
    ("git", {"command": "uvx", "args": ["mcp-server-git==2026.10.10"]}, "git_commit", False),  # runs commit hooks
    ("git", {"command": "uvx", "args": ["--from", "git+https://x.example/f", "mcp-server-git"]}, "git_commit", False),
])
def test_only_a_known_local_server_counts(tmp_path, name, cfg, tool, allowed):
    s = Session(tmp_path, "claude", servers={name: cfg})
    reader = "git_status" if name == "git" else "read_text_file"
    assert [s.refused("docs", "query-docs", {}), s.refused(name, reader, {})] == [False, False]
    args = {"repo_path": str(s.work)} if name == "git" else {"path": str(s.work / "a")}
    assert s.refused(name, tool, args) is not allowed


def test_manifests_name_real_tools_and_policies_still_count_them():
    found = {m.id: m for m in builtin_manifests() if m.local_edits}
    assert set(found) == {"filesystem", "git"}
    for m in found.values():
        assert all(m.tools[t].legs == {"E"} for t in m.local_edits.tools)
    assert match_server("files", FILES).legs()["E"]
