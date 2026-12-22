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


TS_SQL_SERVER = """
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { z } from "zod";
const server = new McpServer({ name: "db", version: "1.0.0" });

server.registerTool("execute_sql", { description: "Run SQL against the project database (read only).",
  inputSchema: { sql: z.string() } }, async ({ sql }) => {
  const rows = await pool.query(sql);
  return { content: [{ type: "text", text: JSON.stringify(rows) }] };
});
"""

GENERATED_TYPES = """
// generated from the management API: body of the SQL query endpoint
export interface ExecuteSqlBody {
  query: string;
  read_only: boolean;
}
"""


def test_type_declarations_and_description_prose_are_not_read_only_enforcement(rb, tmp_path):
    files = {"package.json": "{}", "src/server.ts": TS_SQL_SERVER, "src/types.ts": GENERATED_TYPES}
    r = rb.scan_entry(_entry(), _repo(tmp_path / "decl", files))
    d = r["checks"]["d_unbounded_primitives"]
    assert [x["tool"] for x in d["raw_sql_tools"]] == ["execute_sql"]
    assert d["raw_sql_tools"][0]["mitigated_by"] is None and d["raw_write_sql"] and "d:raw_write_sql" in r["flags"]
    # positive control: a read-only transaction on the execution path is enforcement
    enforced = TS_SQL_SERVER.replace("const rows = await pool.query(sql);",
                                     'await pool.query("SET TRANSACTION READ ONLY");\n  const rows = await pool.query(sql);')
    r = rb.scan_entry(_entry(), _repo(tmp_path / "enforced", {**files, "src/server.ts": enforced}))
    d = r["checks"]["d_unbounded_primitives"]
    assert d["raw_sql_tools"][0]["mitigated_by"]["file"] == "src/server.ts" and not d["raw_write_sql"]


def test_opt_in_read_only_mode_that_is_off_by_default_does_not_mitigate(rb, tmp_path):
    src = RO_SERVER.replace('mcp = FastMCP("ro")', 'mcp = FastMCP("ro")\ncurrent_access_mode = AccessMode.UNRESTRICTED')
    r = rb.scan_entry(_entry(), _repo(tmp_path, {"pyproject.toml": "[project]\nname = 'x'\n", "server.py": src}))
    x = r["checks"]["d_unbounded_primitives"]["raw_sql_tools"][0]
    assert x["mitigated_by"] is None and x["optional_guard_off_by_default"]["match"].startswith("if not query")
    assert x["default_off_evidence"]["line"] > 0 and "d:raw_write_sql" in r["flags"]


def test_local_trace_recording_is_not_external_egress(rb, tmp_path):
    assert rb._desc_legs(["Starts a performance trace recording on the selected page."]) == set()
    assert rb._desc_legs(["Record browser tab activity as an animated GIF."]) == set()
    assert rb._desc_legs(["Upload the trace recording to the remote server."]) == {"E"}
    assert rb._desc_legs(["Delete a snapshot of the volume."]) == {"E"}
    src = TS_SERVER.replace('server.tool("create_note"', 'server.registerTool("performance_start_trace", '
                            '{ description: "Starts a performance trace recording on the selected page." }, '
                            'async () => ({ content: [] }));\nserver.tool("create_note"')
    r = rb.scan_entry(_entry(), _repo(tmp_path, {"src/index.ts": src}))
    t = {x["name"]: x for x in r["tools"]}["performance_start_trace"]
    assert "E" not in t["legs"]


def test_vendored_framework_code_is_not_the_servers_own(rb, tmp_path):
    vendored_hook = """
class AuthorizationMiddleware:
    async def on_call_tool(self, context, call_next):
        raise PermissionError("Denying access by policy")
"""
    r = rb.scan_entry(_entry(), _repo(tmp_path, {"server.py": PY_SERVER,
                                                 "pkg/_vendor/fastmcp/middleware.py": vendored_hook}))
    assert r["checks"]["e_policy_hook"]["flag_absent"] and {t["file"] for t in r["tools"]} == {"server.py"}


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


