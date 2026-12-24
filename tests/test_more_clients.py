"""MCP configs of opencode, Goose, Cline, Kilo Code, Continue, Zed, Kiro, Amazon Q, Junie, Qwen Code, Crush, Amp,
LM Studio and LibreChat: each in the shape its own docs show, read into the same server entities."""

import json

import pytest
from click.testing import CliRunner

from raivana.cli import main
from raivana.nhi import redact
from raivana.nhi.collectors import mcp

GHP = "gh" + "p_" + "R" * 36


@pytest.fixture(autouse=True)
def _salt(tmp_path, monkeypatch):
    monkeypatch.setenv("RAIVANA_HOME", str(tmp_path / "rh"))
    redact.reset_salt_cache()


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")


def servers(tmp_path, projects=()):
    res = mcp.collect(project_dirs=tuple(str(p) for p in projects), home=str(tmp_path / "home"))
    return {(e.metadata["client"], e.name): e for e in res.entities}, res.warnings


def test_opencode_v1_v2_and_jsonc(tmp_path):
    home, repo = tmp_path / "home", tmp_path / "repo"
    write(home / ".config/opencode/opencode.json", {"$schema": "https://opencode.ai/config.json", "mcp": {
        "fs": {"type": "local", "command": ["npx", "-y", "@modelcontextprotocol/server-filesystem@2025.8.21", "~"],
               "environment": {"GITHUB_TOKEN": GHP}},
        "off": {"type": "local", "command": ["uvx", "mcp-server-fetch"], "enabled": False}}})
    write(repo / "opencode.jsonc", """{
      // v2: servers under mcp.servers
      "mcp": {"servers": {
        "docs": {"type": "remote", "url": "https://mcp.example.com/mcp", "headers": {"Authorization": "Bearer x"},},
        "web": {"type": "local", "command": ["uvx", "mcp-server-fetch==2025.4.7"], "disabled": true},
      }},
    }""")
    found, warnings = servers(tmp_path, [repo])
    fs = found[("opencode", "fs")].metadata
    assert fs["command"] == "npx" and fs["package"] == "@modelcontextprotocol/server-filesystem@2025.8.21"
    assert fs["pinned"] is True and fs["transport"] == "stdio" and fs["env_var_names"] == ["GITHUB_TOKEN"]
    assert found[("opencode", "fs")].has_plaintext_secret
    assert found[("opencode", "off")].metadata["disabled"] is True
    docs = found[("opencode", "docs")].metadata
    assert docs["transport"] == "http" and docs["url"] == "https://mcp.example.com/mcp"
    assert docs["config_scope"] == "project" and found[("opencode", "web")].metadata["disabled"] is True
    assert not warnings


def test_goose_extensions_skip_builtins(tmp_path):
    write(tmp_path / "home/.config/goose/config.yaml", """
GOOSE_PROVIDER: anthropic
extensions:
  developer: {type: builtin, name: developer, enabled: true, bundled: true}
  computercontroller: {type: platform, name: computercontroller, enabled: true}
  filesystem:
    type: stdio
    name: filesystem
    enabled: true
    cmd: npx
    args: ["-y", "@modelcontextprotocol/server-filesystem", "/tmp"]
    envs: {}
  remote-tools:
    type: streamable_http
    enabled: false
    uri: "https://example.com/mcp"
""")
    found, _ = servers(tmp_path)
    assert set(found) == {("goose", "filesystem"), ("goose", "remote-tools")}
    assert found[("goose", "filesystem")].metadata["command"] == "npx"
    assert found[("goose", "filesystem")].metadata["pinned"] is False
    remote = found[("goose", "remote-tools")].metadata
    assert remote["url"] == "https://example.com/mcp" and remote["disabled"] is True


