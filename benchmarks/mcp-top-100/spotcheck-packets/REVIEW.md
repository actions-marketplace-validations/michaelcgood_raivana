# Spot-check review packet (scanner 1.4.0, corpus 2026-12-16T14:19:50+00:00)

> PROPOSED_PENDING_HUMAN_REVIEW. Nothing in this packet is a human verdict. Precision is reported only from rows a human stamped.

## What needs a human

- **317 flag-level rows**: 65 human-reviewed, 252 `PENDING_HUMAN_REVIEW`.
- **0 individual evidence hits** human-reviewed (a hit stamp judges that evidence only, not the row's flag).
- By check: a: 66, b: 29, c: 103, d: 20, e: 99
- 986 hits are attached as evidence; stamping a row means: does the flag hold at that commit?
- Absence findings (`e:no_policy_hook`, `c:*`) need reading the entrypoint, not one line.

Stamp either `packets.json` (`human_label`, `human_reviewer`, `human_note`) or the TP/FP column in `../audit-spotcheck.md`, then run `python benchmarks/mcp-top-100/precision.py`.

Fastest path: a pre-drawn random sample (`sample.json`, 65 rows, stratified by check, committed before any review). `python benchmarks/mcp-top-100/sample_review.py review --reviewer <login>` walks through it in the terminal, and `precision.py` reports precision for the sample with a 95% interval.

## Highest-priority suspected false positives (flag level: 0)

None at flag level.

## Human-reviewed rows (65)

| entry | flag | row | label | reviewer | note |
|---|---|---|---|---|---|
| modelcontextprotocol/servers#filesystem | `e:no_policy_hook` | `fbfd02a025ca` | TP | michaelcgood | 2026-12-22 |
| modelcontextprotocol/servers#memory | `e:no_policy_hook` | `2b4539c21468` | TP | michaelcgood | 2026-12-22 |
| ahujasid/mcp-for-blender | `d:unrestricted_shell` | `2fc87b253f09` | TP | michaelcgood | 2026-12-22 |
| github/github-mcp-server | `a:trifecta_ungated` | `e883f0086a5e` | TP | michaelcgood | 2026-12-22 |
| github/github-mcp-server | `d:broad_oauth_scopes` | `fec68f3e0722` | FP | michaelcgood | 2026-12-22 |
| oraios/serena | `b:static_credential_no_short_lived` | `f835d7936dbd` | FP | michaelcgood | 2026-12-22 |
| oraios/serena | `c:all_or_nothing` | `13dbada5612e` | TP | michaelcgood | 2026-12-22 |
| czlonkowski/n8n-mcp | `c:missing_aud` | `18420d77683f` | TP | michaelcgood | 2026-12-22 |
| apify/apify-mcp-server | `c:unauthenticated` | `3fca0a29bf87` | ? | michaelcgood | 2026-12-22 |
| xpzouying/xiaohongshu-mcp | `e:no_policy_hook` | `09780edc411e` | TP | michaelcgood | 2026-12-22 |
| googleapis/mcp-toolbox | `d:broad_oauth_scopes` | `32479cd3acb1` | TP | michaelcgood | 2026-12-22 |
| 0x4m4/hexstrike-ai | `e:no_policy_hook` | `252e68442559` | TP | michaelcgood | 2026-12-22 |
| mrexodia/ida-pro-mcp | `d:unrestricted_shell` | `8bd7367fdaae` | TP | michaelcgood | 2026-12-22 |
| mobile-next/mobile-mcp | `a:trifecta_ungated` | `9644afe95253` | TP | michaelcgood | 2026-12-22 |
| wonderwhy-er/DesktopCommanderMCP | `a:trifecta_ungated` | `70b3c99338ba` | TP | michaelcgood | 2026-12-22 |
| qybaihe/bla | `a:two_leg_ungated` | `c8ee44aedc70` | TP | michaelcgood | 2026-12-22: still technically writing though |
| idosal/git-mcp | `b:static_credential_no_short_lived` | `dcbb6f6983f9` | TP | michaelcgood | 2026-12-22 |
| homeassistant-ai/ha-mcp | `a:trifecta_ungated` | `7f4651ee891b` | TP | michaelcgood | 2026-12-22 |
| firecrawl/firecrawl-mcp-server | `a:trifecta_ungated` | `e0529e141d21` | TP | michaelcgood | 2026-12-22 |
| firecrawl/firecrawl-mcp-server | `d:unbounded_filesystem` | `32daed65355f` | TP | michaelcgood | 2026-12-22 |
| AgentDeskAI/browser-tools-mcp | `a:two_leg_ungated` | `29806a6be930` | FP | michaelcgood | 2026-12-22 |
| Coding-Solo/godot-mcp | `a:two_leg_ungated` | `25125f90ba57` | TP | michaelcgood | 2026-12-22 |
| lharries/whatsapp-mcp | `a:trifecta_ungated` | `02666001ca7c` | TP | michaelcgood | 2026-12-22 |
| jacob-bd/gemini-notebook-mcp-cli | `a:trifecta_ungated` | `22f798d321ff` | ? | michaelcgood | 2026-12-22 |
| jgraph/drawio-mcp | `a:two_leg_ungated` | `fdd5957712cd` | TP | michaelcgood | 2026-12-22 |
| atilaahmettaner/tradingmcp | `a:trifecta_ungated` | `b667d14fe7b9` | FP | michaelcgood | 2026-12-22 |
| atilaahmettaner/tradingmcp | `b:static_credential_no_short_lived` | `5596e1eee9f2` | TP | michaelcgood | 2026-12-22 |
| exa-labs/exa-mcp-server | `b:static_credential_no_short_lived` | `07b8e918b585` | TP | michaelcgood | 2026-12-22 |
| samuelgursky/davinci-resolve-mcp | `c:missing_aud` | `15bb9e125e9b` | TP | michaelcgood | 2026-12-22 |
| MarkusPfundstein/mcp-obsidian | `b:static_credential_no_short_lived` | `9a875522cb64` | TP | michaelcgood | 2026-12-22 |
| cloudflare/mcp-server-cloudflare | `d:unbounded_filesystem` | `660f2af59d39` | FP | michaelcgood | 2026-12-22 |
| stickerdaniel/linkedin-mcp-server | `a:trifecta_ungated` | `92bcb1b7c9e2` | TP | michaelcgood | 2026-12-22 |
| antvis/mcp-server-chart | `c:unauthenticated` | `51212faafbcf` | TP | michaelcgood | 2026-12-22 |
| bytebase/dbhub | `e:no_policy_hook` | `9e0a566f701f` | ? | michaelcgood | 2026-12-22 |
| googleanalytics/google-analytics-mcp | `d:broad_oauth_scopes` | `03a0af02afe0` | TP | michaelcgood | 2026-12-22 |
| grafana/mcp-grafana | `a:two_leg_ungated` | `35088bb1b0be` | FP | michaelcgood | 2026-12-22 |
| grafana/mcp-grafana | `c:missing_exp` | `9afb1dfad7b4` | FP | michaelcgood | 2026-12-22 |
| grafana/mcp-grafana | `e:no_policy_hook` | `5abc4eab0b03` | TP | michaelcgood | 2026-12-22 |
| neka-nat/freecad-mcp | `a:trifecta_ungated` | `a7000731cc1c` | FP | michaelcgood | 2026-12-22 |
| neka-nat/freecad-mcp | `b:static_credential_no_short_lived` | `eedf1dbdd2bb` | TP | michaelcgood | 2026-12-22 |
| neka-nat/freecad-mcp | `c:missing_aud` | `2d8dfc13dafe` | TP | michaelcgood | 2026-12-22 |
| neka-nat/freecad-mcp | `d:unrestricted_shell` | `d1f7ecb92bc5` | TP | michaelcgood | 2026-12-22 |
| taylorwilsdon/google_workspace_mcp | `a:trifecta_ungated` | `48a471e9e509` | TP | michaelcgood | 2026-12-22 |
| taylorwilsdon/google_workspace_mcp | `d:broad_oauth_scopes` | `24f89b5b3761` | TP | michaelcgood | 2026-12-22 |
| vibheksoni/stealth-browser-mcp | `a:trifecta_ungated` | `4a5bb3885fd7` | TP | michaelcgood | 2026-12-22 |
| vibheksoni/stealth-browser-mcp | `d:unrestricted_shell` | `77197b119ccc` | TP | michaelcgood | 2026-12-22 |
| Jpisnice/shadcn-ui-mcp-server | `a:two_leg_ungated` | `342bef06a813` | FP | michaelcgood | 2026-12-22 |
| Jpisnice/shadcn-ui-mcp-server | `e:no_policy_hook` | `a021da85e25b` | TP | michaelcgood | 2026-12-22 |
| supabase/mcp | `a:trifecta_ungated` | `92d4dd28ec89` | TP | michaelcgood | 2026-12-22 |
| chrisryugj/korean-law-mcp | `b:static_credential_no_short_lived` | `2de1842041dc` | TP | michaelcgood | 2026-12-22 |
| jgravelle/jcodemunch-mcp | `a:trifecta_ungated` | `782c5c52caee` | TP | michaelcgood | 2026-12-22 |
| jgravelle/jcodemunch-mcp | `c:missing_exp` | `d12d1990794e` | TP | michaelcgood | 2026-12-22 |
| dsphper/lanhu-mcp | `b:static_credential_no_short_lived` | `2b4892f348c7` | FP | michaelcgood | 2026-12-22 |
| 6551Team/opennews-mcp | `b:static_credential_no_short_lived` | `0f36400739e3` | TP | michaelcgood | 2026-12-22 |
| financial-datasets/mcp-server | `a:two_leg_ungated` | `42ed9d733e77` | FP | michaelcgood | 2026-12-22 |
| chigwell/telegram-mcp | `e:no_policy_hook` | `4f119b6b527d` | TP | michaelcgood | 2026-12-22 |
| Get-Concord-AI/concord-mcp | `a:trifecta_ungated` | `4486925a943f` | FP | michaelcgood | 2026-12-22 |
| vmoranv/jshookmcp | `a:trifecta_ungated` | `312f214cf085` | TP | michaelcgood | 2026-12-22 |
| vmoranv/jshookmcp | `e:no_policy_hook` | `68aa6eba279c` | TP | michaelcgood | 2026-12-22 |
| zereight/gitlab-mcp | `c:missing_aud` | `e6e3acf45b94` | TP | michaelcgood | 2026-12-22 |
| microsoft/azure-devops-mcp | `a:trifecta_ungated` | `03912c966f5b` | TP | michaelcgood | 2026-12-22 |
| arabold/docs-mcp-server | `a:two_leg_ungated` | `7f99a18dbf65` | TP | michaelcgood | 2026-12-22 |
| korotovsky/slack-mcp-server | `b:static_credential_no_short_lived` | `32286594d5fa` | TP | michaelcgood | 2026-12-22 |
| korotovsky/slack-mcp-server | `c:missing_aud` | `f5e94c0d790a` | TP | michaelcgood | 2026-12-22 |
| korotovsky/slack-mcp-server | `e:no_policy_hook` | `43636c13b8df` | FP | michaelcgood | 2026-12-22 |

## Suspected false-positive hits (1)

A suspected-FP hit does not sink a flag when another hit supports the same leg.

| entry | flag | leg | tool | evidence | why | human (this hit only) |
|---|---|---|---|---|---|---|
| BrowserMCP/mcp | `b:static_credential_no_short_lived` |  | `` | [packages/mcp/eval/run.eval.ts:643](https://github.com/BrowserMCP/mcp/blob/a51ddc4ee2210b102468a52b114e6f00e5bd206e/packages/mcp/eval/run.eval.ts#L643) `it.skipIf(!process.env.ANTHROPIC_API_KEY)(` | evidence is in a non-production path (tooling), not the tool's shipped handler | pending |
