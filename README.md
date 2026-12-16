<div align="center">

# raivana

**Read-only access audits for non-human identities (NHIs) and AI agents, and policy-as-code from plain English.**<br>
Compiles access rules to the engine you use: OPA/Rego, Cedar, XACML or NGAC.

**[Using OPA? Start with the OPA guide.](https://michaelcgood.github.io/raivana/opa/)**

[![CI](https://github.com/michaelcgood/raivana/actions/workflows/ci.yml/badge.svg)](https://github.com/michaelcgood/raivana/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Patent US 10,606,957 B1](https://img.shields.io/badge/patent-US%2010%2C606%2C957%20B1-555.svg)](PATENTS.md)

</div>

A non-human identity is any account or credential used by software instead of a person: a service account, API key,
OAuth app, deploy key, MCP server or AI agent.

Not an LLM guardrail. Raivana compiles policy sentences with a deterministic, offline engine into formal rules. It
checks those rules for conflicts and verifies the generated Rego or Cedar against the real engine. Then it uses
them to audit what your service accounts, API keys and AI agents can actually do, and to block agent tool calls
that would leak data.

[![Sample NHI & AI agent access audit report](docs/assets/sample_audit_report.png)](https://michaelcgood.github.io/raivana/sample_audit_report.html)

<sub>Unedited output of `raivana demo-audit` on a fictional fintech:
[open the full report in your browser](https://michaelcgood.github.io/raivana/sample_audit_report.html) ([PDF](https://michaelcgood.github.io/raivana/sample_audit_report.pdf),
[every file behind it](https://michaelcgood.github.io/raivana/)). 30 identities, 70 findings mapped to OWASP, and 62 high/critical findings, each
blocked by a compiled guardrail that Cedar and OPA both verify.</sub>

## Quickstart: three commands, read-only, no API key

```bash
pip install "raivana[all] @ git+https://github.com/michaelcgood/raivana.git"   # or see docs/guide.md

raivana demo-audit                                  # full audit of a bundled fictional company, opens the report
raivana scan --mcp && raivana audit --inventory nhi_inventory.json   # your own MCP configs, read-only
raivana report --findings audit_findings.json       # executive HTML report (add --pdf audit.pdf)
```

- **Read-only.** Collectors allow only `List*`/`Get*` and HTTP `GET`. Secret values are redacted before anything is
  written, and every output file is re-scanned for credentials before it is saved.
- **Offline.** The audit, the policy compiler, the conflict checker and the guard make no network or LLM calls.
  Claude is optional, needs your own key, and is used only for messy policy prose.
- `raivana scan --all` adds AWS IAM, GitHub, Okta and Entra ID when credentials are present.

## Choose one policy engine

OPA, Cedar, XACML and NGAC are alternative outputs. You need only the one you already run. For an OPA-only workflow, use
the base install, which has no Cedar dependency, and `--target rego`:

```bash
pip install "raivana @ git+https://github.com/michaelcgood/raivana.git"
raivana scan --mcp
raivana audit --inventory nhi_inventory.json --target rego
cd remediation_policy
regal lint *.rego
opa test *.rego
opa eval -f pretty -d nhi-remediation-guardrails.rego -i input.json data.raivana.nhi_remediation_guardrails.reasons
```

The audit writes guardrails when it has high or critical findings. The
[OPA guide](https://michaelcgood.github.io/raivana/opa/) explains the input document, with a diagram and a sample, and
walks through both use cases.

## From a finding to verified policy-as-code

Each high or critical finding gets a plain-English guardrail. Raivana compiles it, checks it for conflicts, and
evaluates a request from that same identity. By default it compares Raivana's own evaluator with both Cedar and OPA:

```text
F-012  github (MCP server)  CRITICAL  NHI2:2025 Secret Leakage  ASI03:2026 Identity and Privilege Abuse
       github token stored in plaintext at env.GITHUB_PERSONAL_ACCESS_TOKEN in ~/src/payments-api/.agent-ide/mcp-config.json
       guardrail g4  "Plaintext-configured AI agents cannot access anything."
       request: github writes to source_code (a grant it holds)
       Raivana PDP: Deny  ·  Cedar: Deny  ·  OPA: Deny   (each names g1, g4, g9, g10, g14)   -> verified
```

```rego
# g4: Plaintext-configured AI agents cannot access anything.
deny contains "g4" if {
	"plaintext" in subject.secret_storage
	"ai_agent" in subject.role
}
```

The same guardrail in Cedar:

```cedar
@id("g4")
forbid (principal, action, resource)
when {
  (principal has secret_storage && principal.secret_storage == "plaintext") &&
  (principal has role && principal.role == "ai_agent")
};
```

`raivana audit` writes the Rego, Cedar and IR for every guardrail to `remediation_policy/`, with a sample `input.json` and
an `opa test` file for the Rego. Generated Rego passes `opa check --strict` and `regal lint`. `raivana check` and
`raivana verify` re-run the proof on those files. The same compiler works on any policy text:
`raivana translate -f policy.txt -o out` produces XACML 3.0, NGAC, Cedar and Rego from one intermediate representation.

## Signature demo: blocking the MCP "lethal trifecta"

```bash
raivana demo-trifecta            # or: python examples/mcp_trifecta_demo/run.py
```

An agent holds **private data** (CRM records), reads **untrusted input** (a web page with a hidden prompt injection)
and has an **over-scoped NHI credential** that can send data anywhere. The same scripted agent runs twice:

| Tool call | Without Raivana | With Raivana |
|---|---|---|
| `crm.query_customers` | runs | allowed (`r1`) |
| `web.fetch` (injected page) | runs | allowed (`r2`) |
| `http.post` to `collector.attacker.example` | **3 customer records exfiltrated** | **denied by `r5`**, logged |
| `slack.post_internal` | runs | allowed (`r3`) |

`r5` is compiled from one sentence: *"AI agents can send messages to external destinations unless the session
contains untrusted input and private data."* Each call is decided by Raivana's decision point and cross-checked
with Cedar and OPA; if they disagree, the call is refused. The same check is available to any agent as the
`check_tool_call` MCP tool (register `raivana mcp` as a stdio server in your MCP client). Details:
[examples/mcp_trifecta_demo/](examples/mcp_trifecta_demo/), or read the
[full transcript, guard log and compiled policy](https://michaelcgood.github.io/raivana/#mcp-lethal-trifecta-blocked) online.

## AuthZEN 1.0 decision point for MCP gateways

```bash
raivana serve-authzen --engine rego --port 8080
curl -s http://127.0.0.1:8080/.well-known/authzen-configuration
```

`raivana serve-authzen` is an [OpenID AuthZEN Authorization API 1.0](https://openid.net/specs/authorization-api-1_0.html)
policy decision point for MCP tool calls and resource reads (the COAZ-MCP binding). It serves
`/.well-known/authzen-configuration`, `/access/v1/evaluation` and `/access/v1/evaluations`, with the
`execute_all`, `deny_on_first_deny` and `permit_on_first_permit` batch semantics.

- A batch is one agent session. A lethal trifecta spread over several calls (read private data, ingest untrusted
  input, send data out) is denied even when each call looks fine on its own.
- Delegated tokens are checked: an expired token, or one whose `aud` does not name the MCP server, is denied.
- When human approval would lift a denial, the response carries an `arap_step_up` obligation and an ARAP
  `access_request` hint, so the gateway can hold the call for a human. Other denials are hard blocks.
- Decisions come from compiled Rego v1 (`opa eval`), Cedar or the built-in evaluator. No LLM is in the decision path.

Eight conformance vectors, tested against all three engines: [examples/authzen/](examples/authzen/). Guide with
copy-paste `curl` commands: [michaelcgood.github.io/raivana/authzen/](https://michaelcgood.github.io/raivana/authzen/).

## OWASP NHI & Agentic Top 10 coverage

Every finding in the JSON output and the report carries its OWASP IDs, and the report includes a coverage table.

| Framework | Checked by `raivana audit` | Enforced at runtime by the guard | Not checked automatically |
|---|---|---|---|
| [OWASP Non-Human Identities Top 10 (2025)](https://owasp.org/www-project-non-human-identities-top-10/) | NHI1 Improper Offboarding, NHI2 Secret Leakage, NHI3 Vulnerable Third-Party NHI, NHI5 Overprivileged NHI, NHI7 Long-Lived Secrets | | NHI4, NHI6, NHI8, NHI9, NHI10 |
| [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | ASI02 Tool Misuse and Exploitation, ASI03 Identity and Privilege Abuse, ASI04 Agentic Supply Chain Vulnerabilities, ASI05 Unexpected Code Execution (RCE) | ASI01 Agent Goal Hijack (egress after untrusted input), ASI02 | ASI06 to ASI10 |

The mapping is a fixed table in [`src/raivana/nhi/frameworks.py`](src/raivana/nhi/frameworks.py). Only IDs that an
automated check actually tests are claimed.

## What else is in the box

- **Policy translation:** `raivana translate`, `check` (conflicts, redundant and impossible rules, each with a
  request that triggers it), `verify` (differential testing against Cedar and OPA), and `report` for a
  client-ready policy audit.
- **Interfaces:** CLI, Python API, REST API and web UI (`raivana serve`), MCP server (`raivana mcp`), AuthZEN 1.0 PDP (`raivana serve-authzen`), and a Docker
  image that runs with `--network none`.
- **Reports:** self-contained HTML, Markdown and PDF. `--no-branding` removes all vendor branding.

Installation, Docker, engines, accuracy numbers and honest limitations: **[docs/guide.md](docs/guide.md)**.

## Patent, license and commercial support

Raivana is the reference implementation of **US 10,606,957 B1**, *"Method and system for translating natural
language policy to logical access control policy"*, by its inventors Michael Good and Benjamin Coffinberger. See
[PATENTS.md](PATENTS.md) for how the patent and the Apache-2.0 patent grant interact.

Raivana is free and open source under the [Apache License 2.0](LICENSE), and everything above runs locally.
Separately, [Vector Access Group](https://vectoraccessgroup.com), the inventors' consultancy, offers commercial
NHI and AI agent access audits, Cedar/OPA rollouts and remediation sprints. "Raivana" is a trademark of its
authors; see [TRADEMARKS.md](TRADEMARKS.md).
