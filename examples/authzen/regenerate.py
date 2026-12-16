"""Regenerate the AuthZEN conformance vectors' expected responses, and the Rego files next to them.

    python examples/authzen/regenerate.py           # rewrite vectors/*.json "response", mcp-authzen*.rego, input.json
    python examples/authzen/regenerate.py --check   # exit 1 if anything is out of date (nothing is written)

The requests in vectors/*.json are written by hand. The responses are what Raivana's built-in evaluator returns for the
bundled policy (src/raivana/data/authzen/mcp_policy.txt) and tool catalog, on a fixed clock, so they are reproducible.
tests/test_authzen.py replays every vector against the built-in evaluator, Rego (`opa eval`) and Cedar, directly and
over HTTP, and expects these exact responses.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
VECTORS = HERE / "vectors"
CLOCK = dt.datetime(2026, 12, 1, 12, 0, tzinfo=dt.timezone.utc)
BASE_URL = "http://127.0.0.1:8080"
REGO, TESTS, INPUT = HERE / "mcp-authzen.rego", HERE / "mcp-authzen_test.rego", HERE / "input.json"
INPUT_VECTOR = "04-deny-external-egress-arap-step-up"  # input.json is this vector's evaluated input


def load_vectors() -> list[dict[str, Any]]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(VECTORS.glob("*.json"))]


def make_pdp(engine: str = "builtin") -> Any:
    from raivana.authzen import AuthZenPDP, load_policy

    policy, dictionary = load_policy()
    return AuthZenPDP(policy, engine, dictionary=dictionary, base_url=BASE_URL, clock=lambda: CLOCK)


def replay(pdp: Any, vector: dict[str, Any]) -> Any:
    """The response `pdp` gives to `vector`, without HTTP."""
    from raivana.authzen import EVALUATION, EVALUATIONS, WELL_KNOWN

    route = {("GET", WELL_KNOWN): lambda _: pdp.metadata(), ("POST", EVALUATION): pdp.evaluation,
             ("POST", EVALUATIONS): pdp.evaluations}[(vector["method"], vector["path"])]
    return route(vector.get("request"))


def _decisions(response: dict[str, Any]) -> list[dict[str, Any]]:
    return response["evaluations"] if "evaluations" in response else [response] if "decision" in response else []


def rego_files(pdp: Any, vectors: list[dict[str, Any]]) -> dict[Path, str]:
    """The generated Rego module, an `opa test` module with one test per evaluated call, and a sample input.json."""
    from raivana.generators.rego import RegoGenerator, generate_tests

    cases, sample = [], None
    for v in vectors:
        for i, d in enumerate(_decisions(replay(pdp, v)), 1):
            ctx = d["context"]
            if "evaluated_input" not in ctx:
                continue
            rule = ctx["reasons"][0]["rule_id"] if ctx["reasons"] else None
            cases.append({"name": f"{v['id']} call {i}", "request": ctx["evaluated_input"],
                          "comment": f"{v['title']} (call {i}): {'permit' if d['decision'] else ctx.get('reason')}",
                          "decision": "Permit" if d["decision"] else "Deny", "rule": rule})
            if v["id"] == INPUT_VECTOR and sample is None:
                sample = ctx["evaluated_input"]
    return {REGO: RegoGenerator().generate(pdp.policy), TESTS: generate_tests(pdp.policy, cases),
            INPUT: json.dumps(sample, indent=2) + "\n"}


def expected() -> dict[Path, str]:
    """Every generated file, keyed by path, as it should be on disk."""
    pdp = make_pdp()
    vectors = load_vectors()
    files = {}
    for v in vectors:
        files[VECTORS / f"{v['id']}.json"] = json.dumps({**v, "response": replay(pdp, v)}, indent=2,
                                                       ensure_ascii=False) + "\n"
    files.update(rego_files(pdp, vectors))
    return files


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="report stale files instead of writing them")
    a = ap.parse_args()
    stale = []
    for path, text in expected().items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current == text:
            continue
        stale.append(path.relative_to(HERE).as_posix())
        if not a.check:
            path.write_text(text, encoding="utf-8", newline="\n")
    if a.check and stale:
        print("out of date: " + ", ".join(stale) + "\nrun: python examples/authzen/regenerate.py")
        return 1
    print(("updated: " + ", ".join(stale)) if stale else "up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
