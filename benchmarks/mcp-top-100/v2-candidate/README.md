# Scanner 1.5.0 candidate run (not the published numbers)

Offline re-run of `run_benchmark.py` 1.5.0 over the same pinned commits as the locked 1.2.0 results in the parent
directory. It exists to measure what the 1.3.0, 1.4.0 and 1.5.0 precision fixes change. It is **not** human-verified and is not
quoted anywhere as a result.

    python benchmarks/mcp-top-100/run_benchmark.py --offline --out-dir benchmarks/mcp-top-100/v2-candidate

`results-full.json` and `audit-spotcheck.md` are regenerated locally and not committed (see `../.gitignore`).
What changed and why: `../REPORT-v2-DRAFT.md`, section "What our v1 static scanner got wrong".

**1.5.0** (from the AI-drafted verdicts on the 65-row sample, which are not human labels). The human labels of 2026-12-22 mark all four sampled flags that 1.5.0 drops as FP, and none of the dropped flags as TP. Five flags removed, none
added; the strict and broad trifecta counts are unchanged (47 and 55 of 94):

| entry | flag removed | why |
|---|---|---|
| github/github-mcp-server | d:broad_oauth_scopes | the hits were named scope constants, not a request for them |
| cloudflare/mcp-server-cloudflare | d:unbounded_filesystem | the file calls go to a sandbox container, not the host |
| grafana/mcp-grafana | c:missing_exp | the JWT is decoded by hand and its exp is compared |
| dsphper/lanhu-mcp | b:static_credential_no_short_lived | the token is read by an install script, not the server |
| BrowserMCP/mcp | b:static_credential_no_short_lived | the only read was in eval code (now excluded like tests) |

1.5.0 also fixes how a Python tool's body is found when its `def` fits on one line (it skipped to the next line ending
in a colon, sometimes in the next function). That changed no flag in this corpus. The spot-check sample in
`../spotcheck-packets/` stays the one drawn from 1.4.0; measure 1.5.0 on a fresh sample, not on rows these fixes
were written from.
