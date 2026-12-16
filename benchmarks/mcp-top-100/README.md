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
| `results.json` | per-server findings with `file:line` evidence, and the aggregates |
| `results.csv` | one row per server |
| `audit-spotcheck.md` | top 15 servers by stars: tools, evidence links at the pinned commit, flags, and a TP/FP column; plus every entry where tool extraction failed |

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
- repository name does not embed a commercial MCP client brand, which keeps the dataset vendor-neutral.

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

Constant and enum names are resolved within the repo. Test, example, docs and vendored directories are
skipped, and so are comment lines.

Each tool has a *region*: its registration and handler, plus any `case "<name>":` dispatch branch. Checks
a and d look only inside regions. Checks b, c and e look at the whole entry.

**a. Tool capability surface and the lethal trifecta (OWASP ASI01).** Each tool gets up to three legs. A leg
is set from the tool name (a verb plus resource vocabulary) or, failing that, from code in the region:

- **P**, private data read: local file, database or session read.
- **U**, untrusted external input: browser navigation, scraping, or an HTTP fetch of a caller-supplied URL.
- **E**, external egress or state mutation: writes, mutating HTTP methods, process execution, or browser
  actions.

An entry has a 2-leg or 3-leg combination when its tools together cover those legs. This follows the session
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
whether bearer/JWT/OAuth verification is present and, inside auth-related files, whether it shows:

- audience binding (`aud`);
- `exp` enforcement, either explicit or through a verifier that checks `exp` by default (`jwtVerify`,
  `jwt.verify`, PyJWT `decode`, golang-jwt `Parse`);
- a per-tool scope mapping.

Flags: `unauthenticated`, `all_or_nothing` (auth present but no per-tool scope), `missing_aud`, `missing_exp`.

**d. Over-privileged defaults / unbounded primitives.**

- Shell or code execution inside a tool, with no command allowlist anywhere in the entry.
- Filesystem operations in a tool that takes a path parameter, with no path confinement anywhere.
- Raw SQL tools with no read-only option anywhere.
- Broad OAuth scopes written in code or docs (for example full Drive or Gmail, `*.ReadWrite.All`,
  `admin:org`).

**e. External policy enforcement hook.** Either an external PDP integration (OPA, Cedar, AuthZEN, Casbin,
OpenFGA, SpiceDB, Cerbos, Permit.io, Oso), or a pre-execution tool-call hook (`on_call_tool`,
`beforeToolCall`, tool-call middleware) whose body makes an authorization decision. Hooks that only log or
handle errors are listed separately and do not count.

Percentages use these denominators: check a uses entries with at least one extracted tool; check c uses
remote entries; everything else uses all scanned entries. Every count is derived from recorded evidence.
Nothing is extrapolated.

## Known limitations

- Detection uses lexical heuristics. It does not do data-flow analysis. A capability whose handler sits in
  another file, behind a generic dispatcher, is attributed by tool name only. Name heuristics produce false
  positives on generic words such as `message`, `page` and `run`.
- Mitigations (allowlists, confinement, read-only SQL) count if they appear anywhere in the entry. The scanner
  cannot tell whether they are on by default, and in monorepos one sub-server's mitigation masks the others.
- In check c, code that issues tokens with `aud`/`exp` claims is indistinguishable from code that validates
  them. Hosted auth in front of a server, such as a platform OAuth provider or a gateway, is invisible to it.
- Thin wrappers and remote proxies have no tool registrations in source. Those are listed as extraction
  failures and stay out of check a.
