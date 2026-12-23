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


def test_current_packets_carry_only_the_human_labeled_sample():
    """Exactly the 65 sampled rows carry a human label (2026-12-22); every other row and every hit is still pending."""
    import json
    from collections import Counter

    p = json.loads((BENCH / "spotcheck-packets" / "packets.json").read_text(encoding="utf-8"))
    s = json.loads((BENCH / "spotcheck-packets" / "sample.json").read_text(encoding="utf-8"))
    assert p["scanner_version"] == "1.4.0"
    sample = set(s["ids"])
    assert len(sample) == 65 and sample <= {r["id"] for r in p["rows"]}
    labels = Counter()
    for r in p["rows"]:
        if r["id"] in sample:
            assert r["review_status"] == "HUMAN_REVIEWED" and r["human_reviewer"] == "michaelcgood"
            labels[r["human_label"]] += 1
        else:
            assert r["review_status"] == "PENDING_HUMAN_REVIEW" and not r["human_label"] and not r["human_reviewer"]
        assert all(h["review_status"] == "PENDING_HUMAN_REVIEW" for h in r["hits"])
    assert labels == {"TP": 49, "FP": 13, "?": 3}


def test_archived_v1_packets_carry_only_the_human_reviewed_stamps():
    """Exactly the 1 row and 6 hits reviewed on 2026-12-17 are stamped; everything else is explicitly pending."""
    import json

    p = json.loads((BENCH / "spotcheck-packets" / "v1" / "packets.json").read_text(encoding="utf-8"))
    assert p["scanner_version"] == "1.2.0" and len(p["rows"]) == 331
    rows = {r["id"]: r for r in p["rows"] if r["human_label"]}
    assert set(rows) == {"faf47ff963f3"} and rows["faf47ff963f3"]["human_label"] == "FP"
    hits = {(r["id"], h["leg"], h["tool"], h["file"], h["line"]) for r in p["rows"] for h in r["hits"]
            if h.get("human_label")}
    assert hits == {
        ("4f45c4298e15", "U", "console_data", "packages/admin-mcp/ui/demo/host.ts", 189),
        ("0c8b387e76a2", "P", "fetch", "plugin/src/ui/think.ts", 43),
        ("fdd5957712cd", "P", "create_semantic_diagram", "bench/preview.mjs", 67),
        ("fdd5957712cd", "E", "create_semantic_diagram", "bench/semantic-server.mjs", 83),
        ("faf47ff963f3", "U", "read_me", "src/server.ts", 582),
        ("7bb48e9a0476", "U", "mcp_demo_day_info", "apps/demo-day/src/demo-day.app.ts", 22)}
    for r in p["rows"]:
        assert r["marker"] == "PROPOSED_PENDING_HUMAN_REVIEW" and r["proposed"] in {"suspected_fp", "needs_review"}
        assert r["review_status"] == ("HUMAN_REVIEWED" if r["human_label"] else "PENDING_HUMAN_REVIEW")
        for h in r["hits"]:
            assert h["review_status"] == ("HUMAN_REVIEWED" if h.get("human_label") else "PENDING_HUMAN_REVIEW")


def test_hit_stamps_survive_regeneration_and_never_stamp_the_row(ep):
    res = {"scanner_version": "t", "corpus_pinned_at": "t", "servers": [_server("src/server.ts", "fetch(url)")]}
    old = ep.merge_human(ep.build(res, False), None)
    h0 = old["rows"][0]["hits"][0]
    h0.update(human_label="FP", human_reviewer="mg", human_note="literal URL")
    new = ep.merge_human(ep.build(res, False), old)
    assert new["rows"][0]["hits"][0]["human_label"] == "FP"
    assert new["rows"][0]["hits"][0]["review_status"] == "HUMAN_REVIEWED"
    assert new["rows"][0]["human_label"] == "" and new["rows"][0]["review_status"] == "PENDING_HUMAN_REVIEW"


def test_targeted_reviews_are_kept_out_of_precision(pr):
    rows = [{"entry": "x", "check": "a", "flag": "a:f", "id": "1", "targeted": True, "label": "FP"},
            {"entry": "y", "check": "a", "flag": "a:f", "id": "2", "targeted": False, "label": ""}]
    s = pr.summarize(rows)
    assert s["by_check"]["all"]["precision"] is None and s["stamped_unselected"] == 0
    assert s["targeted_reviews"][0]["id"] == "1"
    assert "Precision not measured" in pr.render("packets.json", s)
