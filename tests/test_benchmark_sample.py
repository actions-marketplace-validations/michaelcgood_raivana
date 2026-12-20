"""The top-100 spot-check sample: deterministic draw, committed sample matches it, precision intervals."""

import importlib.util
import json
from pathlib import Path

import pytest

BENCH = Path(__file__).resolve().parents[1] / "benchmarks" / "mcp-top-100"
pytestmark = pytest.mark.skipif(not (BENCH / "sample_review.py").exists(), reason="benchmark not in this checkout")


def _load(name):
    spec = importlib.util.spec_from_file_location(f"bench_{name}", BENCH / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_committed_sample_is_the_seeded_draw():
    sr = _load("sample_review")
    sample = json.loads((BENCH / "spotcheck-packets" / "sample.json").read_text(encoding="utf-8"))
    packets = json.loads((BENCH / "spotcheck-packets" / "packets.json").read_text(encoding="utf-8"))
    sizes = {k: v["sampled"] for k, v in sample["strata"].items()}
    assert sr.draw(packets, sizes, sample["seed"])["ids"] == sample["ids"]


def test_draw_excludes_suspected_fp_and_respects_strata():
    sr = _load("sample_review")
    packets = json.loads((BENCH / "spotcheck-packets" / "packets.json").read_text(encoding="utf-8"))
    out = sr.draw(packets, sr.DEFAULT_SIZES, sr.DEFAULT_SEED)
    by_id = {r["id"]: r for r in packets["rows"]}
    assert len(out["ids"]) == len(set(out["ids"])) == sum(sr.DEFAULT_SIZES.values())
    assert all(by_id[i].get("proposed") != "suspected_fp" for i in out["ids"])
    for chk, k in sr.DEFAULT_SIZES.items():
        assert sum(by_id[i]["check"] == chk for i in out["ids"]) == k


def test_wilson_interval():
    pr = _load("precision")
    assert pr.wilson(0, 0) is None
    lo, hi = pr.wilson(20, 25)
    assert lo < 0.8 < hi and 0.55 < lo < 0.65 and 0.88 < hi < 0.95
    assert pr.wilson(10, 10)[1] == 1.0


def test_sample_summary_weights_strata_and_estimates_counts():
    pr = _load("precision")
    rows = [{"id": f"a{i}", "check": "a", "human_label": "TP" if i < 8 else "FP"} for i in range(10)]
    rows += [{"id": f"e{i}", "check": "e", "human_label": "TP" if i < 5 else ""} for i in range(10)]
    sample = {"seed": 1, "drawn_on": "2026-12-20", "ids": [r["id"] for r in rows],
              "strata": {"a": {"population": 60, "sampled": 10}, "e": {"population": 100, "sampled": 10}}}
    s = pr.sample_summary({"rows": rows}, sample)
    assert s["by_check"]["a"]["precision"] == 0.8 and s["by_check"]["a"]["estimated_true_flags"] == 48
    assert s["by_check"]["e"]["unreviewed"] == 5 and s["by_check"]["e"]["precision"] == 1.0
    assert s["precision_weighted"] == round((60 * 0.8 + 100 * 1.0) / 160, 3)
    assert "Random sample" in pr.render_sample(s)
