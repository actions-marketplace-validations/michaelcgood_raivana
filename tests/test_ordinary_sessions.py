"""Ordinary sessions, replayed call by call through the generated guard scripts.

The other guard tests ask whether an attack is refused. These ask the opposite: does everyday work get through?
raivana 0.3.10 refused a session's second web fetch, and no test noticed.

* ``ORDINARY`` must never be refused.
* ``REFUSED_TODAY`` is everyday work the guard refuses, some of it on purpose. Each is a strict expected failure:
  when a change lets one through, the test fails until the session moves to ``ORDINARY``.
* ``BLOCK_THEIR_OWN_REPEAT`` lists every tool that is refused the second time it is called. A manifest edit that
  adds one has to say so here.
"""

from __future__ import annotations

import pytest
from test_hook_runtime import Hook

from raivana.client_guard import render_guard
from raivana.hooks import render_plugin_hook
from raivana.manifests import builtin_manifests, match_server


def npx(package, *args):
    return {"command": "npx", "args": ["-y", package, *args]}


def uvx(package, *args):
    return {"command": "uvx", "args": [package, *args]}


SERVERS = {
    "brave": (npx("@brave/brave-search-mcp-server"), "brave-search"),
    "browser": (npx("@playwright/mcp@latest"), "playwright"),
    "commander": (npx("@wonderwhy-er/desktop-commander"), "desktop-commander"),
    "devtools": (npx("chrome-devtools-mcp@latest"), "chrome-devtools"),
    "docs": (npx("@upstash/context7-mcp"), "context7"),
    "exa": (npx("exa-mcp-server"), "exa"),
    "fetch": (uvx("mcp-server-fetch"), "fetch"),
    "files": (npx("@modelcontextprotocol/server-filesystem", "/work/app"), "filesystem"),
    "firecrawl": (npx("firecrawl-mcp"), "firecrawl"),
    "git": (uvx("mcp-server-git"), "git"),
    "github": ({"command": "github-mcp-server", "args": ["stdio"]}, "github"),
    "grafana": ({"command": "mcp-grafana", "args": []}, "grafana"),
    "memory": (npx("@modelcontextprotocol/server-memory"), "memory"),
    "pg": (uvx("postgres-mcp", "--access-mode=unrestricted"), "postgres-mcp"),
    "pg_ro": (uvx("postgres-mcp", "--access-mode=restricted"), "postgres-mcp"),
    "supabase": (npx("@supabase/mcp-server-supabase"), "supabase"),
    "supabase_ro": (npx("@supabase/mcp-server-supabase", "--read-only"), "supabase"),
    "tavily": (npx("tavily-mcp"), "tavily"),
}

ORDINARY = {
    # research
    "search the web and read several pages": "brave.brave_web_search fetch.fetch fetch.fetch brave.brave_web_search "
                                             "fetch.fetch",
    "research with hosted search tools": "tavily.tavily_search tavily.tavily_extract exa.web_search_exa "
                                         "firecrawl.firecrawl_scrape firecrawl.firecrawl_scrape",
    "save research notes to memory": "fetch.fetch memory.create_entities fetch.fetch memory.add_observations",
    "recall notes and add to them": "brave.brave_web_search memory.read_graph memory.add_observations",
    # coding
    "look up library documentation": "docs.resolve-library-id docs.query-docs docs.query-docs",
    "read, edit and commit": "files.list_directory files.read_text_file files.edit_file files.read_text_file "
                             "files.write_file git.git_status git.git_diff git.git_add git.git_commit",
    "triage issues without writing": "github.list_issues github.issue_read github.search_code github.issue_read",
    # data
    "query a read-only database": "pg_ro.execute_sql pg_ro.execute_sql supabase_ro.execute_sql "
                                  "supabase_ro.execute_sql",
    "look at dashboards": "grafana.query_prometheus grafana.query_prometheus",
    # browsing
    "open one page and inspect it": "devtools.new_page devtools.list_console_messages "
                                    "devtools.list_network_requests devtools.take_screenshot",
}

