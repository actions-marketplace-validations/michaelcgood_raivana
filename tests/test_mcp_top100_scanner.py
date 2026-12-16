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
    assert a["strict"]["legs_present"] == ["P", "U", "E"] and a["flag_trifecta_ungated"]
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
    assert "E" in names["create_note"]["legs"]  # code: fetch with method POST
    assert "P" in names["get_issue"]["legs"]  # description text "read an issue"
    # "delete" in the name alone, with no description, parameter or code evidence, is only a broad (heuristic) leg
    assert "E" not in names["delete_branch"]["legs"] and "E" in names["delete_branch"]["name_only_legs"]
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


def test_name_only_legs_are_tracked_as_broad_not_strict(rb, tmp_path):
    src = TS_SERVER.replace('server.tool("create_note"', 'server.tool("get_messages", {}, async () => ({ content: [] }));\n'
                            'server.tool("create_note"')
    r = rb.scan_entry(_entry(), _repo(tmp_path, {"src/index.ts": src}))
    t = {x["name"]: x for x in r["tools"]}["get_messages"]
    assert t["legs"] == {} and set(t["name_only_legs"]) == {"P", "U"}
    a = r["checks"]["a_trifecta"]
    assert a["strict"]["legs_present"] == ["E"] and a["broad"]["legs_present"] == ["P", "U", "E"]
    assert a["heuristic_only_legs"] == ["P", "U"] and not a["flag_two_leg_ungated"]
    assert a["broad_flag_trifecta_ungated"]


AUTH_MINT_ONLY = """
import jwt from "jsonwebtoken";
export function issueSessionToken(user: string) {
  const payload = { sub: user, "aud": "mcp-clients", "exp": Math.floor(Date.now() / 1000) + 3600 };
  return jwt.sign(payload, process.env.SIGNING_KEY);
}
export function requireAuth(req, res, next) {
  if (!req.headers.authorization) return res.status(401).end();
  next();
}
"""

AUTH_VERIFY = """
import { jwtVerify } from "jose";
export async function requireAuth(req, res, next) {
  const token = (req.headers.authorization || "").replace("Bearer ", "");
  const { payload } = await jwtVerify(token, JWKS, { audience: "https://mcp.example", issuer: ISSUER });
  if (payload.exp * 1000 < Date.now()) return res.status(401).end();
  next();
}
"""


def test_token_minting_is_not_audience_or_expiry_validation(rb, tmp_path):
    remote = TS_SERVER.replace("StdioServerTransport", "StreamableHTTPServerTransport")
    minted = rb.scan_entry(_entry("streamable-http"),
                           _repo(tmp_path / "mint", {"src/index.ts": remote, "src/auth.ts": AUTH_MINT_ONLY}))
    c = minted["checks"]["c_remote_auth"]
    assert c["auth_present"] and not c["aud_validated"] and not c["exp_validated"]  # jwt.sign payload only
    assert "c:missing_aud" in minted["flags"] and "c:missing_exp" in minted["flags"]
    verified = rb.scan_entry(_entry("streamable-http"),
                             _repo(tmp_path / "verify", {"src/index.ts": remote, "src/auth.ts": AUTH_VERIFY}))
    c = verified["checks"]["c_remote_auth"]
    assert c["aud_validated"] and c["exp_validated"] and c["exp_basis"] == "explicit"
    assert all(x["file"] == "src/auth.ts" for x in c["evidence"]["aud"] + c["evidence"]["exp"])


RO_SERVER = '''
from mcp.server.fastmcp import FastMCP
import sqlite3
mcp = FastMCP("ro")
conn = sqlite3.connect("db")


@mcp.tool()
def run_query(query: str) -> list:
    """Run a read-only SQL query."""
    if not query.lower().startswith("select"):
        raise ValueError("only SELECT")
    return conn.execute(query).fetchall()


class Policy:
    async def on_call_tool(self, context, call_next):
        if context.message.name not in self.allowed_tools:
            raise PermissionError("denied by policy")
        return await call_next(context)
'''

RW_SERVER = '''
import subprocess
from mcp.server.fastmcp import FastMCP
import sqlite3
mcp = FastMCP("rw")
conn = sqlite3.connect("db")


@mcp.tool()
def execute_sql(sql: str) -> list:
    """Execute any SQL statement."""
    return conn.execute(sql).fetchall()


@mcp.tool()
def run_command(command: str) -> str:
    return subprocess.run(command, shell=True, capture_output=True, text=True).stdout
'''


def test_mitigations_are_scoped_to_the_tool_package_and_ignore_tests(rb, tmp_path):
    root = _repo(tmp_path, {
        "src/ro-server/pyproject.toml": "[project]\nname = 'ro'\n", "src/ro-server/server.py": RO_SERVER,
        "src/rw-server/pyproject.toml": "[project]\nname = 'rw'\n", "src/rw-server/server.py": RW_SERVER,
        # an allowlist that exists only in test code must not mitigate the shell tool
        "src/rw-server/test_guard.py": "ALLOWED_COMMANDS = {'ls'}\n",
        "src/rw-server/__tests__/guard.py": "ALLOWED_COMMANDS = {'ls'}\n",
    })
    r = rb.scan_entry(_entry(), root)
    d = r["checks"]["d_unbounded_primitives"]
    sql = {x["tool"]: x for x in d["raw_sql_tools"]}
    assert sql["run_query"]["package"] == "src/ro-server" and sql["run_query"]["mitigated_by"]
    assert sql["execute_sql"]["package"] == "src/rw-server" and sql["execute_sql"]["mitigated_by"] is None
    assert d["raw_write_sql"] and "d:raw_write_sql" in r["flags"]  # the read-only sibling does not mask it
    assert d["unrestricted_shell"] and d["shell_exec_tools"][0]["mitigated_by"] is None
    e = r["checks"]["e_policy_hook"]
    assert e["tools_covered"] == 1 and e["tools_total"] == 3 and e["partial"]
    assert e["uncovered_packages"] == ["src/rw-server"] and "e:partial_policy_hook" in r["flags"]


def test_committed_outputs_are_consistent():
    """results-summary.json aggregates are recomputable from its per-server rows; the CSV has one row per entry."""
    corpus = json.loads((BENCH / "corpus.json").read_text(encoding="utf-8"))
    path = BENCH / "results-summary.json"
    assert path.stat().st_size < 300_000 and not (BENCH / "results.json").exists()
    res = json.loads(path.read_text(encoding="utf-8"))
    assert 75 <= len(corpus["entries"]) <= 100
    assert all(len(e["commit_sha"]) == 40 for e in corpus["entries"])
    assert [s["id"] for s in res["servers"]] == [e["id"] for e in corpus["entries"]]
    rows = list(csv.DictReader(io.StringIO((BENCH / "results.csv").read_text(encoding="utf-8"))))
    assert [r["id"] for r in rows] == [e["id"] for e in corpus["entries"]]
    with_tools = [s for s in res["servers"] if s.get("tools_extracted")]
    for kind in ("strict", "broad"):
        tri = res["aggregate"][f"a_trifecta_{kind}"]["three_legs"]
        assert tri["of"] == len(with_tools)
        assert tri["n"] == sum(s[f"legs_{kind}"] == "P+U+E" for s in with_tools)
    assert res["aggregate"]["a_trifecta_strict"]["three_legs"]["n"] <= res["aggregate"]["a_trifecta_broad"][
        "three_legs"]["n"]
