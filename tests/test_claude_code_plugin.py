"""The Claude Code plugin pins the same raivana version as the package, everywhere it names one."""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "integrations" / "claude-code-plugin"
if not PLUGIN.is_dir():  # the sdist ships tests/ but not integrations/
    pytest.skip("integrations/claude-code-plugin is not in this checkout", allow_module_level=True)

VERSION = re.search(r'^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(), re.M).group(1)


def test_manifest_and_marketplace_versions_match_the_package():
    assert json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())["version"] == VERSION
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    (entry,) = [p for p in market["plugins"] if p["name"] == "raivana"]
    assert entry["version"] == VERSION
    assert (ROOT / entry["source"]).resolve() == PLUGIN.resolve()


def test_commands_run_the_pinned_release():
    for cmd in (PLUGIN / "commands").glob("*.md"):
        text = cmd.read_text()
        pins = re.findall(r"uvx raivana(\S*)", text)
        assert pins, cmd.name
        assert set(pins) == {f"=={VERSION}"}, (cmd.name, pins)