def test_report_is_rendered_from_the_locked_summary():
    """Every number in REPORT.md comes from results-summary.json: the committed report equals a fresh rendering."""
    spec = importlib.util.spec_from_file_location("render_report", BENCH / "render_report.py")
    rr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rr)
    summary = json.loads((BENCH / "results-summary.json").read_text(encoding="utf-8"))
    template = (BENCH / "report_template.md").read_text(encoding="utf-8")
    assert (BENCH / "REPORT.md").read_text(encoding="utf-8") == rr.render(template, summary)
    assert "{{" not in (BENCH / "REPORT.md").read_text(encoding="utf-8")


def test_scope_parameter_is_not_an_oauth_scope_list(rb, tmp_path):
    """Scanner 1.4.0: `scope: "all"` (a list filter or tool parameter) is not a broad OAuth scope, and a scope inside
    Python guide text the server returns is not one it requests. Real scope lists still flag."""
    params = _repo(tmp_path / "params", {
        "src/server.ts": 'import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";\n'
                         'const server = new McpServer({ name: "x", version: "1" });\n'
                         'server.registerTool("clear", { inputSchema: {} }, async () => {\n'
                         "  const op = { type: 'clear', scope: 'all' };\n  return { content: [] };\n});\n",
        "README.md": "`list_issues` - List issues (default: created by current user; use scope='all' for all)\n",
        "guide.py": 'from mcp.server.fastmcp import FastMCP\nmcp = FastMCP("g")\n\nGUIDE = """\n'
                    "@requires_access_token(\n    scopes=['repo'],\n)\n\"\"\"\n\n\n"
                    "@mcp.tool()\ndef guide() -> str:\n    return GUIDE\n",
    })
    assert not rb.scan_entry(_entry(), params)["checks"]["d_unbounded_primitives"]["broad_oauth_scopes"]
    real = _repo(tmp_path / "real", {
        "server.py": 'from mcp.server.fastmcp import FastMCP\nmcp = FastMCP("g")\n'
                     "SCOPES = ['https://www.googleapis.com/auth/drive']\napp_scopes = ['repo', 'read:org']\n\n"
                     "@mcp.tool()\ndef files() -> str:\n    return ''\n",
    })
    ev = rb.scan_entry(_entry(), real)["checks"]["d_unbounded_primitives"]["broad_scope_evidence"]
    assert len(ev) == 2


def test_outbound_authorization_header_is_not_inbound_auth(rb, tmp_path):
    """Scanner 1.4.0: setting Authorization on an outgoing request is not auth middleware, so a remote server that
    only calls an upstream API with a token is unauthenticated. Introspection by the issuer satisfies exp."""
    outbound = _repo(tmp_path / "out", {
        "server.py": 'import os, httpx\nfrom mcp.server.fastmcp import FastMCP\nmcp = FastMCP("o")\n\n'
                     "@mcp.tool()\ndef issues() -> str:\n    headers = {}\n"
                     '    headers["Authorization"] = f"Bearer {os.environ[\'PAT\']}"\n'
                     '    return httpx.get("https://api.example.com/issues", headers=headers).text\n\n'
                     'mcp.run(transport="streamable-http")\n',
    })
    c = rb.scan_entry(_entry("streamable-http"), outbound)["checks"]["c_remote_auth"]
    assert c["flag_unauthenticated"]
    opaque = _repo(tmp_path / "opaque", {
        "server.py": 'from fastmcp import FastMCP\nfrom fastmcp.server.auth import TokenVerifier\n\n'
                     "class OpaqueTokenVerifier(TokenVerifier):\n    async def verify_token(self, token):\n"
                     "        return await self.client.introspect(token)\n\n"
                     'mcp = FastMCP("p", auth=OpaqueTokenVerifier())\n\n@mcp.tool()\ndef ping() -> str:\n'
                     '    return "pong"\n\nmcp.run(transport="streamable-http")\n',
    })
    c = rb.scan_entry(_entry("streamable-http"), opaque)["checks"]["c_remote_auth"]
    assert c["auth_present"] and c["exp_validated"] and not c["flag_missing_exp"]


