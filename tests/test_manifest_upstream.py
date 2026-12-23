"""scripts/check_manifest_upstream.py: compares two extractions of a server's tools with its manifest. Offline."""

import importlib.util
import sys
from pathlib import Path

import pytest

from raivana.manifests import builtin_manifests

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_manifest_upstream.py"
if not SCRIPT.is_file():
    pytest.skip("scripts are not part of this checkout", allow_module_level=True)
spec = importlib.util.spec_from_file_location("check_manifest_upstream", SCRIPT)
up = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = up
spec.loader.exec_module(up)

FETCH = next(m for m in builtin_manifests() if m.id == "fetch")


def run(before, today, manifest=FETCH):
    shas = {"HEAD": "b" * 40}
    seen = {"a" * 40: set(before), "b" * 40: set(today)}
    return up.compare(manifest, lambda repo, ref: shas.get(ref, "a" * 40), lambda repo, sha, sub: seen[sha])


def test_every_builtin_manifest_names_a_repository_it_can_check():
    pins = {m.id: up.pin(m) for m in builtin_manifests()}
    assert pins["fetch"][:2] == ("modelcontextprotocol/servers", "src/fetch")
    assert pins["grafana"][:2] == ("grafana/mcp-grafana", None)
    assert all(sha is None or len(sha) >= 7 for _, _, sha in pins.values())


def test_a_tool_added_since_the_review_is_new():
    r = run({"fetch"}, {"fetch", "post"})
    assert (r.status, r.new, r.gone) == ("changed", ["post"], [])


def test_a_tool_the_review_left_out_is_unlisted_not_new():
    r = run({"fetch", "helper"}, {"fetch", "helper"})
    assert (r.status, r.new, r.unlisted) == ("incomplete", [], ["helper"])


def test_a_tool_the_manifest_lists_with_its_namespace_is_listed():
    m = FETCH.model_copy(update={"tools": {"web_fetch": FETCH.tools["fetch"]}})
    assert run({"fetch"}, {"fetch"}, m).unlisted == []


def test_no_change_when_the_manifest_lists_every_tool():
    assert run({"fetch"}, {"fetch"}).status == "no change found"


def test_a_manifest_tool_that_was_removed_is_gone():
    assert run({"fetch", "other"}, {"other"}).gone == ["fetch"]


def test_a_manifest_tool_the_extractor_never_saw_is_not_called_gone():
    assert run({"other"}, {"other"}).gone == []


def test_no_tools_found_is_never_reported_as_no_change():
    assert run({"fetch"}, set()).status == "not readable"


def test_without_a_recorded_commit_everything_missing_from_the_manifest_is_new():
    m = FETCH.model_copy(update={"reviewed_against": "mcp-server-fetch 1.0"})
    r = run(set(), {"fetch", "post"}, m)
    assert (r.reviewed, r.new) == (None, ["post"])


def test_one_unreachable_repository_is_an_error_not_a_pass():
    def down(repo, ref):
        raise OSError("no route")

    r = up.compare(FETCH, down, lambda *a: set())
    assert r.status == "error" and "no route" in up.markdown([r])


def test_upstream_text_cannot_break_out_of_the_report():
    row = up.markdown([run({"fetch"}, {"fetch", "x` | <img src=//evil>"})]).splitlines()[-1]
    assert "<" not in row and row.count("|") == 7
