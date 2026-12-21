# Scanner 1.4.0 candidate run (not the published numbers)

Offline re-run of `run_benchmark.py` 1.4.0 over the same pinned commits as the locked 1.2.0 results in the parent
directory. It exists to measure what the 1.3.0 and 1.4.0 precision fixes change. It is **not** human-verified and is not
quoted anywhere as a result.

    python benchmarks/mcp-top-100/run_benchmark.py --offline --out-dir benchmarks/mcp-top-100/v2-candidate

`results-full.json` and `audit-spotcheck.md` are regenerated locally and not committed (see `../.gitignore`).
What changed and why: `../REPORT-v2-DRAFT.md`, section "What our v1 static scanner got wrong".
