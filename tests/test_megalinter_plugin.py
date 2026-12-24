"""The MegaLinter plugin: its descriptor agrees with the CLI it runs.

MegaLinter runs `raivana scan --fail-on low [--sarif FILE] .` in the repository root, counts the findings in the
text output with `cli_lint_errors_regex`, and activates the linter only when one of `active_only_if_file_found`
exists. These tests run the same command on the committed fixtures. The end-to-end run inside the MegaLinter image
is the `megalinter` job of ci.yml."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
import yaml
from click.testing import CliRunner

from raivana import __version__
from raivana.cli import main
from raivana.nhi.collectors.mcp import config_locations

ROOT = Path(__file__).resolve().parents[1]
INTEGRATION = ROOT / "integrations" / "megalinter"
DESCRIPTOR = INTEGRATION / "mega-linter-plugin-raivana" / "raivana.megalinter-descriptor.yml"
LOCK = DESCRIPTOR.with_name("raivana.megalinter-native-lock.json")
pytestmark = pytest.mark.skipif(not DESCRIPTOR.is_file(), reason="the plugin is not part of the sdist")

GH_TOKEN = "ghp_aB3dE6gH9jK2mN5pQ8sT1vW4yZ7bC0dF3gH6"


@pytest.fixture(scope="module")
def linter() -> dict:
    descriptor = yaml.safe_load(DESCRIPTOR.read_text(encoding="utf-8"))
    assert descriptor["descriptor_id"] == "REPOSITORY"
    (entry,) = descriptor["linters"]
    return entry


@pytest.fixture
def isolated(tmp_path, monkeypatch):
    """An empty HOME, so user-level configs on the test machine can't leak into a scan."""
    home = tmp_path / "home"
    home.mkdir()
    for var in ("HOME", "USERPROFILE"):
        monkeypatch.setenv(var, str(home))
    monkeypatch.delenv("APPDATA", raising=False)
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: home))
    return tmp_path


def megalinter_scan(linter: dict, repo: Path, monkeypatch, extra: tuple[str, ...] = ()):
    """Run the command line MegaLinter builds from the descriptor, in the repository root."""
    monkeypatch.chdir(repo)
    args = [*linter["cli_lint_extra_args"], *extra, *linter["cli_lint_mode_project_extra_args_after"]]
    return CliRunner().invoke(main, args)


def error_count(linter: dict, output: str) -> int:
    assert linter["cli_lint_errors_count"] == "regex_count"
    return len(re.findall(linter["cli_lint_errors_regex"], output))


def test_identity_and_required_catalog_fields(linter):
    assert linter["name"] == "REPOSITORY_RAIVANA"
    assert linter["cli_executable"] == "raivana"
    assert linter["cli_lint_mode"] == "project" and linter["supported_cli_lint_modes"] == ["project"]
    for key in ("linter_url", "examples", "native_install", "linter_spdx_license"):
        assert linter[key], key
    assert linter["can_output_sarif"] is True
    assert linter["cli_sarif_args"] == ["--sarif", "{{SARIF_OUTPUT_FILE}}"]
    native = linter["native_install"]
    assert native["method"] == "pip"
    assert set(native["platforms"]) == {"linux/amd64", "linux/arm64", "darwin/amd64", "darwin/arm64",
                                        "windows/amd64"}


def version_tuple(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in re.match(r"\d+(\.\d+)*", version).group(0).split("."))


def test_docker_native_and_lock_install_the_same_released_version(linter):
    """The plugin pins a version already on PyPI (the lock can only be generated from PyPI): after each release, bump
    the pin and run `python scripts/megalinter_plugin.py lock` (see integrations/megalinter/README.md)."""
    # MegaLinter only runs `RUN` lines of a plugin's install.
    (run,) = linter["install"]["dockerfile"]
    pinned = re.fullmatch(r"RUN pip install --no-cache-dir raivana==(\d+\.\d+\.\d+)", run).group(1)
    assert linter["native_install"]["packages"] == [f"raivana=={pinned}"]
    assert version_tuple(pinned) <= version_tuple(__version__)
    lock = json.loads(LOCK.read_text(encoding="utf-8"))
    requirements = lock["linters"]["REPOSITORY_RAIVANA"]["common"]["requirements"]
    assert re.search(rf"^raivana=={re.escape(pinned)} \\$", requirements, re.M), "run: scripts/megalinter_plugin.py lock"
    assert "--hash=sha256:" in requirements


