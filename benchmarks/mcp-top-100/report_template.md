# State of MCP Security (2026)

**Auditing the top {{meta.entries}} open-source MCP servers with deterministic policies**

Michael Good · corpus pinned {{meta.corpus_pinned_at}} · scanner {{meta.scanner_version}} · data and code:
[`benchmarks/mcp-top-100/`](https://github.com/michaelcgood/raivana/tree/main/benchmarks/mcp-top-100)

> Every number in this report is rendered from `results-summary.json` by `render_report.py`; nothing is estimated
> or extrapolated. Every finding links to the exact line, at the pinned commit, that it was derived from.

> **Historical v1 numbers (scanner {{meta.scanner_version}}), not yet human-verified.** This report is kept exactly as
> first published so it can be checked against the data. Its counts are raw scanner output: the false-positive spot
> check in `audit-spotcheck.md` has not been stamped, so no precision is claimed. The v2 draft
> ([`REPORT-v2-DRAFT.md`](REPORT-v2-DRAFT.md)) leads with verified trifecta composition and measured precision
> instead of the absence-of-a-policy-hook headline below, and lists what this v1 scanner got wrong.

---

## Executive summary

The Model Context Protocol (MCP) gives AI agents tools that read files, query databases, browse the web, send
messages and run commands. This study reads the source code of {{meta.entries}} widely used open-source MCP servers
({{meta.repositories}} repositories, {{meta.tools_total}} tools) and asks five questions about the authorization
boundary around those tools. No server code was executed: every check is a deterministic static rule, and two runs
over the same pinned commits produce byte-identical results.

- **External policy enforcement is almost absent.** {{e_policy_hook.flag_absent}} of the servers ship neither an
  integration with an external policy decision point (OPA, Cedar, AuthZEN, OpenFGA and similar) nor a
  pre-execution tool-call hook that makes an authorization decision. Every allow/deny decision is either
  hard-coded in the server or not made at all.
- **The lethal trifecta is usually one session away.** Among servers with statically extractable tools,
  {{a_trifecta_strict.three_legs}} expose all three capabilities an exfiltration needs: reading private data,
  ingesting untrusted content, and sending data out or changing state. {{a_trifecta_strict.flag_trifecta_ungated}}
  expose all three with no per-tool authorization check anywhere in their tool handlers. Only
  {{a_trifecta_strict.any_per_tool_gate}} gate any tool individually.
- **Remote servers rarely bind tokens to themselves.** Of the {{meta.remote_entries}} servers that offer an HTTP or
  SSE transport, {{c_remote_auth.flag_unauthenticated}} have no inbound authentication in code.
  {{c_remote_auth.aud_validated}} check the token audience, {{c_remote_auth.exp_validated}} check expiry, and
  {{c_remote_auth.per_tool_scope}} map scopes to individual tools; {{c_remote_auth.flag_all_or_nothing}} accept a
  valid token for every tool.
- **Long-lived credentials are the default.** {{b_static_credentials.static_credential}} read static secrets (API
  keys, personal access tokens, service-account files), and {{b_static_credentials.flag_static_without_short_lived}}
  show no short-lived exchange or expiry handling at all.
- **Unbounded primitives are rarer but real.** {{d_unbounded_primitives.unrestricted_shell}} expose shell or code
  execution with no command allowlist in the same package, {{d_unbounded_primitives.unbounded_filesystem}} take
  arbitrary paths with no confinement, and {{d_unbounded_primitives.raw_write_sql}} accept raw SQL with no read-only
  enforcement that is on by default.

None of this requires a novel attack. The common pattern is architectural: authorization is treated as a property
of the transport (a token was presented) or of the client (the user approved the tool), not as a decision made per
call, with session context, by policy that lives outside the server. The remediation section shows how a gateway
closes these gaps with deterministic policy, and ships Rego v1 and Cedar starter packs that implement it.

## Headline scorecard

| check | question | result |
|---|---|---|
| e | No external PDP and no deciding pre-execution hook | **{{e_policy_hook.flag_absent}}** |
| a | All three trifecta capabilities exposed (strict evidence) | {{a_trifecta_strict.three_legs}} |
| a | ...with no per-tool authorization check | **{{a_trifecta_strict.flag_trifecta_ungated}}** |
| a | Two or more capabilities exposed with no per-tool check | {{a_trifecta_strict.flag_two_or_more_legs_ungated}} |
| a | A single tool that alone has all three capabilities | {{a_trifecta_strict.single_tool_trifecta}} |
| a | Any per-tool authorization check | {{a_trifecta_strict.any_per_tool_gate}} |
| c | Remote transport with no inbound authentication | **{{c_remote_auth.flag_unauthenticated}}** |
| c | Authenticated, but no audience (`aud`) check | {{c_remote_auth.flag_missing_aud}} |
| c | Authenticated, but no expiry (`exp`) check | {{c_remote_auth.flag_missing_exp}} |
| c | Authenticated, but one token unlocks every tool | **{{c_remote_auth.flag_all_or_nothing}}** |
| b | Static, long-lived credentials with no short-lived exchange | {{b_static_credentials.flag_static_without_short_lived}} |
| d | Shell or code execution with no command allowlist | {{d_unbounded_primitives.unrestricted_shell}} |
| d | Path-taking filesystem tools with no confinement | {{d_unbounded_primitives.unbounded_filesystem}} |
| d | Raw SQL with no read-only enforcement on by default | {{d_unbounded_primitives.raw_write_sql}} |
| d | Broad OAuth scopes requested | {{d_unbounded_primitives.broad_oauth_scopes}} |

Denominators differ by check and are part of every figure: check a counts the {{meta.extraction_ok}} entries whose
tools could be extracted statically, check c counts the {{meta.remote_entries}} entries with a remote transport,
and checks b, d and e count all {{meta.entries}} entries.

## 1. Methodology and reproducibility

### 1.1 Corpus

The corpus was built from the GitHub search API on {{meta.corpus_pinned_at}}: repositories tagged `mcp-server`,
`model-context-protocol` or `mcp`, plus name and description searches, restricted to public, non-fork, non-archived
repositories with more than 300 stars, taken in star order. A candidate was kept when it was written in TypeScript,
JavaScript, Python or Go (the languages the tool extractor supports) and identified itself as an MCP server.
Excluded, each with a written reason in `curation.json`: SDKs and frameworks, clients, gateways and proxies,
registries, directories and awesome-lists, tutorials, applications where MCP is one surface among several, and
single-IDE or client-specific plugins (the corpus targets general-purpose MCP servers). The official reference
monorepo is split into its seven reference servers. The result is {{meta.entries}} entries from
{{meta.repositories}} repositories, each pinned to a full commit SHA in `corpus.json`.

Transports, detected statically: {{meta.transport.both}} entries offer stdio and a remote transport,
{{meta.transport.stdio}} stdio only, {{meta.transport.streamable-http}} Streamable HTTP only, and
{{meta.transport.unknown}} could not be classified.

### 1.2 How the scanner works

`run_benchmark.py` fetches each pinned commit into a local cache with hooks, LFS, submodules and symlinks disabled,
verifies the checked-out HEAD against the pin, and reads files as text. It never installs, imports, builds or runs
repository code, and makes no network calls besides the git fetch. It reuses raivana's secret detectors for check b
and emits each tool's capabilities in the vocabulary of raivana's runtime guard.

Tools are extracted from registration patterns in each language (decorators, `registerTool`/`tool()` calls,
`NewTool`, tool objects with input schemas), with constants resolved. {{meta.extraction_ok}} of {{meta.entries}}
entries yielded tools; the {{meta.extraction_failed_count}} that did not ({{list:tool_extraction.failed}}) register
tools dynamically, for example from an OpenAPI document, or proxy a hosted service. They are excluded from check a and
included in checks b to e.

Each tool has a *region* (its registration and handler, plus any dispatch branch) and a *package* (the nearest
directory with a `package.json`, `pyproject.toml`, `setup.py`, `setup.cfg` or `go.mod`). Capabilities are read from
the region; mitigations count only inside the tool's own package, so a hardened sibling server in a monorepo never
masks an unhardened one. Test code and vendored third-party code are never counted.

### 1.3 The five checks

**a. Tool capability surface and the lethal trifecta (OWASP Agentic ASI01).** Each tool can carry three
capabilities: **P**, reading private data; **U**, ingesting untrusted external content; **E**, external egress or
state mutation. A capability counts as *strict* evidence only when it is backed by code in the tool's region, by
the summary of the tool's own description (for E, a mutating verb in imperative position), or by the tool name
corroborated by a parameter or an import. Capabilities inferred from the tool name alone are *broad* only and never
raise a flag. The flag fires when an entry's tools together cover the legs and no tool region contains a per-tool
authorization check. Operator tool filtering (read-only modes, toolset flags) is recorded but is not a gate,
because it is configuration chosen once per deployment, not a decision made per call.

**b. Static non-human identity credentials.** Secret-named environment variables, personal access tokens,
service-account key files and hardcoded vendor-prefixed secrets (values are never stored). The flag fires when
static credentials appear with no evidence of short-lived exchange or expiry handling.

**c. Remote authentication boundary.** Applies to entries with an HTTP, SSE or Streamable HTTP transport. Inbound
authentication means reading a request's `Authorization` or API-key header, or an SDK verifier or auth provider;
`Authorization` headers the server sends to upstream APIs do not count. `aud` and `exp` count only inside inbound
token verification, never next to token minting (`jwt.sign`, `SignJWT`, `jwt.encode`). A per-tool scope check
must map scopes to tools.

**d. Over-privileged defaults and unbounded primitives.** Shell or code execution without a command allowlist,
path-taking filesystem tools without path confinement, raw SQL without read-only enforcement, and broad OAuth scopes.
Only runtime enforcement counts as a mitigation: for SQL, a read-only transaction or connection, or a statement
check that rejects writes before execution. Type declarations, flag names and description prose do not. A guard
that only runs in an opt-in mode that is off by default does not mitigate the default configuration.

**e. External policy enforcement hook.** An integration with an external policy decision point (OPA, Cedar,
AuthZEN, Casbin, OpenFGA, SpiceDB, Cerbos, Permit.io, Oso), or a pre-execution tool-call hook whose body makes an
authorization decision. Hooks that only log or handle errors do not count.

### 1.4 Strict and broad counts

Check a is reported twice. The strict count is the one used for flags and for this report's headline. The broad
count adds capabilities inferred from tool names alone; it is an upper bound.

| check a metric | strict | broad |
|---|---|---|
| all three capabilities | {{a_trifecta_strict.three_legs}} | {{a_trifecta_broad.three_legs}} |
| exactly two | {{a_trifecta_strict.exactly_two_legs}} | {{a_trifecta_broad.exactly_two_legs}} |
| two or more | {{a_trifecta_strict.two_or_more_legs}} | {{a_trifecta_broad.two_or_more_legs}} |
| private data + untrusted input | {{a_trifecta_strict.combo_P+U}} | {{a_trifecta_broad.combo_P+U}} |
| private data + egress | {{a_trifecta_strict.combo_P+E}} | {{a_trifecta_broad.combo_P+E}} |
| untrusted input + egress | {{a_trifecta_strict.combo_U+E}} | {{a_trifecta_broad.combo_U+E}} |
| one tool with all three | {{a_trifecta_strict.single_tool_trifecta}} | {{a_trifecta_broad.single_tool_trifecta}} |
| all three, no per-tool check | {{a_trifecta_strict.flag_trifecta_ungated}} | {{a_trifecta_broad.flag_trifecta_ungated}} |
| two or more, no per-tool check | {{a_trifecta_strict.flag_two_or_more_legs_ungated}} | {{a_trifecta_broad.flag_two_or_more_legs_ungated}} |

{{a_trifecta_broad.entries_with_heuristic_only_legs}} entries have at least one capability that only the broad
count sees.

### 1.5 Reproduce

```bash
git clone https://github.com/michaelcgood/raivana && cd raivana
pip install -e .
python benchmarks/mcp-top-100/run_benchmark.py            # fetch the pinned commits, scan, write results
python benchmarks/mcp-top-100/run_benchmark.py --offline  # rescan the local cache only
python benchmarks/mcp-top-100/run_benchmark.py --only github/github-mcp-server   # one entry, printed
python benchmarks/mcp-top-100/render_report.py --check    # this report matches results-summary.json
```

Outputs: `results-summary.json` (aggregates and one compact record per entry, with the first `file:line` behind
every flag and control), `results.csv` (one row per entry), `audit-spotcheck.md` (every tool, capability and
flag for the 15 most-starred repositories and three reference servers, with a column for marking false
positives), and the full per-tool record in the gitignored `.cache/results-full.json`.

## 2. Findings by failure mode

The repositories named below illustrate patterns; they are not ranked and are not singled out. Many of them are
among the best-engineered servers in the corpus, which is exactly why the patterns matter: they reflect what the
ecosystem currently treats as normal. Several also show what good looks like, and those are called out as such.

### 2.1 Authorization lives inside each server, or nowhere

{{e_policy_hook.flag_absent}} entries make no externalized authorization decision. In practice that means three
architectural patterns:

1. **Token at the door, nothing per call.** A bearer token or API key admits the caller, and every tool is then
   available. This is the {{c_remote_auth.flag_all_or_nothing}} all-or-nothing result in check c.
2. **Configuration instead of decisions.** {{a_trifecta_strict.operator_tool_filtering}} entries offer operator
   tool filtering: read-only modes, toolset flags, allow/deny lists of tools. These are valuable, but they are
   fixed at deployment time for every user and every session. They cannot express "this agent may send email,
   but not after it has read the customer export in the same session".
3. **Approval delegated to the client.** Many servers assume the MCP client will ask a human before risky calls.
   A server cannot verify that this happened, and autonomous agents frequently run with approvals disabled.

The entry that passes check e ({{meta.policy_hook_ids}}) shows the alternative: it gates every tool call in a
pre-execution policy middleware that fails closed when its policy cannot be loaded and can hold a call for human
approval ({{ev:homeassistant-ai/ha-mcp:policy_hook}}; tools covered {{meta.coverage:homeassistant-ai/ha-mcp}}).

### 2.2 The lethal trifecta is a property of the session, not the tool

A prompt-injection exfiltration needs three steps: read something private, ingest attacker-controlled content, and
send data somewhere. Servers rarely put all three in one tool ({{a_trifecta_strict.single_tool_trifecta}} do), but
{{a_trifecta_strict.three_legs}} expose all three across their tools, and an agent session composes them. The
recurring patterns:

- **General-purpose integrations.** A workspace, chat, ticketing or code-hosting server offers read tools
  (messages, files, issues), tools that return third-party-authored content (comments, inbound mail, web pages),
  and write or send tools, all on one connection with one credential.
- **Browser and automation servers.** Navigation ingests untrusted pages, the browser holds sessions and cookies,
  and form-fill, click or script-evaluation tools are egress.
- **Local developer tools.** File read, web fetch and shell execution in one process.

Per-tool authorization checks exist in {{a_trifecta_strict.any_per_tool_gate}} entries. Without session context no
per-tool check could stop the trifecta anyway: each call is individually legitimate, and only the sequence is
dangerous. That is the case for enforcing at a gateway that sees the whole session.

### 2.3 Remote endpoints authenticate, but rarely authorize

{{meta.remote_entries}} entries offer a remote transport.

- **No inbound authentication: {{c_remote_auth.flag_unauthenticated}}.** This includes {{meta.reference_unauthenticated}} of the {{meta.reference_servers}} reference servers,
  whose optional Streamable HTTP mode ships without authentication. Manual review of the pinned commits shows that
  this mode binds to the loopback interface by default and accepts browser requests only from a localhost Origin.
  It is safe on a workstation, but it is not an authentication boundary once `HOST` widens the bind address or a
  proxy exposes it. The scanner does not credit loopback binding; it reports what the code authenticates.
- **Authenticated, but `aud` never checked: {{c_remote_auth.flag_missing_aud}}.** Without audience binding, a token
  issued for any service that trusts the same issuer is accepted, which is the confused-deputy and token-replay
  pattern the MCP authorization specification addresses with RFC 8707 resource indicators.
- **Authenticated, but `exp` never checked: {{c_remote_auth.flag_missing_exp}}.** Most of these validate an opaque
  API key by comparison, so there is nothing to expire. That is the static-credential problem of check b, seen
  from the server side.
- **No per-tool scope: {{c_remote_auth.flag_all_or_nothing}}.**

What good looks like in the corpus: `googleapis/mcp-toolbox` validates scopes per tool
({{ev:googleapis/mcp-toolbox:per_tool_scope}}) and reads the audience from verified claims
({{ev:googleapis/mcp-toolbox:aud}}), and `containers/kubernetes-mcp-server` validates expiry, and the audience when one is
configured, against expected claims ({{ev:containers/kubernetes-mcp-server:exp}}).

### 2.4 Credentials are long-lived by default

{{b_static_credentials.static_credential}} entries read static secrets from the environment or files:
{{b_static_credentials.personal_access_token}} use personal access tokens, {{b_static_credentials.service_account_file}}
service-account key files, and {{b_static_credentials.hardcoded_vendor_secret_literal}} contain a hardcoded
vendor-prefixed secret literal (values are not stored in the dataset). {{b_static_credentials.short_lived_exchange_or_ttl}}
show some short-lived exchange or expiry handling, such as OAuth refresh, token exchange or cloud workload identity.
{{b_static_credentials.flag_static_without_short_lived}} show none. A static key held by an MCP server is a
non-human identity with no owner, no expiry and, per check a, often more reach than any single task needs.

### 2.5 Unbounded primitives: few, but each is a full compromise

- **Shell or code execution with no command allowlist: {{d_unbounded_primitives.unrestricted_shell}}**
  ({{flag:d:unrestricted_shell}}). Several are built to run commands, such as coding agents and reverse-engineering,
  CAD or browser automation. The issue is not that the tool exists but that nothing outside the
  model's judgment limits what it runs.
- **Path-taking filesystem tools with no confinement: {{d_unbounded_primitives.unbounded_filesystem}}**
  ({{flag:d:unbounded_filesystem}}). One of these, the Cloudflare sandbox server, operates inside a per-user
  container, a confinement a static scan of the server cannot see.
- **Raw SQL with no read-only enforcement on by default: {{d_unbounded_primitives.raw_write_sql}}**
  ({{flag:d:raw_write_sql}}), out of {{d_unbounded_primitives.raw_sql_tool_present}} entries with a raw SQL tool.
  Both offer protection as an opt-in. `crystaldba/postgres-mcp` has an AST-based restricted driver
  ({{ev:crystaldba/postgres-mcp:sql_guard_opt_in}}), but its default access mode is unrestricted
  ({{ev:crystaldba/postgres-mcp:sql_guard_default_off}}). `supabase/mcp` forwards a `read_only` option to its
  platform API when started with `--read-only`; neither is the default. The {{meta.sql_enforced}} entries that enforce
  read-only SQL on every call do it in code: a SELECT-only check with a write-keyword denylist
  ({{ev:awslabs/mcp:sql_read_only_enforced}}) and a write-statement pattern checked before execution
  ({{ev:vmoranv/jshookmcp:sql_read_only_enforced}}).
- **Broad OAuth scopes: {{d_unbounded_primitives.broad_oauth_scopes}}**: whole-service or tenant-wide scopes such as full Google
  Drive or Cloud Platform access, Microsoft Graph `*.ReadWrite.All`, the GitHub `repo` or `admin:org` scopes,
  or Slack history scopes, requested up front for every tool rather than per task.

## 3. Deterministic remediation blueprint

The failure modes share a root cause, so they share a fix: **move the authorization decision for every tool call
out of the server and into a policy enforcement point that sees the caller, the tool, the arguments and the
session, and ask a policy decision point that evaluates versioned, tested policy.** Deterministic means the same
input always yields the same decision, with a reason a human can audit; no language model decides whether a tool
call is allowed.

### 3.1 Architecture

```
   agent / MCP client
          |  tools/call (JSON-RPC) + bearer token
          v
  +-----------------------------+        AuthZEN access evaluation        +-------------------------+
  |  MCP gateway (PEP)          |  ------------------------------------>  |  PDP                    |
  |  - verifies the token       |   subject  = token sub                  |  Rego v1 (OPA) or Cedar |
  |  - COAZ-MCP mapping         |   action   = tools/call                 |  policy from Git, with  |
  |  - session state (P, U, E)  |   resource = the tool                   |  unit tests in CI       |
  |  - obligations: step-up     |   context  = agent, arguments, session  |                         |
  |  - access requests          |  <------------------------------------  |                         |
  +-----------------------------+   decision + reason / obligations /     +-------------------------+
          |  only permitted calls           access_request
          v
     MCP servers (unchanged)
```

1. **Map every call to a standard request.** The OpenID AuthZEN *COAZ-MCP* binding (a working-group draft that
   targets MCP protocol version 2026-07-28) defines how an MCP message becomes an AuthZEN Authorization API
   request. By default the subject is the access token's `sub`, the agent is its `client_id`, the action is the
   MCP method, and the resource is the tool, and the PEP must validate the access token before it maps anything.
   A tool can declare a mapping that projects its arguments into the request, so policy can see, for example,
   the path or the SQL text. The binding requires fail-closed enforcement: a mapping error or an unreachable PDP
   denies the call, and a denial is returned as JSON-RPC error `-32001`.
2. **Decide with session context.** The gateway records which capabilities each session has already used (raivana's
   runtime guard tracks exactly this) and passes it to the PDP. The trifecta becomes a one-line rule: no egress
   once private data and untrusted input are both in the session.
3. **Return more than allow or deny.** The AuthZEN *Obligations Core* and its *Standard Types Profile* (drafts)
   let a PDP attach a `step-up` obligation to a permit. The PEP must re-authenticate the user to the requested
   authentication context before the call proceeds. A PDP returns obligations only to a PEP that has opted in;
   otherwise it denies. The *Access Request and Approval Profile* (ARAP, draft) lets a denial carry an
   `access_request` hint so the PEP can route the call to a human approver and re-evaluate after approval; a
   requestable denial is still a denial.
4. **Keep the servers' own controls.** A gateway sees arguments, not what a server does with them. Read-only
   database roles, OS sandboxes and path confinement inside the server remain necessary; the gateway adds the
   decision the server cannot make, the one that needs identity, scope and session history.

### 3.2 Failure mode to control

| failure mode (check) | gateway control | starter pack |
|---|---|---|
| No external policy (e) | Every `tools/call` goes through a PEP that calls a PDP and fails closed | `rego/mcp/guardrails/decision.rego`, Cedar default deny |
| Lethal trifecta (a) | Session-aware egress rule; requestable denial (ARAP); step-up obligation for private-data egress | `trifecta.rego`; `forbid-lethal-trifecta`, `forbid-egress-without-step-up` |
| No `aud` / `exp` / per-tool scope (c) | Verify signature, `iss`, `aud` bound to the server's resource identifier, a present and unexpired `exp`; map each tool to a required scope; deny unmapped tools | `auth.rego`; `permit-verified-scoped-call` |
| Static credentials (b) | Servers receive short-lived, audience-bound tokens minted per user and per server, never a shared long-lived key; audit the remaining static keys as non-human identities | raivana NHI audit (`raivana scan`, `raivana audit`) |
| Unbounded shell, SQL, filesystem (d) | Command allowlist with no shell syntax, single read statement, absolute paths under allowed roots; keep server-side confinement | `primitives.rego`; `forbid-shell-outside-allowlist`, `forbid-non-read-sql`, `forbid-path-outside-workspace` |

### 3.3 Starter packs

[`remediation/`](remediation/README.md) contains two free, copy-paste policy packs that encode the same decisions:

- **Rego v1** for OPA: an entry point that returns an AuthZEN-shaped decision with step-up obligations and ARAP
  access-request hints, a single configuration file, and 23 unit tests. It is clean under `regal lint`,
  `opa check --strict` and `opa fmt`, and CI runs all four gates on every change. It also refuses tokens without
  an `exp` claim, which the built-in JWT verifier would otherwise accept.
- **Cedar**: a schema, one permit and five forbids, a sample tool inventory, and 19 request/decision cases. The
  policies are validated against the schema, and every case is checked in CI.

### 3.4 Where raivana fits

raivana is the open-source toolkit this study was built with. It compiles plain-English access rules into
Rego, Cedar, XACML or NGAC with a deterministic, offline engine. It checks the rules for conflicts and verifies the
generated Rego and Cedar against the real engines. It also audits what service accounts, API keys and MCP servers
can actually do. For MCP gateways that means:

- **Run a ready-made PDP.** `raivana serve-authzen` serves the AuthZEN 1.0 evaluation and batch endpoints for
  requests in the COAZ-MCP shape. It decides with its built-in evaluator, Rego or Cedar; with Rego or Cedar the
  built-in evaluator cross-checks the result, and any disagreement fails closed. It keeps no state: the gateway
  passes session taint in `context`, so a multi-step trifecta is denied. It also checks a delegated token's `aud`
  and `exp`. A denial that human
  approval would lift carries a step-up obligation and an ARAP access-request hint. Its conformance vectors are
  in `examples/authzen/`.
- **Write the rule once in English** ("agents can send messages to external destinations unless the session
  contains untrusted input and private data") and get equivalent Rego and Cedar with tests (`raivana demo-trifecta`).
- **Guard sessions at runtime** with `raivana.guard`, which tracks the P, U and E capabilities across a session
  and blocks the call that would complete the trifecta.
- **Audit the credentials behind the servers** (`raivana scan --mcp`, `raivana audit`), so that static keys found
  by check b become owned, scoped and expiring non-human identities.

### 3.5 Adoption path

1. **Inventory.** List the MCP servers in use, their tools, and the credential each one holds. Classify each
   tool's P, U and E capabilities; `results-summary.json` and `audit-spotcheck.md` give a starting point for the
   servers in this corpus.
2. **Observe.** Put a gateway in front of the servers, evaluate every call against the starter policy, log the
   decision and its reasons, and enforce nothing yet.
3. **Enforce the auth boundary.** Require audience-bound, expiring tokens with per-tool scopes. Deny unmapped tools.
4. **Enforce the session guard.** Turn on the trifecta rule with requestable denials, and step-up for
   private-data egress.
5. **Bound the primitives.** Add command allowlists, read-only SQL and path roots per server, and keep the
   server-side controls.

## 4. Limitations and threats to validity

- **Static analysis sees code, not deployments.** A hosted gateway, platform OAuth or network policy in front of a
  server is invisible to the scanner, and so is loopback-only binding (section 2.3). Results describe what each
  server enforces by itself, at the pinned commit.
- **Lexical, not data-flow.** Capabilities and mitigations are matched with deterministic patterns inside tool
  regions and packages; there is no data-flow analysis. Strict capability evidence trusts a tool's own description
  summary. The spot check (`audit-spotcheck.md`) lists every tool and flag behind the most-starred entries, with
  links, so each finding can be confirmed or rejected by hand.
- **Mitigation presence is not proof of correctness.** An allowlist or read-only check that exists in the tool's
  package counts, whether or not it can be bypassed. Conversely, enforcement in an external service (for example a
  platform API that applies a read-only role) is not visible.
- **Extraction coverage.** {{meta.extraction_failed_count}} entries register tools dynamically and are excluded from
  check a.
- **Corpus scope.** Star-ranked open-source servers in four languages, as of {{meta.corpus_pinned_at}}. Private,
  commercial and hosted-only servers are out of scope, and so are single-IDE or client-specific plugins.
- **Standards status.** The AuthZEN Authorization API 1.0 is a final specification. COAZ, COAZ-MCP, Obligations
  Core, its Standard Types Profile, and ARAP are OpenID AuthZEN working-group drafts at the time of writing and may
  change.

## 5. Data, code and citation

- Corpus, scanner, results and spot check: [`benchmarks/mcp-top-100/`](https://github.com/michaelcgood/raivana/tree/main/benchmarks/mcp-top-100)
- Starter packs: [`benchmarks/mcp-top-100/remediation/`](remediation/README.md)
- Specifications referenced: [OpenID AuthZEN](https://github.com/openid/authzen) (Authorization API 1.0; COAZ
  framework and COAZ-MCP binding; Obligations Core and Standard Types Profile; Access Request and Approval Profile)

Cite as: Michael Good, *State of MCP Security (2026): Auditing the Top {{meta.entries}} Open-Source MCP Servers with
Deterministic Policies*, raivana benchmark `mcp-top-100`, scanner {{meta.scanner_version}}, corpus pinned
{{meta.corpus_pinned_at}}.
