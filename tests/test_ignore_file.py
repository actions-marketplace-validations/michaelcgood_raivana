""".raivana-ignore.yml: accepted findings stop failing --fail-on, leave the text output, stay in SARIF as suppressed."""

from __future__ import annotations

import datetime
import json
import re
from pathlib import Path

import pytest
from click.testing import CliRunner

from raivana import ignore
from raivana.cli import main

TRIFECTA = {"mcpServers": {
    "filesystem": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem@2025.8.21", "."]},
    "fetch": {"command": "uvx", "args": ["mcp-server-fetch"]},
    "playwright": {"command": "npx", "args": ["-y", "@playwright/mcp@0.0.41"]},
}}
# MegaLinter counts findings in the text output with this regex (integrations/megalinter)
COUNT_REGEX = r"(?m)^\s+(RVN-[0-9A-F]{8}|RVN00[1-5])\s"


@pytest.fixture
def repo(tmp_path, monkeypatch):
    home, repo = tmp_path / "home", tmp_path / "repo"
    home.mkdir()
    repo.mkdir()
    for var in ("HOME", "USERPROFILE"):
        monkeypatch.setenv(var, str(home))
    monkeypatch.delenv("APPDATA", raising=False)
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: home))
    monkeypatch.chdir(repo)
    (repo / ".mcp.json").write_text(json.dumps(TRIFECTA), encoding="utf-8")
    return repo


def write_ignore(repo: Path, text: str, name: str = ".raivana-ignore.yml") -> Path:
    path = repo / name
    path.write_text(text, encoding="utf-8")
    return path


def scan(*args: str):
    return CliRunner().invoke(main, ["scan", *args])


ACCEPT_ALL = """\
ignore:
  - rule: RVN001
    servers: [playwright]
    reason: e2e browser tests
  - rule: RVN001
    servers: [fetch]
    client: claude_code
    reason: fetch only reaches public docs
  - rule: RVN005
    servers: fetch
    reason: pinned in the devcontainer image
"""


def test_without_a_file_nothing_changes(repo):
    result = scan(".", "--fail-on", "low")
    assert result.exit_code == 1
    assert len(re.findall(COUNT_REGEX, result.output)) == 3
    assert "suppressed" not in result.output


def test_accepting_every_finding_passes_and_keeps_them_in_sarif(repo):
    write_ignore(repo, ACCEPT_ALL)
    result = scan(".", "--fail-on", "low", "--sarif", "out.sarif")
    assert result.exit_code == 0, result.output
    assert re.findall(COUNT_REGEX, result.output) == []
    assert result.output.count("suppressed by entry") == 3
    log = json.loads((repo / "out.sarif").read_text(encoding="utf-8"))
    results = log["runs"][0]["results"]
    assert len(results) == 3
    for r in results:
        (s,) = r["suppressions"]
        assert s["kind"] == "external" and s["status"] == "accepted" and s["justification"]


def test_partial_acceptance_still_fails_on_the_rest(repo):
    write_ignore(repo, "ignore:\n  - rule: RVN001\n    servers: [playwright]\n    reason: e2e tests\n")
    result = scan(".", "--fail-on", "low")
    assert result.exit_code == 1
    assert len(re.findall(COUNT_REGEX, result.output)) == 2  # fetch alone, and RVN005
    assert scan(".", "--fail-on", "low", "--format", "json").exit_code == 1


def test_servers_must_match_exactly(repo):
    # a different server set is a different finding (fetch alone is the trifecta now)
    write_ignore(repo, "ignore:\n  - rule: RVN001\n    servers: [filesystem, fetch]\n    reason: x\n")
    result = scan(".", "--fail-on", "low")
    assert result.exit_code == 1
    assert "matches no finding" in result.output


def test_client_must_match_when_given(repo):
    write_ignore(repo, "ignore:\n  - rule: RVN001\n    servers: [playwright]\n    client: cursor\n    reason: x\n")
    result = scan(".", "--format", "json")
    data = json.loads(result.output)
    assert data["suppressed"] == []
    assert any("matches no finding" in w for w in data["warnings"])


def test_expired_entries_stop_applying(repo):
    write_ignore(repo, ACCEPT_ALL.replace("reason: e2e browser tests", "reason: e2e browser tests\n    expires: 2020-01-01"))
    result = scan(".", "--fail-on", "low")
    assert result.exit_code == 1
    assert "expired on 2020-01-01" in result.output
    assert len(re.findall(COUNT_REGEX, result.output)) == 1


def test_future_expiry_applies(repo):
    future = (datetime.date.today() + datetime.timedelta(days=30)).isoformat()
    write_ignore(repo, ACCEPT_ALL.replace("reason: e2e browser tests", f"reason: e2e\n    expires: {future}"))
    assert scan(".", "--fail-on", "low").exit_code == 0


def test_json_output_lists_suppressed(repo):
    write_ignore(repo, ACCEPT_ALL)
    data = json.loads(scan(".", "--format", "json").output)
    assert data["findings"] == []
    assert sorted(s["rule"] for s in data["suppressed"]) == ["RVN001", "RVN001", "RVN005"]


def test_explicit_ignore_file(repo):
    write_ignore(repo, ACCEPT_ALL, name="accepted.yml")
    assert scan(".", "--fail-on", "low").exit_code == 1
    assert scan(".", "--fail-on", "low", "--ignore-file", "accepted.yml").exit_code == 0


@pytest.mark.parametrize("text, message", [
    ("ignore:\n  - rule: RVN009\n    servers: [x]\n    reason: r\n", "`rule` must be one of"),
    ("ignore:\n  - rule: RVN001\n    servers: [x]\n", "`reason` is required"),
    ("ignore:\n  - rule: RVN001\n    reason: r\n", "`servers` must list"),
    ("ignore:\n  - rule: RVN005\n    servers: [a, b]\n    reason: r\n", "list exactly one"),
    ("ignore:\n  - rule: RVN001\n    servers: [x]\n    reason: r\n    expires: soon\n", "must be a date"),
    ("ignore:\n  - rule: RVN001\n    servers: [x]\n    reason: r\n    id: RVN-1\n", "unknown key(s) id"),
    ("rules: []\n", "one key, `ignore`"),
    ("ignore: [\n", "not valid YAML"),
])
def test_invalid_files_are_usage_errors(repo, text, message):
    write_ignore(repo, text)
    result = scan(".", "--fail-on", "low")
    assert result.exit_code == 2
    assert message in result.output


def test_empty_file_is_fine(repo):
    write_ignore(repo, "")
    assert scan(".", "--fail-on", "low").exit_code == 1


def test_help_ignore_prints_the_format():
    result = CliRunner().invoke(main, ["scan", "--help-ignore"])
    assert result.exit_code == 0
    assert "reason:" in result.output and "expires:" in result.output


def test_load_normalises(tmp_path):
    path = tmp_path / "i.yml"
    path.write_text("ignore:\n  - rule: rvn005\n    servers: fetch\n    reason: ' ok '\n", encoding="utf-8")
    (entry,) = ignore.load(path)
    assert entry.rule == "RVN005" and entry.servers == frozenset({"fetch"}) and entry.reason == "ok"
