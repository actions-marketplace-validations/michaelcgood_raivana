"""raivana scan --check-packages (RVN006). No test here touches the network: the registry lookup is replaced."""

import json
import urllib.error

import pytest
from click.testing import CliRunner

from raivana import package_check
from raivana.cli import main


@pytest.fixture
def repo(tmp_path, monkeypatch):
    home, repo = tmp_path / "home", tmp_path / "repo"
    home.mkdir()
    repo.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.chdir(repo)
    return repo


@pytest.fixture
def asked(monkeypatch):
    """Every (ecosystem, name) looked up. Names containing `ghost` don't exist; `flaky` gets no answer."""
    calls = []

    def lookup(ecosystem, name):
        calls.append((ecosystem, name))
        return None if "flaky" in name else "ghost" not in name

    monkeypatch.setattr(package_check.check, "__defaults__", (lookup,))
    return calls


def scan(repo, servers, *args):
    (repo / ".mcp.json").write_text(json.dumps({"mcpServers": servers}), encoding="utf-8")
    r = CliRunner().invoke(main, ["scan", ".mcp.json", "--format", "json", *args])
    assert r.exit_code in (0, 1), r.output
    return r.exit_code, json.loads(r.output)


def npx(*args, **extra):
    return {"command": "npx", "args": ["-y", *args], **extra}


def test_off_by_default(repo, asked):
    _, out = scan(repo, {"a": npx("ghost-mcp")})
    assert asked == [] and out["missing_packages"] == []


@pytest.mark.parametrize(("server", "expected"), [
    (npx("@acme/ghost-mcp@latest"), ("npm", "@acme/ghost-mcp")),
    (npx("ghost-mcp@1.2.3", "--flag"), ("npm", "ghost-mcp")),
    ({"command": "npx", "args": ["-p", "ghost-pkg", "some-command"]}, ("npm", "ghost-pkg")),
    ({"command": "npx", "args": ["--package=ghost-pkg", "some-command"]}, ("npm", "ghost-pkg")),
    ({"command": "uvx", "args": ["Ghost_MCP==1.0"]}, ("pypi", "ghost-mcp")),
    ({"command": "uvx", "args": ["--from", "ghost-mcp[cli]>=1,<2", "serve"]}, ("pypi", "ghost-mcp")),
])
def test_package_is_named_and_looked_up(repo, asked, server, expected):
    _, out = scan(repo, {"a": server}, "--check-packages")
    assert asked == [expected]
    assert [m["server"] for m in out["missing_packages"]] == ["a"] and expected[1] in out["missing_packages"][0]["package"]


@pytest.mark.parametrize("server", [
    npx("./local-ghost"), npx("github:acme/ghost"), npx("https://example.com/ghost.tgz"), npx("git+ssh://x/ghost.git"),
    npx("--registry", "https://npm.acme.example", "ghost-mcp"),
    npx("ghost-mcp", env={"NPM_CONFIG_REGISTRY": "https://npm.acme.example"}),
    {"command": "uvx", "args": ["--from", "git+https://github.com/acme/ghost", "ghost"]},
    {"command": "uvx", "args": ["--index-url", "https://pypi.acme.example", "ghost"]},
    {"command": "uvx", "args": ["ghost"], "env": {"UV_INDEX_URL": "https://pypi.acme.example"}},
    {"command": "docker", "args": ["run", "ghost/image"]}, {"command": "node", "args": ["ghost.js"]},
    {"url": "https://ghost.example/mcp"}, npx("ghost-mcp", disabled=True),
])
def test_nothing_is_asked_when_a_404_would_prove_nothing(repo, asked, server):
    _, out = scan(repo, {"a": server}, "--check-packages")
    assert asked == [] and out["missing_packages"] == []


def test_npmrc_scope_and_local_install_are_skipped(repo, asked):
    (repo / ".npmrc").write_text("@acme:registry=https://npm.acme.example\n", encoding="utf-8")
    (repo / "node_modules" / ".bin").mkdir(parents=True)
    (repo / "node_modules" / ".bin" / "ghost-local").write_text("", encoding="utf-8")
    scan(repo, {"a": npx("@acme/ghost"), "b": npx("ghost-local"), "c": npx("@other/ghost")}, "--check-packages")
    assert asked == [("npm", "@other/ghost")]


def test_same_package_is_asked_once_and_no_answer_is_a_warning_not_a_finding(repo, asked):
    code, out = scan(repo, {"a": npx("flaky-mcp"), "b": npx("flaky-mcp@2")}, "--check-packages", "--fail-on", "high")
    assert asked == [("npm", "flaky-mcp")] and code == 0
    assert out["missing_packages"] == [] and any("flaky-mcp" in w for w in out["warnings"])


def test_sarif_rule_text_output_and_exit_code(repo, asked):
    code, _ = scan(repo, {"a": npx("ghost-mcp")}, "--check-packages", "--fail-on", "high")
    assert code == 1
    r = CliRunner().invoke(main, ["scan", ".mcp.json", "--check-packages", "--format", "sarif"])
    [hit] = [x for x in json.loads(r.output)["runs"][0]["results"] if x["ruleId"] == "RVN006"]
    assert hit["properties"]["severity"] == "high" and "ghost-mcp (npm)" in hit["message"]["text"]
    text = CliRunner().invoke(main, ["scan", ".mcp.json", "--check-packages"]).output
    assert "RVN006" in text and "offline" not in text
    assert "offline" in CliRunner().invoke(main, ["scan", ".mcp.json"]).output


@pytest.mark.parametrize(("code", "answer"), [(404, False), (429, None), (401, None), (500, None)])
def test_only_a_404_means_missing(monkeypatch, code, answer):
    def refuse(request, timeout):
        assert request.full_url == "https://registry.npmjs.org/@acme%2Fghost"
        raise urllib.error.HTTPError(request.full_url, code, "", {}, None)

    monkeypatch.setattr(package_check.urllib.request, "urlopen", refuse)
    assert package_check.exists("npm", "@acme/ghost") is answer


@pytest.mark.parametrize(("value", "read_only"), [("true", True), ("1", True), ("false", False), ("0", False)])
def test_github_read_only_header(repo, value, read_only):
    server = {"type": "http", "url": "https://api.githubcopilot.com/mcp/", "headers": {"X-MCP-Readonly": value}}
    _, out = scan(repo, {"github": server})
    assert out["servers"][0]["read_only"] is read_only and bool(out["findings"]) is not read_only
