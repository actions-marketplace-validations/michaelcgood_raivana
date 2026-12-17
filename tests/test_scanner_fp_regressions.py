"""Every scanner false positive recorded in tests/fixtures/scanner_false_positives.yaml stays fixed.

Each fixture entry is a minimal synthetic reproduction of a finding the MCP top-100 scanner got wrong. The test runs
the scanner over it and asserts the wrong strict leg is gone, and that the same tool still gets the leg when the code
really does it (a positive control, so a fix cannot pass by switching the check off).

To show an entry fails on an older scanner (failing-then-passing), point the module at that scanner:

    git show 642b914:benchmarks/mcp-top-100/run_benchmark.py > /tmp/rb_120.py
    PYTHONPATH=src RAIVANA_SCANNER_PATH=/tmp/rb_120.py pytest tests/test_scanner_fp_regressions.py   # fails
    pytest tests/test_scanner_fp_regressions.py                                        # passes
"""

import importlib.util
import os
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "scanner_false_positives.yaml"
ENTRIES = yaml.safe_load(FIXTURE.read_text(encoding="utf-8"))
STATUSES = {"confirmed", "PROPOSED_PENDING_HUMAN_REVIEW"}


@pytest.fixture(scope="module")
def rb():
    path = Path(os.environ.get("RAIVANA_SCANNER_PATH") or ROOT / "benchmarks" / "mcp-top-100" / "run_benchmark.py")
    spec = importlib.util.spec_from_file_location("mcp_top100_fp_regress", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def _scan(rb, tmp: Path, files: dict[str, str]) -> dict:
    for rel, text in files.items():
        p = tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    entry = {"id": "fp/regress", "repo": "fp/regress", "subpath": None, "stars": 0, "language": "",
             "commit_sha": "0" * 40, "transport": None}
    return rb.scan_entry(entry, tmp)


def test_fixture_is_well_formed():
    ids = [e["id"] for e in ENTRIES]
    assert len(ids) == len(set(ids)) and ENTRIES
    for e in ENTRIES:
        assert e["status"] in STATUSES, e["id"]
        assert set(e["absent_legs"]) <= set("PUE") and e["absent_legs"], e["id"]
        src = e["source"]
        assert len(src["commit"]) == 40 and src["line"] > 0 and src["file"] and src["repo"].count("/") == 1, e["id"]


@pytest.mark.parametrize("entry", ENTRIES, ids=[e["id"] for e in ENTRIES])
def test_false_positive_stays_fixed(rb, tmp_path, entry):
    res = _scan(rb, tmp_path, entry["files"])
    tools = {t["name"]: t for t in res["tools"]}
    assert entry["tool"] in tools, f"the reproduction no longer registers {entry['tool']}: {sorted(tools)}"
    wrong = sorted(set(entry["absent_legs"]) & set(tools[entry["tool"]]["legs"]))
    assert not wrong, f"{entry['id']}: scanner still raises leg(s) {wrong}: {tools[entry['tool']]['legs']}"


def test_positive_controls_still_fire(rb, tmp_path):
    """The fixes must not hide real capabilities: a caller-supplied URL in a production handler is still leg U, and a
    production `case` dispatcher in another file is still followed."""
    res = _scan(rb, tmp_path, {
        "src/server.ts": 'import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";\n'
                         'const server = new McpServer({ name: "x", version: "1" });\n'
                         'server.registerTool("fetch_page", { inputSchema: {} }, async ({ url }) => {\n'
                         '  const r = await fetch(url);\n  return { content: [] };\n});\n'
                         'server.registerTool("wipe", { inputSchema: {} }, async () => ({ content: [] }));\n',
        "src/handlers.ts": 'export async function handle(name, args) {\n  switch (name) {\n'
                           '    case "wipe":\n      await fs.promises.rm(args.dir, { recursive: true });\n'
                           '      fs.rmSync(args.dir);\n      break;\n  }\n}\n',
    })
    tools = {t["name"]: t for t in res["tools"]}
    assert "U" in tools["fetch_page"]["legs"]
    assert "E" in tools["wipe"]["legs"]
