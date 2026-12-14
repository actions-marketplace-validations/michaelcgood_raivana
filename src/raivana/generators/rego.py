"""Open Policy Agent (Rego v1) generator.

Produces one self-contained module per policy:
  * `deny` / `permit` -- partial sets holding the ids of the rules that match the request,
  * `decision` -- "Permit" | "Deny" | "NotApplicable", honouring the combining algorithm,
  * `allow`    -- true iff decision == "Permit" (omitted when the policy can never permit),
  * `reasons`  -- the ids of the rules that determined the decision.

Input shape: {"subject": {...}, "action": "read", "resource": {...}, "environment": {...}}

Request attributes may be single values or lists, so the module reads each one as a set. A missing (or null)
attribute makes a positive condition false and a negated one true, matching Raivana's PDP. In Rego, `not` over an
undefined reference is itself undefined, so negated conditions read the attribute with an explicit empty default.

The output passes `opa check --strict`, `opa fmt` and `regal lint`.
"""

from __future__ import annotations

import json
import re
import textwrap
from typing import Any

from ..explain import describe_rule
from ..ir import AttributeRef, CombiningAlgorithm, Condition, Effect, Operator, Policy, Rule

MAX_LINE = 100  # Regal's default limit is 120
CATEGORIES = ("subject", "resource", "environment")
_IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*\Z")
_KEYWORDS = {"as", "contains", "default", "else", "every", "false", "if", "import", "in", "not", "null", "package",
             "some", "true", "with"}

# The package is named after the policy, and the file can be saved anywhere.
PACKAGE_HEADER = "# The package is named after the policy, so this file can live in any directory.\n" \
                 "# regal ignore:directory-package-mismatch"

AS_SET = """_as_set(value) := {item | some item in value; item != null} if is_array(value)

_as_set(value) := {value} if {
	not is_array(value)
	value != null
}"""


def _lit(v: Any) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    return json.dumps(str(v))


def _comment(text: str) -> list[str]:
    """`text` as comment lines. Whitespace is collapsed, so a newline in the source can never end the comment."""
    return [f"# {line}" for line in textwrap.wrap(" ".join(text.split()), MAX_LINE - 2)]


def _ref(ref: AttributeRef) -> str:
    """The set of values of an attribute; undefined if it is missing."""
    if _IDENT.match(ref.id) and ref.id not in _KEYWORDS:
        return f"{ref.category}.{ref.id}"
    return f"{ref.category}[{json.dumps(ref.id)}]"


def _ref_or_empty(ref: AttributeRef) -> str:
    """The set of values of an attribute; empty if it is missing."""
    return f"object.get({ref.category}, {json.dumps(ref.id)}, set())"


def _one_of(lhs: str, values: list[Any]) -> list[str]:
    lits = list(dict.fromkeys(_lit(v) for v in values))
    if len(lits) == 1:
        return [f"{lhs} == {lits[0]}"]
    line = f"{lhs} in {{{', '.join(lits)}}}"
    if len(line) <= MAX_LINE:
        return [line]
    return [f"{lhs} in {{", *(f"\t{x}," for x in lits), "}"]


def rego_condition(c: Condition, var: str = "value") -> list[str]:
    """The body lines for one condition. `var` names the local variable, if one is needed."""
    op = c.operator
    if isinstance(c.value, AttributeRef):
        if op in (Operator.EQ, Operator.IN):
            return [f"count({_ref(c.attribute)} & {_ref(c.value)}) > 0"]
        return [f"count({_ref_or_empty(c.attribute)} & {_ref_or_empty(c.value)}) == 0"]
    if op in (Operator.NEQ, Operator.NOT_IN):
        return [f"not {lit} in {_ref_or_empty(c.attribute)}" for lit in dict.fromkeys(map(_lit, c.values))]
    if op.is_ordering:
        # Rego orders values of different types, so "abc" > 90 is true: compare numbers only.
        return [f"some {var} in {_ref(c.attribute)}", f"is_number({var})", f"{var} {op.symbol} {_lit(c.values[0])}"]
    if len(set(map(_lit, c.values))) == 1:
        return [f"{_lit(c.values[0])} in {_ref(c.attribute)}"]
    return [f"some {var} in {_ref(c.attribute)}", *_one_of(var, c.values)]


