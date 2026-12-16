"""MCP top-100 remediation starter packs: the Rego pack passes opa check/fmt/test and Regal, its demo inputs decide as
documented, and the Cedar pack validates against its schema and decides every documented case."""

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

PACK = Path(__file__).resolve().parents[1] / "benchmarks" / "mcp-top-100" / "remediation"
REGO, CEDAR = PACK / "rego", PACK / "cedar"
needs_opa = pytest.mark.skipif(shutil.which("opa") is None, reason="opa CLI not installed")
needs_regal = pytest.mark.skipif(shutil.which("regal") is None, reason="regal not installed")
DEMO_QUERY = ('data.mcp.guardrails.decision with data.mcp.guardrails.config.jwt_verification as '
              '{"secret": "demo-secret-do-not-use"}')


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, cwd=REGO, capture_output=True, text=True, timeout=120)


@needs_opa
def test_rego_pack_passes_opa_check_fmt_and_test(tmp_path):
    assert _run("opa", "check", "--strict", "mcp").returncode == 0
    # LF copies: a Windows checkout may have CRLF line endings, which `opa fmt` reports as a diff
    for p in (REGO / "mcp").rglob("*.rego"):
        dest = tmp_path / p.relative_to(REGO)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(p.read_bytes().replace(b"\r\n", b"\n"))
    fmt = subprocess.run(["opa", "fmt", "--list", "--fail", "mcp"], cwd=tmp_path, capture_output=True, text=True,
                         timeout=120)
    assert fmt.returncode == 0, fmt.stdout
    test = _run("opa", "test", "mcp")
    assert test.returncode == 0 and "PASS" in test.stdout, test.stdout + test.stderr


@needs_regal
def test_rego_pack_is_regal_clean():
    lint = _run("regal", "lint", "mcp")
    assert lint.returncode == 0, lint.stdout


@needs_opa
@pytest.mark.parametrize("name, decision, key, value", [
    ("input.json", False, "reason", "lethal_trifecta"),
    ("demo/input-step-up.json", True, "obligations", [{"id": "step-up-before-egress", "type": "step-up",
                                                       "properties": {"acr_value": "urn:example:loa:3",
                                                                      "amr_values": ["mfa"]}}]),
    ("demo/input-path-escape.json", False, "reason", "path_outside_allowed_roots"),
])
def test_rego_demo_inputs_decide_as_documented(name, decision, key, value):
    out = _run("opa", "eval", "-f", "json", "-d", "mcp", "-i", name, DEMO_QUERY)
    assert out.returncode == 0, out.stderr
    result = json.loads(out.stdout)["result"][0]["expressions"][0]["value"]
    assert result["decision"] is decision and result["context"][key] == value


def test_cedar_pack_validates_and_decides_every_case():
    cedarpy = pytest.importorskip("cedarpy")
    policies = (CEDAR / "mcp_guardrails.cedar").read_text(encoding="utf-8")
    schema = (CEDAR / "mcp_guardrails.cedarschema").read_text(encoding="utf-8")
    entities = json.loads((CEDAR / "entities.json").read_text(encoding="utf-8"))
    validation = cedarpy.validate_policies(policies, schema)
    assert validation.validation_passed, validation.errors
    ids = re.findall(r'^@id\("([^"]+)"\)', policies, re.M)  # cedarpy names policies policy0, policy1, ... in order
    cases = json.loads((CEDAR / "cases.json").read_text(encoding="utf-8"))
    assert len(cases) >= 15
    for case in cases:
        result = cedarpy.is_authorized(case["request"], policies, entities, schema=schema)
        assert not result.diagnostics.errors, (case["name"], result.diagnostics.errors)
        reasons = sorted(ids[int(r.removeprefix("policy"))] for r in result.diagnostics.reasons)
        assert ("Allow" if result.allowed else "Deny", reasons) == (case["expect"], sorted(case["reasons"])), case["name"]
