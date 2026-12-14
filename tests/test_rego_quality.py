"""Generated Rego: same decisions as the reference PDP, and clean under opa fmt, opa check, opa test and regal lint."""

from __future__ import annotations

import json
import random
import shutil
import subprocess

import pytest

from raivana import Policy, PolicyComposer, generate
from raivana.analysis import evaluate
from raivana.generators.rego import RegoGenerator, generate_tests, rule_block
from raivana.ir import AttributeRef, CombiningAlgorithm, Condition, Effect, Operator, Rule

needs_opa = pytest.mark.skipif(shutil.which("opa") is None, reason="opa CLI not installed")
needs_regal = pytest.mark.skipif(shutil.which("regal") is None, reason="regal not installed")

STRINGS, NUMBERS = ["a", "b", "c", "d"], [1, 2, 3, 4]
S = [AttributeRef(category=c, id=i) for c, i in
     (("subject", "role"), ("subject", "id"), ("resource", "owner"), ("resource", "odd-name"), ("environment", "zone"))]
N = [AttributeRef(category="subject", id="age", datatype="integer"),
     AttributeRef(category="environment", id="hour", datatype="integer")]


def _random_rule(rng: random.Random, i: int) -> Rule:
    def cond() -> Condition:
        if rng.random() < 0.35:
            op = rng.choice([Operator.GT, Operator.GTE, Operator.LT, Operator.LTE])
            return Condition(attribute=rng.choice(N), operator=op, value=rng.choice(NUMBERS))
        op = rng.choice([Operator.EQ, Operator.NEQ, Operator.IN, Operator.NOT_IN])
        if rng.random() < 0.25:
            return Condition(attribute=S[2], operator=rng.choice([Operator.EQ, Operator.NEQ]), value=S[1])
        many = op in (Operator.IN, Operator.NOT_IN)
        return Condition(attribute=rng.choice(S), operator=op, value=rng.sample(STRINGS, 2) if many else
                         rng.choice(STRINGS))
    conds = [cond() for _ in range(rng.randint(0, 3))]
    return Rule(id=f"r{i}", effect=rng.choice(list(Effect)), actions=rng.choice([[], ["read"], ["read", "write"], ["*"]]),
                source_text=f"Sentence {i}.", **{k: [c for c in conds if c.attribute.category == k]
                                                 for k in ("subject", "resource", "environment")})


def _random_request(rng: random.Random) -> dict:
    req: dict = {"subject": {}, "resource": {}, "environment": {}, "action": rng.choice(["read", "write", "other"])}
    for ref in S + N:
        pool = STRINGS if ref in S else NUMBERS
        v = rng.choice(["missing", "null", "list", "empty", "one", "one", "one"])
        if v != "missing":
            req[ref.category][ref.id] = {"null": None, "list": rng.sample(pool, 2), "empty": [],
                                         "one": rng.choice(pool)}[v]
    return req


def _random_policies(n: int = 60) -> list[Policy]:
    rng = random.Random(11)
    algs = list(CombiningAlgorithm)
    return [Policy(id=f"p{i}", combining=algs[i % len(algs)], default_effect=rng.choice([None, *Effect]),
                   rules=[_random_rule(rng, j) for j in range(rng.randint(0, 5))]) for i in range(n)]


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, capture_output=True, text=True, timeout=120)