def package_name(policy: Policy) -> str:
    return "raivana." + re.sub(r"[^a-z0-9_]", "_", policy.id.lower())


def rule_block(text: str, rule_id: str) -> str:
    """The generated rule with this id, including its comments, or ""."""
    marker = f"contains {json.dumps(rule_id)}"
    return next((b.strip("\n") for b in text.split("\n\n")
                 if any(re.match(r"(deny|permit) " + re.escape(marker) + r"( if \{)?\Z", ln) for ln in b.split("\n"))),
                "")


class RegoGenerator:
    format = "rego"
    extension = ".rego"
    title = "OPA / Rego"

    def __init__(self, dictionary: Any = None, package: str | None = None) -> None:
        self.package = package
        self.warnings: list[str] = []

    def _rule(self, rule: Rule, describe: bool = True) -> str:
        lines = _comment(f"{rule.id}: {rule.source_text or describe_rule(rule)}")
        if rule.source_text and describe:
            lines += _comment(describe_rule(rule))
        body: list[str] = []
        if rule.actions and "*" not in rule.actions:
            body += _one_of("input.action", rule.actions)
        loops: list[str] = []
        for c in rule.all_conditions():
            n = sum(x.startswith("some ") for x in loops)
            cond = rego_condition(c, "value" if n == 0 else f"value_{n + 1}")
            # checks that need no iteration run first
            (loops if cond[0].startswith("some ") else body).extend(cond)
        body += loops
        head = f"{'permit' if rule.effect == Effect.PERMIT else 'deny'} contains {json.dumps(rule.id)}"
        if not body:
            return "\n".join([*lines, head])
        return "\n".join([*lines, f"{head} if {{", *(f"\t{b}" for b in body), "}"])

    @staticmethod
    def _default(policy: Policy) -> str:
        fixed = {CombiningAlgorithm.DENY_UNLESS_PERMIT: "Deny", CombiningAlgorithm.PERMIT_UNLESS_DENY: "Permit"}
        if policy.combining in fixed:
            return fixed[policy.combining]
        return policy.default_effect.value if policy.default_effect is not None else "NotApplicable"

    def _combining(self, policy: Policy, default: str) -> list[str]:
        """The `decision` and `reasons` blocks. Outcomes the policy cannot reach are not emitted."""
        sets = {"Permit": "permit", "Deny": "deny"}
        used = {r.effect.value for r in policy.rules}
        out = ["# METADATA\n# description: The outcome of the request - Permit, Deny or NotApplicable.\n"
               f'# entrypoint: true\ndefault decision := "{default}"']
        if policy.combining == CombiningAlgorithm.FIRST_APPLICABLE and len(policy.rules) > 1:
            ids = ", ".join(json.dumps(r.id) for r in policy.rules)
            listing = f"[{ids}]" if len(ids) <= MAX_LINE - 40 else \
                "[\n" + "".join(f"\t\t{json.dumps(r.id)},\n" for r in policy.rules) + "\t]"
            matching = "(deny | permit)" if len(used) == 2 else sets[next(iter(used))]
            out += [f'decision := "{e}" if matched[0] in {s}' for e, s in sets.items()
                    if e in used and e != default]
            out += ["default reasons := []", "reasons := [matched[0]]",
                    "# The ids of the matching rules in policy order: the first one decides.\n"
                    f"matched := [id |\n\tsome id in {listing}\n\tid in {matching}\n]"]
            return out
        deny_first = policy.combining in (CombiningAlgorithm.DENY_OVERRIDES, CombiningAlgorithm.PERMIT_UNLESS_DENY)
        first, second = ("Deny", "Permit") if deny_first else ("Permit", "Deny")
        if first in used and first != default:
            out.append(f'decision := "{first}" if count({sets[first]}) > 0')
        if second in used and second != default:
            out.append(f'decision := "{second}" if count({sets[second]}) > 0' if first not in used else
                       f'decision := "{second}" if {{\n\tcount({sets[first]}) == 0\n\tcount({sets[second]}) > 0\n}}')
        out.append("default reasons := []")
        out += [f'reasons := sort({sets[e]}) if decision == "{e}"' for e in ("Deny", "Permit") if e in used]
        return out

    def generate(self, policy: Policy) -> str:
        self.warnings = []
        default = self._default(policy)
        can_permit = default == "Permit" or any(r.effect == Effect.PERMIT for r in policy.rules)
        head = [f"# Generated by Raivana from policy {json.dumps(policy.id)} "
                f"({policy.combining.value}, fingerprint {policy.fingerprint()})."]
        if policy.rules and not can_permit:
            head += _comment("Deny rules only: layer this module over the policy that grants access, and refuse the "
                             "request when `deny` is not empty.")
        out = ["\n".join([*head, PACKAGE_HEADER, f"package {self.package or package_name(policy)}"]), "import rego.v1"]
        if can_permit:
            out += ["default allow := false", 'allow if decision == "Permit"']
        out += self._combining(policy, default)
        sources = [r.source_text for r in policy.rules]
        # one sentence can compile to several rules: then say what each of them does
        # (Rego rule order has no meaning: definitions of one set stay together)
        for effect in (Effect.DENY, Effect.PERMIT):
            out += [self._rule(r, describe=sources.count(r.source_text) > 1) for r in policy.rules if r.effect == effect]
        body = "\n\n".join(out[2:])
        cats = [c for c in CATEGORIES if re.search(rf"\b(?<!input\.){c}(\.|\[|, )", "\n".join(
            ln for ln in body.split("\n") if not ln.startswith("#")))]
        if cats:
            norm = ["# A request attribute may be one value or a list. Each is read as a set; null counts as missing."]
            if "object.get(" in body:
                norm.append("# Negated conditions default to the empty set, so they hold when the attribute is missing.")
            out.append("\n".join(norm) + f"\n{cats[0]}[name] := _as_set(value) if some name, value in input.{cats[0]}")
            out += [f"{c}[name] := _as_set(value) if some name, value in input.{c}" for c in cats[1:]]
            out.append(AS_SET)
        return "\n\n".join(out) + "\n"


