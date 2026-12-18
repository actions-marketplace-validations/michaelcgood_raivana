"""`raivana scan PATHS --format sarif / --sarif / --fail-on`: SARIF 2.1.0 for GitHub code scanning. Offline: every
test runs against a synthetic HOME and repository, never the real ones."""

import json
import re
from pathlib import Path

import pytest
from click.testing import CliRunner

from raivana import __version__
from raivana.cli import main
from raivana.sarif import RULES, SEVERITIES, meets, severity_for

GH_TOKEN = "ghp_aB3dE6gH9jK2mN5pQ8sT1vW4yZ7bC0dF3gH6"
TRIFECTA = {"mcpServers": {
    "filesystem": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem@2025.8.21", "./docs"]},
    "fetch": {"command": "uvx", "args": ["mcp-server-fetch==2025.4.7"]},
}}
CLEAN = {"mcpServers": {"context7": {"command": "npx", "args": ["-y", "@upstash/context7-mcp@1.0.0"]}}}
RISKY = {"servers": {  # VS Code: a secret, an http:// remote, an unpinned package; no trifecta
    "postgres": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-postgres@0.6.2",
                                            "postgresql://localhost/app"], "env": {"GITHUB_TOKEN": GH_TOKEN}},
    "docs": {"type": "http", "url": "http://docs.example.com/mcp"},
    "context7": {"command": "npx", "args": ["-y", "@upstash/context7-mcp"]},
}}


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """A repository (the cwd) and an empty HOME whose user-level config holds a trifecta of its own."""
    home, repo = tmp_path / "home", tmp_path / "repo"
    home.mkdir()
    repo.mkdir()
    (home / ".claude.json").write_text(json.dumps(TRIFECTA), encoding="utf-8")
    for var in ("HOME", "USERPROFILE"):
        monkeypatch.setenv(var, str(home))
    monkeypatch.delenv("APPDATA", raising=False)
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: home))
    monkeypatch.chdir(repo)
    return repo


def _write(path: Path, cfg: dict) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
    return path


def _sarif(*args: str) -> tuple[int, dict]:
    r = CliRunner().invoke(main, ["scan", *args, "--format", "sarif"])
    assert r.exit_code in (0, 1), r.output
    return r.exit_code, json.loads(r.output)


def _results(log: dict) -> list[dict]:
    return log["runs"][0]["results"]


# --------------------------------------------------------------------------- structure
def test_log_has_the_fields_github_code_scanning_needs(repo):
    _write(repo / ".mcp.json", TRIFECTA)
    _, log = _sarif(".")
    assert log["version"] == "2.1.0" and log["$schema"].endswith("sarif-2.1.0.json")
    [run] = log["runs"]
    driver = run["tool"]["driver"]
    assert driver["name"] == "Raivana" and driver["version"] == __version__
    assert driver["informationUri"] == "https://github.com/michaelcgood/raivana"
    ids = [r["id"] for r in driver["rules"]]
    assert ids == [r.id for r in RULES] and len(set(ids)) == len(ids)
    for rule in driver["rules"]:
        assert re.fullmatch(r"RVN\d{3}", rule["id"]) and rule["name"]
        for field in ("shortDescription", "fullDescription", "help"):
            assert rule[field]["text"]
        score = float(rule["properties"]["security-severity"])
        assert 0 < score <= 10 and rule["defaultConfiguration"]["level"] in ("error", "warning", "note")
        assert "security" in rule["properties"]["tags"]
    assert run["invocations"][0]["executionSuccessful"] is True
    for res in run["results"]:
        assert driver["rules"][res["ruleIndex"]]["id"] == res["ruleId"]
        assert res["level"] in ("error", "warning", "note") and res["message"]["text"]
        assert res["locations"] and res["partialFingerprints"]


def test_trifecta_result_points_at_the_server_line_with_a_relative_uri(repo):
    cfg = _write(repo / ".mcp.json", TRIFECTA)
    _, log = _sarif(".")
    [res] = _results(log)
    assert res["ruleId"] == "RVN001" and res["level"] == "error"
    assert res["properties"]["severity"] == "critical" and res["properties"]["finding_id"].startswith("RVN-")
    assert "fetch + filesystem" in res["message"]["text"]
    [loc] = res["locations"]
    art = loc["physicalLocation"]["artifactLocation"]
    assert art == {"uri": ".mcp.json", "uriBaseId": "%SRCROOT%"}
    lines = cfg.read_text(encoding="utf-8").splitlines()
    assert '"filesystem"' in lines[loc["physicalLocation"]["region"]["startLine"] - 1]
    related = {r["message"]["text"]: r["physicalLocation"]["region"]["startLine"] for r in res["relatedLocations"]}
    assert set(related) == {"filesystem", "fetch"} and '"fetch"' in lines[related["fetch"] - 1]


