"""The generated Cedar schema, checked with Cedar's own strict validator."""

from __future__ import annotations

from pathlib import Path

import pytest
from click.testing import CliRunner

from raivana.cli import main
from raivana.generators import generate
from raivana.ir import AttributeRef, Condition, Effect, Operator, Policy, Rule
from raivana.verify import verify

cedarpy = pytest.importorskip("cedarpy")
ROOT = Path(__file__).resolve().parents[1]


def ref(category, name, datatype="string"):
    return AttributeRef(category=category, id=name, datatype=datatype)


def policy(*conditions, actions=("read",)):
    groups = {"subject": [], "resource": [], "environment": []}
    for c in conditions:
        groups[c.attribute.category].append(c)
    return Policy(id="p", rules=[Rule(id="r1", effect=Effect.PERMIT, actions=list(actions), **groups)])


def validate(p):
    return cedarpy.validate_policies(generate(p, "cedar").content, generate(p, "cedarschema").content)


@pytest.mark.parametrize("name", ["bank", "hospital", "cloud"])
def test_examples_are_strictly_valid_and_committed_schema_is_current(name):
    p = Policy.load(str(ROOT / "examples" / name / f"{name}.raivana.json"))
    assert validate(p).validation_passed, validate(p).errors
    committed = ROOT / "examples" / name / f"{name}.cedarschema"
    assert committed.read_text(encoding="utf-8") == generate(p, "cedarschema").content


def test_types_come_from_the_values_compared():
    p = policy(Condition(attribute=ref("subject", "level"), operator=Operator.GTE, value=3),
               Condition(attribute=ref("resource", "is public"), operator=Operator.EQ, value=True),
               Condition(attribute=ref("environment", "hour"), operator=Operator.NOT_IN, value=[1, 2]))
    text = generate(p, "cedarschema").content
    assert "level?: Long" in text and '"is public"?: Bool' in text and "hour?: Long" in text
    assert validate(p).validation_passed, validate(p).errors


def test_compared_attributes_share_a_type():
    p = policy(Condition(attribute=ref("subject", "clearance"), operator=Operator.GTE, value=ref("resource", "level")),
               Condition(attribute=ref("subject", "team"), operator=Operator.EQ, value=ref("resource", "team")))
    text = generate(p, "cedarschema").content
    assert "clearance?: Long" in text and "level?: Long" in text and text.count("team?: String") == 2
    assert validate(p).validation_passed, validate(p).errors


def test_policy_without_actions_is_valid_and_warns():
    p = policy(Condition(attribute=ref("subject", "role"), operator=Operator.EQ, value="admin"), actions=())
    assert validate(p).validation_passed, validate(p).errors
    assert generate(p, "cedarschema").warnings


def test_mixed_types_warn_and_fail_verification():
    p = policy(Condition(attribute=ref("subject", "level"), operator=Operator.EQ, value="high"),
               Condition(attribute=ref("subject", "level"), operator=Operator.NEQ, value=3))
    assert "different types" in generate(p, "cedarschema").warnings[0]
    report = verify(p, 5, targets=("cedar",))[0]
    assert not report.ok and "validator rejects" in report.error


def test_schema_catches_a_misspelled_action():
    p = policy(Condition(attribute=ref("subject", "role"), operator=Operator.EQ, value="admin"))
    broken = generate(p, "cedar").content.replace('Action::"read"', 'Action::"raed"')
    assert not cedarpy.validate_policies(broken, generate(p, "cedarschema").content).validation_passed


def test_translate_writes_the_schema_next_to_cedar(tmp_path):
    res = CliRunner().invoke(main, ["translate", "AI agents can read customer records.", "--policy-id", "x", "-F", "cedar", "-o", str(tmp_path)])
    assert res.exit_code == 0, res.output
    assert {f.suffix for f in tmp_path.iterdir()} == {".cedar", ".cedarschema"}
