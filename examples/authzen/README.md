# AuthZEN 1.0 conformance vectors: MCP tool calls (COAZ-MCP) and step-up approval (ARAP)

`raivana serve-authzen` runs an [OpenID AuthZEN Authorization API 1.0](https://openid.net/specs/authorization-api-1_0.html)
policy decision point (PDP). An MCP gateway, or any other policy enforcement point (PEP), asks it whether a tool call
or resource read may proceed. The answer comes from a compiled policy evaluated by Raivana's built-in evaluator, OPA
(Rego v1) or Cedar. No language model is in the decision path.

This folder holds eight request/response pairs that pin down that behavior, plus the Rego the policy compiles to.
Site guide: <https://michaelcgood.github.io/raivana/authzen/>

```bash
raivana serve-authzen --as-of 2026-12-01T12:00:00Z      # the vectors' fixed clock; omit for real time
raivana serve-authzen --engine rego --port 8080          # decide with `opa eval` (cross-checked, fails closed)
```

## The vectors

| # | File | Endpoint | Expected |
|---|---|---|---|
| 1 | [`01-permit-read-only-tool-call.json`](vectors/01-permit-read-only-tool-call.json) | `/access/v1/evaluation` | permit (`r1`) |
| 2 | [`02-deny-destructive-tool-call.json`](vectors/02-deny-destructive-tool-call.json) | `/access/v1/evaluation` | deny (`r2`), hard block |
| 3 | [`03-deny-resource-read-audience-mismatch.json`](vectors/03-deny-resource-read-audience-mismatch.json) | `/access/v1/evaluation` | deny (`r5`): token `aud` does not name the server |
| 4 | [`04-deny-external-egress-arap-step-up.json`](vectors/04-deny-external-egress-arap-step-up.json) | `/access/v1/evaluation` | deny (`r6`) with an `arap_step_up` obligation |
| 5 | [`05-batch-permit-safe-chain.json`](vectors/05-batch-permit-safe-chain.json) | `/access/v1/evaluations` | permit, permit, permit |
| 6 | [`06-batch-deny-lethal-trifecta.json`](vectors/06-batch-deny-lethal-trifecta.json) | `/access/v1/evaluations` | permit, permit, deny (`r8`) |
| 7 | [`07-batch-deny-on-first-deny.json`](vectors/07-batch-deny-on-first-deny.json) | `/access/v1/evaluations` | permit, deny; third call not evaluated |
| 8 | [`08-discovery.json`](vectors/08-discovery.json) | `GET /.well-known/authzen-configuration` | PDP metadata |

Each file has `id`, `title`, `description`, `method`, `path`, `request` (absent for the GET) and `response`.
The requests are written by hand. The responses are generated:

```bash
python examples/authzen/regenerate.py            # rewrite the responses, the .rego files and input.json
python examples/authzen/regenerate.py --check    # fail if any of them is out of date
pytest tests/test_authzen.py                     # replay every vector: built-in, Rego (opa) and Cedar, direct and HTTP
```

## The policy

The PDP's default policy is [`src/raivana/data/authzen/mcp_policy.txt`](../../src/raivana/data/authzen/mcp_policy.txt),
compiled offline by Raivana's rules engine:

```text
AI agents can read customer records.
AI agents cannot delete anything.
AI agents can fetch web pages.
AI agents can send messages to internal destinations.
AI agents cannot do anything with an invalid delegation.
AI agents cannot send messages to external destinations unless they have human approval.
AI agents cannot send messages to external destinations if the session contains untrusted input and private data.
Deny by default.
```

It compiles to [`mcp-authzen.rego`](mcp-authzen.rego) (Rego v1, clean under `opa check --strict`, `opa fmt` and
`regal lint`). [`mcp-authzen_test.rego`](mcp-authzen_test.rego) has one `opa test` case per call in the vectors, and
[`input.json`](input.json) is the evaluated input of vector 4:

```bash
cd examples/authzen
regal lint . && opa test mcp-authzen.rego mcp-authzen_test.rego && opa eval -f pretty -d mcp-authzen.rego -i input.json data.raivana.mcp_authzen.decision
```

Use your own policy and tool catalog with `--policy policy.txt --catalog catalog.json` (the bundled
[`catalog.json`](../../src/raivana/data/authzen/catalog.json) shows the format).

## How a COAZ-MCP request becomes a policy input

| Request | Becomes | Notes |
|---|---|---|
| `action.name`: `tools/call`, `resources/read`, ... | `environment.mcp_method` | An MCP method switches on the mapping below; any other name is passed through as a plain AuthZEN action. |
| `subject` | the user the agent acts for | `subject.role` is set to `ai_agent` and `kind` to `nhi`; the user's own `role` and `kind` become `user_role` and `user_kind`. |
| `context.agent` or `context.delegation.act.sub` | `subject.agent` | The agent identity. |
| `resource.id` (a tool name) | `action`, `resource.type` | Looked up in the tool catalog: `crm.delete_customer` -> `delete` on `customer_record`. Unknown tools become `call` on `tool` and fall to *deny by default*. |
| `resource.properties.server` | `resource.server` | The MCP server the call goes to. |
| `context.arguments.url` (per catalog) | `resource.destination` | `internal` for the catalog's internal domains, otherwise `external`. |
| `resource.properties.annotations.destructiveHint: true` | `action: delete` | Server annotations can only make a call stricter. |
| `context.delegation` `aud`, `exp` | `environment.delegation` | `valid` only if `exp` is in the future and `aud` includes the server; else `invalid`, with the cause in `delegation_status` (`missing`, `expired`, `audience_mismatch`). |
| `context.session`, earlier batch steps | `environment.private_data`, `environment.untrusted_input` | A permitted call to a tool marked `reads_private` or `ingests_untrusted` taints the rest of the batch. A denied call adds nothing. |
| `context.approval.status: "approved"` | `environment.human_approval` | Set by the gateway after a human approves. Never let the agent supply it. |

The PDP computes `delegation`, `delegation_status`, `private_data`, `untrusted_input`, `human_approval` and
`mcp_method` itself: the same keys in `context` are ignored. Every response includes the input that was evaluated
(`context.evaluated_input`), the rules that decided it (`context.reasons`), and for MCP calls the session's taint
flags after the call (`context.session_after`).

## Hard block or step-up

When a call is denied, the PDP re-evaluates the same input with `human_approval` set. If that would be permitted,
the response says so:

- `context.reason` is `approval_required`, and `context.obligations` holds one object with `type: "arap_step_up"`,
  `required_approval: "human_in_the_loop"`, the `policy_rule_id` that denied it, the rule's text as `reason`, and
  `re_evaluate_with`, the context to send once a human has approved.
- `context.access_request` is a hint for ARAP: a `template` id, `expires_at` (`--approval-ttl`, default 900 s) and
  `display` text for the approver.

Otherwise the denial is a hard block (`reason: "denied_by_policy"` or `"no_matching_permit"`, no obligations), and
asking a human would not help. Vector 6 shows the difference: its third call carries an approval, yet rule `r8`
still denies it, because the session holds both private data and untrusted input.

## Engines

`--engine builtin` (default) uses Raivana's evaluator. `--engine rego` runs `opa eval` on the generated module, and
`--engine cedar` uses `cedarpy` (`pip install "raivana[verify]"`). With Rego or Cedar the built-in evaluator decides
as well, and the call is denied (`reason: "engines_disagree"`) if they differ. An engine error is also a denial.
