"""A browser server that is certain to start signed out: its pages are untrusted input, but not private data."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest
from test_hook_runtime import Hook

from raivana.client_guard import render_guard
from raivana.hooks import render_plugin_hook, server_table
from raivana.manifests import match_server
from raivana.mcp_risk import analyze
from raivana.nhi.collectors.mcp import collect

PW, CDT = "@playwright/mcp", "chrome-devtools-mcp"
NO_CONFIG = {"CHROME_DEVTOOLS_MCP_NO_CONFIG_DISCOVERY": "1"}
CDT_ARGS = ["--isolated", "--fileNavigations=false"]


def npx(package, *args, env=None, command="npx", first=("-y",)):
    return {"command": command, "args": [*first, package, *args], **({"env": env} if env else {})}


ISOLATED = npx(PW + "@latest", "--isolated")
ISOLATED_CDT = npx(CDT + "@latest", *CDT_ARGS, env=NO_CONFIG)
FILES = {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", "/work/app"]}
FETCH = {"command": "uvx", "args": ["mcp-server-fetch"]}


@pytest.mark.parametrize("cfg", [
    ISOLATED,
    npx(PW, "--isolated", "--headless", "--browser", "chrome", "--viewport-size=1280x720"),
    npx(PW + "@0.0.55", "--isolated"),
    npx(PW + "@0.0.88", "--isolated", "--caps=vision,pdf"),
    npx(PW, env={"PLAYWRIGHT_MCP_ISOLATED": "true", "PLAYWRIGHT_MCP_HEADLESS": "1", "HOME": "/x"}),
    npx("npx", "-y", PW, "--isolated", command="cmd", first=("/c",)),
    npx(PW, "--isolated", command="bunx", first=()),
    {"command": f"npx -y {PW} --isolated"},
    ISOLATED_CDT,
    npx(CDT + "@1.11.0", "--isolated=true", "--no-file-navigations", "--headless=true", env=NO_CONFIG),
])
def test_signed_out(cfg):
    assert match_server("web", cfg).starts_signed_out(cfg)


@pytest.mark.parametrize("cfg", [
    npx(PW),
    npx(PW, "--headless"),
    npx(PW, "--isolated", "false"),
    npx(PW, "--isolated=false"),
    npx(PW, env={"PLAYWRIGHT_MCP_ISOLATED": "false"}),
    npx(PW + "@0.0.54", "--isolated"),  # opens file:// pages
    npx(PW + "@next", "--isolated"),
    npx(PW, "--isolated", "--storage-state=auth.json"),
    npx(PW, "--isolated", "--storage-state", "auth.json"),
    npx(PW, "--isolated", "--cdp-endpoint", "http://127.0.0.1:9222"),
    npx(PW, "--isolated", "--extension"),
    npx(PW, "--isolated", "--config", "pw.json"),
    npx(PW, "--isolated", "--secrets", ".env"),
    npx(PW, "--isolated", "--init-page", "login.ts"),
    npx(PW, "--isolated", "--allow-unrestricted-file-access"),
    npx(PW, "--isolated", "--caps", "storage"),
    npx(PW, "--isolated", "--caps=vision,storage"),
    npx(PW, "--isolated", "--an-option-added-next-year"),
    npx(PW, "--isolated", env={"PLAYWRIGHT_MCP_STORAGE_STATE": "auth.json"}),
    npx(PW, "--isolated", env={"PLAYWRIGHT_MCP_CONFIG": "pw.json"}),
    {"command": "docker", "args": ["run", "-i", "mcr.microsoft.com/playwright/mcp", "--isolated"]},
    {"command": "node", "args": ["/opt/@playwright/mcp/cli.js", "--isolated"]},
    {"url": "http://127.0.0.1:8931/mcp?x=@playwright/mcp", "args": ["--isolated"]},
    npx(CDT, "--isolated", env=NO_CONFIG),  # opens file:// pages
    npx(CDT, *CDT_ARGS),  # a config file could connect it to another browser
    npx(CDT + "@1.10.1", *CDT_ARGS, env=NO_CONFIG),
    npx(CDT, *CDT_ARGS, "--autoConnect", env=NO_CONFIG),
    npx(CDT, *CDT_ARGS, "--browserUrl=http://127.0.0.1:9222", env=NO_CONFIG),
    npx(CDT, *CDT_ARGS, "--chromeArg=--user-data-dir=/x", env=NO_CONFIG),
    npx(CDT, *CDT_ARGS, "--no-isolated", env=NO_CONFIG),
])
def test_anything_else_counts_as_signed_in(cfg):
    assert not match_server("playwright" if "playwright" in str(cfg) else "chrome-devtools", cfg).starts_signed_out(cfg)


@pytest.fixture(params=["guard", "plugin"])
def hook(request, tmp_path):
    guard = request.param == "guard"
    return Hook(tmp_path, render_guard() if guard else render_plugin_hook(), "claude", guard)


PW_SESSION = ["browser_navigate", "browser_snapshot", "browser_click", "browser_navigate", "browser_type",
              "browser_evaluate", "browser_navigate"]
CDT_SESSION = ["new_page", "take_snapshot", "click", "navigate_page", "fill", "evaluate_script", "navigate_page"]


@pytest.mark.parametrize("cfg,session", [(ISOLATED, PW_SESSION), (ISOLATED_CDT, CDT_SESSION)])
def test_browsing_is_not_refused_until_private_data_is_read(hook, cfg, session):
    hook.configure({"web": cfg, "files": FILES})
    calls = ["mcp__web__" + t for t in session]
    assert hook(*calls) == [0] * len(calls)
    assert hook("mcp__files__read_text_file", calls[0]) == [0, 2]
    assert "--isolated" not in hook.err


@pytest.mark.parametrize("cfg,session", [(npx(PW), PW_SESSION), (npx(CDT), CDT_SESSION)])
def test_by_default_the_refusal_names_the_setting(hook, cfg, session):
    hook.configure({"web": cfg})
    assert hook("mcp__web__" + session[0], "mcp__web__" + session[2]) == [0, 2]
    assert "--isolated" in hook.err


@pytest.mark.parametrize("cfg,tool", [(ISOLATED, "browser_file_upload"), (ISOLATED_CDT, "upload_file"),
                                      (ISOLATED_CDT, "get_os_app_state"), (ISOLATED, "a_tool_added_next_year")])
def test_private_data_that_is_not_a_page_still_counts(hook, cfg, tool):
    hook.configure({"web": cfg, "fetch": FETCH})
    assert 2 in hook("mcp__fetch__fetch", "mcp__web__" + tool, "mcp__fetch__fetch")


def test_environment_the_payload_leaves_out_is_read_from_the_config(tmp_path):
    """Cursor and Gemini send the command line, not the environment, where a saved login may be set."""
    for name, env, want in (("a", None, False), ("b", {"PLAYWRIGHT_MCP_STORAGE_STATE": "auth.json"}, True)):
        tmp = tmp_path / name
        tmp.mkdir()
        hook = Hook(tmp, render_guard(), "cursor", True)
        (hook.home / ".cursor").mkdir()
        servers = {"web": npx(PW, "--isolated", env=env)}
        (hook.home / ".cursor" / "mcp.json").write_text(json.dumps({"mcpServers": servers}), encoding="utf-8")

        def denied(tool, hook=hook):
            data = {"hook_event_name": "beforeMCPExecution", "conversation_id": "s", "mcp_server_name": "web",
                    "tool_name": tool, "command": f"npx -y {PW} --isolated", "workspace_roots": [str(hook.proj)]}
            p = subprocess.run([sys.executable, str(hook.script), *hook.argv], input=json.dumps(data), text=True,
                               capture_output=True, env=hook.env, check=True)
            return json.loads(p.stdout)["permission"] == "deny"
        assert [denied("browser_navigate"), denied("browser_click")] == [False, want]


def test_two_definitions_must_both_be_signed_out(tmp_path):
    hook = Hook(tmp_path, render_guard(), "copilot", True)
    for rel, key, cfg in ((".copilot/mcp-config.json", "mcpServers", ISOLATED),
                          (".config/Code/User/mcp.json", "servers", npx(PW))):
        path = hook.home / rel
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps({key: {"web": cfg}}), encoding="utf-8")
    assert hook("mcp__web__browser_navigate", "mcp__web__browser_click") == [0, "deny"]


@pytest.mark.parametrize("cfg,pages", [
    (npx(PW), True), (ISOLATED, False), (npx(CDT), True), (ISOLATED_CDT, False),
    (npx(PW, "--isolated", env={"PLAYWRIGHT_MCP_STORAGE_STATE": "a.json"}), True)])
def test_scan_and_hook_sync_agree_with_the_guard(tmp_path, monkeypatch, cfg, pages):
    """The scan still reports the server: a signed-out browser can upload a local file."""
    for var in ("HOME", "USERPROFILE"):
        monkeypatch.setenv(var, str(tmp_path))
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: tmp_path))
    repo = tmp_path / "repo"
    repo.mkdir()
    monkeypatch.chdir(repo)
    (repo / ".mcp.json").write_text(json.dumps({"mcpServers": {"web": cfg}}), encoding="utf-8")
    servers = analyze(collect((str(repo),)).entities)["servers"]
    manifest = match_server("web", cfg)
    from_pages = {t for t, c in manifest.tools.items() if c.reads_private and c.resource_type == "web_page"}
    assert from_pages and bool(from_pages & set(servers[0].legs["P"])) is pages
    table = server_table(servers)["web"]["tools"]
    assert any("P" in table[t] for t in from_pages) is pages
    upload = "browser_file_upload" if manifest.id == "playwright" else "upload_file"
    assert upload in servers[0].legs["P"] and table[upload] == ["E", "P"]
