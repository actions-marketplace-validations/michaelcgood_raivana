# Contributing to Raivana

Thanks for your interest! Raivana is the reference implementation of US 10,606,957 B1, and
contributions are welcome under the Apache License 2.0.

## Development setup

```bash
git clone https://github.com/michaelcgood/raivana && cd raivana
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest                      # offline; no API key needed
raivana eval --engine rules # behavioural evaluation suite
ruff check src tests
mypy                        # types; settings in pyproject.toml
```

Optional but recommended: install [Lefthook](https://lefthook.dev/installation/) and run
`lefthook install` once. The hooks in `lefthook.yml` then run `ruff check` on staged
Python, `opa fmt` on staged Rego, and a Raivana self-scan when MCP configs change, before
each commit; `pytest -q` and the eval suite run before each push. CI enforces the same
checks on every pull request whether or not you use the hooks.

**Tests are required.** A pull request that adds behavior or fixes a bug includes tests in `tests/` that fail
without the change. CI runs `ruff` and the full suite on every pull request, and a change merges only when both pass.

Optional: install [OPA](https://www.openpolicyagent.org/docs/latest/#running-opa) so the Rego
differential tests run locally, and [Regal](https://www.openpolicyagent.org/projects/regal) for the Rego lint tests (CI
always runs both). To check every Rego file the project publishes:

```bash
python scripts/build_site.py --out _site
regal lint examples _site
```

## Your first PR: a manifest or a false-positive test (about 5 minutes)

You don't need to know Rego or Cedar for either of these.

### 1. Add a capability manifest for an MCP server

A manifest says what each tool of one MCP server can do: read private data (P), take in content an outsider can
write (U), or send data out / change state (E). `raivana scan`, the hook, the AuthZEN catalog and the Cedar and
Rego are all generated from it. Copy `src/raivana/data/manifests/fetch.yaml`:

```yaml
schema: raivana.capability-manifest/v1
id: my-server
title: My Server (vendor)
source: https://github.com/vendor/my-server            # where you read the tool list
reviewed_against: "my-server@1.4.2"                    # the version or commit you checked
match: ['@vendor/my-server', 'my-server-mcp']          # substrings of the configured command or package
names: [my-server]                                     # usual names in mcpServers
read_only_switches: ['--read-only']                    # flags/env that remove write tools, if any
tools:
  search:   {action: read, resource_type: record, reads_private: true}
  get_page: {action: fetch, resource_type: web_page, url_arg: url, ingests_untrusted: true}
  post:     {action: send, resource_type: message, egress: true}
unknown_tool: {action: read, resource_type: record, reads_private: true, egress: true}   # be conservative
```

Then run `pytest tests/test_local_scan.py`. The suite checks every manifest against the schema, and also checks
that the compiled policy denies each of its egress tools once a session holds P and U. Cite the source and the
version you reviewed. Mark a tool `egress` if it can carry data out through any channel, including a GET URL.

Give the commit you read as `owner/repo@<commit>` in `reviewed_against`. A weekly job
(`python scripts/check_manifest_upstream.py`) uses it to list the tools a server has added or removed since.

### 2. Add a scanner false-positive regression test

If the MCP top-100 scanner (`benchmarks/mcp-top-100/`) flagged something that is not real, add an entry to
`tests/fixtures/scanner_false_positives.yaml`. Give the repository, commit, file, line, the snippet that misled
it, why it is wrong, and a minimal synthetic file that reproduces it. `tests/test_scanner_fp_regressions.py` runs
it automatically. Add the entry with `status: PROPOSED_PENDING_HUMAN_REVIEW`; a maintainer confirms it. The test
must fail on the current scanner before your fix and pass after it.

## Other good contributions

- **Vocabulary packs**: add a domain dictionary in `src/raivana/data/dictionary/` (e.g. education, government, retail).
- **Sample rules**: add phrasing patterns to `src/raivana/data/policysets/`, each with an eval case in `data/evals/cases.yaml`.
- **Eval cases**: real-world policy sentences that Raivana gets wrong are the most valuable bug reports.
- **New targets**: a generator only needs `generate(policy) -> str` and must agree with the reference PDP. Add it to `verify.py`.

## Contributor License Agreement

Before your first pull request can be merged, you must agree to the [Contributor License Agreement](CLA.md)
by ticking the box in the pull request template. The CLA lets the maintainers keep offering Raivana under
Apache-2.0 and in commercial editions. You keep the copyright to your contribution.

## Rules of the road

- Every behaviour change needs a test. Every new phrasing needs an eval case.
- Generators must keep the IR semantics in `docs/architecture.md`. `raivana verify` must stay green.
- Keep the core dependency-light. Optional features go behind extras.
