<div align="center">

# raivana

**Your AI agent's MCP servers may already add up to an exfiltration chain. Find it in seconds, block it locally.**

Local, offline, zero-API-key, deterministic: raivana reads the MCP configs on your machine and finds servers that,
loaded into one session, give an agent private data + untrusted input + a way out (the lethal trifecta). It then
writes the fail-closed rule that blocks the chain.

<!-- mcp-name: io.github.michaelcgood/raivana -->

[![CI](https://github.com/michaelcgood/raivana/actions/workflows/ci.yml/badge.svg)](https://github.com/michaelcgood/raivana/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![raivana MCP server](https://glama.ai/mcp/servers/michaelcgood/raivana/badges/score.svg)](https://glama.ai/mcp/servers/michaelcgood/raivana)
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-michaelcgood-raivana-53ac4578/badge.svg)](https://www.tensorblock.co/mcp/servers/github-michaelcgood-raivana-53ac4578)


</div>

<p align="center"><img src="https://raw.githubusercontent.com/michaelcgood/raivana/main/docs/assets/raivana-demo.gif" alt="uvx raivana scan finds a trifecta; the exported hook allows, allows, denies" width="860"></p>

```console
$ uvx raivana scan
  RVN-D35E78CE  cross-server lethal trifecta  Claude Code (user-level, every project)
    servers: fetch + filesystem
    P private data    filesystem: read_text_file, read_multiple_files, ...
    U untrusted input fetch: fetch
    E egress          fetch: fetch; filesystem: write_file, edit_file, ...
    fix: raivana hook export --finding RVN-D35E78CE --install --scope user

$ raivana hook simulate --scope user mcp__filesystem__read_text_file mcp__fetch__fetch mcp__fetch__fetch
  1. allowed  mcp__filesystem__read_text_file
  2. allowed  mcp__fetch__fetch
  3. denied   mcp__fetch__fetch  (exit 2)
```

## Quickstart

```bash
uvx raivana scan
```

That is the whole setup: no flags, no API key, no account, no Docker, no proxy. It reads Claude Code (user-level and
per-project), Cursor, VS Code, Claude Desktop, Copilot CLI, Windsurf, Gemini CLI and Codex configs, plus the current directory's
`.mcp.json`. Secrets in those files are redacted and never printed or stored. Nothing leaves your machine.
(Before the first PyPI release: `uvx --from git+https://github.com/michaelcgood/raivana raivana scan`.)

Each finding comes with a plain-English reason and one command to block it:

```bash
raivana hook export --finding RVN-XXXXXXXX --install --scope user   # fail-closed Claude Code PreToolUse hook
raivana doctor --claude-code                                         # does your Claude Code really hard-block it?
raivana scan --export-evidence raivana-evidence                      # hook + Cedar + Rego + OWASP-mapped summary
```

The hook is one standard-library Python file with its decision table compiled in. It denies an egress call once
the session holds private data and untrusted input. It exits 2 on deny and on any internal error, and its settings
entry sets `"onFailure": "block"`, so a timeout or crash blocks the call instead of allowing it. Trust-domain
caveats are written next to it ([source](src/raivana/hooks.py)).

## How it compares

raivana is a wedge, not a platform migration: it finds the composition problem locally and feeds the enforcement
layer you already have (Claude Code hooks, an AuthZEN PDP, OPA, Cedar, a gateway).

| | raivana | `snyk/agent-scan` | `cisco-ai-defense/mcp-scanner` | agentgateway, ToolHive |
|---|---|---|---|---|
| What it is | local CLI: config composition check + policy/hook generator | MCP config, tool and skill scanner | MCP tool/server scanner (YARA, LLM, AI Defense API, behavioral and more) | MCP gateway / proxy (agentgateway); MCP server container runtime and gateway (ToolHive) |
| Needs an account or API key | no | a Snyk API token | none for the YARA analyzer; LLM and API analyzers need keys | no for open-source deployments; you operate it |
| Sends data off the machine | no | tool names, descriptions and skill content go to the Agent Scan API (secrets redacted first) | only with the LLM / API analyzers | no; it sits in the call path |
| Connects to your MCP servers | no, reads config files only | yes, to fetch tool descriptions | yes, or scans pre-generated JSON offline | proxies every call |
| Main question | which servers, *together*, form a lethal trifecta in one session | are the tools, prompts or skills malicious or poisoned | are the tools or server code malicious or unsafe | is this call allowed (agentgateway: RBAC with CEL) |
| Output | findings plus a fail-closed hook, Cedar, Rego and an AuthZEN catalog | findings | findings | enforcement |

The tools are complementary: run a description scanner, then raivana for composition, and enforce the result in
your gateway or client. Other projects are described from their own READMEs as of December 2026. Corrections are
welcome via an issue.

## GitHub Actions (CI & Code Scanning)

Copy into `.github/workflows/raivana.yml`. Every pull request is scanned, findings show up in the repository's
**Security > Code scanning** tab and as annotations on the changed config lines, and a high or critical finding
fails the check:

```yaml
name: Raivana
on: [push, pull_request]
permissions:
  contents: read
  security-events: write # upload the SARIF report to code scanning
jobs:
  raivana:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: michaelcgood/raivana@v0.3.3
```

| Input | Default | |
|---|---|---|
| `path` | `.` | Repository folder or MCP config file. Folders are searched for `.mcp.json`, `.cursor/mcp.json` and `.vscode/mcp.json`. |
| `fail-on` | `high` | Fail the step at this severity or higher: `none` (report only), `low`, `medium`, `high`, `critical`. |
| `sarif-file` | `raivana.sarif` | Where the SARIF 2.1.0 report is written. |
| `upload-sarif` | `true` | Upload to code scanning. Without `security-events: write` (or on pull requests from forks) the action warns and carries on. |
| `version` | the action's release | Raivana version from PyPI, or `latest`. |

Outputs: `findings-count`, `sarif-file` and `trifecta-found` (`true` or `false`).

| Rule | Severity | Finding |
|---|---|---|
| `RVN001` | critical | Lethal trifecta: every server's capabilities come from a capability manifest |
| `RVN002` | high | Likely lethal trifecta: at least one server's capabilities are inferred by heuristic |
| `RVN003` | high | Plaintext secret in an MCP config (location and kind only; the value is never reported) |
| `RVN004` | medium | Remote MCP server over unencrypted `http://` |
| `RVN005` | low | MCP server package without a pinned version |

Any other CI system can run the same scan. Paths limit the scan to the repository (no user-level configs):

```bash
uvx raivana scan . --sarif raivana.sarif --fail-on high
```

## Evidence, not adjectives

- **[Live attack vs guarded](benchmarks/live-guardrail/):** the same exfiltration chain runs against real local
  processes. Unguarded it exfiltrated in 100/100 runs. Guarded, it was blocked in 100/100 runs by
  `raivana serve-authzen` (builtin, Rego and Cedar engines) and by the exported hook. Decision latency p50 is
  0.5 ms (builtin), 0.8 ms (Cedar) and 14 ms (Rego via `opa eval`). Pinned versions and a signed decision log are included.
  Reproduce: `python benchmarks/live-guardrail/run.py`.
- **[MCP top-100 static audit](benchmarks/mcp-top-100/):** the v1 scanner results, kept as published, with
  evidence packets for every flag, a measured-precision script, and a public list of what v1 got wrong
  (`REPORT-v2-DRAFT.md`). The numbers are not human-verified yet, and the report says so.
- **[Capability manifests](src/raivana/data/manifests/):** filesystem, fetch, GitHub, Playwright, Context7,
  PostgreSQL and Slack, described once. The hook, the AuthZEN catalog, and the Cedar and Rego are all generated
  from them.

## Going deeper

The scan is the front door. The same deterministic engine also does the following:

- **Plain-English policy to verified policy-as-code.** `raivana translate -f policy.txt -o out` compiles policy
  sentences to Rego v1, Cedar, XACML 3.0 and NGAC from one intermediate representation. `raivana check` finds
  conflicts and impossible rules. `raivana verify` tests the generated Rego and Cedar against the real OPA and
  Cedar engines. Generated Rego passes `opa check --strict` and `regal lint`.
  [OPA guide](https://michaelcgood.github.io/raivana/opa/).
- **NHI and AI agent access audit.** `raivana scan --mcp|--aws|--github|--okta|--entra`, then
  `raivana audit --inventory nhi_inventory.json`, maps every finding to OWASP NHI Top 10 (2025) and Agentic Top
  10 (2026) and compiles a verified guardrail per high or critical finding. `raivana demo-audit` runs it on a
  fictional fintech ([sample report](https://michaelcgood.github.io/raivana/sample_audit_report.html)).
- **AuthZEN 1.0 decision point for MCP gateways.** `raivana serve-authzen --engine rego|cedar|builtin` serves the
  OpenID AuthZEN Authorization API for MCP tool calls. It keeps no state (the gateway passes session taint in
  `context`), checks delegated tokens and supports ARAP step-up. [Conformance vectors](examples/authzen/),
  [guide](https://michaelcgood.github.io/raivana/authzen/).
- **Runtime guard demo.** `raivana demo-trifecta` runs the same agent with and without the guard.
- **Kong Gateway plugin.** [`integrations/kong-authzen/`](integrations/kong-authzen/) enforces `serve-authzen`
  decisions at Kong: fail-closed, with session taint kept in the gateway.
- **agentgateway.** [`integrations/agentgateway/`](integrations/agentgateway/) wires agentgateway's `extAuthz` to
  `serve-authzen` through a small session-taint process. No agentgateway changes.
- **LiteLLM proxy guardrail.** `pip install "raivana[litellm]"`, then set
  `guardrail: raivana.litellm_guardrail.RaivanaGuardrail` with `mode: post_call` in the proxy config. It refuses a
  model response whose tool call would send data out once the conversation holds private data and untrusted input,
  on chat completions, `/v1/messages` and `/v1/responses`, streamed or not.
- **LangChain agent middleware.** `pip install "raivana[langchain]"`, then
  `create_agent(..., middleware=[RaivanaMiddleware(policy="policy.txt", catalog="catalog.json")])`, or
  `RaivanaMiddleware(endpoint=...)` for a running `serve-authzen`. Before each tool runs it asks the AuthZEN decision
  point, with the session rebuilt from the calls already made, and a refused call never runs. Fail-closed by
  default. [Guide](docs/langchain.md).
- **Dify agent strategy.** The *FunctionCalling with Raivana* strategy in
  [`integrations/dify`](integrations/dify) is Dify's own FunctionCalling loop with one change: each tool call goes to
  a running `serve-authzen` before it runs, and a refused call never runs. Fail-closed by default.
- **Interfaces.** CLI, Python API, REST API and web UI (`raivana serve`), MCP server (`raivana mcp`), and a
  Docker image that runs with `--network none`.

Installation options, engines, accuracy numbers and limitations: **[docs/guide.md](docs/guide.md)**.
Releasing: [docs/releasing.md](docs/releasing.md).

## Contributing

The easiest first PR takes about 5 minutes and needs no Rego or Cedar: add a **server capability manifest** or a
**scanner false-positive regression test**. See [CONTRIBUTING.md](CONTRIBUTING.md) (contributions are accepted
under the [CLA](CLA.md)).

## License, patent and support

Apache License 2.0 ([LICENSE](LICENSE)). Everything above runs locally and is free.

The policy compiler is the reference implementation of **US 10,606,957 B1**, *"Method and system for translating
natural language policy to logical access control policy"*, by its inventors Michael Good and Benjamin
Coffinberger. [PATENTS.md](PATENTS.md) explains how the patent and the Apache-2.0 patent grant interact.
"Raivana" is a trademark of its authors ([TRADEMARKS.md](TRADEMARKS.md)). Commercial NHI and AI agent access audits
are available separately from the inventors' consultancy, [Vector Access Group](https://vectoraccessgroup.com).
