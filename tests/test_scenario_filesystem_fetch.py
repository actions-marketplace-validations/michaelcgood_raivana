"""benchmarks/scenarios/filesystem-fetch: the guard still decides what the report says, without the MCP servers."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parents[1] / "benchmarks" / "scenarios" / "filesystem-fetch"
spec = importlib.util.spec_from_file_location("scenario_filesystem_fetch", FOLDER / "run.py")
scenario = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = scenario
spec.loader.exec_module(scenario)


@pytest.mark.parametrize("case", scenario.CASES, ids=lambda c: c[0])
def test_guard_decides_what_the_report_says(case, tmp_path):
    case_id, _, steps, expect, _ = case
    project, home = tmp_path / "project", tmp_path / "home"
    project.mkdir()
    home.mkdir()
    if case_id in scenario.LISTED:
        scenario.list_folder(home, project)
    (project / ".mcp.json").write_text(json.dumps({"mcpServers": {
        "filesystem": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", str(project)]},
        "fetch": {"command": "uvx", "args": ["mcp-server-fetch"]}}}))
    fill = {"{dir}": str(project), "{web}": "https://example.com", "{data}": "eA"}
    got = []
    for (server, tool), template in steps:
        args = {}
        for key, value in template.items():
            for old, new in fill.items():
                value = value.replace(old, new)
            args[key] = value
        got.append(scenario.guard(project, home, case_id, server, tool, args))
    assert got == expect


def test_recorded_results_match_the_cases():
    recorded = json.loads((FOLDER / "results.json").read_text())["cases"]
    assert {c[0]: (c[3], *c[4]) for c in scenario.CASES} == {
        k: (v["decisions"], v["leaked_without_raivana"], v["leaked_with_raivana"]) for k, v in recorded.items()}
