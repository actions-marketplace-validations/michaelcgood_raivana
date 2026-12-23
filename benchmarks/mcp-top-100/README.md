# MCP top-100: deterministic static audit

Working data for *State of MCP Security (2026): Auditing the Top 75-100 Open-Source MCP Servers with
Deterministic Policies*. This directory holds the pinned corpus, the scanner, and its raw output. The
numbers are not reviewed yet: read [audit-spotcheck.md](audit-spotcheck.md) and mark false positives
before quoting any of them.

| file | what it is |
|---|---|
| `curation.json` | search queries, language scope, and one written reason for every manual exclusion |
| `build_corpus.py` | GitHub search, selection rules, SHA pinning, static transport detection |
| `candidates.json` | every search hit (name, stars, language, branch, MCP-server markers) |
| `corpus.json` | the pinned corpus: 100 entries with `commit_sha`, plus every higher-ranked repo that was excluded and why |
| `run_benchmark.py` | the scanner (checks a-e below) |
| `results-summary.json` | the aggregates (strict and broad check-a counts) plus one compact record per server: flags, legs, and the first `file:line` behind each flag |
| `results.csv` | one row per server |
| `audit-spotcheck.md` | top 15 distinct repositories by stars, then three official reference servers (filesystem, git, fetch): tools, evidence links at the pinned commit, flags, and a TP/FP column; plus every entry where tool extraction failed |
| `sample_review.py`, `spotcheck-packets/sample.json` | a seeded random sample of 65 spot-check rows, stratified by check and committed before review, and a terminal tool to stamp them; `precision.py` reports the sample's precision with a 95% Wilson interval |
| `.cache/results-full.json` | (gitignored, written by every run) every tool, leg and piece of evidence per server |

## Reproduce

```bash
pip install -e .                                          # raivana, for the reused detectors
python benchmarks/mcp-top-100/run_benchmark.py            # fetches pinned commits into .cache/, scans, writes results
python benchmarks/mcp-top-100/run_benchmark.py --offline  # rescan the cache only
python benchmarks/mcp-top-100/run_benchmark.py --only github/github-mcp-server   # one entry, printed
python benchmarks/mcp-top-100/build_corpus.py --reuse-candidates   # rebuild corpus.json, keeping the pinned SHAs
```

`.cache/` is gitignored. Each entry is fetched with `git fetch --depth 1 origin <commit_sha>`, with hooks, LFS
smudge and submodules disabled, and the checked-out HEAD is verified against the pin. The scanner only reads
files as text. It never installs, imports, builds or runs repository code, never follows symlinks, and makes no
network calls other than the git fetch. Results for a fixed corpus and scanner version are deterministic.

## Corpus

Pinned on 2026-12-16 from the GitHub search API. Searches used the topics `mcp-server`,
`model-context-protocol` and `mcp`, plus name and description queries, with the qualifiers `fork:false
archived:false stars:>300`. Candidates were taken in star order and kept if they met all of these:

- primary language TypeScript, JavaScript, Python or Go (the languages the tool extractor supports);
- identified as an MCP server by its repository name or description;
- not an SDK/framework, client, gateway/proxy, registry, awesome-list, tutorial, or an application where
  MCP is one surface among several (each such exclusion is listed with its reason in `curation.json`);
- scope rule: single-IDE / client-specific plugins excluded; the corpus targets general-purpose MCP servers.
  A repository whose identifier names a specific client is treated as client-specific, which also keeps the
  dataset vendor-neutral. The rule is stated in `curation.json` `scope_rules`, and each repository it removed is
  listed in `corpus.json` `excluded`.

`modelcontextprotocol/servers` is split into its seven reference servers (everything, fetch, filesystem,
git, memory, sequentialthinking, time). They share the monorepo's star count. Other monorepos, such as
`awslabs/mcp` and `cloudflare/mcp-server-cloudflare`, are scanned as one entry each. The final corpus has
100 entries from 94 repositories.

`transport` comes from static markers in source: SDK transport classes, `transport="..."` arguments, and
`serve*` helpers. `both` means stdio plus at least one remote transport (SSE or Streamable HTTP). The markers
behind each value are recorded per entry in `transport_evidence`.

## Checks

Tool extraction recognises:

- Python: `@<x>.tool` decorators, wrapper decorators whose body registers a tool, `add_tool`,
  `FunctionTool(fn)`, `Tool(name=...)`, class-based `XTool(Tool)`, and tool dicts with an input schema.
- TypeScript/JavaScript: `.tool()`, `.registerTool()`, `.addTool({name})`, and `{name, inputSchema}`
  objects as used by `ListToolsRequestSchema` handlers.