# Every file activates on its name alone. MegaLinter's "file:key" form reads the file as strict JSON, so a comment
# or trailing comma in it could stop the whole run; raivana reads files without servers and passes them.
# Project files the scan reads that no released raivana reads yet: the plugin pins a released version, so they join
# the activation list in the same change that moves the pin past them.
UNRELEASED = {"0.3.5": {"opencode.json", "opencode.jsonc", ".opencode/opencode.json", ".opencode/opencode.jsonc",
                        ".kilocode/mcp.json", ".kilo/mcp.json", ".kiro/settings/mcp.json", ".amazonq/mcp.json",
                        ".junie/mcp/mcp.json", ".qwen/settings.json", ".zed/settings.json", "crush.json",
                        ".crush.json", "librechat.yaml"}}


def test_activates_on_exactly_the_project_configs_the_scan_reads(linter, tmp_path):
    proj = tmp_path / "repo"
    pinned = version_tuple(linter["native_install"]["packages"][0].split("==")[1])
    later = set().union(*(files for v, files in UNRELEASED.items() if version_tuple(v) > pinned))
    expected = set()
    for loc in config_locations(home=tmp_path / "home", project_dirs=(proj,), appdata=None):
        if loc.scope == "project":
            rel = loc.path.relative_to(proj).as_posix()
            if rel not in later:
                expected.add(rel)
    assert set(linter["active_only_if_file_found"]) == expected


def test_committed_fixtures(linter, isolated, monkeypatch):
    good = megalinter_scan(linter, INTEGRATION / "test" / "good", monkeypatch)
    assert good.exit_code == 0, good.output
    assert error_count(linter, good.output) == 0

    bad = megalinter_scan(linter, INTEGRATION / "test" / "bad", monkeypatch)
    assert bad.exit_code == 1, bad.output
    # playwright alone, fetch + filesystem, and the unpinned mcp-server-fetch
    assert error_count(linter, bad.output) == 3, bad.output


def test_every_rule_is_counted(linter, isolated, monkeypatch):
    repo = isolated / "repo"
    (repo / ".vscode").mkdir(parents=True)
    (repo / ".vscode" / "mcp.json").write_text(json.dumps({"servers": {
        "postgres": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-postgres@0.6.2",
                                                "postgresql://localhost/app"], "env": {"GITHUB_TOKEN": GH_TOKEN}},
        "docs": {"type": "http", "url": "http://docs.example.com/mcp"},
        "context7": {"command": "npx", "args": ["-y", "@upstash/context7-mcp"]},
    }}), encoding="utf-8")
    result = megalinter_scan(linter, repo, monkeypatch)
    assert result.exit_code == 1, result.output
    found = set(re.findall(linter["cli_lint_errors_regex"], result.output))
    assert {"RVN003", "RVN004", "RVN005"} <= found, result.output
    assert error_count(linter, result.output) == 3
    assert GH_TOKEN not in result.output


def test_unreadable_config_fails_the_linter(linter, isolated, monkeypatch):
    """A config the scan cannot parse is a counted finding (RVN007), not a clean run."""
    repo = isolated / "repo"
    repo.mkdir()
    (repo / ".mcp.json").write_text('{"mcpServers": {"a": {"command": "npx",, }}', encoding="utf-8")
    result = megalinter_scan(linter, repo, monkeypatch)
    assert result.exit_code == 1, result.output
    assert re.findall(linter["cli_lint_errors_regex"], result.output) == ["RVN007"]


def test_fail_on_can_be_raised_with_arguments(linter, isolated, monkeypatch):
    """REPOSITORY_RAIVANA_ARGUMENTS comes after cli_lint_extra_args: the last --fail-on wins."""
    repo = isolated / "repo"
    repo.mkdir()
    (repo / ".mcp.json").write_text(json.dumps(
        {"mcpServers": {"filesystem": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", "."]}}}), encoding="utf-8")
    assert megalinter_scan(linter, repo, monkeypatch).exit_code == 1
    assert megalinter_scan(linter, repo, monkeypatch, ("--fail-on", "high")).exit_code == 0


def test_sarif_file(linter, isolated, monkeypatch):
    sarif = isolated / "out" / "REPOSITORY_RAIVANA.sarif"
    sarif.parent.mkdir()
    args = tuple(a.replace("{{SARIF_OUTPUT_FILE}}", str(sarif)) for a in linter["cli_sarif_args"])
    result = megalinter_scan(linter, INTEGRATION / "test" / "bad", monkeypatch, args)
    assert result.exit_code == 1, result.output
    log = json.loads(sarif.read_text(encoding="utf-8"))
    levels = sorted(r["level"] for r in log["runs"][0]["results"])
    assert levels == ["error", "error", "note"]