# --------------------------------------------------------------------------- opa test
def _value(v: Any, indent: int) -> str:
    if isinstance(v, dict):
        if not v:
            return "{}"
        pad = "\t" * (indent + 1)
        return "{\n" + "".join(f"{pad}{json.dumps(k)}: {_value(x, indent + 1)},\n" for k, x in v.items()) \
            + "\t" * indent + "}"
    if isinstance(v, (list, tuple)):
        return "[" + ", ".join(_value(x, indent) for x in v) + "]"
    return "null" if v is None else _lit(v)


def generate_tests(policy: Policy, cases: list[dict[str, Any]], package: str | None = None) -> str:
    """An `opa test` module for `policy`.

    Each case is {"name", "comment", "request", "decision", "rule"}; `rule` (optional) must be among the reasons.
    """
    pkg = package or package_name(policy)
    alias = "policy"
    out = [f"# Generated by Raivana: tests for package {pkg}.\n{PACKAGE_HEADER}\npackage {pkg}_test",
           f"import rego.v1\n\nimport data.{pkg} as {alias}"]
    for c in cases:
        name = "test_" + re.sub(r"[^a-z0-9]+", "_", c["name"].lower()).strip("_")
        lines = [*_comment(c.get("comment", "")), f"{name} if {{", f"\treq := {_value(c['request'], 1)}", "",
                 f"\t{alias}.decision == {_lit(c['decision'])} with input as req"]
        if c.get("rule"):
            lines.append(f"\t{_lit(c['rule'])} in {alias}.reasons with input as req")
        out.append("\n".join([*lines, "}"]))
    return "\n\n".join(out) + "\n"
