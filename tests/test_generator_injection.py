"""Text in a policy is data: it must never become policy code in the generated files."""

import copy
import json
import shutil
import subprocess

import pytest

from raivana import PolicyComposer
from raivana.analysis import evaluate
from raivana.generators import generate
from raivana.ir import AccessRequest, Policy

ALLOW_ALL = "permit(principal, action, resource);"
PAYLOADS = [f"x{sep}{ALLOW_ALL}{end}" for sep in ("\n", "\r", "\u2028", "\x0b", '"); ', '")\n', "\\\n") for end in ("", "//", '//"')]


def _base() -> dict:
    policy = PolicyComposer(engine="rules", learn=False).translate(
        "Doctors can read patient records during business hours. Contractors cannot delete or update records.",
        policy_id="a").policy
    return policy.model_dump(mode="json")


def _text_fields(node, path=()):
    items = node.items() if isinstance(node, dict) else enumerate(node) if isinstance(node, list) else ()
    for key, value in items:
        if isinstance(value, str):
            yield (*path, key)
        yield from _text_fields(value, (*path, key))


def _crafted():
    base = _base()
    for path in _text_fields(base):
        for payload in PAYLOADS:
            doc = copy.deepcopy(base)
            node = doc
            for key in path[:-1]:
                node = node[key]
            node[path[-1]] = payload
            try:
                yield path, payload, Policy.model_validate(doc)
            except ValueError:
                continue  # refused outright


def test_policy_text_cannot_add_cedar_policies():
    cedarpy = pytest.importorskip("cedarpy")
    rules = len(_base()["rules"])
    checked = 0
    for path, payload, policy in _crafted():
        parsed = json.loads(cedarpy.policies_to_json_str(generate(policy, "cedar").content))
        assert len(parsed["staticPolicies"]) == rules, (path, payload)
        checked += 1
    assert checked > 100


def test_policy_text_cannot_add_lines_to_ngac():
    lines = len(generate(Policy.model_validate(_base()), "ngac").content.splitlines())
    for path, payload, policy in _crafted():
        if path[-1] not in ("id", "source_text", "description"):
            continue  # other fields change which statements the graph needs
        assert len(generate(policy, "ngac").content.splitlines()) == lines, (path, payload)


@pytest.mark.skipif(not shutil.which("opa"), reason="needs opa")
def test_policy_text_cannot_add_rego_rules(tmp_path):
    for i, (_, _, policy) in enumerate(_crafted()):
        policy.id = f"p{i}"  # one package each
        (tmp_path / f"{i}.rego").write_text(generate(policy, "rego").content, encoding="utf-8")
    r = subprocess.run(["opa", "check", str(tmp_path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[:2000]


@pytest.mark.parametrize("value", ["médecin", "say \"hi\"", "back\\slash", "tab\there", "日本"])
def test_cedar_reads_back_the_same_text(value):
    cedarpy = pytest.importorskip("cedarpy")
    doc = _base()
    rule = doc["rules"][0]
    rule["actions"] = [value]
    rule["subject"][0]["value"] = value
    rule["environment"] = []
    policy = Policy.model_validate(doc | {"rules": [rule]})
    resource = {c["attribute"]["id"]: c["value"] for c in rule["resource"]}
    subject = {rule["subject"][0]["attribute"]["id"]: value}
    request = AccessRequest(subject=subject, action=value, resource=resource)
    assert evaluate(policy, request).decision == "Permit"
    act = json.dumps(value, ensure_ascii=False)
    result = cedarpy.is_authorized(
        {"principal": 'User::"u"', "action": f"Action::{act}", "resource": 'Resource::"r"', "context": {}},
        generate(policy, "cedar").content,
        [{"uid": {"type": "User", "id": "u"}, "attrs": subject, "parents": []},
         {"uid": {"type": "Resource", "id": "r"}, "attrs": resource, "parents": []}])
    assert result.allowed, result.diagnostics.errors