def test_continue_list_and_block_files(tmp_path):
    home, repo = tmp_path / "home", tmp_path / "repo"
    write(home / ".continue/config.yaml", """
name: Local config
version: 0.0.1
mcpServers:
  - name: SQLite MCP
    command: npx
    args: ["-y", "mcp-sqlite", "/Users/me/app.db"]
""")
    write(repo / ".continue/mcpServers/playwright-mcp.yaml", """
name: Playwright mcpServer
version: 0.0.1
schema: v1
mcpServers:
  - name: Browser search
    command: npx
    args: ["@playwright/mcp@latest"]
""")
    write(repo / ".continue/mcpServers/mcp.json", {"mcpServers": {"fetch": {"command": "uvx",
                                                                            "args": ["mcp-server-fetch"]}}})
    write(repo / ".continue/mcpServers/notes.md", "not a config")
    found, warnings = servers(tmp_path, [repo])
    assert {k for k in found if k[0] == "continue"} == {("continue", "SQLite MCP"), ("continue", "Browser search"),
                                                         ("continue", "fetch")}
    assert found[("continue", "Browser search")].metadata["config_scope"] == "project"
    assert not warnings


@pytest.mark.parametrize("client, rel, key", [
    ("cline", ".cline/data/settings/cline_mcp_settings.json", "mcpServers"),
    ("cline", "Library/Application Support/Code/User/globalStorage/saoudrizwan.claude-dev/settings/"
              "cline_mcp_settings.json", "mcpServers"),
    ("kilo_code", ".config/Code/User/globalStorage/kilocode.kilo-code/settings/mcp_settings.json", "mcpServers"),
    ("kiro", ".kiro/settings/mcp.json", "mcpServers"),
    ("amazon_q", ".aws/amazonq/mcp.json", "mcpServers"),
    ("junie", ".junie/mcp/mcp.json", "mcpServers"),
    ("qwen_code", ".qwen/settings.json", "mcpServers"),
    ("lm_studio", ".lmstudio/mcp.json", "mcpServers"),
    ("zed", ".config/zed/settings.json", "context_servers"),
    ("crush", ".config/crush/crush.json", "mcp"),
])
def test_user_level_files(tmp_path, client, rel, key):
    write(tmp_path / "home" / rel, {"theme": "x", key: {
        "github": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-github@2025.4.8"],
                   "env": {"GITHUB_PERSONAL_ACCESS_TOKEN": GHP}},
        "remote": {"type": "http", "url": "https://mcp.linear.app/mcp", "headers": {"Authorization": "Bearer y"}}}})
    found, _ = servers(tmp_path)
    assert set(found) == {(client, "github"), (client, "remote")}
    assert found[(client, "github")].has_plaintext_secret
    assert found[(client, "remote")].metadata["url"] == "https://mcp.linear.app/mcp"


def test_amp_dotted_key_and_zed_legacy_command(tmp_path):
    home = tmp_path / "home"
    write(home / ".config/amp/settings.json", {"amp.mcpServers": {
        "playwright": {"command": "npx", "args": ["-y", "@playwright/mcp@0.0.41"]}}})
    write(home / ".config/zed/settings.json", """{
      // Zed before 0.190
      "context_servers": {"postgres": {"command": {"path": "uvx",
          "args": ["mcp-server-postgres==0.1.0", "postgres://localhost/app"], "env": {}}, "settings": {}}},
      "agent": {"profiles": {"write": {"context_servers": {"postgres": {"tools": {"query": true}}}}}}
    }""")
    found, _ = servers(tmp_path)
    assert set(found) == {("amp", "playwright"), ("zed", "postgres")}
    pg = found[("zed", "postgres")].metadata
    assert pg["command"] == "uvx" and pg["pinned"] is True and pg["args"][0] == "mcp-server-postgres==0.1.0"


