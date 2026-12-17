"""Spot-check tooling: evidence packets propose but never stamp; precision counts only human stamps."""

import importlib.util
import sys
from pathlib import Path

import pytest

BENCH = Path(__file__).resolve().parents[1] / "benchmarks" / "mcp-top-100"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(f"spot_{name}", BENCH / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def ep():
    return _load("evidence_packets")


@pytest.fixture(scope="module")
def pr():
    return _load("precision")


def _server(legs_u_file: str, match: str) -> dict:
    tool = {"name": "console_data", "file": "src/server.ts", "line": 10, "pattern": "ts:.registerTool()",
            "legs": {"U": {"kind": "code: HTTP fetch of a caller-supplied URL", "file": legs_u_file, "line": 5,
                           "match": match}}}
    reader = {"name": "read", "file": "src/server.ts", "line": 20, "pattern": "p",
              "legs": {"P": {"kind": "code: local file / database / session read", "file": "src/server.ts",
                             "line": 21, "match": "readFile(p)"}}}
    return {"id": "o/r", "repo": "o/r", "subpath": None, "stars": 5, "commit_sha": "a" * 40, "transport": "stdio",
            "tools": [tool, reader], "transport_evidence": {}, "flags": ["a:two_leg_ungated"],
            "checks": {"a_trifecta": {"strict": {"legs_present": ["P", "U"]}, "tools_with_per_tool_gate": 0},
                       "b_static_credentials": {}, "c_remote_auth": {}, "d_unbounded_primitives": {},
                       "e_policy_hook": {}}}


def test_packets_tag_non_production_and_never_stamp(ep):
    p = ep.build({"scanner_version": "t", "corpus_pinned_at": "t",
                  "servers": [_server("packages/x/ui/demo/host.ts", 'fetch("console.html")')]}, with_context=False)
    row = p["rows"][0]
    hit = next(h for h in row["hits"] if h["leg"] == "U")
    assert hit["path_class"] == "non_production:demo" and hit["proposed"] == "suspected_fp"
    assert row["proposed"] == "suspected_fp" and row["marker"] == ep.MARK
    assert all(row[k] == "" for k in ep.HUMAN_FIELDS)
    assert {"file", "line", "snippet", "trigger", "call_chain", "url"} <= set(hit)
    assert hit["url"].startswith("https://github.com/o/r/blob/" + "a" * 40)


def test_literal_url_is_suspected_but_caller_url_is_not(ep):
    lit = ep.build({"scanner_version": "t", "corpus_pinned_at": "t",
                    "servers": [_server("src/server.ts", 'await fetch("https://api.example/x", {')]}, False)
    dyn = ep.build({"scanner_version": "t", "corpus_pinned_at": "t",
                    "servers": [_server("src/server.ts", "await fetch(url)")]}, False)
    assert next(h for h in lit["rows"][0]["hits"] if h["leg"] == "U")["proposed"] == "suspected_fp"
    assert next(h for h in dyn["rows"][0]["hits"] if h["leg"] == "U")["proposed"] == "likely_tp"
    assert dyn["rows"][0]["proposed"] == "needs_review"  # never auto-TP at flag level


def test_regeneration_keeps_human_stamps(ep):
    res = {"scanner_version": "t", "corpus_pinned_at": "t", "servers": [_server("src/server.ts", "fetch(url)")]}
    old = ep.build(res, False)
    old["rows"][0].update(human_label="FP", human_reviewer="mg", human_note="demo only")
    new = ep.merge_human(ep.build(res, False), old)
    assert (new["rows"][0]["human_label"], new["rows"][0]["human_reviewer"]) == ("FP", "mg")


def test_precision_counts_only_stamps(pr):
    md = "\n".join([
        "### 1.1 o/r", "### Flag evidence", "| check | finding | evidence | TP/FP |", "|---|---|---|---|",
        "| a | leg U | x | TP |", "| a | leg P | y | FP |", "| a | leg E | z | |", "| b | static | w | ? |",
        "### 1.2 o/s", "### Flag evidence", "| c | unauth | | TP |"])
    s = pr.summarize(pr.from_spotcheck(md))
    assert s["by_check"]["a"] == {"rows": 3, "TP": 1, "FP": 1, "unsure": 0, "unreviewed": 1, "precision": 0.5}
    assert s["by_check"]["all"]["precision"] == round(2 / 3, 3) and s["stamped"] == 4
    assert pr.summarize(pr.from_spotcheck(md.replace("TP |", " |").replace("FP |", " |").replace("? |", " |")))[
        "stamped"] == 0
    assert "not measured" in pr.render("x", pr.summarize([{"check": "a", "label": ""}]))


def test_committed_packets_are_unstamped_proposals():
    import json

    p = json.loads((BENCH / "spotcheck-packets" / "packets.json").read_text(encoding="utf-8"))
    assert p["scanner_version"] == "1.2.0" and p["rows"]
    for r in p["rows"]:
        assert r["marker"] == "PROPOSED_PENDING_HUMAN_REVIEW" and r["proposed"] in {"suspected_fp", "needs_review"}
        assert r["human_label"] in ("", "TP", "FP", "?")
