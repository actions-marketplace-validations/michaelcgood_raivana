# Spot-check review packet (scanner 1.4.0, corpus 2026-12-16T14:19:50+00:00)

> PROPOSED_PENDING_HUMAN_REVIEW. Nothing in this packet is a human verdict. Precision is reported only from rows a human stamped.

## What needs a human

- **317 flag-level rows**: 0 human-reviewed, 317 `PENDING_HUMAN_REVIEW`.
- **0 individual evidence hits** human-reviewed (a hit stamp judges that evidence only, not the row's flag).
- By check: a: 66, b: 29, c: 103, d: 20, e: 99
- 986 hits are attached as evidence; stamping a row means: does the flag hold at that commit?
- Absence findings (`e:no_policy_hook`, `c:*`) need reading the entrypoint, not one line.

Stamp either `packets.json` (`human_label`, `human_reviewer`, `human_note`) or the TP/FP column in `../audit-spotcheck.md`, then run `python benchmarks/mcp-top-100/precision.py`.

Fastest path: a pre-drawn random sample (`sample.json`, 65 rows, stratified by check, committed before any review). `python benchmarks/mcp-top-100/sample_review.py review --reviewer <login>` walks through it in the terminal, and `precision.py` reports precision for the sample with a 95% interval.

## Highest-priority suspected false positives (flag level: 0)

None at flag level.

## Suspected false-positive hits (1)

A suspected-FP hit does not sink a flag when another hit supports the same leg.

| entry | flag | leg | tool | evidence | why | human (this hit only) |
|---|---|---|---|---|---|---|
| BrowserMCP/mcp | `b:static_credential_no_short_lived` |  | `` | [packages/mcp/eval/run.eval.ts:643](https://github.com/BrowserMCP/mcp/blob/a51ddc4ee2210b102468a52b114e6f00e5bd206e/packages/mcp/eval/run.eval.ts#L643) `it.skipIf(!process.env.ANTHROPIC_API_KEY)(` | evidence is in a non-production path (tooling), not the tool's shipped handler | pending |