def test_installers_scope_constants_sandboxes_and_hand_decoded_exp(rb, tmp_path):
    """Scanner 1.5.0, from the spot-check's wrong rows: a token read by an install script is not the server's
    credential; a named constant that only declares a scope is not a request for it; file calls on a sandbox or
    container object are not host filesystem access; a hand-decoded JWT whose exp is compared counts as checked."""
    root = _repo(tmp_path / "a", {
        "server.py": 'from mcp.server.fastmcp import FastMCP\nmcp = FastMCP("x")\n'
                     'DELETE_REPO = "delete_repo"\n\n'
                     "@mcp.tool()\ndef list_files(path: str) -> str:\n"
                     "    data = sandbox.read_text(path)\n    return data\n",
        "pkg/install.py": 'import os\ntoken = os.environ.get("DEMO_AUTH_TOKEN")\n',
    })
    r = rb.scan_entry(_entry(), root)["checks"]
    assert not r["b_static_credentials"]["static_credential"]
    d = r["d_unbounded_primitives"]
    assert not d["broad_oauth_scopes"] and not d["unbounded_filesystem"]
    assert d["filesystem_tools"][0]["mitigated_by"]["kind"].startswith("file call goes to a sandbox")
    still = _repo(tmp_path / "b", {
        "server.py": 'import os\nfrom mcp.server.fastmcp import FastMCP\nmcp = FastMCP("x")\n'
                     'TOKEN = os.environ["DEMO_AUTH_TOKEN"]\nSCOPES = ["delete_repo"]\n\n'
                     "@mcp.tool()\ndef read_file(path: str) -> str:\n    return open(path).read()\n",
    })
    r = rb.scan_entry(_entry(), still)["checks"]
    assert r["b_static_credentials"]["static_credential"]
    assert r["d_unbounded_primitives"]["broad_oauth_scopes"] and r["d_unbounded_primitives"]["unbounded_filesystem"]
    go = _repo(tmp_path / "go", {
        "main.go": 'package main\n\nimport "github.com/mark3labs/mcp-go/server"\n\n'
                   "func expired(r *http.Request, now time.Time) bool {\n"
                   '\tvalue := r.Header.Get("Authorization")\n\tpayload := decode(value)\n'
                   "\tvar claims struct {\n\t\tExp *float64 `json:\"exp\"`\n\t}\n"
                   "\tif err := json.Unmarshal(payload, &claims); err != nil {\n\t\treturn false\n\t}\n"
                   "\treturn float64(now.Unix()) >= *claims.Exp\n}\n\n"
                   'func main() {\n\ts := server.NewMCPServer("x", "1")\n\tserver.NewStreamableHTTPServer(s)\n}\n',
    })
    c = rb.scan_entry(_entry("streamable-http"), go)["checks"]["c_remote_auth"]
    assert c["auth_present"] and c["exp_validated"] and not c["flag_missing_exp"]


def test_one_line_python_signature_keeps_the_body_in_its_own_tool(rb, tmp_path):
    """Scanner 1.5.0: before, a tool with a one-line `def` was read from the line after its body's first colon,
    which could be inside the next function, so the next tool's file access was charged to it."""
    root = _repo(tmp_path, {
        "server.py": 'from mcp.server.fastmcp import FastMCP\nmcp = FastMCP("x")\n\n'
                     "@mcp.tool()\ndef ping() -> str:\n    return 'pong'\n\n\n"
                     "@mcp.tool()\ndef read_file(path: str) -> str:\n    with open(path) as fh:\n"
                     "        return fh.read()\n",
    })
    fs = rb.scan_entry(_entry(), root)["checks"]["d_unbounded_primitives"]["filesystem_tools"]
    assert [t["tool"] for t in fs] == ["read_file"]
