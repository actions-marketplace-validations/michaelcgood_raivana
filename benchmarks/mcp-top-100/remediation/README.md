# MCP guardrail starter packs (Rego v1 and Cedar)

Free, copy-paste policies for the three failure modes the [MCP top-100 study](../REPORT.md) found most often:

| guardrail | study finding it answers | Rego | Cedar policy id |
|---|---|---|---|
| (a) Lethal-trifecta session guard | check a: private-data, untrusted-input and egress tools exposed together with no per-tool gate | `mcp/guardrails/trifecta` | `forbid-lethal-trifecta`, `forbid-egress-without-step-up` |
| (b) Remote auth boundary | check c: no inbound auth, no `aud` or `exp` check, all-or-nothing tokens | `mcp/guardrails/auth` | `permit-verified-scoped-call` |
| (c) Unbounded primitives | check d: shell, raw SQL and path arguments with no enforced limit | `mcp/guardrails/primitives` | `forbid-shell-outside-allowlist`, `forbid-non-read-sql`, `forbid-path-outside-workspace` |

Both packs are written for a gateway that sits in front of MCP servers and acts as the policy enforcement point
(PEP). They encode the same decisions, so pick the engine you already run. Neither pack trusts what a server says
about its own tools: tool capabilities, scopes and allowlists come from the gateway's own inventory.

## Request model

The input is an [OpenID AuthZEN](https://openid.net/specs/authorization-api-1_0.html) access evaluation request in
the shape the COAZ-MCP binding (an AuthZEN working-group draft) produces for `tools/call`. The subject is the
token's `sub`, the action is `tools/call`, and the resource is the tool. The gateway adds what it knows to
`context`:

- **Raw bearer token** (Rego) or verified claims (Cedar).
- **The call's arguments.** Rego reads them raw. For Cedar, the gateway classifies them first: argv[0], whether
  the command line contains shell syntax, the SQL statement kind and count, and the normalized path.
- **Session state.** `private_data_read` and `untrusted_input_seen` become true once any earlier call in the same
  session read private data or ingested untrusted content. raivana's runtime guard (`raivana.guard`) tracks this
  per session.
- **Which obligations the PEP can enforce.** The Rego pack reads `supported_mandatory_extensions` and
  `supported_obligations`; the Cedar pack has no equivalent field.

The Rego output is an AuthZEN decision:

- **Permit:** `{"decision": true, "context": {}}`.
- **Permit with a step-up obligation:** `context.obligations` holds a `step-up` obligation (AuthZEN Obligations
  Core, Standard Types Profile draft). The pack returns it only to a PEP that lists `obligations` and `step-up` in
  its request context. Any other PEP gets a plain deny with reason `step_up_required`, as the Obligations Core
  requires.
- **Deny:** `context.reason` and `context.reason_codes` explain why. A lethal-trifecta denial is *requestable*: it
  also carries `context.access_request` (AuthZEN Access Request and Approval Profile draft), so the PEP can send
  the call to a human approver and re-evaluate after approval.

Cedar has no obligations. The gateway maps the policy ids in the decision's diagnostics instead:

- `forbid-egress-without-step-up` means challenge the user for step-up authentication, then re-evaluate with the
  new `acr`.
- `forbid-lethal-trifecta` means offer an access request.

## Rego v1 (`rego/`)

```
rego/
  input.json                         lethal-trifecta exfiltration attempt (denied, requestable)
  demo/input-step-up.json            private data leaving the session (permitted with a step-up obligation)
  demo/input-path-escape.json        ../ path escape (denied)
  mcp/guardrails/decision.rego       entry point: data.mcp.guardrails.decision
  mcp/guardrails/decision_test.rego
  mcp/guardrails/config/config.rego  the only file to edit: issuer, resource, JWKS, scopes, tool profiles, allowlists
  mcp/guardrails/trifecta/trifecta.rego
  mcp/guardrails/auth/auth.rego
  mcp/guardrails/primitives/primitives.rego
  mcp/guardrails/primitives/primitives_test.rego
```

Run these from `rego/` (CI runs the same gates with OPA 1.23.0 and Regal 0.43.0):

```bash
regal lint mcp                 # zero violations
opa check --strict mcp
opa fmt --diff --fail mcp
opa test -v mcp                # 23 tests
opa eval -f pretty -d mcp -i input.json \
  'data.mcp.guardrails.decision with data.mcp.guardrails.config.jwt_verification as {"secret": "demo-secret-do-not-use"}'
```

The demo inputs carry an HS256 token signed with `demo-secret-do-not-use`; the `with` clause supplies that key
for the demo only. In production, set `jwt_verification` in `config.rego` to `{"cert": "<issuer JWKS>"}`.

Notes for production use:

- **Token checks.** `io.jwt.decode_verify` checks the signature, `iss`, `aud` and `exp`. It accepts a token with
  no `exp` at all, so `auth.rego` refuses those explicitly (tested). An `aud` array is accepted when one member is
  this server's resource identifier.
- **Tools missing from `config.rego`.** A tool missing from `tool_scopes` is denied. A tool missing from
  `tool_profiles` is treated as having all three trifecta legs.
- **SQL keyword check.** The keyword check is a backstop, not a parser, and it is conservative: it also refuses a
  SELECT whose text contains a write keyword, for example inside a string literal. Keep a read-only database role
  behind the server.
- **Paths.** Paths must arrive absolute and normalized. Symlinks are invisible to a gateway, so keep the server
  process confined to the same root (container, chroot, or OS sandbox).

## Cedar (`cedar/`)

```
cedar/
  mcp_guardrails.cedarschema   entity types and the tools/call context
  mcp_guardrails.cedar         one permit and five forbids
  entities.json                sample tool inventory
  cases.json                   19 request/decision cases (expected decision and determining policy ids)
```

Validate and run the cases with the Cedar CLI or with `cedarpy`, as the raivana test suite does
(`tests/test_mcp_remediation_packs.py`):

```python
import cedarpy, json
policies = open("cedar/mcp_guardrails.cedar").read()
schema = open("cedar/mcp_guardrails.cedarschema").read()
assert cedarpy.validate_policies(policies, schema).validation_passed
case = json.load(open("cedar/cases.json"))[1]
print(cedarpy.is_authorized(case["request"], policies, json.load(open("cedar/entities.json")), schema=schema).decision)
```

Cedar cannot parse a JWT or SQL, so the gateway must fill `context.token` from a signature-verified token and
classify the arguments before asking for a decision. Replace the issuer, resource identifier, `acr` value and
workspace root, which are literals in the policies, with your own.

## A ready-made decision point

`raivana serve-authzen` is an AuthZEN 1.0 PDP for COAZ-MCP requests that decides with raivana's built-in evaluator,
Rego or Cedar, fails closed when engines disagree, and keeps no state (the gateway passes session taint in
`context`). Its conformance vectors are
in [`examples/authzen/`](../../../examples/authzen/README.md). The packs here are the stand-alone alternative for a
gateway that already runs OPA or Cedar.

## Generating these from plain English

These packs are hand-written so they can be read in one sitting. raivana can also compile guardrails like these
from policy sentences, check them for conflicts, and verify the generated Rego and Cedar against both engines:

```bash
raivana demo-trifecta
raivana scan --mcp --out nhi_inventory.json
raivana audit --policy ai_access_policy.md --inventory nhi_inventory.json --target rego
```