def test_project_files(tmp_path):
    repo = tmp_path / "repo"
    for _, rel, key in mcp.PROJECT_FILES:
        name = rel.replace("/", "_").strip("._")
        if rel.endswith(".yaml"):
            write(repo / rel, f"{key}:\n  {name}:\n    command: uvx\n    args: [mcp-server-time==0.6.2]\n")
        else:
            write(repo / rel, {key: {name: {"command": "uvx", "args": ["mcp-server-time==0.6.2"]}}})
    found, warnings = servers(tmp_path, [repo])
    assert not warnings
    assert {(c, rel.replace("/", "_").strip("._")) for c, rel, _ in mcp.PROJECT_FILES} == set(found)
    assert all(e.metadata["config_scope"] == "project" for e in found.values())


@pytest.mark.parametrize("rel, client", [
    ("opencode.json", "opencode"), ("x/.continue/mcpServers/a.yaml", "continue"), ("goose/config.yaml", "goose"),
    ("cline_mcp_settings.json", "cline"), (".kiro/settings/mcp.json", "kiro"), ("librechat.yaml", "librechat"),
    (".zed/settings.json", "zed"), ("crush.json", "crush"), ("amp/settings.json", "amp"),
])
def test_explicit_file_names(tmp_path, rel, client):
    assert mcp.file_location(tmp_path / rel).client == client


def test_bad_yaml_is_a_warning(tmp_path):
    write(tmp_path / "home/.config/goose/config.yaml", "extensions: [unclosed\n")
    found, warnings = servers(tmp_path)
    assert not found and any("config.yaml" in w for w in warnings)


def test_scan_reports_a_trifecta_in_a_new_client(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    repo = tmp_path / "repo"
    write(repo / "opencode.json", {"mcp": {
        "fs": {"type": "local", "command": ["npx", "-y", "@modelcontextprotocol/server-filesystem@2025.8.21", "."]},
        "fetch": {"type": "local", "command": ["uvx", "mcp-server-fetch==2025.4.7"]}}})
    result = CliRunner().invoke(main, ["scan", str(repo), "--no-home", "--fail-on", "high"])
    assert result.exit_code == 1, result.output
    assert "lethal trifecta" in result.output and "opencode" in result.output  # fetch alone completes it now


TRIFECTA = {"fs": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem@2025.8.21", "."]},
            "fetch": {"command": "uvx", "args": ["mcp-server-fetch==2025.4.7"]}}


@pytest.mark.parametrize("rel, key, expected", [
    ("home/.cursor/mcp.json", "mcpServers", "raivana guard install --client cursor"),
    ("home/.codeium/windsurf/mcp_config.json", "mcpServers", "raivana guard install --client devin"),
    ("repo/.vscode/mcp.json", "servers", "raivana guard install --client copilot --scope project --project-dir {repo}"),
    ("repo/.gemini/settings.json", "mcpServers",
     "raivana guard install --client gemini --scope project --project-dir {repo}"),
    ("repo/opencode.json", "mcp", "raivana scan --export-evidence raivana-evidence"),
])
def test_fix_points_to_the_guard_for_clients_it_covers(tmp_path, rel, key, expected):
    from raivana.mcp_risk import analyze

    write(tmp_path / rel, {key: TRIFECTA})
    res = mcp.collect(project_dirs=(str(tmp_path / "repo"),), home=str(tmp_path / "home"))
    (finding,) = analyze(res.entities)["findings"]
    assert finding.fix_command == expected.format(repo=(tmp_path / "repo").resolve().as_posix())


def test_pre_commit_hook_runs_for_every_project_config():
    import re
    from pathlib import Path

    import yaml

    root = Path(__file__).resolve().parents[1]
    hooks = root / ".pre-commit-hooks.yaml"
    if not hooks.is_file():
        pytest.skip(".pre-commit-hooks.yaml is not part of the sdist")
    (hook,) = yaml.safe_load(hooks.read_text(encoding="utf-8"))
    files = re.compile(hook["files"])
    for _, rel, _ in mcp.PROJECT_FILES:
        assert files.search(rel) and files.search("sub/" + rel), rel
    assert files.search(".continue/mcpServers/playwright.yaml") and files.search(".raivana-ignore.yml")
    assert not files.search("settings.json") and not files.search("package.json")
