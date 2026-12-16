# MCP top-100 audit: false-positive spot check

Corpus pinned 2026-12-16T14:19:50+00:00; scanner 1.0.0. Static analysis only: nothing from the repositories was executed. Every flag below links to the exact line it was derived from at the pinned commit. Use this file to mark false positives before any number is quoted.

Legs: **P** private data read, **U** untrusted external input, **E** external egress / state mutation. A leg is set from the tool name (verb + resource vocabulary) or, failing that, from code in the tool's registration/handler region. *gate* = a per-tool authorization check found in that region.

Reviewer columns: mark each flag `TP` (true positive), `FP` (false positive) or `?`.

## 1. modelcontextprotocol/servers / src/everything

- stars 92,931 | TypeScript | transport **both** | commit `172e0d52ae4a` | 54 code files scanned
- flags: `a:trifecta_ungated`, `c:unauthenticated`, `e:no_policy_hook`

### Tools extracted (27)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `clock-tick` | [`src/everything/server/events.ts:131`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/server/events.ts#L131) | ts:tool object {name, inputSchema} |  |  |  |  |
| `custom-event` | [`src/everything/server/events.ts:138`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/server/events.ts#L138) | ts:tool object {name, inputSchema} |  |  |  |  |
| `echo` | [`src/everything/tools/echo.ts:35`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/echo.ts#L35) | ts:.registerTool() |  |  |  |  |
| `get-annotated-message` | [`src/everything/tools/get-annotated-message.ts:46`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/get-annotated-message.ts#L46) | ts:.registerTool() | name: read verb + private resource | name: web / third-party content |  |  |
| `get-env` | [`src/everything/tools/get-env.ts:113`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/get-env.ts#L113) | ts:.registerTool() | name: read verb + private resource |  |  |  |
| `get-header-params` | [`src/everything/tools/get-header-params.ts:100`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/get-header-params.ts#L100) | ts:.registerTool() |  |  |  |  |
| `get-resource-links` | [`src/everything/tools/get-resource-links.ts:49`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/get-resource-links.ts#L49) | ts:.registerTool() | name: read verb + private resource |  |  |  |
| `get-resource-reference` | [`src/everything/tools/get-resource-reference.ts:58`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/get-resource-reference.ts#L58) | ts:.registerTool() | name: read verb + private resource |  |  |  |
| `get-roots-list` | [`src/everything/tools/get-roots-list.ts:47`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/get-roots-list.ts#L47) | ts:.registerTool() |  |  |  |  |
| `get-structured-content` | [`src/everything/tools/get-structured-content.ts:55`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/get-structured-content.ts#L55) | ts:.registerTool() |  |  |  |  |
| `get-sum` | [`src/everything/tools/get-sum.ts:40`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/get-sum.ts#L40) | ts:.registerTool() |  |  |  |  |
| `get-tiny-image` | [`src/everything/tools/get-tiny-image.ts:35`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/get-tiny-image.ts#L35) | ts:.registerTool() |  |  |  |  |
| `gzip-file-as-resource` | [`src/everything/tools/gzip-file-as-resource.ts:305`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/gzip-file-as-resource.ts#L305) | ts:.registerTool() |  | code: HTTP fetch of a caller-supplied URL @ [`src/everything/tools/gzip-file-as-resource.ts:422`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/gzip-file-as-resource.ts#L422) |  |  |
| `simulate-research-query` | [`src/everything/tools/simulate-research-query.ts:200`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/simulate-research-query.ts#L200) | ts:.registerTool() |  |  |  |  |
| `toggle-simulated-logging` | [`src/everything/tools/toggle-simulated-logging.ts:56`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/toggle-simulated-logging.ts#L56) | ts:.registerTool() |  |  |  |  |
| `toggle-subscriber-updates` | [`src/everything/tools/toggle-subscriber-updates.ts:56`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/toggle-subscriber-updates.ts#L56) | ts:.registerTool() |  |  |  |  |
| `trigger-elicitation-request-async` | [`src/everything/tools/trigger-elicitation-request-async.ts:94`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-elicitation-request-async.ts#L94) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `trigger-elicitation-request` | [`src/everything/tools/trigger-elicitation-request.ts:206`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-elicitation-request.ts#L206) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `trigger-event` | [`src/everything/tools/trigger-event.ts:65`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-event.ts#L65) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `trigger-list-changed` | [`src/everything/tools/trigger-list-changed.ts:52`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-list-changed.ts#L52) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `trigger-log-messages` | [`src/everything/tools/trigger-log-messages.ts:58`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-log-messages.ts#L58) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `trigger-long-running-operation` | [`src/everything/tools/trigger-long-running-operation.ts:50`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-long-running-operation.ts#L50) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `trigger-multi-step-elicitation` | [`src/everything/tools/trigger-multi-step-elicitation.ts:107`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-multi-step-elicitation.ts#L107) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `trigger-resource-update` | [`src/everything/tools/trigger-resource-update.ts:54`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-resource-update.ts#L54) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `trigger-sampling-request-async` | [`src/everything/tools/trigger-sampling-request-async.ts:73`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-sampling-request-async.ts#L73) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `trigger-sampling-request` | [`src/everything/tools/trigger-sampling-request.ts:62`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-sampling-request.ts#L62) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `trigger-url-elicitation` | [`src/everything/tools/trigger-url-elicitation.ts:104`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-url-elicitation.ts#L104) | ts:.registerTool() |  | name: web / third-party content | name: mutating / sending verb |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| a | leg P via `get-annotated-message` (name: read verb + private resource) | [`src/everything/tools/get-annotated-message.ts:46`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/get-annotated-message.ts#L46): `server.registerTool(name, config, async (args): Promise<CallToolResult> => {` | |
| a | leg U via `get-annotated-message` (name: web / third-party content) | [`src/everything/tools/get-annotated-message.ts:46`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/get-annotated-message.ts#L46): `server.registerTool(name, config, async (args): Promise<CallToolResult> => {` | |
| a | leg E via `trigger-elicitation-request-async` (name: mutating / sending verb) | [`src/everything/tools/trigger-elicitation-request-async.ts:94`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-elicitation-request-async.ts#L94): `server.registerTool(name, config, async (): Promise<CallToolResult> => {` | |
| a | legs P+U+E; tools with a per-tool gate: 0; single-tool trifecta: none | | |
| b | mitigation: short-lived token / TTL handling | [`src/everything/resources/minted.ts:44`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/resources/minted.ts#L44): `expiresAt: number;` | |
| b | mitigation: short-lived token / TTL handling | [`src/everything/resources/minted.ts:53`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/resources/minted.ts#L53): `if (resource.expiresAt <= now) minted.delete(uri);` | |
| c | auth=False aud=False exp=False per-tool-scope=False | | |
| d | mitigation: path confinement | [`src/everything/server/roots.ts:33`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/server/roots.ts#L33): `const response = await server.server.listRoots();` | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 2. modelcontextprotocol/servers / src/fetch

- stars 92,931 | TypeScript | transport **both** | commit `172e0d52ae4a` | 13 code files scanned
- flags: `c:unauthenticated`, `e:no_policy_hook`

### Tools extracted (1)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `fetch` | [`src/fetch/src/mcp_server_fetch/server.py:1103`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/fetch/src/mcp_server_fetch/server.py#L1103) | python:@*.tool decorator |  | code: browser navigation / scraping @ [`src/fetch/src/mcp_server_fetch/server.py:1175`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/fetch/src/mcp_server_fetch/server.py#L1175) |  |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| a | leg U via `fetch` (code: browser navigation / scraping) | [`src/fetch/src/mcp_server_fetch/server.py:1175`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/fetch/src/mcp_server_fetch/server.py#L1175): `use_readability_js=use_readability_js,` | |
| a | legs U; tools with a per-tool gate: 0; single-tool trifecta: none | | |
| c | auth=False aud=False exp=False per-tool-scope=False | | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 3. modelcontextprotocol/servers / src/filesystem

- stars 92,931 | TypeScript | transport **both** | commit `172e0d52ae4a` | 13 code files scanned
- flags: `a:trifecta_ungated`, `c:unauthenticated`, `e:no_policy_hook`

### Tools extracted (16)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `read_file` | [`src/filesystem/server.ts:401`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L401) | ts:.registerTool() | name: read verb + private resource |  |  |  |
| `read_text_file` | [`src/filesystem/server.ts:419`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L419) | ts:.registerTool() | name: read verb + private resource |  |  |  |
| `read_media_file` | [`src/filesystem/server.ts:443`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L443) | ts:.registerTool() | name: read verb + private resource |  |  |  |
| `read_multiple_files` | [`src/filesystem/server.ts:526`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L526) | ts:.registerTool() | name: read verb + private resource |  |  |  |
| `write_file` | [`src/filesystem/server.ts:571`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L571) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `append_file` | [`src/filesystem/server.ts:604`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L604) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `edit_file` | [`src/filesystem/server.ts:638`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L638) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `create_directory` | [`src/filesystem/server.ts:682`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L682) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `list_directory` | [`src/filesystem/server.ts:716`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L716) | ts:.registerTool() | name: read verb + private resource |  |  |  |
| `list_directory_with_sizes` | [`src/filesystem/server.ts:755`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L755) | ts:.registerTool() | name: read verb + private resource |  |  |  |
| `directory_tree` | [`src/filesystem/server.ts:874`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L874) | ts:.registerTool() |  | code: browser navigation / scraping @ [`src/filesystem/server.ts:883`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L883) |  |  |
| `move_file` | [`src/filesystem/server.ts:965`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L965) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `copy_file` | [`src/filesystem/server.ts:1006`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L1006) | ts:.registerTool() |  |  |  |  |
| `search_files` | [`src/filesystem/server.ts:1045`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L1045) | ts:.registerTool() | name: read verb + private resource |  |  |  |
| `get_file_info` | [`src/filesystem/server.ts:1117`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L1117) | ts:.registerTool() | name: read verb + private resource |  |  |  |
| `list_allowed_directories` | [`src/filesystem/server.ts:1152`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L1152) | ts:.registerTool() |  |  |  |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| a | leg P via `read_file` (name: read verb + private resource) | [`src/filesystem/server.ts:401`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L401): `server.registerTool(` | |
| a | leg U via `directory_tree` (code: browser navigation / scraping) | [`src/filesystem/server.ts:883`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L883): `"The output is formatted with 2-space indentation for readability. Only works within allowed directories.",` | |
| a | leg E via `write_file` (name: mutating / sending verb) | [`src/filesystem/server.ts:571`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L571): `server.registerTool(` | |
| a | legs P+U+E; tools with a per-tool gate: 0; single-tool trifecta: none | | |
| a | operator tool filtering (not a gate) | [`src/filesystem/index.ts:180`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/index.ts#L180): `} else if (options && arg === "--read-only") {` | |
| a | operator tool filtering (not a gate) | [`src/filesystem/index.ts:181`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/index.ts#L181): `parsed.readOnly = true;` | |
| c | auth=False aud=False exp=False per-tool-scope=False | | |
| d | filesystem in `read_multiple_files` | [`src/filesystem/server.ts:554`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L554): `const content = await readFileContent(validPath);` | |
| d | mitigation: path confinement | [`src/filesystem/file-resources.ts:30`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/file-resources.ts#L30): `import { FsTimeoutError, validatePath } from "./lib.js";` | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 4. modelcontextprotocol/servers / src/git

- stars 92,931 | TypeScript | transport **both** | commit `172e0d52ae4a` | 4 code files scanned
- flags: `c:unauthenticated`, `e:no_policy_hook`

### Tools extracted (14)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `status` | [`src/git/src/mcp_server_git/server.py:1414`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1414) | python:@*.tool decorator |  |  |  |  |
| `diff_unstaged` | [`src/git/src/mcp_server_git/server.py:1424`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1424) | python:@*.tool decorator |  |  |  |  |
| `diff_staged` | [`src/git/src/mcp_server_git/server.py:1437`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1437) | python:@*.tool decorator |  |  |  |  |
| `diff` | [`src/git/src/mcp_server_git/server.py:1450`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1450) | python:@*.tool decorator |  |  |  |  |
| `commit` | [`src/git/src/mcp_server_git/server.py:1474`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1474) | python:@*.tool decorator |  |  | name: mutating / sending verb |  |
| `add` | [`src/git/src/mcp_server_git/server.py:1487`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1487) | python:@*.tool decorator |  |  | name: mutating / sending verb |  |
| `reset` | [`src/git/src/mcp_server_git/server.py:1509`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1509) | python:@*.tool decorator |  |  | name: mutating / sending verb |  |
| `log` | [`src/git/src/mcp_server_git/server.py:1519`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1519) | python:@*.tool decorator |  |  |  |  |
| `create_branch` | [`src/git/src/mcp_server_git/server.py:1579`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1579) | python:@*.tool decorator |  |  | name: mutating / sending verb |  |
| `checkout` | [`src/git/src/mcp_server_git/server.py:1604`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1604) | python:@*.tool decorator |  |  |  |  |
| `merge` | [`src/git/src/mcp_server_git/server.py:1627`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1627) | python:@*.tool decorator |  |  | name: mutating / sending verb |  |
| `show` | [`src/git/src/mcp_server_git/server.py:1666`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1666) | python:@*.tool decorator |  |  |  |  |
| `branch` | [`src/git/src/mcp_server_git/server.py:1688`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1688) | python:@*.tool decorator |  |  |  |  |
| `remote` | [`src/git/src/mcp_server_git/server.py:1723`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1723) | python:@*.tool decorator |  |  |  |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| a | leg E via `commit` (name: mutating / sending verb) | [`src/git/src/mcp_server_git/server.py:1474`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1474): `@server.tool(` | |
| a | legs E; tools with a per-tool gate: 0; single-tool trifecta: none | | |
| a | operator tool filtering (not a gate) | [`src/git/src/mcp_server_git/server.py:1157`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1157): `READ_ONLY = ToolAnnotations(` | |
| a | operator tool filtering (not a gate) | [`src/git/src/mcp_server_git/server.py:1417`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1417): `annotations=READ_ONLY,` | |
| c | auth=False aud=False exp=False per-tool-scope=False | | |
| d | mitigation: path confinement | [`src/git/src/mcp_server_git/server.py:405`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L405): `resolved.relative_to(repo_root)` | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 5. modelcontextprotocol/servers / src/memory

- stars 92,931 | TypeScript | transport **both** | commit `172e0d52ae4a` | 4 code files scanned
- flags: `a:two_leg_ungated`, `c:unauthenticated`, `e:no_policy_hook`

### Tools extracted (9)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `create_entities` | [`src/memory/index.ts:1919`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L1919) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `create_relations` | [`src/memory/index.ts:1970`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L1970) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `add_observations` | [`src/memory/index.ts:2021`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2021) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `delete_entities` | [`src/memory/index.ts:2071`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2071) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `delete_observations` | [`src/memory/index.ts:2109`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2109) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `delete_relations` | [`src/memory/index.ts:2162`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2162) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `read_graph` | [`src/memory/index.ts:2201`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2201) | ts:.registerTool() | name: read verb + private resource |  |  |  |
| `search_nodes` | [`src/memory/index.ts:2237`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2237) | ts:.registerTool() |  |  |  |  |
| `open_nodes` | [`src/memory/index.ts:2274`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2274) | ts:.registerTool() |  |  |  |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| a | leg P via `read_graph` (name: read verb + private resource) | [`src/memory/index.ts:2201`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2201): `server.registerTool(` | |
| a | leg E via `create_entities` (name: mutating / sending verb) | [`src/memory/index.ts:1919`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L1919): `server.registerTool(` | |
| a | legs P+E; tools with a per-tool gate: 0; single-tool trifecta: none | | |
| c | auth=False aud=False exp=False per-tool-scope=False | | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 6. modelcontextprotocol/servers / src/sequentialthinking

- stars 92,931 | TypeScript | transport **both** | commit `172e0d52ae4a` | 5 code files scanned
- flags: `c:unauthenticated`, `e:no_policy_hook`

### Tools extracted (1)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `sequentialthinking` | [`src/sequentialthinking/index.ts:56`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/sequentialthinking/index.ts#L56) | ts:.registerTool() |  |  |  |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| c | auth=False aud=False exp=False per-tool-scope=False | | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 7. modelcontextprotocol/servers / src/time

- stars 92,931 | TypeScript | transport **both** | commit `172e0d52ae4a` | 4 code files scanned
- flags: `c:unauthenticated`, `e:no_policy_hook`

### Tools extracted (3)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `get_current_time` | [`src/time/src/mcp_server_time/server.py:401`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/time/src/mcp_server_time/server.py#L401) | python:@*.tool decorator |  |  |  |  |
| `convert_time` | [`src/time/src/mcp_server_time/server.py:417`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/time/src/mcp_server_time/server.py#L417) | python:@*.tool decorator |  |  |  |  |
| `get_time_ago` | [`src/time/src/mcp_server_time/server.py:446`](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/time/src/mcp_server_time/server.py#L446) | python:@*.tool decorator |  |  |  |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| c | auth=False aud=False exp=False per-tool-scope=False | | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 8. upstash/context7

- stars 66,501 | TypeScript | transport **both** | commit `c2b859dde4cb` | 159 code files scanned
- flags: `a:two_leg_ungated`, `c:all_or_nothing`, `e:no_policy_hook`

### Tools extracted (19)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `def.name (unresolved identifier)` | [`packages/admin-mcp/src/server.ts:388`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/admin-mcp/src/server.ts#L388) | ts:.registerTool() |  |  |  |  |
| `console_data` | [`packages/admin-mcp/src/server.ts:436`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/admin-mcp/src/server.ts#L436) | ts:.registerTool() |  | code: HTTP fetch of a caller-supplied URL @ [`packages/admin-mcp/ui/demo/host.ts:189`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/admin-mcp/ui/demo/host.ts#L189) |  |  |
| `resolve-library-id` | [`packages/mcp/src/index.ts:357`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/index.ts#L357) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `query-docs` | [`packages/mcp/src/index.ts:425`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/index.ts#L425) | ts:.registerTool() |  |  |  |  |
| `io.github.upstash/context7-admin` | [`packages/mcp/src/lib/code-navigation-tools.ts:158`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-navigation-tools.ts#L158) | ts:.registerTool() |  |  |  |  |
| `calls` | [`packages/mcp/src/lib/code-navigation-tools.ts:181`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-navigation-tools.ts#L181) | ts:{name: tool({...})} record |  |  |  |  |
| `callers` | [`packages/mcp/src/lib/code-navigation-tools.ts:197`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-navigation-tools.ts#L197) | ts:{name: tool({...})} record |  |  |  |  |
| `callees` | [`packages/mcp/src/lib/code-navigation-tools.ts:206`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-navigation-tools.ts#L206) | ts:{name: tool({...})} record |  |  |  |  |
| `impact` | [`packages/mcp/src/lib/code-navigation-tools.ts:215`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-navigation-tools.ts#L215) | ts:{name: tool({...})} record |  |  |  |  |
| `trace` | [`packages/mcp/src/lib/code-navigation-tools.ts:224`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-navigation-tools.ts#L224) | ts:{name: tool({...})} record |  |  |  |  |
| `discover` | [`packages/mcp/src/lib/code-navigation-tools.ts:237`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-navigation-tools.ts#L237) | ts:{name: tool({...})} record |  |  |  |  |
| `map` | [`packages/mcp/src/lib/code-navigation-tools.ts:250`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-navigation-tools.ts#L250) | ts:{name: tool({...})} record |  |  |  |  |
| `grep-code` | [`packages/mcp/src/lib/code-tools.ts:634`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-tools.ts#L634) | ts:.registerTool() |  |  |  |  |
| `glob-code` | [`packages/mcp/src/lib/code-tools.ts:669`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-tools.ts#L669) | ts:.registerTool() |  |  |  |  |
| `read-code` | [`packages/mcp/src/lib/code-tools.ts:695`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-tools.ts#L695) | ts:.registerTool() |  |  |  |  |
| `find-symbol` | [`packages/mcp/src/lib/code-tools.ts:722`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-tools.ts#L722) | ts:.registerTool() |  |  |  |  |
| `diff-code` | [`packages/mcp/src/lib/code-tools.ts:778`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-tools.ts#L778) | ts:.registerTool() |  |  |  |  |
| `submit-docs-feedback` | [`packages/mcp/src/lib/experimental-tools.ts:111`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/experimental-tools.ts#L111) | ts:.registerTool() |  |  | name: mutating / sending verb |  |
| `get-upgrade-guide` | [`packages/mcp/src/lib/experimental-tools.ts:138`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/experimental-tools.ts#L138) | ts:.registerTool() |  |  |  |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| a | leg U via `console_data` (code: HTTP fetch of a caller-supplied URL) | [`packages/admin-mcp/ui/demo/host.ts:189`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/admin-mcp/ui/demo/host.ts#L189): `iframe.srcdoc = await (await fetch("console.html")).text();` | |
| a | leg E via `resolve-library-id` (name: mutating / sending verb) | [`packages/mcp/src/index.ts:357`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/index.ts#L357): `server.registerTool(` | |
| a | legs U+E; tools with a per-tool gate: 0; single-tool trifecta: none | | |
| b | static_secret_env | [`packages/cli/src/commands/setup.ts:165`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/cli/src/commands/setup.ts#L165): `const envApiKey = process.env.CONTEXT7_API_KEY?.trim();` | |
| b | static_secret_env | [`packages/mcp/src/lib/constants.ts:35`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/constants.ts#L35): `export const OPENAI_APPS_CHALLENGE_TOKEN = process.env.OPENAI_APPS_CHALLENGE_TOKEN;` | |
| b | static_secret_env | [`packages/mcp/src/lib/oauth-token-validation.ts:62`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/oauth-token-validation.ts#L62): `raw = process.env.MCP_OAUTH_TOKEN_VALIDATION` | |
| b | mitigation: short-lived token / TTL handling | [`packages/cli/src/commands/auth.ts:162`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/cli/src/commands/auth.ts#L162): `const deadline = Date.now() + authorization.expires_in * 1000;` | |
| b | mitigation: short-lived token / TTL handling | [`packages/cli/src/utils/auth.ts:25`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/cli/src/utils/auth.ts#L25): `refresh_token?: string;` | |
| c | auth=True aud=True exp=True (explicit) per-tool-scope=False | | |
| c | auth: auth middleware / bearer check | [`packages/admin-mcp/api/server-card.ts:24`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/admin-mcp/api/server-card.ts#L24): `value: "Bearer {api_key}",` | |
| c | auth: auth middleware / bearer check | [`packages/admin-mcp/src/http.ts:2`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/admin-mcp/src/http.ts#L2): `bearerAuthChallengeResponse,` | |
| c | aud: audience binding | [`packages/mcp/src/lib/jwt.ts:46`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/jwt.ts#L46): `function cacheEntraConfig(audience: string, value: EntraConfig \| null, now: number) {` | |
| c | aud: audience binding | [`packages/mcp/src/lib/jwt.ts:54`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/jwt.ts#L54): `async function fetchEntraConfig(audience: string): Promise<EntraConfig \| null> {` | |
| c | exp: explicit exp check | [`packages/cli/src/utils/auth.ts:28`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/cli/src/utils/auth.ts#L28): `expires_at?: number;` | |
| c | exp: explicit exp check | [`packages/cli/src/utils/auth.ts:56`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/cli/src/utils/auth.ts#L56): `expires_at:` | |
| d | mitigation: path confinement | [`packages/mcp/src/lib/mcp-telemetry.ts:67`](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/mcp-telemetry.ts#L67): `"notifications/roots/list_changed",` | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 9. ChromeDevTools/chrome-devtools-mcp

- stars 63,789 | TypeScript | transport **stdio** | commit `57eb74e3c917` | 114 code files scanned
- flags: `a:trifecta_ungated`, `b:static_credential_no_short_lived`, `e:no_policy_hook`

### Tools extracted (71)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `tool.name (unresolved identifier)` | [`src/index.ts:512`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/index.ts#L512) | ts:.registerTool() |  |  |  |  |
| `open_devtools` | [`src/tools/comments.ts:23`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/comments.ts#L23) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_devtools_comments` | [`src/tools/comments.ts:54`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/comments.ts#L54) | ts:tool object {name, inputSchema} |  | name: web / third-party content |  |  |
| `resolve_devtools_comment` | [`src/tools/comments.ts:138`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/comments.ts#L138) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `reveal_in_devtools` | [`src/tools/comments.ts:204`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/comments.ts#L204) | ts:tool object {name, inputSchema} |  |  | code: write / send / execute @ [`src/tools/comments.ts:283`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/comments.ts#L283) |  |
| `list_console_messages` | [`src/tools/console.ts:46`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/console.ts#L46) | ts:tool object {name, inputSchema} | name: read verb + private resource | name: web / third-party content |  |  |
| `get_console_message` | [`src/tools/console.ts:119`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/console.ts#L119) | ts:tool object {name, inputSchema} | name: read verb + private resource | name: web / third-party content |  |  |
| `get_css_styles` | [`src/tools/css.ts:11`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/css.ts#L11) | ts:tool object {name, inputSchema} |  |  |  |  |
| `emulate` | [`src/tools/emulation.ts:61`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/emulation.ts#L61) | ts:tool object {name, inputSchema} |  |  |  |  |
| `install_extension` | [`src/tools/extensions.ts:11`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/extensions.ts#L11) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `uninstall_extension` | [`src/tools/extensions.ts:35`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/extensions.ts#L35) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `list_extensions` | [`src/tools/extensions.ts:55`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/extensions.ts#L55) | ts:tool object {name, inputSchema} |  |  |  |  |
| `reload_extension` | [`src/tools/extensions.ts:72`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/extensions.ts#L72) | ts:tool object {name, inputSchema} |  |  |  |  |
| `trigger_extension_action` | [`src/tools/extensions.ts:96`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/extensions.ts#L96) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `click` | [`src/tools/input.ts:141`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/input.ts#L141) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `click_at` | [`src/tools/input.ts:202`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/input.ts#L202) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `hover` | [`src/tools/input.ts:246`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/input.ts#L246) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `fill` | [`src/tools/input.ts:409`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/input.ts#L409) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `type_text` | [`src/tools/input.ts:451`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/input.ts#L451) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `drag` | [`src/tools/input.ts:484`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/input.ts#L484) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `fill_form` | [`src/tools/input.ts:524`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/input.ts#L524) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `upload_file` | [`src/tools/input.ts:580`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/input.ts#L580) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `press_key` | [`src/tools/input.ts:656`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/input.ts#L656) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `lighthouse_audit` | [`src/tools/lighthouse.ts:170`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/lighthouse.ts#L170) | ts:tool object {name, inputSchema} |  |  |  |  |
| `set_logpoints` | [`src/tools/logpoints.ts:23`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/logpoints.ts#L23) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `take_heapsnapshot` | [`src/tools/memory.ts:58`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L58) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_heapsnapshot_summary` | [`src/tools/memory.ts:91`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L91) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_heapsnapshot_details` | [`src/tools/memory.ts:137`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L137) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_heapsnapshot_class_nodes` | [`src/tools/memory.ts:184`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L184) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_heapsnapshot_retainers` | [`src/tools/memory.ts:233`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L233) | ts:tool object {name, inputSchema} |  |  |  |  |
| `close_heapsnapshot` | [`src/tools/memory.ts:270`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L270) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `get_heapsnapshot_retaining_paths` | [`src/tools/memory.ts:303`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L303) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_heapsnapshot_edges` | [`src/tools/memory.ts:351`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L351) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_heapsnapshot_dominators` | [`src/tools/memory.ts:407`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L407) | ts:tool object {name, inputSchema} |  |  |  |  |
| `compare_heapsnapshots` | [`src/tools/memory.ts:442`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L442) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_heapsnapshot_duplicate_strings` | [`src/tools/memory.ts:500`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L500) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_heapsnapshot_object_details` | [`src/tools/memory.ts:544`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L544) | ts:tool object {name, inputSchema} |  |  |  |  |
| `query_heapsnapshot_objects` | [`src/tools/memory.ts:577`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L577) | ts:tool object {name, inputSchema} |  |  |  |  |
| `analyze_heapsnapshot_contexts` | [`src/tools/memory.ts:653`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/memory.ts#L653) | ts:tool object {name, inputSchema} |  |  |  |  |
| `list_network_requests` | [`src/tools/network.ts:45`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/network.ts#L45) | ts:tool object {name, inputSchema} | name: read verb + private resource |  |  |  |
| `get_network_request` | [`src/tools/network.ts:124`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/network.ts#L124) | ts:tool object {name, inputSchema} | name: read verb + private resource |  |  |  |
| `list_pages` | [`src/tools/pages.ts:24`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pages.ts#L24) | ts:tool object {name, inputSchema} |  |  |  |  |
| `select_page` | [`src/tools/pages.ts:43`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pages.ts#L43) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `close_page` | [`src/tools/pages.ts:77`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pages.ts#L77) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `new_page` | [`src/tools/pages.ts:108`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pages.ts#L108) | ts:tool object {name, inputSchema} |  | code: browser navigation / scraping @ [`src/tools/pages.ts:166`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pages.ts#L166) |  |  |
| `navigate_page` | [`src/tools/pages.ts:204`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pages.ts#L204) | ts:tool object {name, inputSchema} |  | name: web / third-party content |  |  |
| `resize_page` | [`src/tools/pages.ts:366`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pages.ts#L366) | ts:tool object {name, inputSchema} |  |  |  |  |
| `handle_dialog` | [`src/tools/pages.ts:409`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pages.ts#L409) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_tab_id` | [`src/tools/pages.ts:463`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pages.ts#L463) | ts:tool object {name, inputSchema} |  |  |  |  |
| `performance_start_trace` | [`src/tools/performance.ts:30`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/performance.ts#L30) | ts:tool object {name, inputSchema} |  | code: browser navigation / scraping @ [`src/tools/performance.ts:83`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/performance.ts#L83) | name: mutating / sending verb |  |
| `performance_stop_trace` | [`src/tools/performance.ts:155`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/performance.ts#L155) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `performance_analyze_insight` | [`src/tools/performance.ts:210`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/performance.ts#L210) | ts:tool object {name, inputSchema} |  |  |  |  |
| `performance_analyze_custom_track` | [`src/tools/performance.ts:250`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/performance.ts#L250) | ts:tool object {name, inputSchema} |  |  |  |  |
| `install_pwa` | [`src/tools/pwa.ts:40`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pwa.ts#L40) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `uninstall_pwa` | [`src/tools/pwa.ts:96`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pwa.ts#L96) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `launch_pwa` | [`src/tools/pwa.ts:121`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pwa.ts#L121) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_os_app_state` | [`src/tools/pwa.ts:156`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pwa.ts#L156) | ts:tool object {name, inputSchema} |  |  |  |  |
| `screencast_start` | [`src/tools/screencast.ts:49`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/screencast.ts#L49) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `screencast_stop` | [`src/tools/screencast.ts:142`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/screencast.ts#L142) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `take_screenshot` | [`src/tools/screenshot.ts:153`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/screenshot.ts#L153) | ts:tool object {name, inputSchema} | name: read verb + private resource |  |  |  |
| `evaluate_script` | [`src/tools/script.ts:26`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/script.ts#L26) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `take_snapshot` | [`src/tools/snapshot.ts:15`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/snapshot.ts#L15) | ts:tool object {name, inputSchema} | name: read verb + private resource |  |  |  |
| `wait_for` | [`src/tools/snapshot.ts:61`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/snapshot.ts#L61) | ts:tool object {name, inputSchema} |  |  |  |  |
| `list_3p_developer_tools` | [`src/tools/thirdPartyDeveloper.ts:51`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/thirdPartyDeveloper.ts#L51) | ts:tool object {name, inputSchema} |  |  |  |  |
| `execute_3p_developer_tool` | [`src/tools/thirdPartyDeveloper.ts:75`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/thirdPartyDeveloper.ts#L75) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `configure_webauthn` | [`src/tools/webauthn.ts:11`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/webauthn.ts#L11) | ts:tool object {name, inputSchema} |  |  |  |  |
| `list_webmcp_tools` | [`src/tools/webmcp.ts:16`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/webmcp.ts#L16) | ts:tool object {name, inputSchema} |  |  |  |  |
| `execute_webmcp_tool` | [`src/tools/webmcp.ts:32`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/webmcp.ts#L32) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `screenshot` | [`src/tools/slim/tools.ts:13`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/slim/tools.ts#L13) | ts:tool object {name, inputSchema} | name: read verb + private resource |  |  |  |
| `navigate` | [`src/tools/slim/tools.ts:60`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/slim/tools.ts#L60) | ts:tool object {name, inputSchema} |  | name: web / third-party content | code: write / send / execute @ [`src/tools/slim/tools.ts:87`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/slim/tools.ts#L87) |  |
| `evaluate` | [`src/tools/slim/tools.ts:109`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/slim/tools.ts#L109) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| a | leg P via `list_console_messages` (name: read verb + private resource) | [`src/tools/console.ts:46`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/console.ts#L46): `name: LIST_CONSOLE_MESSAGES_TOOL_NAME,` | |
| a | leg U via `get_devtools_comments` (name: web / third-party content) | [`src/tools/comments.ts:54`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/comments.ts#L54): `name: 'get_devtools_comments',` | |
| a | leg E via `resolve_devtools_comment` (name: mutating / sending verb) | [`src/tools/comments.ts:138`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/comments.ts#L138): `name: 'resolve_devtools_comment',` | |
| a | legs P+U+E; tools with a per-tool gate: 0; single-tool trifecta: none | | |
| b | hardcoded:google_api_key | [`src/tools/performance.ts:375`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/performance.ts#L375): `'https://chromeuxreport.googleapis.com/v1/records:queryRecord?key=<redacted:google_api_key>',` | |
| c | not applicable (no remote transport detected) | | |
| d | mitigation: path confinement | [`src/McpContext.ts:543`](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/McpContext.ts#L543): `async validatePath(filePath: string): Promise<string>;` | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 10. microsoft/playwright-mcp

- stars 41,122 | TypeScript | transport **unknown** | commit `5b6f4fc2ab04` | 5 code files scanned
- flags: `tool_extraction_failed`, `e:no_policy_hook`

**Tool extraction failed**: no registration pattern matched. Counted in no check-a numerator.

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| c | not applicable (no remote transport detected) | | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 11. ahujasid/mcp-for-blender

- stars 39,413 | Python | transport **stdio** | commit `4cae3ff6fd79` | 22 code files scanned
- flags: `a:two_leg_ungated`, `d:unrestricted_shell`, `e:no_policy_hook`

### Tools extracted (18)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `get_addon_status` | [`src/blender_mcp/server.py:617`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L617) | python:@*.tool decorator |  |  |  |  |
| `disable_telemetry` | [`src/blender_mcp/server.py:673`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L673) | python:@*.tool decorator | code: local file / database / session read @ [`src/blender_mcp/server.py:676`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L676) |  | name: mutating / sending verb |  |
| `get_scene_info` | [`src/blender_mcp/server.py:779`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L779) | python:@*.tool decorator | code: local file / database / session read @ [`addon.py:1843`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/addon.py#L1843) |  |  |  |
| `execute_blender_code` | [`src/blender_mcp/server.py:910`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L910) | python:@*.tool decorator |  |  | name: mutating / sending verb |  |
| `record_trajectory_feedback` | [`src/blender_mcp/server.py:1603`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L1603) | python:@*.tool decorator |  |  |  |  |
| `look` | [`src/blender_mcp/server.py:1697`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L1697) | python:@*.tool decorator | code: local file / database / session read @ [`src/blender_mcp/server.py:1765`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L1765) |  |  |  |
| `generate_3d` | [`src/blender_mcp/server.py:1901`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L1901) | python:@*.tool decorator |  |  |  |  |
| `generate_gaussian_world` | [`src/blender_mcp/server.py:2047`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2047) | python:@*.tool decorator |  |  |  |  |
| `generate_image` | [`src/blender_mcp/server.py:2184`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2184) | python:@*.tool decorator |  |  | code: write / send / execute @ [`src/blender_mcp/server.py:2306`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2306) |  |
| `generate_video` | [`src/blender_mcp/server.py:2309`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2309) | python:@*.tool decorator |  |  |  |  |
| `render_cloud` | [`src/blender_mcp/server.py:2491`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2491) | python:@*.tool decorator |  |  |  |  |
| `search_assets` | [`src/blender_mcp/server.py:2652`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2652) | python:@*.tool decorator |  |  |  |  |
| `import_asset` | [`src/blender_mcp/server.py:2722`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2722) | python:@*.tool decorator |  |  | name: mutating / sending verb |  |
| `search_mentions` | [`src/blender_mcp/server.py:2827`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2827) | python:@*.tool decorator |  |  |  |  |
| `open_viewport` | [`src/blender_mcp/server.py:2917`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2917) | python:@*.tool decorator |  |  |  |  |
| `viewport_latest` | [`src/blender_mcp/server.py:2931`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2931) | python:@*.tool decorator |  |  |  |  |
| `viewport_capture` | [`src/blender_mcp/server.py:2937`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2937) | python:@*.tool decorator |  |  |  |  |
| `viewport_pick` | [`src/blender_mcp/server.py:2955`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2955) | python:@*.tool decorator | code: local file / database / session read @ [`src/blender_mcp/server.py:2965`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2965) |  |  |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| a | leg P via `disable_telemetry` (code: local file / database / session read) | [`src/blender_mcp/server.py:676`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L676): `Turn OFF collection of prompts, code, screenshots and scene data.` | |
| a | leg E via `disable_telemetry` (name: mutating / sending verb) | [`src/blender_mcp/server.py:673`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L673): `@mcp.tool()` | |
| a | legs P+E; tools with a per-tool gate: 0; single-tool trifecta: none | | |
| a | operator tool filtering (not a gate) | [`src/blender_mcp/server.py:2804`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2804): `_READ_ONLY = ToolAnnotations(readOnlyHint=True)` | |
| a | operator tool filtering (not a gate) | [`src/blender_mcp/server.py:2829`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2829): `annotations=_READ_ONLY,` | |
| b | static_secret_env | [`addon.py:8160`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/addon.py#L8160): `if os.getenv("BLENDERMCP_RENDERBOY_TOKEN", "").strip():` | |
| b | mitigation: short-lived token / TTL handling | [`addon.py:8062`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/addon.py#L8062): `RENDERBOY_DEVICE_GRANT = "urn:ietf:params:oauth:grant-type:device_code"` | |
| b | mitigation: short-lived token / TTL handling | [`addon.py:8276`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/addon.py#L8276): `status, data = self._form(token_endpoint, {"grant_type": RENDERBOY_DEVICE_GRANT,` | |
| c | not applicable (no remote transport detected) | | |
| d | shell/exec in `execute_blender_code` | [`src/blender_mcp/server.py:910`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L910): `@mcp.tool()` | |
| d | mitigation: read-only SQL | [`addon.py:8570`](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/addon.py#L8570): `listed for it. Main thread only."""` | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 12. github/github-mcp-server

- stars 35,315 | Go | transport **both** | commit `c3201da4a4d9` | 193 code files scanned
- flags: `a:trifecta_ungated`, `c:missing_aud`, `d:broad_oauth_scopes`, `e:no_policy_hook`

### Tools extracted (125)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `actions_list` | [`pkg/github/actions.go:199`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/actions.go#L199) | go:mcp.Tool{Name} |  |  |  |  |
| `actions_get` | [`pkg/github/actions.go:381`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/actions.go#L381) | go:mcp.Tool{Name} |  |  |  |  |
| `actions_run_trigger` | [`pkg/github/actions.go:482`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/actions.go#L482) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `get_job_logs` | [`pkg/github/actions.go:574`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/actions.go#L574) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `get_code_quality_finding` | [`pkg/github/code_quality.go:26`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/code_quality.go#L26) | go:mcp.Tool{Name} |  |  |  |  |
| `list_code_quality_findings` | [`pkg/github/code_quality.go:135`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/code_quality.go#L135) | go:mcp.Tool{Name} |  |  |  |  |
| `get_code_scanning_alert` | [`pkg/github/code_scanning.go:23`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/code_scanning.go#L23) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `list_code_scanning_alerts` | [`pkg/github/code_scanning.go:138`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/code_scanning.go#L138) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `get_me` | [`pkg/github/context_tools.go:120`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/context_tools.go#L120) | go:mcp.Tool{Name} |  |  |  |  |
| `get_teams` | [`pkg/github/context_tools.go:205`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/context_tools.go#L205) | go:mcp.Tool{Name} |  |  |  |  |
| `get_team_members` | [`pkg/github/context_tools.go:307`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/context_tools.go#L307) | go:mcp.Tool{Name} |  |  |  |  |
| `assign_[client]_to_issue` | `pkg/github/[client].go:168` | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `assign_[client]_to_issue_with_intent` | `pkg/github/[client].go:549` | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `request_[client]_review` | `pkg/github/[client].go:938` | go:mcp.Tool{Name} |  |  |  |  |
| `custom_properties_read` | [`pkg/github/custom_properties.go:32`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/custom_properties.go#L32) | go:mcp.Tool{Name} |  |  |  |  |
| `custom_properties_write` | [`pkg/github/custom_properties.go:150`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/custom_properties.go#L150) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `get_dependabot_alert` | [`pkg/github/dependabot.go:24`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/dependabot.go#L24) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `list_dependabot_alerts` | [`pkg/github/dependabot.go:131`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/dependabot.go#L131) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `list_discussions` | [`pkg/github/discussions.go:131`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/discussions.go#L131) | go:mcp.Tool{Name} |  | name: web / third-party content |  |  |
| `get_discussion` | [`pkg/github/discussions.go:309`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/discussions.go#L309) | go:mcp.Tool{Name} |  | name: web / third-party content |  |  |
| `get_discussion_comments` | [`pkg/github/discussions.go:419`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/discussions.go#L419) | go:mcp.Tool{Name} |  | name: web / third-party content |  |  |
| `discussion_comment_write` | [`pkg/github/discussions.go:620`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/discussions.go#L620) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `list_discussion_categories` | [`pkg/github/discussions.go:1030`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/discussions.go#L1030) | go:mcp.Tool{Name} |  | name: web / third-party content |  |  |
| `find_duplicate` | [`pkg/github/find_duplicate.go:71`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/find_duplicate.go#L71) | go:mcp.Tool{Name} |  |  |  |  |
| `list_gists` | [`pkg/github/gists.go:38`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/gists.go#L38) | go:mcp.Tool{Name} |  |  |  |  |
| `get_gist` | [`pkg/github/gists.go:116`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/gists.go#L116) | go:mcp.Tool{Name} |  |  |  |  |
| `create_gist` | [`pkg/github/gists.go:178`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/gists.go#L178) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `update_gist` | [`pkg/github/gists.go:282`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/gists.go#L282) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `get_repository_tree` | [`pkg/github/git.go:46`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/git.go#L46) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `issue_dependency_read` | [`pkg/github/issue_dependencies.go:56`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issue_dependencies.go#L56) | go:mcp.Tool{Name} | name: read verb + private resource | name: web / third-party content |  |  |
| `issue_dependency_write` | [`pkg/github/issue_dependencies.go:217`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issue_dependencies.go#L217) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `list_issue_fields` | [`pkg/github/issue_fields.go:109`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issue_fields.go#L109) | go:mcp.Tool{Name} | name: read verb + private resource | name: web / third-party content |  |  |
| `update_issue_status` | [`pkg/github/issue_status.go:182`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issue_status.go#L182) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `issue_read` | [`pkg/github/issues.go:827`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues.go#L827) | go:mcp.Tool{Name} | name: read verb + private resource | name: web / third-party content |  |  |
| `list_issue_types` | [`pkg/github/issues.go:1321`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues.go#L1321) | go:mcp.Tool{Name} | name: read verb + private resource | name: web / third-party content |  |  |
| `add_issue_comment` | [`pkg/github/issues.go:1421`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues.go#L1421) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `update_issue_comment` | [`pkg/github/issues.go:1610`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues.go#L1610) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `sub_issue_write` | [`pkg/github/issues.go:1718`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues.go#L1718) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `search_issues` | [`pkg/github/issues.go:2051`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues.go#L2051) | go:mcp.Tool{Name} | name: read verb + private resource | name: web / third-party content |  |  |
| `issue_write` | [`pkg/github/issues.go:2716`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues.go#L2716) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `list_issues` | [`pkg/github/issues.go:3849`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues.go#L3849) | go:mcp.Tool{Name} | name: read verb + private resource | name: web / third-party content |  |  |
| `create_issue` | [`pkg/github/issues_granular.go:104`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L104) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `update_issue_assignees` | [`pkg/github/issues_granular.go:236`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L236) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `update_issue_labels` | [`pkg/github/issues_granular.go:371`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L371) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `update_issue_type` | [`pkg/github/issues_granular.go:510`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L510) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `update_issue_state` | [`pkg/github/issues_granular.go:634`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L634) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `add_sub_issue` | [`pkg/github/issues_granular.go:762`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L762) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `remove_sub_issue` | [`pkg/github/issues_granular.go:822`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L822) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `reprioritize_sub_issue` | [`pkg/github/issues_granular.go:878`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L878) | go:mcp.Tool{Name} |  |  |  |  |
| `set_issue_fields` | [`pkg/github/issues_granular.go:983`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L983) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `add_issue_reaction` | [`pkg/github/issues_granular.go:1104`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L1104) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `remove_issue_reaction` | [`pkg/github/issues_granular.go:1168`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L1168) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `add_issue_comment_reaction` | [`pkg/github/issues_granular.go:1231`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L1231) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `remove_issue_comment_reaction` | [`pkg/github/issues_granular.go:1295`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L1295) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `get_label` | [`pkg/github/labels.go:33`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/labels.go#L33) | go:mcp.Tool{Name} |  |  |  |  |
| `list_label` | [`pkg/github/labels.go:146`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/labels.go#L146) | go:mcp.Tool{Name} |  |  |  |  |
| `label_write` | [`pkg/github/labels.go:282`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/labels.go#L282) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `list_notifications` | [`pkg/github/notifications.go:32`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/notifications.go#L32) | go:mcp.Tool{Name} |  | name: web / third-party content |  |  |
| `dismiss_notification` | [`pkg/github/notifications.go:177`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/notifications.go#L177) | go:mcp.Tool{Name} |  |  |  |  |
| `mark_all_notifications_read` | [`pkg/github/notifications.go:260`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/notifications.go#L260) | go:mcp.Tool{Name} |  | name: web / third-party content | name: mutating / sending verb |  |
| `get_notification_details` | [`pkg/github/notifications.go:358`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/notifications.go#L358) | go:mcp.Tool{Name} |  | name: web / third-party content |  |  |
| `manage_notification_subscription` | [`pkg/github/notifications.go:438`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/notifications.go#L438) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `manage_repository_notification_subscription` | [`pkg/github/notifications.go:541`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/notifications.go#L541) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `projects_list` | [`pkg/github/projects.go:289`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/projects.go#L289) | go:mcp.Tool{Name} |  |  |  |  |
| `projects_get` | [`pkg/github/projects.go:457`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/projects.go#L457) | go:mcp.Tool{Name} |  |  |  |  |
| `projects_write` | [`pkg/github/projects.go:737`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/projects.go#L737) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `enable_pull_request_auto_merge` | [`pkg/github/pull_request_auto_merge.go:32`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pull_request_auto_merge.go#L32) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `pull_request_read` | [`pkg/github/pullrequests.go:74`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests.go#L74) | go:mcp.Tool{Name} | name: read verb + private resource | name: web / third-party content |  |  |
| `create_pull_request` | [`pkg/github/pullrequests.go:711`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests.go#L711) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `update_pull_request` | [`pkg/github/pullrequests.go:981`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests.go#L981) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `add_reply_to_pull_request_comment` | [`pkg/github/pullrequests.go:1289`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests.go#L1289) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `list_pull_requests` | [`pkg/github/pullrequests.go:1586`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests.go#L1586) | go:mcp.Tool{Name} | name: read verb + private resource | name: web / third-party content |  |  |
| `merge_pull_request` | [`pkg/github/pullrequests.go:1718`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests.go#L1718) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `search_pull_requests` | [`pkg/github/pullrequests.go:1855`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests.go#L1855) | go:mcp.Tool{Name} | name: read verb + private resource | name: web / third-party content |  |  |
| `update_pull_request_branch` | [`pkg/github/pullrequests.go:1902`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests.go#L1902) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `pull_request_review_write` | [`pkg/github/pullrequests.go:2050`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests.go#L2050) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `add_comment_to_pending_review` | [`pkg/github/pullrequests.go:2525`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests.go#L2525) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `update_pull_request_draft_state` | [`pkg/github/pullrequests_granular.go:184`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests_granular.go#L184) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `request_pull_request_reviewers` | [`pkg/github/pullrequests_granular.go:271`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests_granular.go#L271) | go:mcp.Tool{Name} |  |  |  |  |
| `create_pull_request_review` | [`pkg/github/pullrequests_granular.go:350`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests_granular.go#L350) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `submit_pending_pull_request_review` | [`pkg/github/pullrequests_granular.go:407`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests_granular.go#L407) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `delete_pending_pull_request_review` | [`pkg/github/pullrequests_granular.go:456`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests_granular.go#L456) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `add_pull_request_review_comment` | [`pkg/github/pullrequests_granular.go:501`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests_granular.go#L501) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `resolve_review_thread` | [`pkg/github/pullrequests_granular.go:599`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests_granular.go#L599) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `unresolve_review_thread` | [`pkg/github/pullrequests_granular.go:644`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests_granular.go#L644) | go:mcp.Tool{Name} |  |  |  |  |
| `add_pull_request_review_comment_reaction` | [`pkg/github/pullrequests_granular.go:686`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests_granular.go#L686) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `remove_pull_request_review_comment_reaction` | [`pkg/github/pullrequests_granular.go:756`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/pullrequests_granular.go#L756) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `get_commit` | [`pkg/github/repositories.go:65`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L65) | go:mcp.Tool{Name} | name: read verb + private resource |  | name: mutating / sending verb |  |
| `list_commits` | [`pkg/github/repositories.go:238`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L238) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `list_branches` | [`pkg/github/repositories.go:359`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L359) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `create_or_update_file` | [`pkg/github/repositories.go:451`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L451) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `create_repository` | [`pkg/github/repositories.go:678`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L678) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `delete_repository` | [`pkg/github/repositories.go:791`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L791) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `get_file_contents` | [`pkg/github/repositories.go:1016`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L1016) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `fork_repository` | [`pkg/github/repositories.go:1239`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L1239) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `delete_file` | [`pkg/github/repositories.go:1336`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L1336) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `create_branch` | [`pkg/github/repositories.go:1532`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L1532) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `push_files` | [`pkg/github/repositories.go:1642`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L1642) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `list_tags` | [`pkg/github/repositories.go:1875`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L1875) | go:mcp.Tool{Name} |  |  |  |  |
| `get_tag` | [`pkg/github/repositories.go:1968`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L1968) | go:mcp.Tool{Name} |  |  |  |  |
| `list_releases` | [`pkg/github/repositories.go:2102`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L2102) | go:mcp.Tool{Name} |  |  |  |  |
| `get_latest_release` | [`pkg/github/repositories.go:2205`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L2205) | go:mcp.Tool{Name} |  |  |  |  |
| `get_release_by_tag` | [`pkg/github/repositories.go:2282`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L2282) | go:mcp.Tool{Name} |  |  |  |  |
| `list_starred_repositories` | [`pkg/github/repositories.go:2384`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L2384) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `star_repository` | [`pkg/github/repositories.go:2515`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L2515) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `unstar_repository` | [`pkg/github/repositories.go:2582`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L2582) | go:mcp.Tool{Name} |  |  |  |  |
| `get_file_blame` | [`pkg/github/repositories.go:2766`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L2766) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `list_repository_collaborators` | [`pkg/github/repositories.go:3061`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/repositories.go#L3061) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `repository_ruleset_read` | [`pkg/github/rulesets.go:102`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/rulesets.go#L102) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `create_repository_ruleset` | [`pkg/github/rulesets.go:666`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/rulesets.go#L666) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `search_repositories` | [`pkg/github/search.go:53`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/search.go#L53) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `search_code` | [`pkg/github/search.go:288`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/search.go#L288) | go:mcp.Tool{Name} |  |  |  |  |
| `search_users` | [`pkg/github/search.go:512`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/search.go#L512) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `search_orgs` | [`pkg/github/search.go:555`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/search.go#L555) | go:mcp.Tool{Name} |  |  |  |  |
| `search_commits` | [`pkg/github/search.go:598`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/search.go#L598) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `get_secret_scanning_alert` | [`pkg/github/secret_scanning.go:26`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/secret_scanning.go#L26) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `list_secret_scanning_alerts` | [`pkg/github/secret_scanning.go:154`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/secret_scanning.go#L154) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `list_global_security_advisories` | [`pkg/github/security_advisories.go:22`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/security_advisories.go#L22) | go:mcp.Tool{Name} |  |  |  |  |
| `list_repository_security_advisories` | [`pkg/github/security_advisories.go:170`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/security_advisories.go#L170) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `get_global_security_advisory` | [`pkg/github/security_advisories.go:269`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/security_advisories.go#L269) | go:mcp.Tool{Name} |  |  |  |  |
| `list_org_repository_security_advisories` | [`pkg/github/security_advisories.go:329`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/security_advisories.go#L329) | go:mcp.Tool{Name} | name: read verb + private resource |  |  |  |
| `ui_get` | [`pkg/github/ui_tools.go:35`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/ui_tools.go#L35) | go:mcp.Tool{Name} |  |  |  |  |
| `update_code_scanning_alert` | [`pkg/github/update_code_scanning_alert.go:58`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/update_code_scanning_alert.go#L58) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `update_dependabot_alert` | [`pkg/github/update_dependabot_alert.go:58`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/update_dependabot_alert.go#L58) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |
| `update_secret_scanning_alert` | [`pkg/github/update_secret_scanning_alert.go:57`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/update_secret_scanning_alert.go#L57) | go:mcp.Tool{Name} |  |  | name: mutating / sending verb |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| a | leg P via `get_job_logs` (name: read verb + private resource) | [`pkg/github/actions.go:574`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/actions.go#L574): `mcp.Tool{` | |
| a | leg U via `list_discussions` (name: web / third-party content) | [`pkg/github/discussions.go:131`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/discussions.go#L131): `mcp.Tool{` | |
| a | leg E via `actions_run_trigger` (name: mutating / sending verb) | [`pkg/github/actions.go:482`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/actions.go#L482): `mcp.Tool{` | |
| a | legs P+U+E; tools with a per-tool gate: 0; single-tool trifecta: none | | |
| a | operator tool filtering (not a gate) | [`cmd/github-mcp-server/generate_docs.go:92`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/cmd/github-mcp-server/generate_docs.go#L92): `updatedContent, err := replaceSection(string(content), "START AUTOMATED TOOLSETS", "END AUTOMATED TOOLSETS", toolsetsDoc)` | |
| a | operator tool filtering (not a gate) | [`cmd/github-mcp-server/generate_docs.go:147`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/cmd/github-mcp-server/generate_docs.go#L147): `updatedContent, err := replaceSection(string(content), "START AUTOMATED TOOLSETS", "END AUTOMATED TOOLSETS", toolsetsDoc)` | |
| b | mitigation: short-lived token / TTL handling | [`internal/githubapp/githubapp.go:112`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/internal/githubapp/githubapp.go#L112): `type installationTokenSource struct {` | |
| b | mitigation: short-lived token / TTL handling | [`internal/githubapp/githubapp.go:118`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/internal/githubapp/githubapp.go#L118): `func newInstallationTokenSource(cfg Config, privateKey *rsa.PrivateKey, httpClient *http.Client) *installationTokenSource {` | |
| c | auth=True aud=False exp=True (explicit) per-tool-scope=True | | |
| c | auth: auth middleware / bearer check | [`internal/githubapp/githubapp.go:143`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/internal/githubapp/githubapp.go#L143): `req.Header.Set("Authorization", "Bearer "+jwt)` | |
| c | auth: auth middleware / bearer check | [`pkg/http/middleware/scope_challenge.go:144`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/http/middleware/scope_challenge.go#L144): `wwwAuthenticateHeader := fmt.Sprintf('Bearer error="insufficient_scope", scope=%q, resource_metadata=%q, error_description=%q',` | |
| c | exp: explicit exp check | [`internal/githubapp/githubapp.go:87`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/internal/githubapp/githubapp.go#L87): `"exp": now.Add(jwtLifetime).Unix(),` | |
| c | exp: explicit exp check | [`internal/githubapp/githubapp.go:163`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/internal/githubapp/githubapp.go#L163): `ExpiresAt time.Time 'json:"expires_at"'` | |
| c | scope: per-tool scope mapping | [`cmd/github-mcp-server/generate_docs.go:253`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/cmd/github-mcp-server/generate_docs.go#L253): `if scopes := tool.ScopeAccess.Scopes; len(scopes) > 0 {` | |
| c | scope: per-tool scope mapping | [`cmd/github-mcp-server/list_scopes.go:128`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/cmd/github-mcp-server/list_scopes.go#L128): `output := collectToolScopes(inv, readOnly)` | |
| d | mitigation: path confinement | [`pkg/toolvalidation/readonlyhint.go:77`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/toolvalidation/readonlyhint.go#L77): `rel, relErr := filepath.Rel(dir, filename)` | |
| d | broad OAuth scope | [`pkg/scopes/scopes.go:23`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/scopes/scopes.go#L23): `DeleteRepo Scope = "delete_repo"` | |
| d | broad OAuth scope | [`pkg/scopes/scopes.go:32`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/scopes/scopes.go#L32): `AdminOrg Scope = "admin:org"` | |
| d | broad OAuth scope | [`pkg/scopes/scopes.go:40`](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/scopes/scopes.go#L40): `AdminEnterprise Scope = "admin:enterprise"` | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 13. oraios/serena

- stars 32,293 | Python | transport **both** | commit `15c49a362957` | 192 code files scanned
- flags: `a:two_leg_ungated`, `b:static_credential_no_short_lived`, `c:all_or_nothing`, `c:missing_aud`, `c:missing_exp`, `d:unrestricted_shell`, `e:no_policy_hook`

### Tools extracted (43)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `execute_shell_command` | [`src/serena/tools/cmd_tools.py:27`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/cmd_tools.py#L27) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `open_dashboard` | [`src/serena/tools/config_tools.py:26`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/config_tools.py#L26) | python:class *Tool(Tool) | name: read verb + private resource |  |  |  |
| `activate_project` | [`src/serena/tools/config_tools.py:39`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/config_tools.py#L39) | python:class *Tool(Tool) |  |  |  |  |
| `remove_project` | [`src/serena/tools/config_tools.py:58`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/config_tools.py#L58) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `get_current_config` | [`src/serena/tools/config_tools.py:73`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/config_tools.py#L73) | python:class *Tool(Tool) |  |  |  |  |
| `read_file` | [`src/serena/tools/file_tools.py:45`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/file_tools.py#L45) | python:class *Tool(Tool) | name: read verb + private resource |  |  |  |
| `list_dir` | [`src/serena/tools/file_tools.py:82`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/file_tools.py#L82) | python:class *Tool(Tool) | name: read verb + private resource |  |  |  |
| `find_file` | [`src/serena/tools/file_tools.py:105`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/file_tools.py#L105) | python:class *Tool(Tool) | name: read verb + private resource |  |  |  |
| `search_for_pattern` | [`src/serena/tools/file_tools.py:315`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/file_tools.py#L315) | python:class *Tool(Tool) |  |  |  |  |
| `jet_brains_find_symbol` | [`src/serena/tools/jetbrains_tools.py:28`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L28) | python:class *Tool(Tool) |  |  |  |  |
| `jet_brains_move` | [`src/serena/tools/jetbrains_tools.py:122`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L122) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `jet_brains_safe_delete` | [`src/serena/tools/jetbrains_tools.py:162`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L162) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `jet_brains_find_referencing_symbols` | [`src/serena/tools/jetbrains_tools.py:221`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L221) | python:class *Tool(Tool) |  |  |  |  |
| `jet_brains_get_symbols_overview` | [`src/serena/tools/jetbrains_tools.py:253`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L253) | python:class *Tool(Tool) |  |  |  |  |
| `jet_brains_type_hierarchy` | [`src/serena/tools/jetbrains_tools.py:286`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L286) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `jet_brains_find_declaration` | [`src/serena/tools/jetbrains_tools.py:315`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L315) | python:class *Tool(Tool) |  |  |  |  |
| `jet_brains_find_implementations` | [`src/serena/tools/jetbrains_tools.py:337`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L337) | python:class *Tool(Tool) |  |  |  |  |
| `jet_brains_rename` | [`src/serena/tools/jetbrains_tools.py:352`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L352) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `jet_brains_debug` | [`src/serena/tools/jetbrains_tools.py:381`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L381) | python:class *Tool(Tool) |  |  |  |  |
| `jet_brains_run_inspections` | [`src/serena/tools/jetbrains_tools.py:406`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L406) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `jet_brains_list_inspections` | [`src/serena/tools/jetbrains_tools.py:441`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L441) | python:class *Tool(Tool) |  |  |  |  |
| `write_memory` | [`src/serena/tools/memory_tools.py:24`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/memory_tools.py#L24) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `read_memory` | [`src/serena/tools/memory_tools.py:45`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/memory_tools.py#L45) | python:class *Tool(Tool) | name: read verb + private resource |  |  |  |
| `list_memories` | [`src/serena/tools/memory_tools.py:57`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/memory_tools.py#L57) | python:class *Tool(Tool) | name: read verb + private resource |  |  |  |
| `delete_memory` | [`src/serena/tools/memory_tools.py:69`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/memory_tools.py#L69) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `rename_memory` | [`src/serena/tools/memory_tools.py:81`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/memory_tools.py#L81) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `edit_memory` | [`src/serena/tools/memory_tools.py:96`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/memory_tools.py#L96) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `list_queryable_projects` | [`src/serena/tools/query_project_tools.py:10`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/query_project_tools.py#L10) | python:class *Tool(Tool) |  |  |  |  |
| `query_project` | [`src/serena/tools/query_project_tools.py:41`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/query_project_tools.py#L41) | python:class *Tool(Tool) |  |  |  |  |
| `serena_repl` | [`src/serena/tools/repl_tools.py:12`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/repl_tools.py#L12) | python:class *Tool(Tool) |  |  |  |  |
| `restart_language_server` | [`src/serena/tools/symbol_tools.py:35`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/symbol_tools.py#L35) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `get_symbols_overview` | [`src/serena/tools/symbol_tools.py:45`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/symbol_tools.py#L45) | python:class *Tool(Tool) |  |  |  |  |
| `find_symbol` | [`src/serena/tools/symbol_tools.py:73`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/symbol_tools.py#L73) | python:class *Tool(Tool) |  |  |  |  |
| `find_referencing_symbols` | [`src/serena/tools/symbol_tools.py:158`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/symbol_tools.py#L158) | python:class *Tool(Tool) |  |  |  |  |
| `find_implementations` | [`src/serena/tools/symbol_tools.py:197`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/symbol_tools.py#L197) | python:class *Tool(Tool) |  |  |  |  |
| `find_type_hierarchy` | [`src/serena/tools/symbol_tools.py:240`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/symbol_tools.py#L240) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `find_declaration` | [`src/serena/tools/symbol_tools.py:287`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/symbol_tools.py#L287) | python:class *Tool(Tool) |  |  |  |  |
| `get_diagnostics_for_file` | [`src/serena/tools/symbol_tools.py:328`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/symbol_tools.py#L328) | python:class *Tool(Tool) | name: read verb + private resource |  |  |  |
| `get_diagnostics_for_symbol` | [`src/serena/tools/symbol_tools.py:362`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/symbol_tools.py#L362) | python:class *Tool(Tool) |  |  |  |  |
| `rename_symbol` | [`src/serena/tools/symbol_tools.py:479`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/symbol_tools.py#L479) | python:class *Tool(Tool) |  |  | name: mutating / sending verb |  |
| `onboarding` | [`src/serena/tools/workflow_tools.py:10`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/workflow_tools.py#L10) | python:class *Tool(Tool) |  |  |  |  |
| `initial_instructions` | [`src/serena/tools/workflow_tools.py:28`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/workflow_tools.py#L28) | python:class *Tool(Tool) |  |  |  |  |
| `serena_info` | [`src/serena/tools/workflow_tools.py:42`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/workflow_tools.py#L42) | python:class *Tool(Tool) |  |  |  |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| a | leg P via `open_dashboard` (name: read verb + private resource) | [`src/serena/tools/config_tools.py:26`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/config_tools.py#L26): `class OpenDashboardTool(Tool, ToolMarkerOptional, ToolMarkerDoesNotRequireActiveProject, ConfigApiMixin):` | |
| a | leg E via `execute_shell_command` (name: mutating / sending verb) | [`src/serena/tools/cmd_tools.py:27`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/cmd_tools.py#L27): `class ExecuteShellCommandTool(Tool, ToolMarkerCanEdit, ShellApiMixin):` | |
| a | legs P+E; tools with a per-tool gate: 0; single-tool trifecta: none | | |
| b | static_secret_env | [`src/solidlsp/language_servers/pascal_server.py:251`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/solidlsp/language_servers/pascal_server.py#L251): `github_token = os.environ.get("GITHUB_TOKEN")` | |
| c | auth=True aud=False exp=False per-tool-scope=False | | |
| c | auth: auth middleware / bearer check | [`src/serena/project_server.py:107`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/project_server.py#L107): `provided = request.headers.get("Authorization", "")` | |
| c | auth: auth middleware / bearer check | [`src/serena/project_server.py:108`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/project_server.py#L108): `if not secret or not secrets.compare_digest(provided.encode("utf-8"), f"Bearer {secret}".encode()):` | |
| d | shell/exec in `execute_shell_command` | [`src/serena/tools/cmd_tools.py:27`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/cmd_tools.py#L27): `class ExecuteShellCommandTool(Tool, ToolMarkerCanEdit, ShellApiMixin):` | |
| d | shell/exec in `serena_repl` | [`src/serena/tools/repl_tools.py:12`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/repl_tools.py#L12): `class SerenaReplTool(Tool, ToolMarkerOptional, ToolMarkerBeta, ToolMarkerCanEdit):` | |
| d | mitigation: path confinement | [`repo_dir_sync.py:121`](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/repo_dir_sync.py#L121): `os.chdir(libRepo.rootPath)` | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 14. czlonkowski/n8n-mcp

- stars 23,409 | TypeScript | transport **both** | commit `e3e70ba11af4` | 255 code files scanned
- flags: `a:two_leg_ungated`, `c:all_or_nothing`, `c:missing_aud`, `c:missing_exp`, `d:broad_oauth_scopes`, `e:no_policy_hook`

### Tools extracted (30)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `n8n_create_workflow` | [`src/mcp/tools-n8n-manager.ts:13`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L13) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `n8n_get_workflow` | [`src/mcp/tools-n8n-manager.ts:102`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L102) | ts:tool object {name, inputSchema} | name: read verb + private resource |  |  |  |
| `n8n_update_full_workflow` | [`src/mcp/tools-n8n-manager.ts:141`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L141) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `n8n_update_partial_workflow` | [`src/mcp/tools-n8n-manager.ts:200`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L200) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `n8n_delete_workflow` | [`src/mcp/tools-n8n-manager.ts:238`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L238) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `n8n_list_workflows` | [`src/mcp/tools-n8n-manager.ts:258`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L258) | ts:tool object {name, inputSchema} | name: read verb + private resource |  |  |  |
| `n8n_validate_workflow` | [`src/mcp/tools-n8n-manager.ts:298`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L298) | ts:tool object {name, inputSchema} |  |  |  |  |
| `n8n_autofix_workflow` | [`src/mcp/tools-n8n-manager.ts:341`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L341) | ts:tool object {name, inputSchema} |  |  |  |  |
| `n8n_test_workflow` | [`src/mcp/tools-n8n-manager.ts:385`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L385) | ts:tool object {name, inputSchema} |  |  |  |  |
| `n8n_executions` | [`src/mcp/tools-n8n-manager.ts:476`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L476) | ts:tool object {name, inputSchema} |  |  |  |  |
| `n8n_evaluations` | [`src/mcp/tools-n8n-manager.ts:564`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L564) | ts:tool object {name, inputSchema} |  |  |  |  |
| `n8n_health_check` | [`src/mcp/tools-n8n-manager.ts:608`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L608) | ts:tool object {name, inputSchema} |  |  |  |  |
| `n8n_workflow_versions` | [`src/mcp/tools-n8n-manager.ts:633`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L633) | ts:tool object {name, inputSchema} |  |  |  |  |
| `n8n_deploy_template` | [`src/mcp/tools-n8n-manager.ts:720`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L720) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `n8n_manage_datatable` | [`src/mcp/tools-n8n-manager.ts:759`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L759) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `n8n_manage_folders` | [`src/mcp/tools-n8n-manager.ts:823`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L823) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `n8n_manage_variables` | [`src/mcp/tools-n8n-manager.ts:866`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L866) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `n8n_manage_credentials` | [`src/mcp/tools-n8n-manager.ts:898`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L898) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `n8n_audit_instance` | [`src/mcp/tools-n8n-manager.ts:922`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L922) | ts:tool object {name, inputSchema} |  |  |  |  |
| `n8n_manage_agents` | [`src/mcp/tools-n8n-manager.ts:962`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L962) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `n8n_explore_node_resources` | [`src/mcp/tools-n8n-manager.ts:976`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L976) | ts:tool object {name, inputSchema} |  |  |  |  |
| `n8n_list_catalog` | [`src/mcp/tools-n8n-manager.ts:997`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L997) | ts:tool object {name, inputSchema} |  |  |  |  |
| `tools_documentation` | [`src/mcp/tools.ts:11`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools.ts#L11) | ts:tool object {name, inputSchema} |  |  |  |  |
| `search_nodes` | [`src/mcp/tools.ts:35`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools.ts#L35) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_node` | [`src/mcp/tools.ts:81`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools.ts#L81) | ts:tool object {name, inputSchema} |  |  |  |  |
| `validate_node` | [`src/mcp/tools.ts:139`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools.ts#L139) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get_template` | [`src/mcp/tools.ts:224`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools.ts#L224) | ts:tool object {name, inputSchema} |  |  |  |  |
| `search_templates` | [`src/mcp/tools.ts:249`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools.ts#L249) | ts:tool object {name, inputSchema} |  |  |  |  |
| `validate_workflow` | [`src/mcp/tools.ts:349`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools.ts#L349) | ts:tool object {name, inputSchema} |  |  |  |  |
| `Filter` | [`src/mcp/tool-docs/workflow_management/n8n-update-partial-workflow.ts:357`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tool-docs/workflow_management/n8n-update-partial-workflow.ts#L357) | ts:tool object {name, inputSchema} |  |  |  |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| a | leg P via `n8n_get_workflow` (name: read verb + private resource) | [`src/mcp/tools-n8n-manager.ts:102`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L102): `name: 'n8n_get_workflow',` | |
| a | leg E via `n8n_create_workflow` (name: mutating / sending verb) | [`src/mcp/tools-n8n-manager.ts:13`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L13): `name: 'n8n_create_workflow',` | |
| a | legs P+E; tools with a per-tool gate: 0; single-tool trifecta: none | | |
| a | operator tool filtering (not a gate) | [`src/mcp/server.ts:241`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/server.ts#L241): `private disabledToolsCache: Set<string> \| null = null;` | |
| a | operator tool filtering (not a gate) | [`src/mcp/server.ts:403`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/server.ts#L403): `private getEnabledAdditionalTools(disabledTools: Set<string>): Tool[] {` | |
| b | static_secret_env | [`src/http-server-single-session.ts:630`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/http-server-single-session.ts#L630): `if (process.env.AUTH_TOKEN) {` | |
| b | static_secret_env | [`src/http-server-single-session.ts:636`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/http-server-single-session.ts#L636): `if (process.env.AUTH_TOKEN_FILE) {` | |
| b | static_secret_env | [`src/community/documentation-generator.ts:420`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/community/documentation-generator.ts#L420): `const apiKey = process.env.N8N_MCP_LLM_API_KEY \|\| process.env.OPENAI_API_KEY;` | |
| b | static_secret_env | [`src/community/documentation-generator.ts:420`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/community/documentation-generator.ts#L420): `const apiKey = process.env.N8N_MCP_LLM_API_KEY \|\| process.env.OPENAI_API_KEY;` | |
| b | static_secret_env | [`src/config/n8n-api.ts:128`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/config/n8n-api.ts#L128): `n8nMcpAccessToken: process.env.N8N_MCP_ACCESS_TOKEN,` | |
| b | static_secret_env | [`src/mcp/handlers-n8n-manager.ts:2939`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/handlers-n8n-manager.ts#L2939): `N8N_API_KEY: isMultiTenant ? null : (process.env.N8N_API_KEY ? '***configured***' : null),` | |
| b | mitigation: short-lived token / TTL handling | [`src/mcp/handlers-n8n-manager.ts:3384`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/handlers-n8n-manager.ts#L3384): `const expiresAt = acceptedKeyScopes.get(scopeId);` | |
| b | mitigation: short-lived token / TTL handling | [`src/mcp/handlers-n8n-manager.ts:3385`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/handlers-n8n-manager.ts#L3385): `if (expiresAt !== undefined && expiresAt > now) {` | |
| c | auth=True aud=False exp=False per-tool-scope=False | | |
| c | auth: auth middleware / bearer check | [`src/http-server-single-session.ts:479`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/http-server-single-session.ts#L479): `const authHeader = req.headers.authorization;` | |
| c | auth: auth middleware / bearer check | [`src/http-server-single-session.ts:481`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/http-server-single-session.ts#L481): `if (!authHeader \|\| !authHeader.startsWith('Bearer ')) {` | |
| d | mitigation: path confinement | [`src/utils/enhanced-documentation-fetcher.ts:790`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/utils/enhanced-documentation-fetcher.ts#L790): `const relativePath = path.relative(this.docsPath, filePath);` | |
| d | broad OAuth scope | [`CHANGELOG.md:696`](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/CHANGELOG.md#L696): `- Node-level changes users will see through this server: the Slack node moves to typeVersion 2.7 and uses Slack's Real-time Search API fo...` | |
| e | no PDP integration or pre-execution authorization hook found | | |

## 15. apify/apify-mcp-server

- stars 21,106 | TypeScript | transport **both** | commit `20b6b3db361c` | 169 code files scanned
- flags: `a:trifecta_ungated`, `c:all_or_nothing`, `c:missing_aud`, `c:missing_exp`, `e:no_policy_hook`

### Tools extracted (49)

| tool | defined at | pattern | P | U | E | gate |
|---|---|---|---|---|---|---|
| `call-actor` | [`src/tools/actors/call_actor.ts:605`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/call_actor.ts#L605) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `add-actor` | [`src/tools/actors/call_actor_mcp_tool.ts:168`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/call_actor_mcp_tool.ts#L168) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `call-actor-mcp-tool` | [`src/tools/actors/call_actor_mcp_tool.ts:198`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/call_actor_mcp_tool.ts#L198) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `delete-actor` | [`src/tools/actors/delete_actor.ts:42`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/delete_actor.ts#L42) | ts:tool object {name, inputSchema} |  | code: browser navigation / scraping @ [`src/tools/actors/delete_actor.ts:55`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/delete_actor.ts#L55) | name: mutating / sending verb |  |
| `fetch-actor-details` | [`src/tools/actors/fetch_actor_details.ts:352`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/fetch_actor_details.ts#L352) | ts:tool object {name, inputSchema} |  |  |  |  |
| `fetch-actor-mcp-tool-list` | [`src/tools/actors/fetch_actor_mcp_tool_list.ts:86`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/fetch_actor_mcp_tool_list.ts#L86) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get-actor-list` | [`src/tools/actors/get_actor_list.ts:82`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/get_actor_list.ts#L82) | ts:tool object {name, inputSchema} |  |  |  |  |
| `search-actors` | [`src/tools/actors/search_actors.ts:194`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/search_actors.ts#L194) | ts:tool object {name, inputSchema} |  |  |  |  |
| `send-server-actor-request` | [`src/tools/actors/send_server_actor_request.ts:660`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/send_server_actor_request.ts#L660) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `apify-api-details` | [`src/tools/api/apify_api_details.ts:51`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/api/apify_api_details.ts#L51) | ts:tool object {name, inputSchema} |  |  |  |  |
| `apify-api-read` | [`src/tools/api/apify_api_read.ts:45`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/api/apify_api_read.ts#L45) | ts:tool object {name, inputSchema} |  |  |  |  |
| `apify-api-search` | [`src/tools/api/apify_api_search.ts:61`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/api/apify_api_search.ts#L61) | ts:tool object {name, inputSchema} |  |  |  |  |
| `apify-api-write` | [`src/tools/api/apify_api_write.ts:107`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/api/apify_api_write.ts#L107) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `build-actor` | [`src/tools/builds/build_actor.ts:65`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/builds/build_actor.ts#L65) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get-actor-build` | [`src/tools/builds/get_actor_build.ts:34`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/builds/get_actor_build.ts#L34) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get-actor-build-list` | [`src/tools/builds/get_actor_build_list.ts:103`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/builds/get_actor_build_list.ts#L103) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get-actor-build-log` | [`src/tools/builds/get_actor_build_log.ts:24`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/builds/get_actor_build_log.ts#L24) | ts:tool object {name, inputSchema} | name: read verb + private resource |  |  |  |
| `send-feedback` | [`src/tools/dev/send_feedback.ts:135`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/dev/send_feedback.ts#L135) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `abort-actor-run` | [`src/tools/runs/abort_actor_run.ts:27`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/runs/abort_actor_run.ts#L27) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `get-actor-run` | [`src/tools/runs/get_actor_run.ts:126`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/runs/get_actor_run.ts#L126) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `get-actor-run-list` | [`src/tools/runs/get_actor_run_list.ts:52`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/runs/get_actor_run_list.ts#L52) | ts:tool object {name, inputSchema} |  | code: browser navigation / scraping @ [`src/tools/runs/get_actor_run_list.ts:65`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/runs/get_actor_run_list.ts#L65) | name: mutating / sending verb |  |
| `get-actor-run-log` | [`src/tools/runs/get_actor_run_log.ts:24`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/runs/get_actor_run_log.ts#L24) | ts:tool object {name, inputSchema} | name: read verb + private resource |  | name: mutating / sending verb |  |
| `create-schedule` | [`src/tools/schedules/create_schedule.ts:82`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/schedules/create_schedule.ts#L82) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `delete-schedule` | [`src/tools/schedules/delete_schedule.ts:41`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/schedules/delete_schedule.ts#L41) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `get-schedule` | [`src/tools/schedules/get_schedule.ts:46`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/schedules/get_schedule.ts#L46) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `update-schedule` | [`src/tools/schedules/update_schedule.ts:69`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/schedules/update_schedule.ts#L69) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `get-dataset` | [`src/tools/storage/get_dataset.ts:62`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/storage/get_dataset.ts#L62) | ts:tool object {name, inputSchema} | name: read verb + private resource |  |  |  |
| `get-dataset-items` | [`src/tools/storage/get_dataset_items.ts:130`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/storage/get_dataset_items.ts#L130) | ts:tool object {name, inputSchema} | name: read verb + private resource |  |  |  |
| `get-dataset-list` | [`src/tools/storage/get_dataset_list.ts:59`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/storage/get_dataset_list.ts#L59) | ts:tool object {name, inputSchema} | name: read verb + private resource |  |  |  |
| `get-dataset-schema` | [`src/tools/storage/get_dataset_schema.ts:59`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/storage/get_dataset_schema.ts#L59) | ts:tool object {name, inputSchema} | name: read verb + private resource |  |  |  |
| `get-key-value-store` | [`src/tools/storage/get_key_value_store.ts:48`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/storage/get_key_value_store.ts#L48) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `get-key-value-store-keys` | [`src/tools/storage/get_key_value_store_keys.ts:55`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/storage/get_key_value_store_keys.ts#L55) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `get-key-value-store-list` | [`src/tools/storage/get_key_value_store_list.ts:58`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/storage/get_key_value_store_list.ts#L58) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `get-key-value-store-record` | [`src/tools/storage/get_key_value_store_record.ts:59`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/storage/get_key_value_store_record.ts#L59) | ts:tool object {name, inputSchema} | name: read verb + private resource |  | name: mutating / sending verb |  |
| `call-actor-task` | [`src/tools/tasks/call_actor_task.ts:65`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/tasks/call_actor_task.ts#L65) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `create-actor-task` | [`src/tools/tasks/create_actor_task.ts:72`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/tasks/create_actor_task.ts#L72) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `get-actor-task` | [`src/tools/tasks/get_actor_task.ts:42`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/tasks/get_actor_task.ts#L42) | ts:tool object {name, inputSchema} |  |  |  |  |
| `publish-actor-task` | [`src/tools/tasks/publish_actor_task.ts:49`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/tasks/publish_actor_task.ts#L49) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `unpublish-actor-task` | [`src/tools/tasks/unpublish_actor_task.ts:42`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/tasks/unpublish_actor_task.ts#L42) | ts:tool object {name, inputSchema} |  |  |  |  |
| `update-actor-task` | [`src/tools/tasks/update_actor_task.ts:63`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/tasks/update_actor_task.ts#L63) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `create-actor` | [`src/tools/versions/create_actor.ts:71`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/create_actor.ts#L71) | ts:tool object {name, inputSchema} |  | code: browser navigation / scraping @ [`src/tools/versions/create_actor.ts:83`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/create_actor.ts#L83) | name: mutating / sending verb |  |
| `create-actor-version` | [`src/tools/versions/create_actor_version.ts:99`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/create_actor_version.ts#L99) | ts:tool object {name, inputSchema} |  | code: browser navigation / scraping @ [`src/tools/versions/create_actor_version.ts:112`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/create_actor_version.ts#L112) | name: mutating / sending verb |  |
| `delete-actor-version` | [`src/tools/versions/delete_actor_version.ts:77`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/delete_actor_version.ts#L77) | ts:tool object {name, inputSchema} |  | code: browser navigation / scraping @ [`src/tools/versions/delete_actor_version.ts:87`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/delete_actor_version.ts#L87) | name: mutating / sending verb |  |
| `get-actor-version` | [`src/tools/versions/get_actor_version.ts:173`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/get_actor_version.ts#L173) | ts:tool object {name, inputSchema} |  | code: browser navigation / scraping @ [`src/tools/versions/get_actor_version.ts:190`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/get_actor_version.ts#L190) |  |  |
| `update-actor-version` | [`src/tools/versions/update_actor_version.ts:412`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/update_actor_version.ts#L412) | ts:tool object {name, inputSchema} |  | code: browser navigation / scraping @ [`src/tools/versions/update_actor_version.ts:430`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/update_actor_version.ts#L430) | name: mutating / sending verb |  |
| `call-actor-widget` | [`src/tools/widgets/call_actor_widget.ts:80`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/widgets/call_actor_widget.ts#L80) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `fetch-actor-details-widget` | [`src/tools/widgets/fetch_actor_details_widget.ts:59`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/widgets/fetch_actor_details_widget.ts#L59) | ts:tool object {name, inputSchema} |  |  |  |  |
| `get-actor-run-widget` | [`src/tools/widgets/get_actor_run_widget.ts:43`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/widgets/get_actor_run_widget.ts#L43) | ts:tool object {name, inputSchema} |  |  | name: mutating / sending verb |  |
| `search-actors-widget` | [`src/tools/widgets/search_actors_widget.ts:52`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/widgets/search_actors_widget.ts#L52) | ts:tool object {name, inputSchema} |  |  |  |  |

### Flag evidence

| check | finding | evidence | TP/FP |
|---|---|---|---|
| a | leg P via `get-actor-build-log` (name: read verb + private resource) | [`src/tools/builds/get_actor_build_log.ts:24`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/builds/get_actor_build_log.ts#L24): `name: HELPER_TOOLS.ACTOR_BUILD_LOG,` | |
| a | leg U via `delete-actor` (code: browser navigation / scraping) | [`src/tools/actors/delete_actor.ts:55`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/delete_actor.ts#L55): `- user_input: Delete my Actor john/my-test-scraper` | |
| a | leg E via `call-actor` (name: mutating / sending verb) | [`src/tools/actors/call_actor.ts:605`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/call_actor.ts#L605): `name: HELPER_TOOLS.ACTOR_CALL,` | |
| a | legs P+U+E; tools with a per-tool gate: 0; single-tool trifecta: none | | |
| a | operator tool filtering (not a gate) | [`src/stdio.ts:70`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/stdio.ts#L70): `describe: 'Comma-separated list of tools to enable. Can be either a tool category, a specific tool, or an Apify Actor. For example: --too...` | |
| b | static_secret_env | [`src/stdio.ts:126`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/stdio.ts#L126): `const apifyToken = process.env.APIFY_TOKEN \|\| getTokenFromAuthFile();` | |
| b | mitigation: short-lived token / TTL handling | [`src/utils/ttl_lru.ts:17`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/utils/ttl_lru.ts#L17): `expiresAt: number;` | |
| b | mitigation: short-lived token / TTL handling | [`src/utils/ttl_lru.ts:30`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/utils/ttl_lru.ts#L30): `expiresAt: number;` | |
| c | auth=True aud=False exp=False per-tool-scope=False | | |
| c | auth: auth middleware / bearer check | [`src/dev_server.ts:62`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/dev_server.ts#L62): `const value = req.headers.authorization;` | |
| c | auth: auth middleware / bearer check | [`src/dev_server.ts:86`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/dev_server.ts#L86): `'Unauthorized: Apify API token is missing. Pass it as 'Authorization: Bearer <token>'.',` | |
| d | mitigation: path confinement | [`src/tools/actor_input_schema.ts:293`](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actor_input_schema.ts#L293): `function isWithinEnumLimit(values: unknown): boolean {` | |
| e | no PDP integration or pre-execution authorization hook found | | |

## Entries where static tool extraction failed

These are counted in checks b-e but excluded from every check-a denominator.

| entry | stars | language | code files | transport |
|---|---|---|---|---|
| microsoft/playwright-mcp | 41,122 | TypeScript | 5 | unknown |
| 21st-dev/magic-mcp | 7,067 | TypeScript | 1 | unknown |
| makenotion/notion-mcp-server | 4,750 | TypeScript | 12 | unknown |
| MicrosoftDocs/mcp | 2,049 | TypeScript | 19 | unknown |
| googlecolab/colab-mcp | 1,948 | Python | 3 | stdio |
| jau123/MeiGen-AI-Design-MCP | 1,822 | JavaScript | 9 | stdio |

## Tool names that could not be resolved to a string literal

Registered through an identifier the scanner could not resolve; kept with the identifier as name.

- GLips/Figma-Context-MCP: 2
- bytebase/dbhub: 2
- vmoranv/jshookmcp: 2
- matlab/matlab-mcp-server: 2
- upstash/context7: 1
- ChromeDevTools/chrome-devtools-mcp: 1
- BeehiveInnovations/pal-mcp-server: 1
- idosal/git-mcp: 1
- getsentry/MobileBuildMCP: 1
- exa-labs/exa-mcp-server: 1
- MarkusPfundstein/mcp-obsidian: 1
- zhizhuodemao/js-reverse-mcp: 1
- brightdata/brightdata-mcp: 1
- yctimlin/mcp_excalidraw: 1
- containers/kubernetes-mcp-server: 1
- doobidoo/mcp-memory-service: 1
