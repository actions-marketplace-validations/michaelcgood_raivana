"""server.json stays publishable to the official MCP Registry (registry.modelcontextprotocol.io)."""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "server.json"


@pytest.fixture
def server():
    if not SERVER.is_file():
        pytest.skip("server.json is not part of the sdist")
    return json.loads(SERVER.read_text(encoding="utf-8"))


def test_versions_match_the_package(server):
    version = re.search(r'^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(encoding="utf-8"), re.M)[1]
    assert server["version"] == version
    assert [p["version"] for p in server["packages"]] == [version]


def test_readme_proves_pypi_ownership(server):
    """The registry looks for "mcp-name: <name>" followed by a boundary in the PyPI description (the README)."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert re.search(rf"mcp-name: {re.escape(server['name'])}(?=\s|-->|<)", readme)


def test_registry_limits_and_package(server):
    assert server["name"] == "io.github.michaelcgood/raivana"
    assert 1 <= len(server["description"]) <= 100
    [package] = server["packages"]
    assert (package["registryType"], package["registryBaseUrl"], package["identifier"]) == (
        "pypi", "https://pypi.org", "raivana")
    assert [a["value"] for a in package["packageArguments"]] == ["mcp"]
    assert package["transport"] == {"type": "stdio"}