REFUSED_TODAY = {
    "visit two pages": ("browser.browser_navigate browser.browser_navigate",
                        "a page may be signed in, so every visit counts as a private read"),
    "open a page and click": ("browser.browser_navigate browser.browser_click", "as above; a click can submit a form"),
    "open a page and click (DevTools)": ("devtools.new_page devtools.take_snapshot devtools.click", "as above"),
    "look up docs, then edit a file": ("docs.query-docs files.read_text_file files.edit_file",
                                       "a local file write counts as sending data out"),
    "look up docs, then commit": ("docs.query-docs git.git_diff git.git_commit",
                                  "a local commit counts as sending data out, though the server cannot push"),
    "read two files (Desktop Commander)": ("commander.read_file commander.read_file",
                                           "read_file can also fetch a URL; the guard does not look at arguments"),
    "run two commands (Desktop Commander)": ("commander.start_process commander.start_process",
                                             "a command can do anything"),
    "run two queries (Postgres, writes on)": ("pg.execute_sql pg.execute_sql", "SQL can write"),
    "run two queries (Supabase, writes on)": ("supabase.execute_sql supabase.execute_sql",
                                              "on purpose: SQL can write, and this is a published exfiltration"),
    "run two SQL panels (Grafana)": ("grafana.query_sql grafana.query_sql", "SQL can write"),
}

BLOCK_THEIR_OWN_REPEAT = {
    "chrome-devtools": {"evaluate", "evaluate_script", "execute_3p_developer_tool", "execute_webmcp_tool", "navigate",
                        "navigate_page", "new_page"},
    "desktop-commander": {"interact_with_process", "read_file", "start_process"},
    "google-workspace": {"download_chat_attachment"},
    "grafana": {"ask_assistant", "query_datasource", "query_influxdb", "query_sql"},
    "kubernetes": {"pods_exec"},
    "playwright": {"browser_evaluate", "browser_navigate"},
    "postgres-mcp": {"execute_sql"},
    "supabase": {"execute_sql", "run_notebook"},
}


@pytest.fixture(params=["guard", "plugin"])
def replay(request, tmp_path):
    """Run a session; return the calls that were refused."""
    guard = request.param == "guard"
    hook = Hook(tmp_path, render_guard() if guard else render_plugin_hook(), "claude", guard)
    hook.configure({name: cfg for name, (cfg, _) in SERVERS.items()})

    def run(session):
        calls = session.split()
        codes = hook(*("mcp__" + c.replace(".", "__") for c in calls))
        assert set(codes) <= {0, 2}, hook.err
        return [f"call {i}: {c}" for i, (c, code) in enumerate(zip(calls, codes, strict=True), 1) if code]
    return run


@pytest.mark.parametrize("session", ORDINARY.values(), ids=ORDINARY)
def test_ordinary_session_is_never_refused(replay, session):
    assert replay(session) == []


@pytest.mark.parametrize("session", [pytest.param(s, marks=pytest.mark.xfail(strict=True, reason=why), id=name)
                                     for name, (s, why) in REFUSED_TODAY.items()])
def test_session_refused_today(replay, session):
    assert replay(session) == []


def test_the_replay_does_refuse_an_exfiltration(replay):
    """Otherwise a guard that is not running would pass every test above."""
    assert replay("fetch.fetch files.read_text_file fetch.fetch") == ["call 3: fetch.fetch"]


@pytest.mark.parametrize("name", SERVERS)
def test_sessions_use_real_servers_and_tools(name):
    """A misspelled tool gets the manifest's default legs, and an unknown server is never refused."""
    cfg, manifest_id = SERVERS[name]
    manifest = match_server(name, cfg)
    assert manifest is not None and manifest.id == manifest_id
    sessions = [*ORDINARY.values(), *(s for s, _ in REFUSED_TODAY.values())]
    used = {tool for s in sessions for srv, tool in (c.split(".", 1) for c in s.split()) if srv == name}
    assert used and used <= set(manifest.tools)


def test_tools_that_block_their_own_repeat_are_listed():
    found = {m.id: {name for name, tool in m.tools.items() if tool.legs == {"P", "U", "E"}}
             for m in builtin_manifests()}
    assert {k: v for k, v in found.items() if v} == BLOCK_THEIR_OWN_REPEAT
