"""A negated or misunderstood condition must never compile to the opposite, or to a rule without it."""

from __future__ import annotations

import pytest

from raivana.analysis import evaluate
from raivana.composer import PolicyComposer
from raivana.guard import guard_dictionary_path
from raivana.nhi.policy import nhi_dictionary_path


def translate(text):
    c = PolicyComposer(engine="rules", learn=False, extra_dictionaries=(nhi_dictionary_path(), guard_dictionary_path()))
    return c.translate(text, policy_id="t", formats=["json"])


def decide(res, subject=None, resource=None, env=None, action="read"):
    return evaluate(res.policy, {"subject": subject or {}, "action": action, "resource": resource or {},
                                 "environment": env or {}}).decision


@pytest.mark.parametrize("condition", [
    "if the session does not contain private data", "if the session doesn't contain private data",
    "if the session contains no private data", "if there is no private data"])
def test_negated_fact_in_a_permit(condition):
    res = translate(f"AI agents can send messages to external destinations {condition}.")
    who, what = {"role": "ai_agent"}, {"type": "message", "destination": "external"}
    assert not res.unresolved
    assert decide(res, who, what, {"private_data": False}, "share") == "Permit"
    assert decide(res, who, what, {"private_data": True}, "share") != "Permit"
    assert decide(res, who, what, {}, "share") != "Permit"  # an unknown fact does not open access


def test_negated_fact_in_a_denial_covers_a_missing_fact():
    res = translate("Doctors cannot read medical records if there is no emergency.")
    who, what = {"role": "doctor"}, {"type": "medical_record"}
    assert decide(res, who, what, {"emergency": True}) != "Deny"
    assert decide(res, who, what, {"emergency": False}) == decide(res, who, what, {}) == "Deny"


def test_negated_subject():
    res = translate("Users who are not managers cannot approve invoices.")
    assert decide(res, {"role": "clerk"}, {"type": "invoice"}, action="approve") == "Deny"
    assert decide(res, {"role": "manager"}, {"type": "invoice"}, action="approve") != "Deny"


def test_no_contractor_may_still_denies_contractors():
    res = translate("No contractor may read medical records.")
    assert decide(res, {"employment_type": "contractor"}, {"type": "medical_record"}) == "Deny"


@pytest.mark.parametrize("sentence", [
    "AI agents can fetch web pages if private data is false.",
    "AI agents can fetch web pages when private data is absent.",
    "AI agents can fetch web pages if the session is free of private data.",
    "AI agents can fetch web pages unless the session does not contain private data.",
    "AI agents can fetch web pages if the session does not contain untrusted input or private data.",
    "Users can read documents if the device is not managed.",
    "Users can access reports if MFA is not enabled.",
    "Users can read documents if the moon is full."])
def test_what_is_not_understood_is_refused(sentence):
    res = translate(sentence)
    assert res.unresolved and not res.policy.rules


def test_a_verb_inside_the_condition_is_not_granted():
    res = translate("Users can read documents if the device is managed.")
    assert all("manage" not in r.actions for r in res.policy.rules)


def test_it_is_not_the_it_department():
    res = translate("Doctors can read medical records if it is an emergency.")
    assert [c.attribute.id for c in res.policy.rules[0].all_conditions()] == ["role", "type", "emergency"]