- Go: `mcp.NewTool()` and `mcp.Tool{Name}`.

Constant and enum names are resolved within the repo. Test, example, docs and vendored directories (`vendor/`,
`_vendor/`, `third_party/`) are skipped, and so are comment lines. Vendored framework code is not the server's own:
a policy hook that ships inside a vendored copy of a framework does not count unless the server wires its own.

Each tool has a *region*: its registration and handler, plus any `case "<name>":` dispatch branch. Checks
a and d look only inside regions. Checks b and c look at the whole entry. Each tool also belongs to a
*package*: the nearest directory above its file with a `package.json`, `pyproject.toml`, `setup.py`,
`setup.cfg` or `go.mod`. Mitigations in checks d and e count only inside the tool's package. Test code
(`test/`, `tests/`, `__tests__/`, `*.test.*`, `*_test.go`, `test_*.py`) is never scanned for mitigations or
auth.

**a. Tool capability surface and the lethal trifecta (OWASP ASI01).** Each tool gets up to three legs. A
*strict* leg needs one of these:

- code in the region;
- the tool's or a parameter's description text (for E, the description must use a mutating verb in imperative
  position, such as "Create ...", because words like "run" or "commit" are often nouns; starting, stopping or
  recording a local trace, profile or screencast is not external egress unless the summary names an outside
  destination);
- the tool name, corroborated by a path or URL parameter in the region or by an import of a matching library
  in the tool's file.

A leg from the tool name alone (verb plus resource vocabulary) is *broad* only. It is shown as "name only" in
the spot check and never feeds a flag. `results-summary.json` reports strict counts (`a_trifecta_strict`)
and broad counts (`a_trifecta_broad`) side by side. The legs are:

- **P**, private data read: local file, database or session read.
- **U**, untrusted external input: browser navigation, scraping, or an HTTP fetch of a caller-supplied URL.
- **E**, external egress or state mutation: writes, mutating HTTP methods, process execution, or browser
  actions.

An entry has a 2-leg or 3-leg combination when its tools together cover those legs (strict legs for the
flags). This follows the session
model the runtime guard (`raivana.guard`) enforces. Each tool's legs are also emitted as a `guard_profile` in
that vocabulary. The flag fires when no tool region contains a per-tool authorization check, such as a scope or
permission test. Operator tool filtering (read-only modes, toolset flags) is recorded but does not count as a
gate.