@needs_opa
def test_decisions_and_reasons_match_the_reference_pdp_for_random_policies(tmp_path):
    """Every operator and combining algorithm, with missing, null, empty and multi-valued attributes."""
    rng = random.Random(5)
    policies, requests = _random_policies(), [_random_request(rng) for _ in range(120)]
    (tmp_path / "i.json").write_text(json.dumps({"requests": requests}))
    for p in policies:
        (tmp_path / f"{p.id}.rego").write_text(RegoGenerator().generate(p))
    query = "{" + ", ".join(f'"{p.id}": [[d, r] | some x in input.requests; d := data.raivana.{p.id}.decision with input'
                            f' as x; r := data.raivana.{p.id}.reasons with input as x]' for p in policies) + "}"
    files = [a for p in policies for a in ("-d", str(tmp_path / f"{p.id}.rego"))]
    res = _run("opa", "eval", "-f", "json", *files, "-i", str(tmp_path / "i.json"), query)
    assert res.returncode == 0, res.stderr or res.stdout
    got = json.loads(res.stdout)["result"][0]["expressions"][0]["value"]
    for p in policies:
        assert len(got[p.id]) == len(requests)
        for req, (decision, reasons) in zip(requests, got[p.id], strict=True):
            want = evaluate(p, req)
            assert (decision, sorted(reasons)) == (want.decision, sorted(want.determining_rules)), (p, req)


@needs_opa
@needs_regal
def test_random_policies_are_formatted_and_lint_clean(tmp_path):
    for p in _random_policies():
        (tmp_path / f"{p.id}.rego").write_text(RegoGenerator().generate(p))
    assert _run("opa", "fmt", "--diff", "--fail", str(tmp_path)).stdout == ""
    res = _run("opa", "check", "--strict", str(tmp_path))
    assert res.returncode == 0, res.stderr
    res = _run("regal", "lint", str(tmp_path))
    assert res.returncode == 0, res.stdout


def test_negated_condition_defaults_a_missing_attribute():
    """`not` over an undefined reference is undefined in Rego, so the attribute needs an explicit default."""
    c = Condition(attribute=S[0], operator=Operator.NEQ, value="a")
    rego = RegoGenerator().generate(Policy(id="p", rules=[Rule(id="r1", effect=Effect.DENY, subject=[c])]))
    assert 'not "a" in object.get(subject, "role", set())' in rego


def test_source_text_cannot_escape_its_comment():
    r = Rule(id="r1", effect=Effect.DENY, source_text="Deny all.\npermit contains \"x\"\n" + "word " * 60)
    rego = RegoGenerator().generate(Policy(id="p", rules=[r]))
    assert all(ln.startswith("#") for ln in rego.split("\n") if "word" in ln or "Deny all" in ln)
    assert max(map(len, rego.split("\n"))) <= 120
    assert rule_block(rego, "r1").endswith('deny contains "r1"')


def test_deny_only_policy_has_no_allow_rule():
    rego = RegoGenerator().generate(Policy(id="p", rules=[Rule(id="r1", effect=Effect.DENY, actions=["write"])]))
    assert "allow" not in rego and "permit" not in rego and 'decision := "Deny" if count(deny) > 0' in rego


@needs_opa
@needs_regal
def test_generated_test_module_passes_and_detects_a_removed_rule(tmp_path):
    text = "AI agents cannot delete anything.\nNurses can read patient records."
    policy = PolicyComposer(engine="rules", learn=False).translate(text, policy_id="ward").policy
    deny = next(r for r in policy.rules if r.effect == Effect.DENY)
    req = {"subject": {c.attribute.id: c.values[0] for c in deny.subject}, "action": "delete", "resource": {},
           "environment": {}}
    assert evaluate(policy, req).decision == "Deny"
    rego = generate(policy, "rego").content
    tests = generate_tests(policy, [{"name": "agent delete", "request": req, "decision": "Deny", "rule": deny.id}])
    (tmp_path / "ward.rego").write_text(rego)
    (tmp_path / "ward_test.rego").write_text(tests)
    assert _run("opa", "fmt", "--diff", "--fail", str(tmp_path)).stdout == ""
    res = _run("regal", "lint", str(tmp_path))
    assert res.returncode == 0, res.stdout
    assert _run("opa", "test", str(tmp_path)).returncode == 0
    (tmp_path / "ward.rego").write_text(rego.replace(rule_block(rego, deny.id), 'deny contains "x" if false'))
    assert _run("opa", "test", str(tmp_path)).returncode != 0
