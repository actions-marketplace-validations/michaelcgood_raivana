# Spot-check review packet (scanner 1.2.0, corpus 2026-12-16T14:19:50+00:00)

> PROPOSED_PENDING_HUMAN_REVIEW. Nothing in this packet is a human verdict. Precision is reported only from rows a human stamped.

## What needs a human

- **331 flag-level rows**: 1 human-reviewed, 330 `PENDING_HUMAN_REVIEW`.
- **6 individual evidence hits** human-reviewed (a hit stamp judges that evidence only, not the row's flag).
- By check: a: 68, b: 29, c: 109, d: 26, e: 99
- 1058 hits are attached as evidence; stamping a row means: does the flag hold at that commit?
- Absence findings (`e:no_policy_hook`, `c:*`) need reading the entrypoint, not one line.

Stamp either `packets.json` (`human_label`, `human_reviewer`, `human_note`) or the TP/FP column in `../audit-spotcheck.md`, then run `python benchmarks/mcp-top-100/precision.py`.

Fastest path: a pre-drawn random sample (`sample.json`, 65 rows, stratified by check, committed before any review). `python benchmarks/mcp-top-100/sample_review.py review --reviewer <login>` walks through it in the terminal, and `precision.py` reports precision for the sample with a 95% interval.

## Highest-priority suspected false positives (flag level: 1)

| entry | flag | why (proposed) | row |
|---|---|---|---|
| excalidraw/excalidraw-mcp (5,762★) | `a:two_leg_ungated` | leg(s) U rest only on suspected false-positive hits; without them the flag does not hold | `faf47ff963f3` |

## Human-reviewed rows (1)

| entry | flag | row | label | reviewer | note |
|---|---|---|---|---|---|
| excalidraw/excalidraw-mcp | `a:two_leg_ungated` | `faf47ff963f3` | FP | michaelcgood | 2026-12-17: Confirmed FP: the only untrusted-input evidence is an HTTP call to a hard-coded string-literal URL (read_me), not caller-supplied input. |

## Suspected false-positive hits (6)

A suspected-FP hit does not sink a flag when another hit supports the same leg.

| entry | flag | leg | tool | evidence | why | human (this hit only) |
|---|---|---|---|---|---|---|
| upstash/context7 | `a:trifecta_ungated` | U | `console_data` | [packages/admin-mcp/ui/demo/host.ts:189](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/admin-mcp/ui/demo/host.ts#L189) `iframe.srcdoc = await (await fetch("console.html")).text();` | evidence is in a non-production path (demo), not the tool's shipped handler | FP (michaelcgood) |
| 54yyyu/zotero-mcp | `a:trifecta_ungated` | P | `fetch` | [plugin/src/ui/think.ts:43](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/plugin/src/ui/think.ts#L43) `return file ? think("reading", "work.readFile", { file }) : think("reading", "wo` | evidence is in a non-production path (ui), not the tool's shipped handler | FP (michaelcgood) |
| jgraph/drawio-mcp | `a:two_leg_ungated` | P | `create_semantic_diagram` | [bench/preview.mjs:67](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/bench/preview.mjs#L67) `const files = fs.readdirSync(out).filter(function(f)` | evidence is in a non-production path (tooling), not the tool's shipped handler | FP (michaelcgood) |
| jgraph/drawio-mcp | `a:two_leg_ungated` | E | `create_semantic_diagram` | [bench/semantic-server.mjs:83](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/bench/semantic-server.mjs#L83) `fs.writeFileSync(path.join(runDir, tag + "-call" + n + ".json"), JSON.stringify(` | evidence is in a non-production path (tooling), not the tool's shipped handler | FP (michaelcgood) |
| excalidraw/excalidraw-mcp | `a:two_leg_ungated` | U | `read_me` | [src/server.ts:582](https://github.com/excalidraw/excalidraw-mcp/blob/157aa23ceb1976008aadc89eb05e3444060f09d6/src/server.ts#L582) `const res = await fetch("https://json.excalidraw.com/api/v2/post/", {` | HTTP call with a hardcoded string-literal URL: not a caller-supplied URL | FP (michaelcgood) |
| cloudflare/mcp-server-cloudflare | `a:trifecta_ungated` | U | `mcp_demo_day_info` | [apps/demo-day/src/demo-day.app.ts:22](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/demo-day/src/demo-day.app.ts#L22) `const res = await context.env.ASSETS.fetch('https://assets.local/index.html')` | HTTP call with a hardcoded string-literal URL: not a caller-supplied URL | FP (michaelcgood) |