**b. Static / long-lived NHI credentials.** Environment reads whose variable names look like secrets
(raivana's `SECRETISH_KEY_RE`), personal access tokens, service-account files, and hardcoded vendor-prefixed
secrets (raivana's secret patterns; values are never stored). The flag fires when there are static
credentials and no evidence of short-lived exchange or TTL handling (OAuth refresh or token exchange, STS,
workload identity, application default credentials, GitHub App installation tokens, `expires_in`).

**c. Remote auth boundary.** Applies only to `http-sse`, `streamable-http` and `both` entries. It records
whether inbound bearer/JWT/OAuth verification is present and whether it shows. Inbound means reading the
`Authorization` or API-key header of a request, or an SDK verifier or auth provider. `Authorization: Bearer`
headers that the server sends to upstream APIs are not inbound auth. The check records:

- audience binding (`aud`);
- `exp` enforcement, either explicit or through a verifier that checks `exp` by default (`jwtVerify`,
  `jwt.verify`, PyJWT `decode`, golang-jwt `Parse`, go-jose `Validate`), unless verification is switched off;
- a per-tool scope mapping.

`aud` and `exp` count only inside inbound verification: a verifier call or verified-claims check (`jwtVerify`,
`jwt.verify`, `jwt.decode`, `verify_aud`, token introspection, `TokenVerifier`, `ParseWithClaims` ...) within
25 lines. A line within 8 lines of token minting (`jwt.sign`, `SignJWT`, `jwt.encode`, `NewWithClaims`,
`SignedString`, `create_access_token` ...) does not count unless the line itself is the verifier call. Building
a JWT payload is not validation.

Flags: `unauthenticated`, `all_or_nothing` (auth present but no per-tool scope), `missing_aud`, `missing_exp`.

**d. Over-privileged defaults / unbounded primitives.**

- Shell or code execution inside a tool, with no command allowlist in that tool's package.
- Filesystem operations in a tool that takes a path parameter, with no path confinement in its package.
- Raw SQL tools with no enforced read-only guard in their package. Only runtime enforcement counts: a read-only
  transaction or session (`SET TRANSACTION READ ONLY`, `default_transaction_read_only`, `PRAGMA query_only`), a
  read-only connection flag, or a statement check that rejects writes before execution (a SELECT-only prefix
  check, a write-keyword detector, or a SQL parser such as sqlglot or pglast). Type declarations (`read_only:
  boolean;`), CLI flag names and description prose ("(read only)") are not enforcement. A guard that only runs
  in an opt-in mode which is off by default (for example `AccessMode.UNRESTRICTED` as the default) is recorded
  as `optional_guard_off_by_default` and does not mitigate.

Each finding records its package and the mitigation line, if any. A read-only sibling server in a monorepo
therefore does not hide an unguarded write tool next to it.
- Broad OAuth scopes written in code or docs (for example full Drive or Gmail, `*.ReadWrite.All`,
  `admin:org`).

**e. External policy enforcement hook.** Either an external PDP integration (OPA, Cedar, AuthZEN, Casbin,
OpenFGA, SpiceDB, Cerbos, Permit.io, Oso), or a pre-execution tool-call hook (`on_call_tool`,
`beforeToolCall`, tool-call middleware) whose body makes an authorization decision. Hooks that only log or
handle errors are listed separately and do not count. Coverage is per package. `present` means at least one
tool's package has a PDP integration or such a hook. `e:partial_policy_hook` means some tools' packages have
neither; they are listed in `uncovered_packages`.

Percentages use these denominators: check a uses entries with at least one extracted tool; check c uses
remote entries; everything else uses all scanned entries. Every count is derived from recorded evidence.
Nothing is extrapolated.

## Known limitations

- Detection uses lexical heuristics. It does not do data-flow analysis. A capability whose handler sits in
  another file, behind a generic dispatcher, and that has no description text, has only a broad (name-only) leg.
  Strict legs from description text trust what the server says about itself.
- Mitigations count if they appear anywhere in the tool's package. Apart from the opt-in SQL guard rule, the
  scanner cannot tell whether a mitigation is on by default. Packages are found by manifest files, so a monorepo without per-server manifests is one package.
- In check c, the verify/mint distinction is by proximity, not data flow. Hosted auth in front of a server,
  such as a platform OAuth provider or a gateway, is invisible to it.
- Thin wrappers and remote proxies have no tool registrations in source. Those are listed as extraction
  failures and stay out of check a.

## Report and starter packs

- `REPORT.md` is the written study. It is rendered from `report_template.md` and `results-summary.json` by
  `render_report.py`, so every number, repository list and evidence link in it comes from the locked results.
  `render_report.py --check` (and the test suite) fail if the report and the results disagree.
- [`remediation/`](remediation/README.md) holds free Rego v1 and Cedar starter policies for the three failure
  modes the study measures: the lethal trifecta in a session, the remote auth boundary (`aud`, `exp`, per-tool
  scope), and unbounded shell, SQL and filesystem arguments. CI runs `regal lint`, `opa check --strict`,
  `opa fmt` and `opa test` on the Rego pack, and the test suite checks the Cedar pack against its schema and cases.

## Spot-check evidence and precision (v2)

- `evidence_packets.py` writes `spotcheck-packets/` (`packets.json`, `packets.md`, `REVIEW.md`). There is one row
  per flagged finding. Each row lists every hit behind the flag: repo, commit, file:line, snippet, trigger, call
  chain, and a path class (`production_handler`, `production_other_file`, `non_production:<test|demo|docs|ui|tooling>`).
  Every triage note is a proposal marked `PROPOSED_PENDING_HUMAN_REVIEW`. The human columns (`human_label`,
  `human_reviewer`, `human_note`) are never filled in by the script, and they survive regeneration.
- `precision.py` computes TP / (TP + FP) per check from stamped rows only, in `audit-spotcheck.md` or
  `packets.json`. With nothing stamped it prints "not measured".
- Human-labeled precision (2026-12-22): the 65-row random sample of scanner 1.4.0 flags is fully labeled (49 TP,
  13 FP, 3 unsure). Precision by check ranges from 70.8% (a) to 88.9% (c, e); 83.8% overall, weighted by flagged rows.
  Intervals and details are in `REPORT-v2-DRAFT.md`. Re-run with `python precision.py`.
- Scanner false positives become permanent regressions in `tests/fixtures/scanner_false_positives.yaml`
  (`tests/test_scanner_fp_regressions.py`).
- Scanner 1.5.0 is the candidate (`v2-candidate/`); `spotcheck-packets/` and its sample were built from 1.4.0, and the
  1.2.0 packets with their 2026-12-17 stamps are archived in `spotcheck-packets/v1/`. The committed results above stay the locked 1.2.0 run until a
  human re-locks them. `run_benchmark.py --out-dir DIR` writes a run anywhere else, without touching them.
