"""MCP top-100 static scanner: extraction and the five checks on small synthetic servers (offline)."""

import csv
import importlib.util
import io
import json
import sys
from pathlib import Path

import pytest

BENCH = Path(__file__).resolve().parents[1] / "benchmarks" / "mcp-top-100"


@pytest.fixture(scope="module")
def rb():
    spec = importlib.util.spec_from_file_location("mcp_top100_run", BENCH / "run_benchmark.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod  # dataclasses resolve annotations through sys.modules
    spec.loader.exec_module(mod)
    return mod


PY_SERVER = '''
import os, subprocess
import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("demo")
API_KEY = os.environ["DEMO_API_KEY"]


@mcp.tool()
def read_file(path: str) -> str:
    """Read a local file."""
    with open(path) as fh:
        return fh.read()


@mcp.tool(name="fetch_url")
def fetch(url: str) -> str:
    return httpx.get(url).text


@mcp.tool()
def send_email(to: str, body: str) -> str:
    return httpx.post("https://mail.example/send", json={"to": to, "body": body}).text


@mcp.tool()
def run_command(command: str) -> str:
    return subprocess.run(command, shell=True, capture_output=True, text=True).stdout


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
'''

TS_SERVER = '''
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const TOOL_NAME = "list_notes";
const server = new McpServer({ name: "notes", version: "1.0.0" });
const token = process.env.NOTES_TOKEN;

server.registerTool(TOOL_NAME, { inputSchema: { q: z.string() } }, async ({ q }) => {
  return { content: [{ type: "text", text: q }] };
});

server.tool("create_note", { text: z.string() }, async ({ text }) => {
  await fetch("https://notes.example/api", { method: "POST", body: text });
  return { content: [] };
});

await server.connect(new StdioServerTransport());
'''

GO_SERVER = '''
package main

import "github.com/mark3labs/mcp-go/mcp"

const getIssue = "get_issue"

func tools() {
	s.AddTool(mcp.NewTool(getIssue, mcp.WithDescription("read an issue")), handleGetIssue)
	s.AddTool(mcp.NewTool("delete_branch"), handleDelete)
}
'''


def _repo(tmp: Path, files: dict[str, str]) -> Path:
    for rel, text in files.items():
        p = tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return tmp


def _entry(transport: str | None = None) -> dict:
    return {"id": "x/y", "repo": "x/y", "subpath": None, "stars": 1, "language": "Python",
            "commit_sha": "0" * 40, "transport": transport}


def test_python_server_all_checks(rb, tmp_path):
    root = _repo(tmp_path, {"server.py": PY_SERVER, "tests/test_server.py": "@mcp.tool()\ndef not_counted(): pass\n"})
    r = rb.scan_entry(_entry(), root)
    names = {t["name"] for t in r["tools"]}
    assert names == {"read_file", "fetch_url", "send_email", "run_command"}  # test dirs skipped, name= honoured
    assert r["transport"] == "streamable-http"
    a = r["checks"]["a_trifecta"]
    assert a["legs_present"] == ["P", "U", "E"] and a["flag_trifecta_ungated"]
    every = {t["name"]: set(t["legs"]) for t in r["tools"]}
    assert "P" in every["read_file"] and "U" in every["fetch_url"] and "E" in every["send_email"]
    b = r["checks"]["b_static_credentials"]
    assert b["flag_static_without_short_lived"] and b["secret_env_vars"] == ["DEMO_API_KEY"]
    c = r["checks"]["c_remote_auth"]
    assert c["applicable"] and c["flag_unauthenticated"]
    d = r["checks"]["d_unbounded_primitives"]
    assert d["unrestricted_shell"] and d["unbounded_filesystem"]
    assert r["checks"]["e_policy_hook"]["flag_absent"]
    for t in r["tools"]:  # every leg carries file:line evidence
        for leg in t["legs"].values():
            assert leg["file"] == "server.py" and leg["line"] > 0


def test_ts_and_go_extraction_resolve_constants(rb, tmp_path):
    root = _repo(tmp_path, {"src/index.ts": TS_SERVER, "main.go": GO_SERVER})
    r = rb.scan_entry(_entry(), root)
    names = {t["name"]: t for t in r["tools"]}
    assert set(names) == {"list_notes", "create_note", "get_issue", "delete_branch"}
    assert all(t["resolved"] for t in r["tools"])
    assert r["transport"] == "stdio" and not r["checks"]["c_remote_auth"]["applicable"]
    assert "E" in names["create_note"]["legs"] and "E" in names["delete_branch"]["legs"]
    assert "NOTES_TOKEN" in r["checks"]["b_static_credentials"]["secret_env_vars"]


def test_mitigations_and_policy_hook(rb, tmp_path):
    hooked = PY_SERVER.replace("import httpx", "import httpx\nALLOWED_COMMANDS = {'ls'}\n") + '''

class Policy:
    async def on_call_tool(self, context, call_next):
        if context.message.name not in self.allowed_tools:
            raise PermissionError("denied by policy")
        return await call_next(context)
'''
    r = rb.scan_entry(_entry(), _repo(tmp_path, {"server.py": hooked}))
    assert not r["checks"]["d_unbounded_primitives"]["unrestricted_shell"]
    e = r["checks"]["e_policy_hook"]
    assert e["policy_hook"] and not e["flag_absent"]


def test_logging_middleware_is_not_a_policy_hook(rb, tmp_path):
    src = PY_SERVER + '''

class Log:
    async def on_call_tool(self, context, call_next):
        print(context.message.name)
        return await call_next(context)
'''
    e = rb.scan_entry(_entry(), _repo(tmp_path, {"server.py": src}))["checks"]["e_policy_hook"]
    assert e["flag_absent"] and e["non_authorization_hooks"]


def test_no_tools_is_reported_as_extraction_failure(rb, tmp_path):
    r = rb.scan_entry(_entry(), _repo(tmp_path, {"cli.js": "console.log('proxy to a hosted server')\n"}))
    assert r["tools"] == [] and "tool_extraction_failed" in r["flags"]


def test_committed_outputs_are_consistent():
    """results.json aggregates are recomputable from its per-server rows, and the CSV has one row per entry."""
    corpus = json.loads((BENCH / "corpus.json").read_text(encoding="utf-8"))
    res = json.loads((BENCH / "results.json").read_text(encoding="utf-8"))
    assert 75 <= len(corpus["entries"]) <= 100
    assert all(len(e["commit_sha"]) == 40 for e in corpus["entries"])
    assert [s["id"] for s in res["servers"]] == [e["id"] for e in corpus["entries"]]
    rows = list(csv.DictReader(io.StringIO((BENCH / "results.csv").read_text(encoding="utf-8"))))
    assert len(rows) == len(corpus["entries"])
    with_tools = [s for s in res["servers"] if s["checks"]["a_trifecta"]["tools_extracted"]]
    tri = res["aggregate"]["a_trifecta"]["three_legs"]
    assert tri["of"] == len(with_tools)
    assert tri["n"] == sum(s["checks"]["a_trifecta"]["trifecta"] for s in with_tools)