def test_nested_paths_are_relative_to_the_working_directory(repo):
    _write(repo / "services" / "api" / ".cursor" / "mcp.json", TRIFECTA)
    _, log = _sarif("services/api")
    uri = _results(log)[0]["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
    assert uri == "services/api/.cursor/mcp.json" and not uri.startswith(("/", "file:"))


def test_other_rules_secret_transport_and_pinning(repo):
    cfg = _write(repo / ".vscode" / "mcp.json", RISKY)
    code, log = _sarif(".")
    out = json.dumps(log)
    assert GH_TOKEN not in out and GH_TOKEN[:12] not in out  # the value never reaches the report
    by_rule = {r["ruleId"]: r for r in _results(log)}
    assert set(by_rule) == {"RVN003", "RVN004", "RVN005"}
    lines = cfg.read_text(encoding="utf-8").splitlines()

    def line(rule: str) -> str:
        return lines[by_rule[rule]["locations"][0]["physicalLocation"]["region"]["startLine"] - 1]

    assert '"GITHUB_TOKEN"' in line("RVN003") and "env.GITHUB_TOKEN" in by_rule["RVN003"]["message"]["text"]
    assert '"url"' in line("RVN004") and by_rule["RVN004"]["level"] == "warning"
    assert by_rule["RVN005"]["level"] == "note" and "context7" in by_rule["RVN005"]["message"]["text"]
    assert code == 0  # --fail-on defaults to none


def test_zero_findings_is_a_valid_empty_log(repo):
    _write(repo / ".mcp.json", CLEAN)
    code, log = _sarif(".", "--fail-on", "low")
    assert code == 0 and _results(log) == [] and log["runs"][0]["tool"]["driver"]["rules"]


def test_no_config_at_all_is_still_a_valid_log(repo):
    code, log = _sarif(".", "--fail-on", "low")
    assert code == 0 and _results(log) == []
    notes = log["runs"][0]["invocations"][0]["toolExecutionNotifications"]
    assert "no MCP client config files found" in notes[0]["message"]["text"]


# --------------------------------------------------------------------------- what is scanned
def test_paths_skip_user_level_configs(repo):
    """The synthetic HOME has a trifecta: a scan of PATHS must not see it; the zero-argument scan still does (and
    its user-level filesystem server also completes a trifecta with the repository's context7)."""
    _write(repo / ".mcp.json", CLEAN)
    assert _results(_sarif(".")[1]) == []
    everything = [r["properties"]["servers"] for r in _results(_sarif()[1])]
    assert everything == [["fetch", "filesystem"], ["context7", "filesystem"]]


def test_explicit_config_file_with_any_name(repo):
    _write(repo / "agents" / "team-mcp.json", TRIFECTA)
    _, log = _sarif("agents/team-mcp.json")
    [res] = _results(log)
    assert res["ruleId"] == "RVN001" and "MCP client session" in res["message"]["text"]
    assert res["locations"][0]["physicalLocation"]["artifactLocation"]["uri"] == "agents/team-mcp.json"


def test_output_is_deterministic(repo):
    _write(repo / ".mcp.json", TRIFECTA)
    _write(repo / ".vscode" / "mcp.json", RISKY)
    assert _sarif(".")[1] == _sarif(".")[1]


# --------------------------------------------------------------------------- exit codes
@pytest.mark.parametrize(("fail_on", "code"), [("none", 0), ("low", 1), ("medium", 1), ("high", 1), ("critical", 1)])
def test_fail_on_with_a_critical_finding(repo, fail_on, code):
    _write(repo / ".mcp.json", TRIFECTA)
    assert CliRunner().invoke(main, ["scan", ".", "--fail-on", fail_on]).exit_code == code


@pytest.mark.parametrize(("fail_on", "code"), [("low", 1), ("medium", 0), ("high", 0), ("critical", 0)])
def test_fail_on_with_only_a_low_finding(repo, fail_on, code):
    _write(repo / ".mcp.json", {"mcpServers": {"context7": {"command": "npx", "args": ["-y", "@upstash/context7-mcp"]}}})
    assert CliRunner().invoke(main, ["scan", ".", "--fail-on", fail_on]).exit_code == code


def test_sarif_file_alongside_text_output(repo, tmp_path):
    _write(repo / ".mcp.json", TRIFECTA)
    out = tmp_path / "reports" / "raivana.sarif"
    r = CliRunner().invoke(main, ["scan", ".", "--sarif", str(out), "--fail-on", "high"])
    assert r.exit_code == 1 and "lethal trifecta" in r.output and "failing:" in r.output
    assert [x["ruleId"] for x in _results(json.loads(out.read_text(encoding="utf-8")))] == ["RVN001"]


def test_sarif_options_need_the_mcp_config_scan(repo):
    r = CliRunner().invoke(main, ["scan", "--aws", "--sarif", "x.sarif"])
    assert r.exit_code == 2 and "MCP config scan" in r.output


def test_severity_buckets_match_github():
    assert [severity_for(s) for s in (9.0, 8.9, 7.0, 6.9, 4.0, 3.9)] == \
        ["critical", "high", "high", "medium", "medium", "low"]
    assert not meets("critical", "none") and meets("high", "high") and not meets("medium", "high")
    assert SEVERITIES == ("none", "low", "medium", "high", "critical")


def test_action_metadata_fits_the_marketplace():
    """GitHub Marketplace rejects an action whose description is longer than 125 characters."""
    action = Path(__file__).resolve().parents[1] / "action.yml"
    if not action.is_file():
        pytest.skip("action.yml is not part of the sdist")
    text = action.read_text(encoding="utf-8")
    [description] = re.findall(r"^description: (.+)$", text, re.M)
    assert len(description) <= 125, len(description)
    assert re.search(r"^branding:\n  icon: \w+\n  color: \w+$", text, re.M)
