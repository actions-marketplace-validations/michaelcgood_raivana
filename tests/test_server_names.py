"""Two configured names can become one in tool names (`my files`, `my.files`): then the legs of both count."""

from __future__ import annotations

import json

import pytest
from test_hook_runtime import FETCH, Hook, files

from raivana._hook_runtime import tool_prefix
from raivana.client_guard import render_guard
from raivana.hooks import matcher, render_hook, render_plugin_hook
from raivana.manifests import find_manifest


@pytest.mark.parametrize("script", ["guard", "plugin"])
@pytest.mark.parametrize("order", [1, -1])
def test_names_that_become_one_keep_every_leg(script, order, tmp_path):
    hook = Hook(tmp_path, render_guard() if script == "guard" else render_plugin_hook(), "claude", script == "guard")
    docs = {"command": "npx", "args": ["-y", "@upstash/context7-mcp"]}
    hook.configure(dict([("my files", files()), ("my.files", docs), ("web", FETCH)][::order]))
    assert hook("mcp__my_files__read_text_file", "mcp__web__fetch") == [0, 2]  # private from one, untrusted from the other


ENTRY = {"tools": {"read": ["P", "U"]}, "default": ["P", "U"], "finding": "f"}
SEND = {"tools": {"send": ["E"]}, "default": ["E"], "finding": "g"}


def test_an_exported_hook_covers_the_name_the_client_uses(tmp_path):
    table = {"my db": ENTRY, "out.box": SEND}
    assert "mcp__my_db__.*" in matcher(table).split("|")
    hook = Hook(tmp_path, render_hook(table), "claude", False)
    assert hook("mcp__my_db__read", "mcp__out_box__send") == [0, 2]


def test_a_synced_table_covers_the_name_the_client_uses(tmp_path):
    hook = Hook(tmp_path, render_guard(), "claude", True)
    (hook.home / ".raivana").mkdir()
    table = {"my db": ENTRY, "my.db": SEND, "out.box": SEND}
    (hook.home / ".raivana" / "claude-code-hook-table.json").write_text(json.dumps(table), encoding="utf-8")
    assert hook("mcp__out_box__send", "mcp__my_db__other", "mcp__out_box__send") == [0, 0, 2]
    assert hook("mcp__my_db__other", "mcp__my_db__other", session="t") == [0, 2]  # read, and can send too


def test_the_authzen_catalog_uses_the_name_the_client_uses():
    assert "mcp__my_web__fetch" in find_manifest("uvx mcp-server-fetch", "x").to_catalog("my web")


@pytest.mark.parametrize("name,written", [("my files", "my_files"), ("caf\u00e9", "caf_"), ("\U0001f4c1 files", "___files")])
def test_names_are_written_as_claude_code_writes_them(name, written):
    """Read from Claude Code 2.1.358, with a server configured under each name."""
    assert tool_prefix(name) == written


@pytest.mark.parametrize("script", ["guard", "plugin"])
@pytest.mark.parametrize("name", ["my files", "\U0001f4c1 files", "\U0001f4c1"])
def test_a_tool_keeps_its_own_legs_under_any_name(script, name, tmp_path):
    """The name can be longer in the tool name than in the config: the tool must not lose its first letters."""
    hook = Hook(tmp_path, render_guard() if script == "guard" else render_plugin_hook(), "claude", script == "guard")
    hook.configure({name: files(), "web": FETCH})
    assert hook("mcp__web__fetch", f"mcp__{tool_prefix(name)}__read_text_file", "mcp__web__fetch") == [0, 0, 2]


@pytest.mark.parametrize("script", ["guard", "plugin"])
@pytest.mark.parametrize("name", ["@playwright/mcp", "Google Workspace"])
def test_a_server_known_only_by_its_name(script, name, tmp_path):
    """The command says nothing, so the configured name decides, special characters included."""
    hook = Hook(tmp_path, render_guard() if script == "guard" else render_plugin_hook(), "claude", script == "guard")
    hook.configure({name: {"command": "/opt/run.sh"}, "web": FETCH})
    assert hook("mcp__web__fetch", f"mcp__{tool_prefix(name)}__not_a_listed_tool", "mcp__web__fetch")[1:] != [0, 0]
