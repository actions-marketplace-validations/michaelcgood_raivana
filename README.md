<div align="center">

# raivana

Finds combinations of MCP servers that let an AI agent leak private data, and generates a rule to block them.

<!-- mcp-name: io.github.michaelcgood/raivana -->

[![CI](https://github.com/michaelcgood/raivana/actions/workflows/ci.yml/badge.svg)](https://github.com/michaelcgood/raivana/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)

</div>

<p align="center"><img src="https://raw.githubusercontent.com/michaelcgood/raivana/main/docs/assets/raivana-demo.gif" alt="uvx raivana scan finds a trifecta; the exported hook allows, allows, denies" width="860"></p>

An agent that can read private data, take in untrusted content and send data out can be talked into leaking
that data. Simon Willison calls this the
[lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/). Usually no single MCP server gives
an agent all three. The problem comes from the combination, for example `filesystem` plus `fetch` in the same
session.

`raivana scan` reads the MCP config files on your machine, works out which servers share a session, and reports
the combinations that cover all three. For each one it can generate a Claude Code hook, or Cedar and Rego
policies, that block the outbound call once the session has touched both private data and untrusted input.

It only reads config files. It doesn't connect to your MCP servers, call an LLM or need an API key.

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

The scan reads configs for Claude Code (user-level and per project), Cursor, VS Code, Claude Desktop, Copilot CLI
and Windsurf, plus `.mcp.json` in the current directory. Secrets in those files are redacted. They're never printed
or stored.

Each finding comes with the command that blocks it:

```bash
raivana hook export --finding RVN-XXXXXXXX --install --scope user   # install a Claude Code PreToolUse hook
raivana doctor --claude-code                                         # check that Claude Code will actually block
raivana scan --export-evidence raivana-evidence                      # hook, Cedar, Rego and an OWASP-mapped summary
```

The exported hook is a single Python file that uses only the standard library, with the decision table built in.
It denies an outbound call once the session has read private data and taken in untrusted input. It exits with
code 2 on a deny and on any internal error, and its settings entry sets `"onFailure": "block"`, so a crash or
timeout blocks the call rather than allowing it. What the hook can't protect against is described in
[its source](src/raivana/hooks.py).

### Claude Code plugin

To skip the scan-and-export step, install the plugin. It recognizes servers that have a bundled capability
manifest on its own, wherever they are configured, and applies the same fail-closed rule to every MCP tool call:

```text
/plugin install raivana --marketplace michaelcgood/raivana
```

`raivana hook sync` extends it to every other server the scan can classify. Organizations can force-enable it
through managed settings, and it keeps running under `allowManagedHooksOnly`. See
[the plugin's README](integrations/claude-code/README.md).

## Compared with other tools

raivana finds the problem and writes rules. Apart from the Claude Code hook, enforcement is left to something you
already run: an AuthZEN decision point, OPA, Cedar or a gateway.

| | raivana | `snyk/agent-scan` | `cisco-ai-defense/mcp-scanner` | agentgateway, ToolHive |
|---|---|---|---|---|
| What it is | CLI that checks how configured servers combine, and generates policies and hooks | Scanner for MCP configs, tools and skills | Scanner for MCP tools and servers (YARA, LLM, AI Defense API, behavioral and more) | MCP gateway / proxy (agentgateway); MCP server container runtime and gateway (ToolHive) |
| Account or API key | No | Snyk API token | None for the YARA analyzer; the LLM and API analyzers need keys | No for open-source deployments; you run it |
| Sends data off the machine | No | Tool names, descriptions and skill content go to the Agent Scan API, after secrets are redacted | Only with the LLM or API analyzers | No; it sits in the call path |
| Connects to your MCP servers | No, reads config files only | Yes, to fetch tool descriptions | Yes, or scans pre-generated JSON offline | Proxies every call |
| Question it answers | Which servers together form a lethal trifecta in one session | Are the tools, prompts or skills malicious or poisoned | Are the tools or server code malicious or unsafe | Is this call allowed (agentgateway: RBAC with CEL) |
| Output | Findings, plus a hook, Cedar, Rego and an AuthZEN catalog | Findings | Findings | Enforcement |

These tools can be used together: a description scanner looks for poisoned tools, raivana looks at how servers
combine, and your gateway or client enforces the result. The other projects are described from their READMEs as
of December 2026. If something here is wrong, please open an issue.

## GitHub Action

Add this as `.github/workflows/raivana.yml`. It scans every pull request and shows findings in **Security > Code
scanning** and as annotations on the changed config lines. A high or critical finding fails the check.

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
| `upload-sarif` | `true` | Upload to code scanning. Without `security-events: write` (or on pull requests from forks) the action prints a warning and continues. |
| `version` | the action's release | Raivana version from PyPI, or `latest`. |

Outputs: `findings-count`, `sarif-file` and `trifecta-found` (`true` or `false`).

| Rule | Severity | Finding |
|---|---|---|
| `RVN001` | critical | Lethal trifecta, with every server's capabilities taken from a capability manifest |
| `RVN002` | high | Likely lethal trifecta, with at least one server's capabilities inferred by heuristic |
| `RVN003` | high | Plaintext secret in an MCP config (only the location and kind are reported, never the value) |
| `RVN004` | medium | Remote MCP server over unencrypted `http://` |
| `RVN005` | low | MCP server package without a pinned version |

On other CI systems, run the scan directly. Passing a path limits it to the repository and skips user-level configs:

```bash
uvx raivana scan . --sarif raivana.sarif --fail-on high
```

## Benchmarks

- **[Live attack, with and without the guard](benchmarks/live-guardrail/).** The same exfiltration chain runs
  against real local processes. Without a guard it leaked data in 100 of 100 runs. It was blocked in 100 of 100
  runs by `raivana serve-authzen` (builtin, Rego and Cedar engines) and by the exported hook. Median decision
  latency was 0.5 ms (builtin), 0.8 ms (Cedar) and 14 ms (Rego via `opa eval`). Versions are pinned and the
  decision log is signed. To reproduce: `python benchmarks/live-guardrail/run.py`.
- **[Static audit of the top 100 MCP servers](benchmarks/mcp-top-100/).** Results from the first version of the
  scanner, left as published, with the evidence for every flag, a script that measures precision, and a list of
  what that version got wrong (`REPORT-v2-DRAFT.md`). The numbers haven't been checked by hand yet.
- **[Capability manifests](src/raivana/data/manifests/)** for filesystem, fetch, GitHub, Playwright, Context7,
  PostgreSQL and Slack. The hook, the AuthZEN catalog and the Cedar and Rego policies are all generated from them.

## Other features

The scanner is built on the same policy engine as these:

- **Plain-English policy to Rego, Cedar, XACML and NGAC.** `raivana translate -f policy.txt -o out` compiles
  policy sentences to Rego v1, Cedar, XACML 3.0 and NGAC through one intermediate representation. `raivana check`
  finds conflicting and impossible rules. `raivana verify` runs the generated Rego and Cedar in the real OPA and
  Cedar engines and compares the results. Generated Rego passes `opa check --strict` and `regal lint`. See the
  [OPA guide](https://michaelcgood.github.io/raivana/opa/).
- **Access audit for non-human identities and AI agents.** `raivana scan --mcp|--aws|--github|--okta|--entra`,
  then `raivana audit --inventory nhi_inventory.json`, maps findings to the OWASP NHI Top 10 (2025) and Agentic
  Top 10 (2026) and writes a tested policy for each high or critical finding. `raivana demo-audit` runs it against
  a made-up fintech company ([sample report](https://michaelcgood.github.io/raivana/sample_audit_report.html)).
- **AuthZEN 1.0 decision point for MCP gateways.** `raivana serve-authzen --engine rego|cedar|builtin` implements
  the OpenID AuthZEN Authorization API for MCP tool calls. It's stateless (the gateway passes session state in
  `context`), checks delegated tokens and supports ARAP step-up.
  [Conformance vectors](examples/authzen/), [guide](https://michaelcgood.github.io/raivana/authzen/).
- **Guard demo.** `raivana demo-trifecta` runs the same agent with and without the guard.
- **Kong Gateway plugin.** [`integrations/kong-authzen/`](integrations/kong-authzen/) enforces `serve-authzen`
  decisions in Kong, keeps session state in the gateway, and blocks calls if the decision point can't be reached.
- **LiteLLM proxy guardrail.** `pip install "raivana[litellm]"`, then set
  `guardrail: raivana.litellm_guardrail.RaivanaGuardrail` with `mode: post_call` in the proxy config. It rejects a
  model response whose tool call would send data out after the conversation has seen private data and untrusted
  input. It works on chat completions, `/v1/messages` and `/v1/responses`, streamed or not.
- **LangChain agent middleware.** `pip install "raivana[langchain]"`, then
  `create_agent(..., middleware=[RaivanaMiddleware(policy="policy.txt", catalog="catalog.json")])`, or
  `RaivanaMiddleware(endpoint=...)` to use a running `serve-authzen`. Before each tool runs, it rebuilds the
  session from earlier calls and asks the decision point. A denied call doesn't run, and errors deny by default.
  [Guide](docs/langchain.md).
- **Dify agent strategy.** *FunctionCalling with Raivana* in [`integrations/dify`](integrations/dify) is Dify's
  FunctionCalling loop with one change: each tool call is checked by a running `serve-authzen` first. A denied
  call doesn't run, and errors deny by default.
- **Other ways to run it.** CLI, Python API, REST API and web UI (`raivana serve`), MCP server (`raivana mcp`),
  and a Docker image that runs with `--network none`.

Installation options, engines, accuracy numbers and limitations are in [docs/guide.md](docs/guide.md). The release
process is in [docs/releasing.md](docs/releasing.md).

## Contributing

Good first contributions don't need any Rego or Cedar: add a capability manifest for an MCP server, or a
regression test for a scanner false positive. See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions are accepted
under the [CLA](CLA.md).

## License and patent

Apache License 2.0 ([LICENSE](LICENSE)).

The policy compiler implements US patent 10,606,957 B1, *"Method and system for translating natural language
policy to logical access control policy"*, by Michael Good and Benjamin Coffinberger. [PATENTS.md](PATENTS.md)
explains how the patent and the Apache-2.0 patent grant interact. "Raivana" is a trademark of its authors
([TRADEMARKS.md](TRADEMARKS.md)). Paid NHI and AI agent access audits are available from the inventors'
consultancy, [Vector Access Group](https://vectoraccessgroup.com).
