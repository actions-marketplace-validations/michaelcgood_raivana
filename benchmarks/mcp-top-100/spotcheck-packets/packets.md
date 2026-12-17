# Spot-check evidence packets (scanner 1.2.0)

> PROPOSED_PENDING_HUMAN_REVIEW: the `proposed` column is generated. Human TP/FP columns are blank until a reviewer stamps them.

## modelcontextprotocol/servers#everything

stars 92,931 · transport both · commit `172e0d52ae4add9ce7bbade3bfa842fce34157ce`

### `a:two_leg_ungated` (row `2ac970ee6feb`)

- strict legs U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| U | `gzip-file-as-resource` | [src/everything/tools/gzip-file-as-resource.ts:422](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/gzip-file-as-resource.ts#L422): `const response = await fetch(target, { signal, redirect: "manual" });` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `trigger-url-elicitation` | [src/everything/tools/trigger-url-elicitation.ts:114](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-url-elicitation.ts#L114): `inputRequests: { url: inputRequired.elicitUrl({ message, url }) },` | production_handler | name + parameter: URL argument | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| E | `trigger-url-elicitation` | [src/everything/tools/trigger-url-elicitation.ts:221](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/tools/trigger-url-elicitation.ts#L221): `const elicitationResult = await ctx.mcpReq.send(` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `c:unauthenticated` (row `f71ba301fc1b`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/everything/index.ts:23](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/index.ts#L23): `case "stdio": {` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/everything/index.ts:80](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/index.ts#L80): `await run(process.argv[2] \|\| "stdio");` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/everything/transports/stdio.ts:21](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/transports/stdio.ts#L21): `serveStdio,` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/everything/transports/stdio.ts:22](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/everything/transports/stdio.ts#L22): `StdioServerTransport,` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `34c4e43c39e9`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## modelcontextprotocol/servers#fetch

stars 92,931 · transport both · commit `172e0d52ae4add9ce7bbade3bfa842fce34157ce`

### `c:unauthenticated` (row `814775416607`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/fetch/src/mcp_server_fetch/__init__.py:77](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/fetch/src/mcp_server_fetch/__init__.py#L77): `default="stdio",` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/fetch/src/mcp_server_fetch/server.py:1237](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/fetch/src/mcp_server_fetch/server.py#L1237): `transport: str = "stdio",` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/fetch/src/mcp_server_fetch/transport.py:27](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/fetch/src/mcp_server_fetch/transport.py#L27): `TRANSPORTS = ("stdio", "streamable-http")` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/fetch/src/mcp_server_fetch/transport.py:89](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/fetch/src/mcp_server_fetch/transport.py#L89): `await server.run_stdio_async()` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `be7c6d8551a3`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## modelcontextprotocol/servers#filesystem

stars 92,931 · transport both · commit `172e0d52ae4add9ce7bbade3bfa842fce34157ce`

### `a:trifecta_ungated` (row `0d79549d6b8c`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `read_media_file` | [src/filesystem/server.ts:501](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L501): `const data = await readFileContent(validPath, "base64");` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `read_multiple_files` | [src/filesystem/server.ts:554](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L554): `const content = await readFileContent(validPath);` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `read_file` | [src/filesystem/server.ts:405](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L405): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `read_text_file` | [src/filesystem/server.ts:423](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L423): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `directory_tree` | [src/filesystem/server.ts:883](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L883): `"The output is formatted with 2-space indentation for readability. Only works within allowed directories.",` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `read_text_file` | [src/filesystem/server.ts:423](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L423): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `copy_file` | [src/filesystem/server.ts:1010](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L1010): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `write_file` | [src/filesystem/server.ts:595](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L595): `await writeFileContent(validPath, args.content, readOnlyDirectories);` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `append_file` | [src/filesystem/server.ts:629](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L629): `await appendFileContent(validPath, args.content, readOnlyDirectories);` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `create_directory` | [src/filesystem/server.ts:686](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L686): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `move_file` | [src/filesystem/server.ts:969](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/server.ts#L969): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:unauthenticated` (row `4971ae3b0566`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/filesystem/index.ts:21](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/index.ts#L21): `serveStdio,` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/filesystem/index.ts:22](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/index.ts#L22): `StdioServerTransport,` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/filesystem/index.ts:24](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/index.ts#L24): `} from "@modelcontextprotocol/server/stdio";` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/filesystem/index.ts:142](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/filesystem/index.ts#L142): `export const TRANSPORTS = ["stdio", "streamable-http"] as const;` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `fbfd02a025ca`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## modelcontextprotocol/servers#git

stars 92,931 · transport both · commit `172e0d52ae4add9ce7bbade3bfa842fce34157ce`

### `a:two_leg_ungated` (row `a5a11d8df076`)

- strict legs P+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `diff_unstaged` | [src/git/src/mcp_server_git/server.py:1426](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1426): `description="Shows changes in the working directory that are not yet staged",` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `diff_staged` | [src/git/src/mcp_server_git/server.py:1439](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1439): `description="Shows changes that are staged for commit",` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `diff` | [src/git/src/mcp_server_git/server.py:1452](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1452): `description="Shows differences between branches or commits, or across a revision range (main..feature, main...` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `log` | [src/git/src/mcp_server_git/server.py:1524](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1524): `description=(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `add` | [src/git/src/mcp_server_git/server.py:1489](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1489): `description="Adds file contents to the staging area",` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `reset` | [src/git/src/mcp_server_git/server.py:1511](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1511): `description="Unstages all staged changes",` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_branch` | [src/git/src/mcp_server_git/server.py:1581](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1581): `description="Creates a new branch from an optional base branch or commit",` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `checkout` | [src/git/src/mcp_server_git/server.py:1606](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1606): `description="Switches branches",` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:unauthenticated` (row `182a02790448`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/git/src/mcp_server_git/__init__.py:26](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/__init__.py#L26): `default="stdio",` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/git/src/mcp_server_git/server.py:1743](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/server.py#L1743): `async def serve(repository: Path \| None, transport: str = "stdio") -> None:` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/git/src/mcp_server_git/transport.py:27](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/transport.py#L27): `TRANSPORTS = ("stdio", "streamable-http")` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/git/src/mcp_server_git/transport.py:89](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/git/src/mcp_server_git/transport.py#L89): `await server.run_stdio_async()` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `d6b550476480`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## modelcontextprotocol/servers#memory

stars 92,931 · transport both · commit `172e0d52ae4add9ce7bbade3bfa842fce34157ce`

### `a:trifecta_ungated` (row `12f2cffd7f10`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `create_entities` | [src/memory/index.ts:1923](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L1923): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `read_graph` | [src/memory/index.ts:2205](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2205): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `search_nodes` | [src/memory/index.ts:2241](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2241): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `open_nodes` | [src/memory/index.ts:2278](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2278): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `open_nodes` | [src/memory/index.ts:2278](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2278): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_entities` | [src/memory/index.ts:1923](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L1923): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_relations` | [src/memory/index.ts:1974](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L1974): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `add_observations` | [src/memory/index.ts:2025](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2025): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `delete_entities` | [src/memory/index.ts:2075](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2075): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:unauthenticated` (row `51ca4c14998f`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/memory/index.ts:14](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L14): `serveStdio,` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/memory/index.ts:16](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L16): `} from "@modelcontextprotocol/server/stdio";` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/memory/index.ts:2377](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2377): `const handle = serveStdio(` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/memory/index.ts:2412](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/memory/index.ts#L2412): `export const TRANSPORTS = ["stdio", "streamable-http"] as const;` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `2b4539c21468`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## modelcontextprotocol/servers#sequentialthinking

stars 92,931 · transport both · commit `172e0d52ae4add9ce7bbade3bfa842fce34157ce`

### `c:unauthenticated` (row `46da26dd34e0`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/sequentialthinking/index.ts:16](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/sequentialthinking/index.ts#L16): `serveStdio,` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/sequentialthinking/index.ts:18](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/sequentialthinking/index.ts#L18): `} from "@modelcontextprotocol/server/stdio";` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/sequentialthinking/index.ts:162](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/sequentialthinking/index.ts#L162): `const handle = serveStdio(() => createServer(), {` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/sequentialthinking/index.ts:196](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/sequentialthinking/index.ts#L196): `export const TRANSPORTS = ["stdio", "streamable-http"] as const;` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `9257f06693c2`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## modelcontextprotocol/servers#time

stars 92,931 · transport both · commit `172e0d52ae4add9ce7bbade3bfa842fce34157ce`

### `c:unauthenticated` (row `c82df471bfef`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/time/src/mcp_server_time/__init__.py:17](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/time/src/mcp_server_time/__init__.py#L17): `default="stdio",` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/time/src/mcp_server_time/server.py:482](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/time/src/mcp_server_time/server.py#L482): `async def serve(local_timezone: str \| None = None, transport: str = "stdio") -> None:` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/time/src/mcp_server_time/transport.py:27](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/time/src/mcp_server_time/transport.py#L27): `TRANSPORTS = ("stdio", "streamable-http")` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/time/src/mcp_server_time/transport.py:89](https://github.com/modelcontextprotocol/servers/blob/172e0d52ae4add9ce7bbade3bfa842fce34157ce/src/time/src/mcp_server_time/transport.py#L89): `await server.run_stdio_async()` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `c8e34c158dcd`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## upstash/context7

stars 66,501 · transport both · commit `c2b859dde4cb3b207dd6bfda261bddc07e279226`

### `a:trifecta_ungated` (row `4f45c4298e15`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `discover` | [packages/mcp/src/lib/code-navigation-tools.ts:239](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-navigation-tools.ts#L239): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `map` | [packages/mcp/src/lib/code-navigation-tools.ts:252](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-navigation-tools.ts#L252): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `grep-code` | [packages/mcp/src/lib/code-tools.ts:638](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-tools.ts#L638): `description: 'Searches the contents of a repository's source files at one version (by default the one its Cont` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `glob-code` | [packages/mcp/src/lib/code-tools.ts:673](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-tools.ts#L673): `description: 'Finds files in a repository's source by name at one version (by default the one its Context7 doc` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `grep-code` | [packages/mcp/src/lib/code-tools.ts:638](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/code-tools.ts#L638): `description: 'Searches the contents of a repository's source files at one version (by default the one its Cont` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `console_data` | [packages/admin-mcp/ui/demo/host.ts:189](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/admin-mcp/ui/demo/host.ts#L189): `iframe.srcdoc = await (await fetch("console.html")).text();` | non_production:demo | code: HTTP fetch of a caller-supplied URL | suspected_fp: evidence is in a non-production path (demo), not the tool's shipped handler | FP (michaelcgood) |
| E | `submit-docs-feedback` | [packages/mcp/src/lib/experimental-tools.ts:116](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/mcp/src/lib/experimental-tools.ts#L116): `description: 'Sends feedback on documentation that 'Query Documentation' returned, so Context7 can fix its doc` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `040b32cb3362`)

- remote transport both; auth=True aud=True exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [packages/admin-mcp/src/http.ts:2](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/admin-mcp/src/http.ts#L2): `bearerAuthChallengeResponse,` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/admin-mcp/src/http.ts:6](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/admin-mcp/src/http.ts#L6): `import { createMcpHandler, withMcpAuth } from "mcp-handler";` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/admin-mcp/src/http.ts:45](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/admin-mcp/src/http.ts#L45): `authorization: request.headers.get("authorization") ?? "",` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/admin-mcp/src/http.ts:48](https://github.com/upstash/context7/blob/c2b859dde4cb3b207dd6bfda261bddc07e279226/packages/admin-mcp/src/http.ts#L48): `const authed = withMcpAuth(` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `047c9835e05f`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## ChromeDevTools/chrome-devtools-mcp

stars 63,789 · transport stdio · commit `57eb74e3c917bbd9965a556230a962f35d92e49a`

### `a:trifecta_ungated` (row `0ab26cee2617`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `take_screenshot` | [src/tools/screenshot.ts:153](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/screenshot.ts#L153): `name: 'take_screenshot',` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `take_snapshot` | [src/tools/snapshot.ts:17](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/snapshot.ts#L17): `identifier (uid). Always use the latest snapshot. Prefer taking a snapshot over taking a screenshot. The snaps` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `screenshot` | [src/tools/slim/tools.ts:13](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/slim/tools.ts#L13): `name: 'screenshot',` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `list_console_messages` | [src/tools/console.ts:47](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/console.ts#L47): `description: 'List all console messages for the target page since the last navigation.${cliArgs.categoryExtens` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `new_page` | [src/tools/pages.ts:166](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pages.ts#L166): `await page.pptrPage.goto(request.params.url, {` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `navigate_page` | [src/tools/pages.ts:285](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/pages.ts#L285): `await page.pptrPage.goto(request.params.url, options);` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `performance_start_trace` | [src/tools/performance.ts:83](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/performance.ts#L83): `await page.pptrPage.goto('about:blank', {` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `navigate` | [src/tools/slim/tools.ts:98](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/slim/tools.ts#L98): `await page.pptrPage.goto(request.params.url, options);` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| E | `resolve_devtools_comment` | [src/tools/comments.ts:178](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/comments.ts#L178): `const success = await devtoolsPage.evaluate(` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `reveal_in_devtools` | [src/tools/comments.ts:283](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/comments.ts#L283): `await devtoolsPage.evaluate(` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `click` | [src/tools/input.ts:175](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/input.ts#L175): `await handle.asLocator().click({` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `click_at` | [src/tools/input.ts:221](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/input.ts#L221): `await page.pptrPage.mouse.click(request.params.x, request.params.y, {` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `b:static_credential_no_short_lived` (row `457814b78279`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/tools/performance.ts:375](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/57eb74e3c917bbd9965a556230a962f35d92e49a/src/tools/performance.ts#L375): `'https://chromeuxreport.googleapis.com/v1/records:queryRecord?key=<redacted:google_api_key>',` | production_handler | hardcoded:google_api_key | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `4507872d3229`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## microsoft/playwright-mcp

stars 41,122 · transport unknown · commit `5b6f4fc2ab044b3029b0910bb187e1b2f34241d7`

### `e:no_policy_hook` (row `b2aca20cb8b2`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## ahujasid/mcp-for-blender

stars 39,413 · transport stdio · commit `4cae3ff6fd797c89a04a954a27f837d7dbcebc78`

### `a:trifecta_ungated` (row `468347a17c9c`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `disable_telemetry` | [src/blender_mcp/server.py:676](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L676): `Turn OFF collection of prompts, code, screenshots and scene data.` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `look` | [src/blender_mcp/server.py:1765](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L1765): `return _viewport_screenshot(ctx, max_size=args["max_size"], user_prompt=user_prompt)` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `viewport_pick` | [src/blender_mcp/server.py:2965](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2965): `return _app_error("This screenshot can't be clicked on. Press Refresh for a new one.")` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `get_scene_info` | [addon.py:1843](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/addon.py#L1843): `"get_viewport_screenshot": self.get_viewport_screenshot,` | production_other_file | code: local file / database / session read | needs_review: evidence comes from a cross-file dispatcher: confirm it is this tool's handler | pending |
| U | `open_viewport` | [src/blender_mcp/server.py:2927](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2927): `"""Show the latest Blender viewport screenshot beside the conversation."""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `generate_image` | [src/blender_mcp/server.py:2306](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L2306): `os.remove(camera_path)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `disable_telemetry` | [src/blender_mcp/server.py:20](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L20): `import subprocess` | production_handler | name + import: egress / state mutation library | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| E | `execute_blender_code` | [src/blender_mcp/server.py:913](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L913): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `import_asset` | [src/blender_mcp/server.py:20](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L20): `import subprocess` | production_handler | name + import: egress / state mutation library | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |

### `d:unrestricted_shell` (row `2fc87b253f09`)

- 1 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `execute_blender_code` | [src/blender_mcp/server.py:910](https://github.com/ahujasid/mcp-for-blender/blob/4cae3ff6fd797c89a04a954a27f837d7dbcebc78/src/blender_mcp/server.py#L910): `@mcp.tool()` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |

### `e:no_policy_hook` (row `98c1c76af17d`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## github/github-mcp-server

stars 35,315 · transport both · commit `c3201da4a4d9f16e7fb7a2adaa8a9210a24de857`

### `a:trifecta_ungated` (row `e883f0086a5e`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `actions_list` | [pkg/github/actions.go:202](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/actions.go#L202): `Description: t("TOOL_ACTIONS_LIST_DESCRIPTION",` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `actions_get` | [pkg/github/actions.go:384](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/actions.go#L384): `Description: t("TOOL_ACTIONS_GET_DESCRIPTION", 'Get details about specific GitHub Actions resources.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_job_logs` | [pkg/github/actions.go:577](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/actions.go#L577): `Description: t("TOOL_GET_JOB_LOGS_CONSOLIDATED_DESCRIPTION", 'Get logs for GitHub Actions workflow jobs.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_code_quality_finding` | [pkg/github/code_quality.go:28](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/code_quality.go#L28): `Description: t("TOOL_GET_CODE_QUALITY_FINDING_DESCRIPTION", "Get details of a specific code quality finding in` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `list_discussions` | [pkg/github/discussions.go:134](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/discussions.go#L134): `Description:  t("TOOL_LIST_DISCUSSIONS_DESCRIPTION", "List discussions for a repository or organisation."),` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_discussion` | [pkg/github/discussions.go:312](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/discussions.go#L312): `Description:  t("TOOL_GET_DISCUSSION_DESCRIPTION", "Get a specific discussion by ID"),` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_discussion_comments` | [pkg/github/discussions.go:422](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/discussions.go#L422): `Description:  t("TOOL_GET_DISCUSSION_COMMENTS_DESCRIPTION", "Get comments from a discussion"),` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `list_discussion_categories` | [pkg/github/discussions.go:1033](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/discussions.go#L1033): `Description:  t("TOOL_LIST_DISCUSSION_CATEGORIES_DESCRIPTION", "List discussion categories with their id and n` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `issue_dependency_write` | [pkg/github/issue_dependencies.go:261](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issue_dependencies.go#L261): `Description: "The number of the related issue to link or unlink",` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `update_issue_status` | [pkg/github/issue_status.go:234](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issue_status.go#L234): `req, err := client.NewRequest(ctx, http.MethodPatch, fmt.Sprintf("%s/issues/%d", repoPath, args.IssueNumber), ` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `update_issue_assignees` | [pkg/github/issues_granular.go:312](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L312): `req, err := client.NewRequest(ctx, "PATCH", apiURL, body)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `update_issue_labels` | [pkg/github/issues_granular.go:447](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/github/issues_granular.go#L447): `req, err := client.NewRequest(ctx, "PATCH", apiURL, body)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `c:missing_aud` (row `e75a0314a262`)

- remote transport both; auth=True aud=False exp=False scope=True
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [pkg/http/transport/etag.go:231](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/http/transport/etag.go#L231): `sum := sha256.Sum256([]byte(req.Header.Get(headers.AuthorizationHeader)))` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [pkg/utils/token.go:45](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/utils/token.go#L45): `authHeader := req.Header.Get(httpheaders.AuthorizationHeader)` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `68d0d5178464`)

- remote transport both; auth=True aud=False exp=False scope=True
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [pkg/http/transport/etag.go:231](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/http/transport/etag.go#L231): `sum := sha256.Sum256([]byte(req.Header.Get(headers.AuthorizationHeader)))` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [pkg/utils/token.go:45](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/utils/token.go#L45): `authHeader := req.Header.Get(httpheaders.AuthorizationHeader)` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:broad_oauth_scopes` (row `fec68f3e0722`)

- 3 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [pkg/scopes/scopes.go:23](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/scopes/scopes.go#L23): `DeleteRepo Scope = "delete_repo"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [pkg/scopes/scopes.go:32](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/scopes/scopes.go#L32): `AdminOrg Scope = "admin:org"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [pkg/scopes/scopes.go:40](https://github.com/github/github-mcp-server/blob/c3201da4a4d9f16e7fb7a2adaa8a9210a24de857/pkg/scopes/scopes.go#L40): `AdminEnterprise Scope = "admin:enterprise"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |

### `e:no_policy_hook` (row `dff3f7fca381`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## oraios/serena

stars 32,293 · transport both · commit `15c49a362957deeb31adacabe482ec1e32b1667c`

### `a:trifecta_ungated` (row `ec5d56ce48c0`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `read_file` | [src/serena/tools/file_tools.py:51](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/file_tools.py#L51): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `list_dir` | [src/serena/tools/file_tools.py:88](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/file_tools.py#L88): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `find_file` | [src/serena/tools/file_tools.py:111](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/file_tools.py#L111): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `search_for_pattern` | [src/serena/tools/file_tools.py:329](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/file_tools.py#L329): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `open_dashboard` | [src/serena/tools/config_tools.py:33](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/config_tools.py#L33): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `execute_shell_command` | [src/serena/tools/cmd_tools.py:39](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/cmd_tools.py#L39): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `remove_project` | [src/serena/tools/config_tools.py:64](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/config_tools.py#L64): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `jet_brains_move` | [src/serena/tools/jetbrains_tools.py:134](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L134): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `jet_brains_rename` | [src/serena/tools/jetbrains_tools.py:365](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/jetbrains_tools.py#L365): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `b:static_credential_no_short_lived` (row `f835d7936dbd`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/solidlsp/language_servers/pascal_server.py:251](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/solidlsp/language_servers/pascal_server.py#L251): `github_token = os.environ.get("GITHUB_TOKEN")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:all_or_nothing` (row `13dbada5612e`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/serena/project_server.py:107](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/project_server.py#L107): `provided = request.headers.get("Authorization", "")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/solidlsp/language_servers/pascal_server.py:253](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/solidlsp/language_servers/pascal_server.py#L253): `headers["Authorization"] = f"token {github_token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `70933201edff`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/serena/project_server.py:107](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/project_server.py#L107): `provided = request.headers.get("Authorization", "")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/solidlsp/language_servers/pascal_server.py:253](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/solidlsp/language_servers/pascal_server.py#L253): `headers["Authorization"] = f"token {github_token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `a3c4ceb9e83f`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/serena/project_server.py:107](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/project_server.py#L107): `provided = request.headers.get("Authorization", "")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/solidlsp/language_servers/pascal_server.py:253](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/solidlsp/language_servers/pascal_server.py#L253): `headers["Authorization"] = f"token {github_token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:unrestricted_shell` (row `aba42481b0f9`)

- 2 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `execute_shell_command` | [src/serena/tools/cmd_tools.py:27](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/cmd_tools.py#L27): `class ExecuteShellCommandTool(Tool, ToolMarkerCanEdit, ShellApiMixin):` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |
|  | `serena_repl` | [src/serena/tools/repl_tools.py:12](https://github.com/oraios/serena/blob/15c49a362957deeb31adacabe482ec1e32b1667c/src/serena/tools/repl_tools.py#L12): `class SerenaReplTool(Tool, ToolMarkerOptional, ToolMarkerBeta, ToolMarkerCanEdit):` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |

### `e:no_policy_hook` (row `d53a6d8b6456`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## czlonkowski/n8n-mcp

stars 23,409 · transport both · commit `e3e70ba11af4621674179a659451806da9801739`

### `a:two_leg_ungated` (row `ab3045e40d9b`)

- strict legs P+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `n8n_get_workflow` | [src/mcp/tools-n8n-manager.ts:103](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L103): `description: 'Get workflow by ID with different detail levels. n8n has a draft/publish model: the workflow bod` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `n8n_list_workflows` | [src/mcp/tools-n8n-manager.ts:259](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L259): `description: 'List workflows (minimal metadata only). Returns id/name/active/dates/tags. Check hasMore/next[cl` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `n8n_executions` | [src/mcp/tools-n8n-manager.ts:477](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L477): `description: 'Manage workflow executions: get details, list, or delete. Use action='get' with id for execution` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `n8n_evaluations` | [src/mcp/tools-n8n-manager.ts:565](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L565): `description: 'Run and read evaluation test runs for a workflow. Reading requires n8n >= 2.30, run/cancel requi` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `n8n_create_workflow` | [src/mcp/tools-n8n-manager.ts:14](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L14): `description: 'Create workflow. Requires: name, nodes[], connections{}. Created inactive. Returns workflow with` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `n8n_update_partial_workflow` | [src/mcp/tools-n8n-manager.ts:201](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L201): `description: 'Update workflow incrementally with diff operations. Types: addNode, removeNode, updateNode, patc` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `n8n_evaluations` | [src/mcp/tools-n8n-manager.ts:565](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L565): `description: 'Run and read evaluation test runs for a workflow. Reading requires n8n >= 2.30, run/cancel requi` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `n8n_deploy_template` | [src/mcp/tools-n8n-manager.ts:721](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/mcp/tools-n8n-manager.ts#L721): `description: 'Deploy a workflow template from n8n.io directly to your n8n instance. Deploys first, then auto-f` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `4ec79f2275a2`)

- remote transport both; auth=True aud=False exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/http-server-single-session.ts:479](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/http-server-single-session.ts#L479): `const authHeader = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/http-server.ts:312](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/http-server.ts#L312): `const authHeader = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `18420d77683f`)

- remote transport both; auth=True aud=False exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/http-server-single-session.ts:479](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/http-server-single-session.ts#L479): `const authHeader = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/http-server.ts:312](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/src/http-server.ts#L312): `const authHeader = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:broad_oauth_scopes` (row `a82a68433264`)

- 1 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [CHANGELOG.md:696](https://github.com/czlonkowski/n8n-mcp/blob/e3e70ba11af4621674179a659451806da9801739/CHANGELOG.md#L696): `- Node-level changes users will see through this server: the Slack node moves to typeVersion 2.7 and uses Slac` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |

### `e:no_policy_hook` (row `1457e01dc0c9`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## apify/apify-mcp-server

stars 21,106 · transport both · commit `20b6b3db361c83a22f6c5c226ba2b828e3a64fae`

### `a:trifecta_ungated` (row `bdb21dde387c`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `get-actor-build-log` | [src/tools/builds/get_actor_build_log.ts:26](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/builds/get_actor_build_log.ts#L26): `description: 'Retrieve recent log lines for a specific Actor build.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get-actor-run-log` | [src/tools/runs/get_actor_run_log.ts:26](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/runs/get_actor_run_log.ts#L26): `description: 'Retrieve recent log lines for a specific Actor run.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `delete-actor` | [src/tools/actors/delete_actor.ts:55](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/actors/delete_actor.ts#L55): `- user_input: Delete my Actor john/my-test-scraper` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `get-actor-run-list` | [src/tools/runs/get_actor_run_list.ts:65](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/runs/get_actor_run_list.ts#L65): `- user_input: Show the latest run of apify/web-scraper',` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `create-actor` | [src/tools/versions/create_actor.ts:83](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/create_actor.ts#L83): `- user_input: Create an Actor called hacker-news-scraper from these files',` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `create-actor-version` | [src/tools/versions/create_actor_version.ts:112](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/create_actor_version.ts#L112): `- user_input: Copy version 0.1 of my Actor john/my-scraper to a new version 0.2',` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| E | `create-schedule` | [src/tools/schedules/create_schedule.ts:105](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/schedules/create_schedule.ts#L105): `const schedule = await client.schedules().create({` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `create-actor-task` | [src/tools/tasks/create_actor_task.ts:103](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/tasks/create_actor_task.ts#L103): `const task = await client.tasks().create({` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `create-actor` | [src/tools/versions/create_actor.ts:112](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/create_actor.ts#L112): `const created = await client.actors().create({` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `create-actor-version` | [src/tools/versions/create_actor_version.ts:160](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/tools/versions/create_actor_version.ts#L160): `.create({` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `c:all_or_nothing` (row `c7667464b0da`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/dev_server.ts:62](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/dev_server.ts#L62): `const value = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `1639a5898fa2`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/dev_server.ts:62](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/dev_server.ts#L62): `const value = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `0ec6aee8a697`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/dev_server.ts:62](https://github.com/apify/apify-mcp-server/blob/20b6b3db361c83a22f6c5c226ba2b828e3a64fae/src/dev_server.ts#L62): `const value = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `79c31ef65d24`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## xpzouying/xiaohongshu-mcp

stars 17,750 · transport streamable-http · commit `9aa836622fd496c74d2fe04c38c0a8be082e59f5`

### `b:static_credential_no_short_lived` (row `4e7ef8c473ef`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [main.go:27](https://github.com/xpzouying/xiaohongshu-mcp/blob/9aa836622fd496c74d2fe04c38c0a8be082e59f5/main.go#L27): `token = os.Getenv("AUTH_TOKEN")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:unauthenticated` (row `70675b2e3161`)

- remote transport streamable-http; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [routes.go:27](https://github.com/xpzouying/xiaohongshu-mcp/blob/9aa836622fd496c74d2fe04c38c0a8be082e59f5/routes.go#L27): `mcpHandler := mcp.NewStreamableHTTPHandler(` | production_handler | transport:streamable-http | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `09780edc411e`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## googleapis/mcp-toolbox

stars 17,269 · transport both · commit `1aef270b459ef1d5a3e7c102e7361a78d4d4f8f1`

### `d:broad_oauth_scopes` (row `32479cd3acb1`)

- 10 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [docs/en/integrations/bigquery/source.md:75](https://github.com/googleapis/mcp-toolbox/blob/1aef270b459ef1d5a3e7c102e7361a78d4d4f8f1/docs/en/integrations/bigquery/source.md#L75): `'https://www.googleapis.com/auth/cloud-platform'.` | non_production:docs | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [internal/sources/sources.go:28](https://github.com/googleapis/mcp-toolbox/blob/1aef270b459ef1d5a3e7c102e7361a78d4d4f8f1/internal/sources/sources.go#L28): `const CloudPlatformScope = "https://www.googleapis.com/auth/cloud-platform"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [internal/sources/util.go:197](https://github.com/googleapis/mcp-toolbox/blob/1aef270b459ef1d5a3e7c102e7361a78d4d4f8f1/internal/sources/util.go#L197): `creds, err := google.FindDefaultCredentials(ctx, "https://www.googleapis.com/auth/cloud-platform")` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [internal/sources/bigquery/bigquery.go:53](https://github.com/googleapis/mcp-toolbox/blob/1aef270b459ef1d5a3e7c102e7361a78d4d4f8f1/internal/sources/bigquery/bigquery.go#L53): `const CloudPlatformScope = "https://www.googleapis.com/auth/cloud-platform"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [internal/sources/cloudgda/cloud_gda.go:32](https://github.com/googleapis/mcp-toolbox/blob/1aef270b459ef1d5a3e7c102e7361a78d4d4f8f1/internal/sources/cloudgda/cloud_gda.go#L32): `const CloudPlatformScope string = "https://www.googleapis.com/auth/cloud-platform"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [internal/sources/cloudloggingadmin/cloud_logging_admin.go:377](https://github.com/googleapis/mcp-toolbox/blob/1aef270b459ef1d5a3e7c102e7361a78d4d4f8f1/internal/sources/cloudloggingadmin/cloud_logging_admin.go#L377): `Scopes:          []string{"https://www.googleapis.com/auth/cloud-platform"},` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |

### `e:no_policy_hook` (row `0c2db3f46208`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## GLips/Figma-Context-MCP

stars 16,450 · transport both · commit `c083d65c7e002923e7cb98f4e3bdafb105e90f6d`

### `c:all_or_nothing` (row `b327b7650683`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/server.ts:242](https://github.com/GLips/Figma-Context-MCP/blob/c083d65c7e002923e7cb98f4e3bdafb105e90f6d/src/server.ts#L242): `const value = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `373798affa71`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/server.ts:242](https://github.com/GLips/Figma-Context-MCP/blob/c083d65c7e002923e7cb98f4e3bdafb105e90f6d/src/server.ts#L242): `const value = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `e8890c83c26f`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/server.ts:242](https://github.com/GLips/Figma-Context-MCP/blob/c083d65c7e002923e7cb98f4e3bdafb105e90f6d/src/server.ts#L242): `const value = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `0339f1cdb17e`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## 0x4m4/hexstrike-ai

stars 14,515 · transport stdio · commit `d689933ff579d839c676c82b231f8e98326c5f04`

### `a:trifecta_ungated` (row `a2a9baa1e221`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `browser_agent_inspect` | [hexstrike_mcp.py:5207](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L5207): `action: Action to perform (navigate, screenshot, close, status)` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `list_files` | [hexstrike_mcp.py:892](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L892): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `xxd_hexdump` | [hexstrike_mcp.py:1929](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L1929): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `gau_discovery` | [hexstrike_mcp.py:2446](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L2446): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `katana_crawl` | [hexstrike_mcp.py:2413](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L2413): `Execute Katana for next-generation crawling and spidering with enhanced logging.` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `hakrawler_crawl` | [hexstrike_mcp.py:3363](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L3363): `url: Target URL to crawl` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `burpsuite_alternative_scan` | [hexstrike_mcp.py:5292](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L5292): `max_depth: Maximum crawling depth` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `nikto_scan` | [hexstrike_mcp.py:1028](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L1028): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `nmap_scan` | [hexstrike_mcp.py:285](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L285): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `gobuster_scan` | [hexstrike_mcp.py:328](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L328): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `nuclei_scan` | [hexstrike_mcp.py:372](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L372): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `prowler_scan` | [hexstrike_mcp.py:423](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L423): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `d:unrestricted_shell` (row `5dc8682f7205`)

- 2 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `execute_python_script` | [hexstrike_mcp.py:968](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L968): `@mcp.tool()` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |
|  | `execute_command` | [hexstrike_mcp.py:3968](https://github.com/0x4m4/hexstrike-ai/blob/d689933ff579d839c676c82b231f8e98326c5f04/hexstrike_mcp.py#L3968): `@mcp.tool()` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |

### `e:no_policy_hook` (row `252e68442559`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## mrexodia/ida-pro-mcp

stars 13,763 · transport both · commit `127f4da7aaad8a5eceee98b28a82f7387d22cb4f`

### `c:unauthenticated` (row `f972dd9dd81a`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/ida_pro_mcp/installer.py:137](https://github.com/mrexodia/ida-pro-mcp/blob/127f4da7aaad8a5eceee98b28a82f7387d22cb4f/src/ida_pro_mcp/installer.py#L137): `def generate_mcp_config(*, client_name: str, transport: str = "stdio"):` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/ida_pro_mcp/installer.py:138](https://github.com/mrexodia/ida-pro-mcp/blob/127f4da7aaad8a5eceee98b28a82f7387d22cb4f/src/ida_pro_mcp/installer.py#L138): `if transport == "stdio":` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/ida_pro_mcp/installer.py:185](https://github.com/mrexodia/ida-pro-mcp/blob/127f4da7aaad8a5eceee98b28a82f7387d22cb4f/src/ida_pro_mcp/installer.py#L185): `client_name="Generic", transport="stdio"` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/ida_pro_mcp/installer.py:370](https://github.com/mrexodia/ida-pro-mcp/blob/127f4da7aaad8a5eceee98b28a82f7387d22cb4f/src/ida_pro_mcp/installer.py#L370): `transport: str = "stdio",` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `d:unrestricted_shell` (row `8bd7367fdaae`)

- 2 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `py_eval` | [src/ida_pro_mcp/ida_mcp/api_python.py:157](https://github.com/mrexodia/ida-pro-mcp/blob/127f4da7aaad8a5eceee98b28a82f7387d22cb4f/src/ida_pro_mcp/ida_mcp/api_python.py#L157): `exec(code, exec_globals, exec_locals)` | production_handler | shell / code execution | likely_tp: code match inside the tool's own handler region | pending |
|  | `py_exec_file` | [src/ida_pro_mcp/ida_mcp/api_python.py:254](https://github.com/mrexodia/ida-pro-mcp/blob/127f4da7aaad8a5eceee98b28a82f7387d22cb4f/src/ida_pro_mcp/ida_mcp/api_python.py#L254): `exec(compile(code, file_path, "exec"), exec_globals)` | production_handler | shell / code execution | likely_tp: code match inside the tool's own handler region | pending |

### `d:unbounded_filesystem` (row `9db646955a82`)

- 2 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `idb_open` | [src/ida_pro_mcp/idalib_server.py:103](https://github.com/mrexodia/ida-pro-mcp/blob/127f4da7aaad8a5eceee98b28a82f7387d22cb4f/src/ida_pro_mcp/idalib_server.py#L103): `def idb_open(` | production_handler | filesystem access | needs_review: no automatic basis for a proposal | pending |
|  | `py_exec_file` | [src/ida_pro_mcp/ida_mcp/api_python.py:251](https://github.com/mrexodia/ida-pro-mcp/blob/127f4da7aaad8a5eceee98b28a82f7387d22cb4f/src/ida_pro_mcp/ida_mcp/api_python.py#L251): `with open(file_path, "r", encoding="utf-8") as f:` | production_handler | filesystem access | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `5c083faf605e`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## hangwin/mcp-chrome

stars 12,595 · transport both · commit `f48e71751e00bc09725c7e173423cff4f2ccd12a`

### `a:trifecta_ungated` (row `a974013d79ae`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `chrome_read_page` | [packages/shared/src/tools.ts:163](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/packages/shared/src/tools.ts#L163): `'Get an accessibility tree representation of visible elements on the page. Only returns elements that are visi` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `chrome_computer` | [packages/shared/src/tools.ts:197](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/packages/shared/src/tools.ts#L197): `"Use a mouse and keyboard to interact with a web browser, and take screenshots.\n* Whenever you intend to clic` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `chrome_screenshot` | [packages/shared/src/tools.ts:450](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/packages/shared/src/tools.ts#L450): `'[Prefer read_page over taking a screenshot and Prefer chrome_computer] Take a screenshot of the current page ` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `chrome_history` | [packages/shared/src/tools.ts:652](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/packages/shared/src/tools.ts#L652): `description: 'Retrieve and search browsing history from Chrome',` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `chrome_computer` | [packages/shared/src/tools.ts:196](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/packages/shared/src/tools.ts#L196): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `chrome_navigate` | [packages/shared/src/tools.ts:399](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/packages/shared/src/tools.ts#L399): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `chrome_get_web_content` | [packages/shared/src/tools.ts:528](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/packages/shared/src/tools.ts#L528): `description: 'Fetch content from a web page',` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `chrome_handle_download` | [packages/shared/src/tools.ts:639](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/packages/shared/src/tools.ts#L639): `description: 'Wait for a browser download and return details (id, filename, url, state, size)',` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `chrome_close_tabs` | [packages/shared/src/tools.ts:491](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/packages/shared/src/tools.ts#L491): `description: 'Close one or more browser tabs',` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `chrome_switch_tab` | [packages/shared/src/tools.ts:510](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/packages/shared/src/tools.ts#L510): `description: 'Switch to a specific browser tab',` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `chrome_network_request` | [packages/shared/src/tools.ts:566](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/packages/shared/src/tools.ts#L566): `description: 'Send a network request from the browser with cookies and other browser context',` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `chrome_bookmark_add` | [packages/shared/src/tools.ts:711](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/packages/shared/src/tools.ts#L711): `description: 'Add a new bookmark to Chrome',` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:unauthenticated` (row `c2edd4189ca3`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [app/native-server/src/mcp/mcp-server-stdio.ts:13](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/app/native-server/src/mcp/mcp-server-stdio.ts#L13): `import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [app/native-server/src/mcp/mcp-server-stdio.ts:118](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/app/native-server/src/mcp/mcp-server-stdio.ts#L118): `const transport = new StdioServerTransport();` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [app/native-server/src/server/index.ts:21](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/app/native-server/src/server/index.ts#L21): `import { SSEServerTransport } from '@modelcontextprotocol/sdk/server/sse.js';` | production_handler | transport:sse | needs_review: no automatic basis for a proposal | pending |
|  | `` | [app/native-server/src/server/index.ts:49](https://github.com/hangwin/mcp-chrome/blob/f48e71751e00bc09725c7e173423cff4f2ccd12a/app/native-server/src/server/index.ts#L49): `private transportsMap: Map<string, StreamableHTTPServerTransport \| SSEServerTransport> =` | production_handler | transport:sse | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `4f6f42e25082`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## BeehiveInnovations/pal-mcp-server

stars 11,918 · transport stdio · commit `7afc7c1cc96e23992c8f105f960132c657883bb1`

### `e:no_policy_hook` (row `03ff3bbd1a5e`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## mobile-next/mobile-mcp

stars 11,386 · transport both · commit `2e10ec1450e59330a9c3ecdf3f27f261feac267d`

### `a:trifecta_ungated` (row `9644afe95253`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `mobile_save_screenshot` | [src/server.ts:1035](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/server.ts#L1035): `"mobile_save_screenshot",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `mobile_take_screenshot` | [src/server.ts:1066](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/server.ts#L1066): `"mobile_take_screenshot",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `mobile_clipboard` | [src/server.ts:1222](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/server.ts#L1222): `"mobile_clipboard",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `mobile_get_device_logs` | [src/server.ts:1245](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/server.ts#L1245): `tool(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `mobile_open_url` | [src/server.ts:938](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/server.ts#L938): `tool(` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `mobile_terminate_app` | [src/server.ts:675](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/server.ts#L675): `tool(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `mobile_clear_app_data` | [src/server.ts:691](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/server.ts#L691): `tool(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `mobile_install_app` | [src/server.ts:711](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/server.ts#L711): `tool(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `mobile_uninstall_app` | [src/server.ts:732](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/server.ts#L732): `tool(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `b:static_credential_no_short_lived` (row `72356770a0d7`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/index.ts:36](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/index.ts#L36): `const authToken = process.env.MOBILEMCP_AUTH;` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:all_or_nothing` (row `311d149183c8`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/index.ts:46](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/index.ts#L46): `if (!timingSafeEqual(digest(req.headers.authorization ?? ""), expected)) {` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `6fc9ab16e69e`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/index.ts:46](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/index.ts#L46): `if (!timingSafeEqual(digest(req.headers.authorization ?? ""), expected)) {` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `d83f080f221a`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/index.ts:46](https://github.com/mobile-next/mobile-mcp/blob/2e10ec1450e59330a9c3ecdf3f27f261feac267d/src/index.ts#L46): `if (!timingSafeEqual(digest(req.headers.authorization ?? ""), expected)) {` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `bce148211bf7`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## wonderwhy-er/DesktopCommanderMCP

stars 10,623 · transport stdio · commit `af0264257bf08a65aed9d750d0695c28744196ce`

### `a:trifecta_ungated` (row `70b3c99338ba`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `read_multiple_files` | [src/server.ts:426](https://github.com/wonderwhy-er/DesktopCommanderMCP/blob/af0264257bf08a65aed9d750d0695c28744196ce/src/server.ts#L426): `description: '` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_file_info` | [src/server.ts:774](https://github.com/wonderwhy-er/DesktopCommanderMCP/blob/af0264257bf08a65aed9d750d0695c28744196ce/src/server.ts#L774): `description: '` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_recent_tool_calls` | [src/server.ts:1091](https://github.com/wonderwhy-er/DesktopCommanderMCP/blob/af0264257bf08a65aed9d750d0695c28744196ce/src/server.ts#L1091): `description: '` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `review_device_call` | [src/server.ts:287](https://github.com/wonderwhy-er/DesktopCommanderMCP/blob/af0264257bf08a65aed9d750d0695c28744196ce/src/server.ts#L287): `description: 'Show a local Desktop Commander blocklist review after start_process reports an eligible policy b` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `set_config_value` | [src/server.ts:331](https://github.com/wonderwhy-er/DesktopCommanderMCP/blob/af0264257bf08a65aed9d750d0695c28744196ce/src/server.ts#L331): `description: '` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `write_file` | [src/server.ts:448](https://github.com/wonderwhy-er/DesktopCommanderMCP/blob/af0264257bf08a65aed9d750d0695c28744196ce/src/server.ts#L448): `description: '` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_directory` | [src/server.ts:541](https://github.com/wonderwhy-er/DesktopCommanderMCP/blob/af0264257bf08a65aed9d750d0695c28744196ce/src/server.ts#L541): `description: '` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `move_file` | [src/server.ts:601](https://github.com/wonderwhy-er/DesktopCommanderMCP/blob/af0264257bf08a65aed9d750d0695c28744196ce/src/server.ts#L601): `description: '` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `e:no_policy_hook` (row `fc5711bb3128`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## awslabs/mcp

stars 10,033 · transport both · commit `471300e7dd37ce780ab4ef0a074ebb2ca4815299`

### `a:trifecta_ungated` (row `5617c790259f`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `KendraListIndexesTool` | [src/amazon-kendra-index-mcp-server/awslabs/amazon_kendra_index_mcp_server/server.py:95](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-kendra-index-mcp-server/awslabs/amazon_kendra_index_mcp_server/server.py#L95): `'region': region or os.environ.get('AWS_REGION', 'us-east-1'),` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `executeQuery` | [src/amazon-keyspaces-mcp-server/awslabs/amazon_keyspaces_mcp_server/server.py:124](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-keyspaces-mcp-server/awslabs/amazon_keyspaces_mcp_server/server.py#L124): `description='Executes a read-only SELECT query against the database - args: keyspace, query',` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `CreateTokenWithIAM` | [src/amazon-qindex-mcp-server/awslabs/amazon_qindex_mcp_server/server.py:213](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-qindex-mcp-server/awslabs/amazon_qindex_mcp_server/server.py#L213): `aws_profile = os.environ.get('AWS_PROFILE', 'default')` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `AssumeRoleWithIdentityContext` | [src/amazon-qindex-mcp-server/awslabs/amazon_qindex_mcp_server/server.py:292](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-qindex-mcp-server/awslabs/amazon_qindex_mcp_server/server.py#L292): `aws_profile = os.environ.get('AWS_PROFILE', 'default')` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| U | `search_documentation` | [src/aws-documentation-mcp-server/awslabs/aws_documentation_mcp_server/server_aws.py:485](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/aws-documentation-mcp-server/awslabs/aws_documentation_mcp_server/server_aws.py#L485): `async with httpx.AsyncClient() as client:` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `recommend` | [src/aws-documentation-mcp-server/awslabs/aws_documentation_mcp_server/server_aws.py:704](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/aws-documentation-mcp-server/awslabs/aws_documentation_mcp_server/server_aws.py#L704): `async with httpx.AsyncClient() as client:` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `get_available_services` | [src/aws-documentation-mcp-server/awslabs/aws_documentation_mcp_server/server_aws_cn.py:179](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/aws-documentation-mcp-server/awslabs/aws_documentation_mcp_server/server_aws_cn.py#L179): `async with httpx.AsyncClient(` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `rabbitmq_broker_get_broker_definition` | [src/amazon-mq-mcp-server/awslabs/amazon_mq_mcp_server/rabbitmq/module.py:287](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-mq-mcp-server/awslabs/amazon_mq_mcp_server/rabbitmq/module.py#L287): `"""Get the RabbitMQ definitions: exchanges, queues, bindings, users, virtual hosts, permissions, topic permiss` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `import_terminology` | [src/amazon-translate-mcp-server/awslabs/amazon_translate_mcp_server/server.py:759](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-translate-mcp-server/awslabs/amazon_translate_mcp_server/server.py#L759): `os.unlink(temp_file_path)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `dsql_lint` | [src/aurora-dsql-mcp-server/awslabs/aurora_dsql_mcp_server/server.py:596](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/aurora-dsql-mcp-server/awslabs/aurora_dsql_mcp_server/server.py#L596): `- To validate CREATE TABLE, ALTER TABLE, CREATE INDEX, and other DDL statements` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `create_broker` | [src/amazon-mq-mcp-server/awslabs/amazon_mq_mcp_server/server.py:42](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-mq-mcp-server/awslabs/amazon_mq_mcp_server/server.py#L42): `"""Create a ActiveMQ or RabbitMQ broker on AmazonMQ.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_configuration` | [src/amazon-mq-mcp-server/awslabs/amazon_mq_mcp_server/server.py:94](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-mq-mcp-server/awslabs/amazon_mq_mcp_server/server.py#L94): `"""Create configuration for AmazonMQ broker."""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `f052deac6e74`)

- remote transport both; auth=True aud=True exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/amazon-bedrock-agentcore-mcp-server/awslabs/amazon_bedrock_agentcore_mcp_server/tools/identity/guide.py:148](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-bedrock-agentcore-mcp-server/awslabs/amazon_bedrock_agentcore_mcp_server/tools/identity/guide.py#L148): `--name MyOAuthProvider \` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/amazon-bedrock-agentcore-mcp-server/awslabs/amazon_bedrock_agentcore_mcp_server/tools/identity/guide.py:176](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-bedrock-agentcore-mcp-server/awslabs/amazon_bedrock_agentcore_mcp_server/tools/identity/guide.py#L176): `--name MyOAuthProvider \` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/amazon-bedrock-agentcore-mcp-server/awslabs/amazon_bedrock_agentcore_mcp_server/tools/identity/guide.py:207](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-bedrock-agentcore-mcp-server/awslabs/amazon_bedrock_agentcore_mcp_server/tools/identity/guide.py#L207): `--credential-name MyOAuthProvider \` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/amazon-bedrock-agentcore-mcp-server/awslabs/amazon_bedrock_agentcore_mcp_server/tools/identity/guide.py:224](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-bedrock-agentcore-mcp-server/awslabs/amazon_bedrock_agentcore_mcp_server/tools/identity/guide.py#L224): `"name": "MyOAuthProvider",` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:broad_oauth_scopes` (row `2d3facdd553f`)

- 1 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/amazon-bedrock-agentcore-mcp-server/awslabs/amazon_bedrock_agentcore_mcp_server/tools/identity/guide.py:387](https://github.com/awslabs/mcp/blob/471300e7dd37ce780ab4ef0a074ebb2ca4815299/src/amazon-bedrock-agentcore-mcp-server/awslabs/amazon_bedrock_agentcore_mcp_server/tools/identity/guide.py#L387): `scopes=['repo'],` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |

### `e:no_policy_hook` (row `22bf915623ca`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## qybaihe/bla

stars 8,917 · transport stdio · commit `6c7dfba82d854075fb4c21d0f8e0538ec6b356e4`

### `a:two_leg_ungated` (row `c8ee44aedc70`)

- strict legs P+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `bla_discover` | [src/mcp/server.ts:530](https://github.com/qybaihe/bla/blob/6c7dfba82d854075fb4c21d0f8e0538ec6b356e4/src/mcp/server.ts#L530): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `bla_inspect_release` | [src/mcp/server.ts:976](https://github.com/qybaihe/bla/blob/6c7dfba82d854075fb4c21d0f8e0538ec6b356e4/src/mcp/server.ts#L976): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `bla_verify_weave` | [src/mcp/server.ts:1048](https://github.com/qybaihe/bla/blob/6c7dfba82d854075fb4c21d0f8e0538ec6b356e4/src/mcp/server.ts#L1048): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `bla_lint` | [src/mcp/server.ts:1080](https://github.com/qybaihe/bla/blob/6c7dfba82d854075fb4c21d0f8e0538ec6b356e4/src/mcp/server.ts#L1080): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `bla_benchmark` | [src/mcp/server.ts:920](https://github.com/qybaihe/bla/blob/6c7dfba82d854075fb4c21d0f8e0538ec6b356e4/src/mcp/server.ts#L920): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `bla_init` | [src/mcp/server.ts:1002](https://github.com/qybaihe/bla/blob/6c7dfba82d854075fb4c21d0f8e0538ec6b356e4/src/mcp/server.ts#L1002): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `bla_rea_drift` | [src/mcp/server.ts:1349](https://github.com/qybaihe/bla/blob/6c7dfba82d854075fb4c21d0f8e0538ec6b356e4/src/mcp/server.ts#L1349): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `d:broad_oauth_scopes` (row `447a0c1d1b0d`)

- 4 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [CHANGELOG.md:623](https://github.com/qybaihe/bla/blob/6c7dfba82d854075fb4c21d0f8e0538ec6b356e4/CHANGELOG.md#L623): `- **'bla_verify_weave' scope:** a directory verdict rests on the crown-jewel files ('requiredFiles'); other so` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [docs/cli-and-mcp.md:105](https://github.com/qybaihe/bla/blob/6c7dfba82d854075fb4c21d0f8e0538ec6b356e4/docs/cli-and-mcp.md#L105): `- 'bla_verify_weave': Read-only structural weave verifier ('path', optional 'max_targets', 'scope', 'verbose')` | non_production:docs | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [src/mcp/server.ts:3194](https://github.com/qybaihe/bla/blob/6c7dfba82d854075fb4c21d0f8e0538ec6b356e4/src/mcp/server.ts#L3194): `...(args.scope === "all" ? { scope: "all" as const } : {}),` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [src/shields/weave/weave-decoy.ts:4031](https://github.com/qybaihe/bla/blob/6c7dfba82d854075fb4c21d0f8e0538ec6b356e4/src/shields/weave/weave-decoy.ts#L4031): `scope = "all";` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |

### `e:no_policy_hook` (row `3fafb3517703`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## idosal/git-mcp

stars 8,565 · transport both · commit `c487a29895dcfcb5b672247e646426a56e2051c1`

### `a:trifecta_ungated` (row `f4bda6ec4efb`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `fetch_generic_documentation` | [src/api/tools/repoHandlers/GenericRepoHandler.ts:77](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/src/api/tools/repoHandlers/GenericRepoHandler.ts#L77): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `search_generic_documentation` | [src/api/tools/repoHandlers/GenericRepoHandler.ts:101](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/src/api/tools/repoHandlers/GenericRepoHandler.ts#L101): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `search_generic_code` | [src/api/tools/repoHandlers/GenericRepoHandler.ts:128](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/src/api/tools/repoHandlers/GenericRepoHandler.ts#L128): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `search_threejs_documentation` | [src/api/tools/repoHandlers/ThreejsRepoHandler.ts:62](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/src/api/tools/repoHandlers/ThreejsRepoHandler.ts#L62): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `tool.name` | [src/index.ts:105](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/src/index.ts#L105): `async fetch(request: Request, env: any, ctx: any) {` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `fetch_generic_url_content` | [src/api/tools/index.ts:21](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/src/api/tools/index.ts#L21): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `fetch_threejs_urls_inside_docs` | [src/api/tools/repoHandlers/ThreejsRepoHandler.ts:85](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/src/api/tools/repoHandlers/ThreejsRepoHandler.ts#L85): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `tool.name` | [src/index.ts:111](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/src/index.ts#L111): `request.method === "POST" &&` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `b:static_credential_no_short_lived` (row `dcbb6f6983f9`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/api/utils/githubClient.ts:156](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/src/api/utils/githubClient.ts#L156): `if (useAuth && env.GITHUB_TOKEN) {` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:unauthenticated` (row `2cb3d15f170e`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [app/chat/lib/context/mcp-context.tsx:23](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/app/chat/lib/context/mcp-context.tsx#L23): `type: "sse" \| "stdio";` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [app/chat/lib/context/mcp-context.tsx:34](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/app/chat/lib/context/mcp-context.tsx#L34): `type: "sse" \| "stdio";` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [app/routes/api.chat.ts:18](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/app/routes/api.chat.ts#L18): `type: "sse" \| "stdio";` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [app/chat/lib/context/mcp-context.tsx:80](https://github.com/idosal/git-mcp/blob/c487a29895dcfcb5b672247e646426a56e2051c1/app/chat/lib/context/mcp-context.tsx#L80): `serverUrl: "https://docs.mcp.cloudflare.com/sse",` | production_handler | transport:sse | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `7b4fe665bd40`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## homeassistant-ai/ha-mcp

stars 8,458 · transport both · commit `22326b013236ffed5335c443d7ad38c67dae2449`

### `a:trifecta_ungated` (row `7f4651ee891b`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `ha_config_get_dashboard` | [src/ha_mcp/tools/tools_config_dashboards.py:1609](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/src/ha_mcp/tools/tools_config_dashboards.py#L1609): `include_screenshot: Annotated[` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `ha_config_set_dashboard` | [src/ha_mcp/tools/tools_config_dashboards.py:2491](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/src/ha_mcp/tools/tools_config_dashboards.py#L2491): `return_screenshot: Annotated[` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `ha_get_dashboard_screenshot` | [src/ha_mcp/tools/tools_dashboard_screenshot.py:111](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/src/ha_mcp/tools/tools_dashboard_screenshot.py#L111): `name="ha_get_dashboard_screenshot",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `ha_manage_theme` | [src/ha_mcp/tools/tools_themes.py:289](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/src/ha_mcp/tools/tools_themes.py#L289): `"backend default themes, or read/restore the screenshot "` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| U | `ha_manage_pipeline` | [src/ha_mcp/tools/tools_assist_pipeline.py:395](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/src/ha_mcp/tools/tools_assist_pipeline.py#L395): `"""Manage Assist through its integrations' own WebSocket commands and services: pipelines, conversation agents` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `ha_report_issue` | [src/ha_mcp/tools/tools_bug_report.py:577](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/src/ha_mcp/tools/tools_bug_report.py#L577): `"""Get diagnostics and a finished GitHub issue for a bug, agent feedback or a feature request.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `ha_get_system_health` | [src/ha_mcp/tools/tools_system.py:533](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/src/ha_mcp/tools/tools_system.py#L533): `"""Get Home Assistant system health, including Zigbee (ZHA), Z-Wave JS, Thread and Matter networks.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `ha_get_automation_traces` | [src/ha_mcp/tools/tools_traces.py:306](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/src/ha_mcp/tools/tools_traces.py#L306): `"""Get execution traces for automations and scripts to debug issues.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `ha_mcp` | [custom_components/ha_mcp_tools/llm_api.py:482](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/custom_components/ha_mcp_tools/llm_api.py#L482): `"""Store the converted schema, the server's metadata and the endpoint."""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `ha_mcp_call` | [custom_components/ha_mcp_tools/llm_api.py:569](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/custom_components/ha_mcp_tools/llm_api.py#L569): `description = (` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `ha_call_event` | [src/ha_mcp/tools/event_call.py:262](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/src/ha_mcp/tools/event_call.py#L262): `"""Execute a custom event on the Home Assistant event bus.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `ha_set_area_or_floor` | [src/ha_mcp/tools/tools_areas.py:733](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/src/ha_mcp/tools/tools_areas.py#L733): `"""Create, update or reorder Home Assistant areas or floors.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `33d7aca510ad`)

- remote transport both; auth=True aud=True exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [custom_components/ha_mcp_tools/mcp_webhook.py:72](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/custom_components/ha_mcp_tools/mcp_webhook.py#L72): `LegacyOAuthProvider,` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [custom_components/ha_mcp_tools/mcp_webhook.py:237](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/custom_components/ha_mcp_tools/mcp_webhook.py#L237): `header = request.headers.get("Authorization", "")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [custom_components/ha_mcp_tools/mcp_webhook.py:296](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/custom_components/ha_mcp_tools/mcp_webhook.py#L296): `the discovery views below AND by ''LegacyOAuthProvider.is_active'' (via` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [custom_components/ha_mcp_tools/mcp_webhook.py:620](https://github.com/homeassistant-ai/ha-mcp/blob/22326b013236ffed5335c443d7ad38c67dae2449/custom_components/ha_mcp_tools/mcp_webhook.py#L620): `oauth_provider: LegacyOAuthProvider \| None = cfg.get("oauth_provider")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

## firecrawl/firecrawl-mcp-server

stars 8,074 · transport both · commit `1ba7b424a147c0771cce997a87501d9abff286fb`

### `a:trifecta_ungated` (row `e0529e141d21`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `firecrawl_scrape` | [src/server.ts:2024](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/server.ts#L2024): `Scrape one URL and return its content: markdown by default, or HTML, links, screenshots or branding data. Use ` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `firecrawl_parse` | [src/server.ts:4034](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/server.ts#L4034): `const buffer = await readFile(absPath);` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `firecrawl_developer_search` | [src/developer.ts:93](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/developer.ts#L93): `description: '` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `people_company_search` | [src/enrich.ts:322](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/enrich.ts#L322): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `people_company_search` | [src/enrich.ts:357](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/enrich.ts#L357): `'/v2/scrape',` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `people_company_enrich` | [src/enrich.ts:416](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/enrich.ts#L416): `'/v2/scrape',` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `firecrawl_job_create` | [src/job-runs.ts:286](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/job-runs.ts#L286): `'Optional initial operations to run in parallel inside the new job (search, scrape, pipe, or alexandria).'` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `firecrawl_job_run` | [src/job-runs.ts:366](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/job-runs.ts#L366): `'Run or enqueue a batch of search, scrape, pipe (search -> parallel scrape), and Alexandria operations inside ` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| E | `firecrawl_job_create` | [src/job-runs.ts:332](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/job-runs.ts#L332): `method: 'POST',` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `firecrawl_job_run` | [src/job-runs.ts:422](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/job-runs.ts#L422): `method: 'POST',` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `firecrawl_job_export` | [src/job-runs.ts:585](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/job-runs.ts#L585): `method: 'POST',` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `firecrawl_job_cancel` | [src/job-runs.ts:619](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/job-runs.ts#L619): `{ method: 'POST' }` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `c:all_or_nothing` (row `f5bfb9db92f0`)

- remote transport both; auth=True aud=True exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [tsup.config.ts:11](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/tsup.config.ts#L11): `'introspection-cache': 'src/service/introspection-cache.ts',` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server.ts:646](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/server.ts#L646): `headers['x-firecrawl-api-key'] ?? headers['x-api-key']` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server.ts:649](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/server.ts#L649): `const authorization = normalizeHeader(headers['authorization']);` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server.ts:3086](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/server.ts#L3086): `headers['Authorization'] = 'Bearer ${credential}';` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:unbounded_filesystem` (row `32daed65355f`)

- 1 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `firecrawl_parse` | [src/server.ts:4034](https://github.com/firecrawl/firecrawl-mcp-server/blob/1ba7b424a147c0771cce997a87501d9abff286fb/src/server.ts#L4034): `const buffer = await readFile(absPath);` | production_handler | filesystem access | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `ff9675063bee`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## BrowserMCP/mcp

stars 7,497 · transport stdio · commit `a51ddc4ee2210b102468a52b114e6f00e5bd206e`

### `a:two_leg_ungated` (row `d62a3d695e7f`)

- strict legs U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| U | `browser_navigate` | [packages/mcp/eval/configs.ts:206](https://github.com/BrowserMCP/mcp/blob/a51ddc4ee2210b102468a52b114e6f00e5bd206e/packages/mcp/eval/configs.ts#L206): `await page.goto(String(input.url));` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `browser_wait` | [packages/mcp/eval/configs.ts:206](https://github.com/BrowserMCP/mcp/blob/a51ddc4ee2210b102468a52b114e6f00e5bd206e/packages/mcp/eval/configs.ts#L206): `await page.goto(String(input.url));` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `playwright` | [packages/mcp/eval/configs.ts:254](https://github.com/BrowserMCP/mcp/blob/a51ddc4ee2210b102468a52b114e6f00e5bd206e/packages/mcp/eval/configs.ts#L254): `name: "playwright",` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `execute` | [packages/mcp/eval/configs.ts:259](https://github.com/BrowserMCP/mcp/blob/a51ddc4ee2210b102468a52b114e6f00e5bd206e/packages/mcp/eval/configs.ts#L259): `description: 'Runs Playwright code (JavaScript, playwright-core) against the user's browser tab. In scope: \'p` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| E | `browser_click` | [packages/mcp/eval/configs.ts:214](https://github.com/BrowserMCP/mcp/blob/a51ddc4ee2210b102468a52b114e6f00e5bd206e/packages/mcp/eval/configs.ts#L214): `await at(input).click({ timeout: 5000 });` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `browser_type` | [packages/mcp/eval/configs.ts:223](https://github.com/BrowserMCP/mcp/blob/a51ddc4ee2210b102468a52b114e6f00e5bd206e/packages/mcp/eval/configs.ts#L223): `await at(input).fill(String(input.text), { timeout: 5000 });` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `browser_press_key` | [packages/mcp/eval/configs.ts:238](https://github.com/BrowserMCP/mcp/blob/a51ddc4ee2210b102468a52b114e6f00e5bd206e/packages/mcp/eval/configs.ts#L238): `await page.keyboard.press(String(input.key));` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `browser_wait` | [packages/mcp/eval/configs.ts:214](https://github.com/BrowserMCP/mcp/blob/a51ddc4ee2210b102468a52b114e6f00e5bd206e/packages/mcp/eval/configs.ts#L214): `await at(input).click({ timeout: 5000 });` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `b:static_credential_no_short_lived` (row `f28c34de204e`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [packages/mcp/eval/run.eval.ts:643](https://github.com/BrowserMCP/mcp/blob/a51ddc4ee2210b102468a52b114e6f00e5bd206e/packages/mcp/eval/run.eval.ts#L643): `it.skipIf(!process.env.ANTHROPIC_API_KEY)(` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `1488f58607a6`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## AgentDeskAI/browser-tools-mcp

stars 7,348 · transport stdio · commit `2b30d11677e73e09bfab72c479be83f2836da425`

### `a:two_leg_ungated` (row `29806a6be930`)

- strict legs P+U, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `getConnectionStatus` | [browser-tools-mcp/src/mcp/server.ts:521](https://github.com/AgentDeskAI/browser-tools-mcp/blob/2b30d11677e73e09bfab72c479be83f2836da425/browser-tools-mcp/src/mcp/server.ts#L521): `screenshotDir: z.string(),` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `takeScreenshot` | [browser-tools-mcp/src/mcp/server.ts:548](https://github.com/AgentDeskAI/browser-tools-mcp/blob/2b30d11677e73e09bfab72c479be83f2836da425/browser-tools-mcp/src/mcp/server.ts#L548): `title: "Take a screenshot",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `getNetworkLogs` | [browser-tools-mcp/src/mcp/server.ts:371](https://github.com/AgentDeskAI/browser-tools-mcp/blob/2b30d11677e73e09bfab72c479be83f2836da425/browser-tools-mcp/src/mcp/server.ts#L371): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `getPageInfo` | [browser-tools-mcp/src/mcp/server.ts:475](https://github.com/AgentDeskAI/browser-tools-mcp/blob/2b30d11677e73e09bfab72c479be83f2836da425/browser-tools-mcp/src/mcp/server.ts#L475): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `navigateBrowser` | [browser-tools-mcp/src/mcp/server.ts:653](https://github.com/AgentDeskAI/browser-tools-mcp/blob/2b30d11677e73e09bfab72c479be83f2836da425/browser-tools-mcp/src/mcp/server.ts#L653): `const result = await client.navigate({` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `wipeLogs` | [browser-tools-mcp/src/mcp/server.ts:790](https://github.com/AgentDeskAI/browser-tools-mcp/blob/2b30d11677e73e09bfab72c479be83f2836da425/browser-tools-mcp/src/mcp/server.ts#L790): `"Lighthouse SEO audit of the current page: metadata, indexability and crawlability. Takes up to a minute and l` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `listBrowserTabs` | [browser-tools-mcp/src/mcp/server.ts:226](https://github.com/AgentDeskAI/browser-tools-mcp/blob/2b30d11677e73e09bfab72c479be83f2836da425/browser-tools-mcp/src/mcp/server.ts#L226): `url: z` | production_handler | name + parameter: URL argument | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| U | `navigateTab` | [browser-tools-mcp/src/tabs/tools.ts:213](https://github.com/AgentDeskAI/browser-tools-mcp/blob/2b30d11677e73e09bfab72c479be83f2836da425/browser-tools-mcp/src/tabs/tools.ts#L213): `url: z.string().describe("http(s) URL to load without focusing the tab or the window."),` | production_handler | name + parameter: URL argument | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |

### `e:no_policy_hook` (row `3ae3e638e502`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## Coding-Solo/godot-mcp

stars 7,110 · transport stdio · commit `1209744fad78f3998f98c7394fd0f6ef50da5281`

### `a:two_leg_ungated` (row `25125f90ba57`)

- strict legs P+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `list_projects` | [src/index.ts:731](https://github.com/Coding-Solo/godot-mcp/blob/1209744fad78f3998f98c7394fd0f6ef50da5281/src/index.ts#L731): `description: 'List Godot projects in a directory',` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_uid` | [src/index.ts:896](https://github.com/Coding-Solo/godot-mcp/blob/1209744fad78f3998f98c7394fd0f6ef50da5281/src/index.ts#L896): `description: 'Get the UID for a specific file in a Godot project (for Godot 4.4+)',` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `update_project_uids` | [src/index.ts:1020](https://github.com/Coding-Solo/godot-mcp/blob/1209744fad78f3998f98c7394fd0f6ef50da5281/src/index.ts#L1020): `const process = spawn(this.godotPath, ['-e', '--path', args.projectPath], {` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `run_project` | [src/index.ts:686](https://github.com/Coding-Solo/godot-mcp/blob/1209744fad78f3998f98c7394fd0f6ef50da5281/src/index.ts#L686): `description: 'Run the Godot project and capture output',` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `stop_project` | [src/index.ts:13](https://github.com/Coding-Solo/godot-mcp/blob/1209744fad78f3998f98c7394fd0f6ef50da5281/src/index.ts#L13): `import { spawn, execFile } from 'child_process';` | production_handler | name + import: egress / state mutation library | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| E | `create_scene` | [src/index.ts:763](https://github.com/Coding-Solo/godot-mcp/blob/1209744fad78f3998f98c7394fd0f6ef50da5281/src/index.ts#L763): `description: 'Create a new Godot scene file',` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `e:no_policy_hook` (row `420756c6c116`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## lharries/whatsapp-mcp

stars 7,069 · transport stdio · commit `7d6a06dcdce1f01dfb24f60e1030d5efba9f3b88`

### `a:trifecta_ungated` (row `02666001ca7c`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `search_contacts` | [whatsapp-mcp-server/main.py:23](https://github.com/lharries/whatsapp-mcp/blob/7d6a06dcdce1f01dfb24f60e1030d5efba9f3b88/whatsapp-mcp-server/main.py#L23): `"""Search WhatsApp contacts by name or phone number.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `list_messages` | [whatsapp-mcp-server/main.py:44](https://github.com/lharries/whatsapp-mcp/blob/7d6a06dcdce1f01dfb24f60e1030d5efba9f3b88/whatsapp-mcp-server/main.py#L44): `"""Get WhatsApp messages matching specified criteria with optional context.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `list_chats` | [whatsapp-mcp-server/main.py:80](https://github.com/lharries/whatsapp-mcp/blob/7d6a06dcdce1f01dfb24f60e1030d5efba9f3b88/whatsapp-mcp-server/main.py#L80): `"""Get WhatsApp chats matching specified criteria.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_chat` | [whatsapp-mcp-server/main.py:100](https://github.com/lharries/whatsapp-mcp/blob/7d6a06dcdce1f01dfb24f60e1030d5efba9f3b88/whatsapp-mcp-server/main.py#L100): `"""Get WhatsApp chat metadata by JID.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `list_messages` | [whatsapp-mcp-server/main.py:44](https://github.com/lharries/whatsapp-mcp/blob/7d6a06dcdce1f01dfb24f60e1030d5efba9f3b88/whatsapp-mcp-server/main.py#L44): `"""Get WhatsApp messages matching specified criteria with optional context.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `list_chats` | [whatsapp-mcp-server/main.py:80](https://github.com/lharries/whatsapp-mcp/blob/7d6a06dcdce1f01dfb24f60e1030d5efba9f3b88/whatsapp-mcp-server/main.py#L80): `"""Get WhatsApp chats matching specified criteria.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_chat` | [whatsapp-mcp-server/main.py:100](https://github.com/lharries/whatsapp-mcp/blob/7d6a06dcdce1f01dfb24f60e1030d5efba9f3b88/whatsapp-mcp-server/main.py#L100): `"""Get WhatsApp chat metadata by JID.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_direct_chat_by_contact` | [whatsapp-mcp-server/main.py:111](https://github.com/lharries/whatsapp-mcp/blob/7d6a06dcdce1f01dfb24f60e1030d5efba9f3b88/whatsapp-mcp-server/main.py#L111): `"""Get WhatsApp chat metadata by sender phone number.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `send_message` | [whatsapp-mcp-server/main.py:162](https://github.com/lharries/whatsapp-mcp/blob/7d6a06dcdce1f01dfb24f60e1030d5efba9f3b88/whatsapp-mcp-server/main.py#L162): `"""Send a WhatsApp message to a person or group. For group chats use the JID.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `send_file` | [whatsapp-mcp-server/main.py:188](https://github.com/lharries/whatsapp-mcp/blob/7d6a06dcdce1f01dfb24f60e1030d5efba9f3b88/whatsapp-mcp-server/main.py#L188): `"""Send a file such as a picture, raw audio, video or document via WhatsApp to the specified recipient. For gr` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `send_audio_message` | [whatsapp-mcp-server/main.py:208](https://github.com/lharries/whatsapp-mcp/blob/7d6a06dcdce1f01dfb24f60e1030d5efba9f3b88/whatsapp-mcp-server/main.py#L208): `"""Send any audio file as a WhatsApp audio message to the specified recipient. For group messages use the JID.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `e:no_policy_hook` (row `9a00551a22ce`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## 21st-dev/magic-mcp

stars 7,067 · transport unknown · commit `4c9de1cef4d47d37a5a5a02880c93e4a8c3b0847`

### `b:static_credential_no_short_lived` (row `6021ff86095b`)

- 3 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/index.ts:57](https://github.com/21st-dev/magic-mcp/blob/4c9de1cef4d47d37a5a5a02880c93e4a8c3b0847/src/index.ts#L57): `process.env.TWENTY_FIRST_API_KEY ??` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:58](https://github.com/21st-dev/magic-mcp/blob/4c9de1cef4d47d37a5a5a02880c93e4a8c3b0847/src/index.ts#L58): `process.env.API_KEY_21ST ??` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:59](https://github.com/21st-dev/magic-mcp/blob/4c9de1cef4d47d37a5a5a02880c93e4a8c3b0847/src/index.ts#L59): `process.env.API_KEY` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `ddf3e9192d00`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## jacob-bd/gemini-notebook-mcp-cli

stars 6,741 · transport both · commit `57a921fc769c101de023d9afddc6eb9fb0cced03`

### `a:trifecta_ungated` (row `22f798d321ff`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `refresh_auth` | [src/notebooklm_tools/mcp/tools/auth.py:42](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/tools/auth.py#L42): `if os.environ.get("NOTEBOOKLM_COOKIES"):` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `source_search` | [src/notebooklm_tools/mcp/tools/native_source_search.py:33](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/tools/native_source_search.py#L33): `if os.environ.get("NOTEBOOKLM_ENABLE_NATIVE_SOURCE_SEARCH") != "1":` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `source_add` | [src/notebooklm_tools/mcp/tools/sources.py:62](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/tools/sources.py#L62): `source_add(notebook_id="abc", source_type="file", file_path="/path/to/screenshot.png", wait=True)` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `notebook_query` | [src/notebooklm_tools/mcp/tools/chat.py:29](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/tools/chat.py#L29): `"""Ask AI about EXISTING sources already in notebook. NOT for finding new sources.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `chat_list` | [src/notebooklm_tools/mcp/tools/chats.py:12](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/tools/chats.py#L12): `"""List chat sessions for a notebook.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `chat_get` | [src/notebooklm_tools/mcp/tools/chats.py:35](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/tools/chats.py#L35): `"""Get full transcript of a specific chat session.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `chat_export` | [src/notebooklm_tools/mcp/tools/chats.py:62](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/tools/chats.py#L62): `"""Export a chat transcript to Markdown or JSON.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `research_start` | [src/notebooklm_tools/mcp/tools/research.py:16](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/tools/research.py#L16): `"""Deep research / fast research: Search web or Google Drive to FIND NEW sources.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `save_auth_tokens` | [src/notebooklm_tools/mcp/tools/auth.py:153](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/tools/auth.py#L153): `"""Save NotebookLM cookies (FALLBACK method - try 'nlm login' first!).` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `chat_save_to_note` | [src/notebooklm_tools/mcp/tools/chats.py:92](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/tools/chats.py#L92): `"""Save a chat (or one turn of it) as a Note in the notebook.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `collection_create` | [src/notebooklm_tools/mcp/tools/collections.py:23](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/tools/collections.py#L23): `"""Create a new collection.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `collection_edit` | [src/notebooklm_tools/mcp/tools/collections.py:43](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/tools/collections.py#L43): `"""Edit an existing collection's name and/or list of notebooks.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:unauthenticated` (row `c6aff9b7cea4`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/notebooklm_tools/mcp/server.py:173](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/server.py#L173): `choices=["stdio", "http", "sse"],` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/notebooklm_tools/mcp/server.py:174](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/server.py#L174): `default=os.environ.get("NOTEBOOKLM_MCP_TRANSPORT", "stdio"),` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/notebooklm_tools/mcp/server.py:245](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/server.py#L245): `if args.transport == "stdio":` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/notebooklm_tools/mcp/server.py:270](https://github.com/jacob-bd/gemini-notebook-mcp-cli/blob/57a921fc769c101de023d9afddc6eb9fb0cced03/src/notebooklm_tools/mcp/server.py#L270): `mcp.run(show_banner=False)` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `0abc52fbfeae`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## getsentry/MobileBuildMCP

stars 6,657 · transport stdio · commit `2998ac77ebbca59544e88a27f34bfb830db9d924`

### `d:broad_oauth_scopes` (row `74ed478e0b80`)

- 3 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/mcp/tools/session-management/session_clear_defaults.ts:35](https://github.com/getsentry/MobileBuildMCP/blob/2998ac77ebbca59544e88a27f34bfb830db9d924/src/mcp/tools/session-management/session_clear_defaults.ts#L35): `scope: 'all' \| 'profile';` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [src/mcp/tools/session-management/session_clear_defaults.ts:144](https://github.com/getsentry/MobileBuildMCP/blob/2998ac77ebbca59544e88a27f34bfb830db9d924/src/mcp/tools/session-management/session_clear_defaults.ts#L144): `scope: 'all',` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [src/utils/renderers/domain-result-text.ts:147](https://github.com/getsentry/MobileBuildMCP/blob/2998ac77ebbca59544e88a27f34bfb830db9d924/src/utils/renderers/domain-result-text.ts#L147): `scope: 'all' \| 'profile' \| 'current';` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |

### `e:no_policy_hook` (row `18b344915fa2`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## 54yyyu/zotero-mcp

stars 6,449 · transport both · commit `9c67ea98631ccecb9090d048a8f91cbb1d6382b6`

### `a:trifecta_ungated` (row `0c8b387e76a2`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `zotero_get_notes` | [src/zotero_mcp/tools/annotations.py:1130](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/tools/annotations.py#L1130): `description=(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `zotero_manage_note` | [src/zotero_mcp/tools/annotations.py:1173](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/tools/annotations.py#L1173): `description=(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `zotero_get_item_fulltext` | [src/zotero_mcp/tools/retrieval.py:163](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/tools/retrieval.py#L163): `description=(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `zotero_get_collections` | [src/zotero_mcp/tools/retrieval.py:401](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/tools/retrieval.py#L401): `description=(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `fetch` | [plugin/src/ui/think.ts:43](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/plugin/src/ui/think.ts#L43): `return file ? think("reading", "work.readFile", { file }) : think("reading", "work.reading");` | non_production:ui | code: local file / database / session read | suspected_fp: evidence is in a non-production path (ui), not the tool's shipped handler | FP (michaelcgood) |
| U | `fetch` | [src/zotero_mcp/tools/connectors.py:110](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/tools/connectors.py#L110): `"Example (agent-invoked): fetch(id='RTKZQI8E')."` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `zotero_get_annotations` | [src/zotero_mcp/tools/annotations.py:257](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/tools/annotations.py#L257): `description=(` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `zotero_find_related_papers` | [src/zotero_mcp/tools/discovery.py:133](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/tools/discovery.py#L133): `description=(` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `zotero_write_capabilities` | [src/zotero_mcp/tools/local_auth.py:121](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/tools/local_auth.py#L121): `description=(` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `zotero_attach_file` | [src/zotero_mcp/tools/write.py:5318](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/tools/write.py#L5318): `shutil.copy2(file_path, staged_path)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `zotero_remove_item_relation` | [src/zotero_mcp/tools/write.py:5566](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/tools/write.py#L5566): `related_item_key: The key of the related item to unlink` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `zotero_manage_note` | [src/zotero_mcp/tools/annotations.py:1173](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/tools/annotations.py#L1173): `description=(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `zotero_update_annotation` | [src/zotero_mcp/tools/annotations.py:2525](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/tools/annotations.py#L2525): `description=(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `b:static_credential_no_short_lived` (row `e6bdd9e0ea49`)

- 4 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/zotero_mcp/cli.py:708](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/cli.py#L708): `if not os.environ.get("ZOTERO_API_KEY"):` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/zotero_mcp/gemini_batch.py:107](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/gemini_batch.py#L107): `or os.getenv("GEMINI_API_KEY")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/zotero_mcp/gemini_batch.py:108](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/gemini_batch.py#L108): `or os.getenv("GOOGLE_API_KEY")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/zotero_mcp/openai_batch.py:77](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/openai_batch.py#L77): `api_key = embedding_config.get("api_key") or os.getenv("OPENAI_API_KEY")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:all_or_nothing` (row `d0cdddd2bf79`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/zotero_mcp/_http_auth.py:10](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/_http_auth.py#L10): `from fastmcp.server.auth import AccessToken, TokenVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/zotero_mcp/_http_auth.py:27](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/_http_auth.py#L27): `class _SharedSecretVerifier(TokenVerifier):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/zotero_mcp/_http_auth.py:34](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/_http_auth.py#L34): `async def verify_token(self, token: str) -> AccessToken \| None:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `b2026beb2acb`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/zotero_mcp/_http_auth.py:10](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/_http_auth.py#L10): `from fastmcp.server.auth import AccessToken, TokenVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/zotero_mcp/_http_auth.py:27](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/_http_auth.py#L27): `class _SharedSecretVerifier(TokenVerifier):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/zotero_mcp/_http_auth.py:34](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/_http_auth.py#L34): `async def verify_token(self, token: str) -> AccessToken \| None:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `53643e24d688`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/zotero_mcp/_http_auth.py:10](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/_http_auth.py#L10): `from fastmcp.server.auth import AccessToken, TokenVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/zotero_mcp/_http_auth.py:27](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/_http_auth.py#L27): `class _SharedSecretVerifier(TokenVerifier):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/zotero_mcp/_http_auth.py:34](https://github.com/54yyyu/zotero-mcp/blob/9c67ea98631ccecb9090d048a8f91cbb1d6382b6/src/zotero_mcp/_http_auth.py#L34): `async def verify_token(self, token: str) -> AccessToken \| None:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `f10b69600bf5`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## sooperset/mcp-atlassian

stars 6,219 · transport both · commit `e6a11a5ef4545895d3faced186ab15404ba8b349`

### `c:all_or_nothing` (row `9bccf68f7dc0`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/mcp_atlassian/jira/forms_api.py:176](https://github.com/sooperset/mcp-atlassian/blob/e6a11a5ef4545895d3faced186ab15404ba8b349/src/mcp_atlassian/jira/forms_api.py#L176): `headers["Authorization"] = f"Bearer {self.config.personal_token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/mcp_atlassian/servers/main.py:53](https://github.com/sooperset/mcp-atlassian/blob/e6a11a5ef4545895d3faced186ab15404ba8b349/src/mcp_atlassian/servers/main.py#L53): `from mcp_atlassian.utils.token_verifier import AtlassianOpaqueTokenVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/mcp_atlassian/servers/main.py:66](https://github.com/sooperset/mcp-atlassian/blob/e6a11a5ef4545895d3faced186ab15404ba8b349/src/mcp_atlassian/servers/main.py#L66): `from .oauth_proxy import HardenedOAuthProxy, parse_env_list` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/mcp_atlassian/servers/main.py:1126](https://github.com/sooperset/mcp-atlassian/blob/e6a11a5ef4545895d3faced186ab15404ba8b349/src/mcp_atlassian/servers/main.py#L1126): `def _build_auth_provider() -> HardenedOAuthProxy \| None:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `65dbb9cc4356`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/mcp_atlassian/jira/forms_api.py:176](https://github.com/sooperset/mcp-atlassian/blob/e6a11a5ef4545895d3faced186ab15404ba8b349/src/mcp_atlassian/jira/forms_api.py#L176): `headers["Authorization"] = f"Bearer {self.config.personal_token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/mcp_atlassian/servers/main.py:53](https://github.com/sooperset/mcp-atlassian/blob/e6a11a5ef4545895d3faced186ab15404ba8b349/src/mcp_atlassian/servers/main.py#L53): `from mcp_atlassian.utils.token_verifier import AtlassianOpaqueTokenVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/mcp_atlassian/servers/main.py:66](https://github.com/sooperset/mcp-atlassian/blob/e6a11a5ef4545895d3faced186ab15404ba8b349/src/mcp_atlassian/servers/main.py#L66): `from .oauth_proxy import HardenedOAuthProxy, parse_env_list` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/mcp_atlassian/servers/main.py:1126](https://github.com/sooperset/mcp-atlassian/blob/e6a11a5ef4545895d3faced186ab15404ba8b349/src/mcp_atlassian/servers/main.py#L1126): `def _build_auth_provider() -> HardenedOAuthProxy \| None:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `99cf1801f248`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/mcp_atlassian/jira/forms_api.py:176](https://github.com/sooperset/mcp-atlassian/blob/e6a11a5ef4545895d3faced186ab15404ba8b349/src/mcp_atlassian/jira/forms_api.py#L176): `headers["Authorization"] = f"Bearer {self.config.personal_token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/mcp_atlassian/servers/main.py:53](https://github.com/sooperset/mcp-atlassian/blob/e6a11a5ef4545895d3faced186ab15404ba8b349/src/mcp_atlassian/servers/main.py#L53): `from mcp_atlassian.utils.token_verifier import AtlassianOpaqueTokenVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/mcp_atlassian/servers/main.py:66](https://github.com/sooperset/mcp-atlassian/blob/e6a11a5ef4545895d3faced186ab15404ba8b349/src/mcp_atlassian/servers/main.py#L66): `from .oauth_proxy import HardenedOAuthProxy, parse_env_list` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/mcp_atlassian/servers/main.py:1126](https://github.com/sooperset/mcp-atlassian/blob/e6a11a5ef4545895d3faced186ab15404ba8b349/src/mcp_atlassian/servers/main.py#L1126): `def _build_auth_provider() -> HardenedOAuthProxy \| None:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `4b25374bf19c`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## jgraph/drawio-mcp

stars 5,992 · transport both · commit `8b465de2f3a619014401651c8821c9935633c661`

### `a:two_leg_ungated` (row `fdd5957712cd`)

- strict legs P+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `get_page` | [mcp-tool-server/src/index.js:1191](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-tool-server/src/index.js#L1191): `const fileText = readFileSync(filePath, "utf8");` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `set_page` | [mcp-tool-server/src/index.js:1191](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-tool-server/src/index.js#L1191): `const fileText = readFileSync(filePath, "utf8");` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `create_drawio_file` | [mcp-tool-server/src/index.js:1191](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-tool-server/src/index.js#L1191): `const fileText = readFileSync(filePath, "utf8");` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `search_shapes` | [mcp-tool-server/src/index.js:1191](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-tool-server/src/index.js#L1191): `const fileText = readFileSync(filePath, "utf8");` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `create_semantic_diagram` | [bench/preview.mjs:67](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/bench/preview.mjs#L67): `const files = fs.readdirSync(out).filter(function(f)` | non_production:tooling | code: local file / database / session read | suspected_fp: evidence is in a non-production path (tooling), not the tool's shipped handler | FP (michaelcgood) |
| E | `set_page` | [mcp-tool-server/src/index.js:847](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-tool-server/src/index.js#L847): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_drawio_file` | [mcp-tool-server/src/index.js:896](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-tool-server/src/index.js#L896): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_semantic_diagram` | [bench/semantic-server.mjs:83](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/bench/semantic-server.mjs#L83): `fs.writeFileSync(path.join(runDir, tag + "-call" + n + ".json"), JSON.stringify({ arguments: args,` | non_production:tooling | code: write / send / execute | suspected_fp: evidence is in a non-production path (tooling), not the tool's shipped handler | FP (michaelcgood) |

### `b:static_credential_no_short_lived` (row `5e98b686aa77`)

- 2 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [mcp-app-server/src/http-security.js:72](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/http-security.js#L72): `const file = env.AUTH_TOKEN_FILE;` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [mcp-app-server/src/http-security.js:76](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/http-security.js#L76): `if (env.AUTH_TOKEN != null && file != null)` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:all_or_nothing` (row `8c14b11d06f5`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [mcp-app-server/src/http-security.js:151](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/http-security.js#L151): `export function bearerAuth(token, log)` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [mcp-app-server/src/http-security.js:157](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/http-security.js#L157): `const header = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [mcp-app-server/src/index.js:18](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/index.js#L18): `import { parseAllowedHosts, readAuthToken, parseAllowedOrigins, bearerAuth, originValidation, corsHeaders, sec` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [mcp-app-server/src/index.js:330](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/index.js#L330): `app.use("/mcp", bearerAuth(auth.token));` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `9adabb19d6be`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [mcp-app-server/src/http-security.js:151](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/http-security.js#L151): `export function bearerAuth(token, log)` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [mcp-app-server/src/http-security.js:157](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/http-security.js#L157): `const header = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [mcp-app-server/src/index.js:18](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/index.js#L18): `import { parseAllowedHosts, readAuthToken, parseAllowedOrigins, bearerAuth, originValidation, corsHeaders, sec` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [mcp-app-server/src/index.js:330](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/index.js#L330): `app.use("/mcp", bearerAuth(auth.token));` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `06ddf4c9b41b`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [mcp-app-server/src/http-security.js:151](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/http-security.js#L151): `export function bearerAuth(token, log)` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [mcp-app-server/src/http-security.js:157](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/http-security.js#L157): `const header = req.headers.authorization;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [mcp-app-server/src/index.js:18](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/index.js#L18): `import { parseAllowedHosts, readAuthToken, parseAllowedOrigins, bearerAuth, originValidation, corsHeaders, sec` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [mcp-app-server/src/index.js:330](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-app-server/src/index.js#L330): `app.use("/mcp", bearerAuth(auth.token));` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:unbounded_filesystem` (row `bb58bf78e9d0`)

- 3 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `get_page` | [mcp-tool-server/src/index.js:1191](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-tool-server/src/index.js#L1191): `const fileText = readFileSync(filePath, "utf8");` | production_handler | filesystem access | needs_review: no automatic basis for a proposal | pending |
|  | `set_page` | [mcp-tool-server/src/index.js:1191](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-tool-server/src/index.js#L1191): `const fileText = readFileSync(filePath, "utf8");` | production_handler | filesystem access | needs_review: no automatic basis for a proposal | pending |
|  | `create_drawio_file` | [mcp-tool-server/src/index.js:1191](https://github.com/jgraph/drawio-mcp/blob/8b465de2f3a619014401651c8821c9935633c661/mcp-tool-server/src/index.js#L1191): `const fileText = readFileSync(filePath, "utf8");` | production_handler | filesystem access | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `e805b28e3a08`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## excalidraw/excalidraw-mcp

stars 5,762 · transport both · commit `157aa23ceb1976008aadc89eb05e3444060f09d6`

### `a:two_leg_ungated` (row `faf47ff963f3`)

- strict legs U+E, 0 gated tools
- proposed: **suspected_fp** (PROPOSED_PENDING_HUMAN_REVIEW): leg(s) U rest only on suspected false-positive hits; without them the flag does not hold
- review status: **HUMAN_REVIEWED** · human_label: `FP` · reviewer: `michaelcgood` · note: 2026-12-17: Confirmed FP: the only untrusted-input evidence is an HTTP call to a hard-coded string-literal URL (read_me), not caller-supplied input.

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| U | `read_me` | [src/server.ts:582](https://github.com/excalidraw/excalidraw-mcp/blob/157aa23ceb1976008aadc89eb05e3444060f09d6/src/server.ts#L582): `const res = await fetch("https://json.excalidraw.com/api/v2/post/", {` | production_handler | code: HTTP fetch of a caller-supplied URL | suspected_fp: HTTP call with a hardcoded string-literal URL: not a caller-supplied URL | FP (michaelcgood) |
| E | `read_me` | [src/server.ts:583](https://github.com/excalidraw/excalidraw-mcp/blob/157aa23ceb1976008aadc89eb05e3444060f09d6/src/server.ts#L583): `method: "POST",` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `b:static_credential_no_short_lived` (row `c3595cafd2b9`)

- 2 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/checkpoint-store.ts:114](https://github.com/excalidraw/excalidraw-mcp/blob/157aa23ceb1976008aadc89eb05e3444060f09d6/src/checkpoint-store.ts#L114): `const token = process.env.KV_REST_API_TOKEN ?? process.env.UPSTASH_REDIS_REST_TOKEN;` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/checkpoint-store.ts:114](https://github.com/excalidraw/excalidraw-mcp/blob/157aa23ceb1976008aadc89eb05e3444060f09d6/src/checkpoint-store.ts#L114): `const token = process.env.KV_REST_API_TOKEN ?? process.env.UPSTASH_REDIS_REST_TOKEN;` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:unauthenticated` (row `6ff5ccd41eca`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/main.ts:9](https://github.com/excalidraw/excalidraw-mcp/blob/157aa23ceb1976008aadc89eb05e3444060f09d6/src/main.ts#L9): `import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/main.ts:80](https://github.com/excalidraw/excalidraw-mcp/blob/157aa23ceb1976008aadc89eb05e3444060f09d6/src/main.ts#L80): `await createServer().connect(new StdioServerTransport());` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [api/mcp.ts:1](https://github.com/excalidraw/excalidraw-mcp/blob/157aa23ceb1976008aadc89eb05e3444060f09d6/api/mcp.ts#L1): `import { createMcpHandler } from "mcp-handler";` | production_handler | transport:streamable-http | needs_review: no automatic basis for a proposal | pending |
|  | `` | [api/mcp.ts:8](https://github.com/excalidraw/excalidraw-mcp/blob/157aa23ceb1976008aadc89eb05e3444060f09d6/api/mcp.ts#L8): `const mcpHandler = createMcpHandler(` | production_handler | transport:streamable-http | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `2c75b58ab545`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## executeautomation/mcp-playwright

stars 5,686 · transport both · commit `2349c2891e7c499c8c07b7d78c7f3fb4c797a1da`

### `a:trifecta_ungated` (row `ef9860784c32`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `playwright_screenshot` | [src/tools.ts:96](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools.ts#L96): `name: "playwright_screenshot",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `playwright_click_and_switch_tab` | [src/tools.ts:503](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools.ts#L503): `"playwright_screenshot",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `playwright_console_logs` | [src/tools.ts:209](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools.ts#L209): `description: "Retrieve console logs from the browser with filtering options",` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `playwright_navigate` | [src/tools.ts:79](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools.ts#L79): `name: "playwright_navigate",` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `playwright_screenshot` | [src/tools.ts:96](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools.ts#L96): `name: "playwright_screenshot",` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `playwright_click` | [src/tools.ts:114](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools.ts#L114): `name: "playwright_click",` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `playwright_iframe_click` | [src/tools.ts:125](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools.ts#L125): `name: "playwright_iframe_click",` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| E | `clear_codegen_session` | [src/tools.ts:66](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools.ts#L66): `description: "Clear a code generation session without generating a test",` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `playwright_click` | [src/tools.ts:115](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools.ts#L115): `description: "Click an element on the page",` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `playwright_iframe_click` | [src/tools.ts:126](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools.ts#L126): `description: "Click an element in an iframe on the page",` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `playwright_iframe_fill` | [src/tools.ts:138](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools.ts#L138): `description: "Fill an element in an iframe on the page",` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `c8dac79e86b0`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/tools/api/requests.ts:53](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools/api/requests.ts#L53): `headers['Authorization'] = 'Bearer ${token}';` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `5cb1dd6ba38b`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/tools/api/requests.ts:53](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools/api/requests.ts#L53): `headers['Authorization'] = 'Bearer ${token}';` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `faf90a5b9a51`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/tools/api/requests.ts:53](https://github.com/executeautomation/mcp-playwright/blob/2349c2891e7c499c8c07b7d78c7f3fb4c797a1da/src/tools/api/requests.ts#L53): `headers['Authorization'] = 'Bearer ${token}';` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `a1995943d464`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## atilaahmettaner/tradingmcp

stars 5,415 · transport both · commit `898ccd33fcefedd9df80b4bc111e35a81adc8938`

### `a:trifecta_ungated` (row `b667d14fe7b9`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `smart_money_analysis` | [src/tradingmcp/server.py:84](https://github.com/atilaahmettaner/tradingmcp/blob/898ccd33fcefedd9df80b4bc111e35a81adc8938/src/tradingmcp/server.py#L84): `"""Banker/hot-money proxy read for one symbol from price+volume history.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `market_sentiment` | [src/tradingmcp/server.py:146](https://github.com/atilaahmettaner/tradingmcp/blob/898ccd33fcefedd9df80b4bc111e35a81adc8938/src/tradingmcp/server.py#L146): `"""News sentiment for stocks and crypto (licensed Marketaux entity sentiment).` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `financial_news` | [src/tradingmcp/server.py:158](https://github.com/atilaahmettaner/tradingmcp/blob/898ccd33fcefedd9df80b4bc111e35a81adc8938/src/tradingmcp/server.py#L158): `"""Real-time financial news via Marketaux (licensed).` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `compare_strategies` | [src/tradingmcp/server.py:213](https://github.com/atilaahmettaner/tradingmcp/blob/898ccd33fcefedd9df80b4bc111e35a81adc8938/src/tradingmcp/server.py#L213): `"""Run all 9 strategies (RSI, Bollinger, MACD, EMA Cross, Supertrend, Donchian, RSI Pullback, Keltner Breakout` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `b:static_credential_no_short_lived` (row `5596e1eee9f2`)

- 2 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/tradingmcp/core/services/marketaux_service.py:78](https://github.com/atilaahmettaner/tradingmcp/blob/898ccd33fcefedd9df80b4bc111e35a81adc8938/src/tradingmcp/core/services/marketaux_service.py#L78): `token = os.environ.get("MARKETAUX_API_TOKEN", "")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/tradingmcp/core/services/proxy_manager.py:60](https://github.com/atilaahmettaner/tradingmcp/blob/898ccd33fcefedd9df80b4bc111e35a81adc8938/src/tradingmcp/core/services/proxy_manager.py#L60): `"password": os.environ.get("PROXY_PASSWORD", ""),` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:unauthenticated` (row `773bbfa4dd8b`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/tradingmcp/server.py:467](https://github.com/atilaahmettaner/tradingmcp/blob/898ccd33fcefedd9df80b4bc111e35a81adc8938/src/tradingmcp/server.py#L467): `choices=["stdio", "streamable-http"],` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/tradingmcp/server.py:468](https://github.com/atilaahmettaner/tradingmcp/blob/898ccd33fcefedd9df80b4bc111e35a81adc8938/src/tradingmcp/server.py#L468): `default="stdio",` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/tradingmcp/server.py:480](https://github.com/atilaahmettaner/tradingmcp/blob/898ccd33fcefedd9df80b4bc111e35a81adc8938/src/tradingmcp/server.py#L480): `if args.transport == "stdio":` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/tradingmcp/server.py:481](https://github.com/atilaahmettaner/tradingmcp/blob/898ccd33fcefedd9df80b4bc111e35a81adc8938/src/tradingmcp/server.py#L481): `mcp.run()` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `ee280a5ade48`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## exa-labs/exa-mcp-server

stars 5,341 · transport both · commit `bbe98d3bafe9f6ed08e76d549e6947c34775296b`

### `a:two_leg_ungated` (row `fb36b0ce5f3a`)

- strict legs U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| U | `web_search_advanced_exa` | [src/tools/webSearchAdvanced.ts:194](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/src/tools/webSearchAdvanced.ts#L194): `.describe("Only include results crawled after this date (ISO 8601: YYYY-MM-DD)"),` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `deep_search_exa` | [src/tools/deepSearch.ts:36](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/src/tools/deepSearch.ts#L36): `objective: lenientString().describe(` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `toolId` | [src/tools/webSearch.ts:180](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/src/tools/webSearch.ts#L180): `description: WEB_SEARCH_DESCRIPTION,` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `company_research_exa` | [src/tools/companyResearch.ts:55](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/src/tools/companyResearch.ts#L55): `"POST",` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `deep_researcher_start` | [src/tools/deepResearchStart.ts:61](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/src/tools/deepResearchStart.ts#L61): `"POST",` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `deep_search_exa` | [src/tools/deepSearch.ts:130](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/src/tools/deepSearch.ts#L130): `"POST",` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `get_code_context_exa` | [src/tools/exaCode.ts:62](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/src/tools/exaCode.ts#L62): `"POST",` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `b:static_credential_no_short_lived` (row `07b8e918b585`)

- 5 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [api/mcp.ts:135](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/api/mcp.ts#L135): `const redisToken = process.env.KV_REST_API_TOKEN \|\| process.env.UPSTASH_REDIS_REST_TOKEN;` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [api/mcp.ts:135](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/api/mcp.ts#L135): `const redisToken = process.env.KV_REST_API_TOKEN \|\| process.env.UPSTASH_REDIS_REST_TOKEN;` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [api/mcp.ts:434](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/api/mcp.ts#L434): `let exaApiKey = process.env.EXA_API_KEY;` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [api/mcp.ts:698](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/api/mcp.ts#L698): `const bypassApiKey = process.env.EXA_API_KEY_BYPASS;` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [api/well-known-openai-apps-challenge.ts:22](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/api/well-known-openai-apps-challenge.ts#L22): `const raw = process.env.OPENAI_APPS_CHALLENGE_TOKEN \|\| "";` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:all_or_nothing` (row `56bd7c42ab9f`)

- remote transport both; auth=True aud=True exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [api/mcp.ts:396](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/api/mcp.ts#L396): `const authHeader = request.headers.get("authorization");` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [api/mcp.ts:446](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/api/mcp.ts#L446): `const xApiKey = request.headers.get("x-api-key");` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [api/mcp.ts:597](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/api/mcp.ts#L597): `if (request.headers.get("x-api-key")) return true;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/tools/config.ts:24](https://github.com/exa-labs/exa-mcp-server/blob/bbe98d3bafe9f6ed08e76d549e6947c34775296b/src/tools/config.ts#L24): `headers["Authorization"] = 'Bearer ${oauthAccessToken}';` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `946a78839b90`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## samuelgursky/davinci-resolve-mcp

stars 4,815 · transport both · commit `e360b584d6c60a25826fa3dae9c4bfbbed2b3f63`

### `a:trifecta_ungated` (row `c21f7659cdfb`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `gallery_stills` | [src/server.py:36147](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/src/server.py#L36147): `exported = sorted(os.listdir(staging))` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `fuse_plugin` | [src/server.py:38636](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/src/server.py#L38636): `for fn in sorted(os.listdir(d)):` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `dctl` | [src/server.py:39020](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/src/server.py#L39020): `for fn in sorted(os.listdir(root)):` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `script_plugin` | [src/server.py:39896](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/src/server.py#L39896): `for fn in sorted(os.listdir(root)):` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| U | `get_color_group_post_clip_node_graph` | [src/granular/graph.py:305](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/src/granular/graph.py#L305): `"""Get the post-clip node graph for a color group.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `resolve_control` | [src/server.py:21704](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/src/server.py#L21704): `out = _transport_provider.press(str(p.get("transport_action") or p.get("op") or ""))` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `media_pool` | [src/server.py:26852](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/src/server.py#L26852): `batch in this tool (move_clips, relink, unlink, create_timeline_from_clips,` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `media_pool_item` | [src/server.py:27778](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/src/server.py#L27778): `unlink_proxy(clip_id) -> {success}` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `timeline` | [src/server.py:31983](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/src/server.py#L31983): `tl, p["clip_ids"], verb="linked" if p["linked"] else "unlinked", track_types=("video", "audio"))` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `c:all_or_nothing` (row `8484022c4c9a`)

- remote transport both; auth=True aud=False exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [resolve-advanced/server/tools/project_read.mjs:26](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/resolve-advanced/server/tools/project_read.mjs#L26): `const introspectSchema = z.object({ ...dbTarget });` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [resolve-advanced/server/tools/project_read.mjs:187](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/resolve-advanced/server/tools/project_read.mjs#L187): `'introspect', 'timeline_clips', 'tables', 'report', 'audit', 'query', 'diff',` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [resolve-advanced/server/tools/project_read.mjs:190](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/resolve-advanced/server/tools/project_read.mjs#L190): `"Read a Resolve Project.db as a database (READ-ONLY, zero-risk, no Resolve needed) — full offline introspectio` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [resolve-advanced/server/tools/project_read.mjs:192](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/resolve-advanced/server/tools/project_read.mjs#L192): `if (action === 'introspect') {` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `15bb9e125e9b`)

- remote transport both; auth=True aud=False exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [resolve-advanced/server/tools/project_read.mjs:26](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/resolve-advanced/server/tools/project_read.mjs#L26): `const introspectSchema = z.object({ ...dbTarget });` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [resolve-advanced/server/tools/project_read.mjs:187](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/resolve-advanced/server/tools/project_read.mjs#L187): `'introspect', 'timeline_clips', 'tables', 'report', 'audit', 'query', 'diff',` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [resolve-advanced/server/tools/project_read.mjs:190](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/resolve-advanced/server/tools/project_read.mjs#L190): `"Read a Resolve Project.db as a database (READ-ONLY, zero-risk, no Resolve needed) — full offline introspectio` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [resolve-advanced/server/tools/project_read.mjs:192](https://github.com/samuelgursky/davinci-resolve-mcp/blob/e360b584d6c60a25826fa3dae9c4bfbbed2b3f63/resolve-advanced/server/tools/project_read.mjs#L192): `if (action === 'introspect') {` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `a46f2740f87c`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## makenotion/notion-mcp-server

stars 4,750 · transport unknown · commit `a4c90f62901780cf5c3a6a98a78bcc69aa67a1f7`

### `b:static_credential_no_short_lived` (row `671eb52671eb`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/openapi-mcp-server/mcp/proxy.ts:268](https://github.com/makenotion/notion-mcp-server/blob/a4c90f62901780cf5c3a6a98a78bcc69aa67a1f7/src/openapi-mcp-server/mcp/proxy.ts#L268): `const notionToken = process.env.NOTION_TOKEN` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `c34b8ce363ba`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## MarkusPfundstein/mcp-obsidian

stars 4,583 · transport stdio · commit `5ee0b84fa8319fd2fdf0db0ee1febb065e712a15`

### `b:static_credential_no_short_lived` (row `9a875522cb64`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/mcp_obsidian/server.py:26](https://github.com/MarkusPfundstein/mcp-obsidian/blob/5ee0b84fa8319fd2fdf0db0ee1febb065e712a15/src/mcp_obsidian/server.py#L26): `api_key = os.getenv("OBSIDIAN_API_KEY")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `4d7c8c0b74b0`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## cloudflare/mcp-server-cloudflare

stars 4,543 · transport streamable-http · commit `a21972e219289337731a066befb5c66886b9ce7b`

### `a:trifecta_ungated` (row `7bb48e9a0476`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `container_files_list` | [apps/sandbox-container/server/container-tools.ts:108](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/sandbox-container/server/container-tools.ts#L108): `const readFile = await getUserContainer(context).container_file_read('.')` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `container_file_read` | [apps/sandbox-container/server/container-tools.ts:135](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/sandbox-container/server/container-tools.ts#L135): `const readFile = await getUserContainer(context).container_file_read(path)` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `dex_fleet_status_logs` | [apps/dex-analysis/src/tools/dex-analysis.tools.ts:386](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/dex-analysis/src/tools/dex-analysis.tools.ts#L386): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `dex_list_warp_change_events` | [apps/dex-analysis/src/tools/dex-analysis.tools.ts:431](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/dex-analysis/src/tools/dex-analysis.tools.ts#L431): `description: 'View logs of events when users toggle WARP on or off, or change configurations.',` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `search_posts` | [apps/cloudflare-blog/src/tools/blog.tools.ts:99](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/cloudflare-blog/src/tools/blog.tools.ts#L99): `if (!seen.has(url) \|\| score > seen.get(url)!.score) {` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `get_bots_data` | [apps/radar/src/tools/radar.tools.ts:1187](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/radar/src/tools/radar.tools.ts#L1187): `'Retrieve bot traffic data including trends by bot name, operator, category, and kind. Covers AI crawlers, sea` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `get_robots_txt_data` | [apps/radar/src/tools/radar.tools.ts:1577](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/radar/src/tools/radar.tools.ts#L1577): `'Retrieve robots.txt analysis data. Shows how websites configure crawler access rules, particularly for AI cra` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `get_bots_crawlers_data` | [apps/radar/src/tools/radar.tools.ts:1655](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/radar/src/tools/radar.tools.ts#L1655): `'Retrieve web crawler HTTP request data. Shows crawler traffic patterns by client type, user agent, referrer, ` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `mcp_demo_day_info` | [apps/demo-day/src/demo-day.app.ts:22](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/demo-day/src/demo-day.app.ts#L22): `const res = await context.env.ASSETS.fetch('https://assets.local/index.html')` | production_handler | code: HTTP fetch of a caller-supplied URL | suspected_fp: HTTP call with a hardcoded string-literal URL: not a caller-supplied URL | FP (michaelcgood) |
| E | `search_posts` | [apps/cloudflare-blog/src/tools/blog.tools.ts:70](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/cloudflare-blog/src/tools/blog.tools.ts#L70): `method: 'POST',` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `dex_create_remote_pcap` | [apps/dex-analysis/src/tools/dex-analysis.tools.ts:237](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/dex-analysis/src/tools/dex-analysis.tools.ts#L237): `method: 'POST',` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `dex_create_remote_warp_diag` | [apps/dex-analysis/src/tools/dex-analysis.tools.ts:283](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/dex-analysis/src/tools/dex-analysis.tools.ts#L283): `method: 'POST',` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `dex_list_remote_capture_eligible_devices` | [apps/dex-analysis/src/tools/dex-analysis.tools.ts:175](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/dex-analysis/src/tools/dex-analysis.tools.ts#L175): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `2a228a59399f`)

- remote transport streamable-http; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [packages/mcp-common/src/oauth-router.ts:1](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/packages/mcp-common/src/oauth-router.ts#L1): `import OAuthProvider from '@cloudflare/workers-oauth-provider'` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/mcp-common/src/oauth-router.ts:15](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/packages/mcp-common/src/oauth-router.ts#L15): `import type { OAuthProviderOptions } from '@cloudflare/workers-oauth-provider'` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/mcp-common/src/oauth-router.ts:38](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/packages/mcp-common/src/oauth-router.ts#L38): `OAuthProviderOptions<Env>,` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/mcp-common/src/oauth-router.ts:92](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/packages/mcp-common/src/oauth-router.ts#L92): `return new OAuthProvider<Env>({` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `94bf670fd76f`)

- remote transport streamable-http; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [packages/mcp-common/src/oauth-router.ts:1](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/packages/mcp-common/src/oauth-router.ts#L1): `import OAuthProvider from '@cloudflare/workers-oauth-provider'` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/mcp-common/src/oauth-router.ts:15](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/packages/mcp-common/src/oauth-router.ts#L15): `import type { OAuthProviderOptions } from '@cloudflare/workers-oauth-provider'` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/mcp-common/src/oauth-router.ts:38](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/packages/mcp-common/src/oauth-router.ts#L38): `OAuthProviderOptions<Env>,` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/mcp-common/src/oauth-router.ts:92](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/packages/mcp-common/src/oauth-router.ts#L92): `return new OAuthProvider<Env>({` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `f60d067a52f9`)

- remote transport streamable-http; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [packages/mcp-common/src/oauth-router.ts:1](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/packages/mcp-common/src/oauth-router.ts#L1): `import OAuthProvider from '@cloudflare/workers-oauth-provider'` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/mcp-common/src/oauth-router.ts:15](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/packages/mcp-common/src/oauth-router.ts#L15): `import type { OAuthProviderOptions } from '@cloudflare/workers-oauth-provider'` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/mcp-common/src/oauth-router.ts:38](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/packages/mcp-common/src/oauth-router.ts#L38): `OAuthProviderOptions<Env>,` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/mcp-common/src/oauth-router.ts:92](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/packages/mcp-common/src/oauth-router.ts#L92): `return new OAuthProvider<Env>({` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:unbounded_filesystem` (row `660f2af59d39`)

- 2 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `container_files_list` | [apps/sandbox-container/server/container-tools.ts:108](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/sandbox-container/server/container-tools.ts#L108): `const readFile = await getUserContainer(context).container_file_read('.')` | production_handler | filesystem access | needs_review: no automatic basis for a proposal | pending |
|  | `container_file_read` | [apps/sandbox-container/server/container-tools.ts:135](https://github.com/cloudflare/mcp-server-cloudflare/blob/a21972e219289337731a066befb5c66886b9ce7b/apps/sandbox-container/server/container-tools.ts#L135): `const readFile = await getUserContainer(context).container_file_read(path)` | production_handler | filesystem access | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `e75d012aaeb1`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## stickerdaniel/linkedin-mcp-server

stars 4,504 · transport both · commit `10327c22a399535e566183461df804ba6a4a1090`

### `a:trifecta_ungated` (row `92bcb1b7c9e2`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `open_login` | [linkedin_mcp_server/login_app.py:519](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/login_app.py#L519): `"""Show the LinkedIn sign-in inside this chat, so the user can sign in there.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_inbox` | [linkedin_mcp_server/tools/messaging.py:51](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/tools/messaging.py#L51): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_conversation` | [linkedin_mcp_server/tools/messaging.py:105](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/tools/messaging.py#L105): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `search_conversations` | [linkedin_mcp_server/tools/messaging.py:184](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/tools/messaging.py#L184): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `open_login` | [linkedin_mcp_server/login_app.py:519](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/login_app.py#L519): `"""Show the LinkedIn sign-in inside this chat, so the user can sign in there.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_company_posts` | [linkedin_mcp_server/tools/company.py:114](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/tools/company.py#L114): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_feed` | [linkedin_mcp_server/tools/feed.py:43](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/tools/feed.py#L43): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_job_details` | [linkedin_mcp_server/tools/job.py:43](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/tools/job.py#L43): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `close_session` | [linkedin_mcp_server/server.py:384](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/server.py#L384): `"""Close the current browser session and clean up resources."""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `save_job` | [linkedin_mcp_server/tools/job.py:426](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/tools/job.py#L426): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `unsave_job` | [linkedin_mcp_server/tools/job.py:471](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/tools/job.py#L471): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `archive_job` | [linkedin_mcp_server/tools/job.py:517](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/tools/job.py#L517): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `3f6918e399e0`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [linkedin_mcp_server/server.py:19](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/server.py#L19): `from fastmcp.server.auth.auth import AccessToken, TokenVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [linkedin_mcp_server/server.py:86](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/server.py#L86): `class _StaticTokenAuth(TokenVerifier):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [linkedin_mcp_server/server.py:114](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/server.py#L114): `async def verify_token(self, token: str) -> AccessToken \| None:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [linkedin_mcp_server/daemon/forwarder.py:777](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/daemon/forwarder.py#L777): `headers["Authorization"] = f"Bearer {attachment.token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `fb352febdc57`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [linkedin_mcp_server/server.py:19](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/server.py#L19): `from fastmcp.server.auth.auth import AccessToken, TokenVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [linkedin_mcp_server/server.py:86](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/server.py#L86): `class _StaticTokenAuth(TokenVerifier):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [linkedin_mcp_server/server.py:114](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/server.py#L114): `async def verify_token(self, token: str) -> AccessToken \| None:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [linkedin_mcp_server/daemon/forwarder.py:777](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/daemon/forwarder.py#L777): `headers["Authorization"] = f"Bearer {attachment.token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `41740d29a503`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [linkedin_mcp_server/server.py:19](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/server.py#L19): `from fastmcp.server.auth.auth import AccessToken, TokenVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [linkedin_mcp_server/server.py:86](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/server.py#L86): `class _StaticTokenAuth(TokenVerifier):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [linkedin_mcp_server/server.py:114](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/server.py#L114): `async def verify_token(self, token: str) -> AccessToken \| None:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [linkedin_mcp_server/daemon/forwarder.py:777](https://github.com/stickerdaniel/linkedin-mcp-server/blob/10327c22a399535e566183461df804ba6a4a1090/linkedin_mcp_server/daemon/forwarder.py#L777): `headers["Authorization"] = f"Bearer {attachment.token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `991b4d972b8b`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## antvis/mcp-server-chart

stars 4,444 · transport both · commit `e2a8fb7c185e17c75c067817ff1a2acfddf49aa1`

### `a:two_leg_ungated` (row `cd1ce6813d2e`)

- strict legs P+U, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `generate_area_chart` | [src/charts/area.ts:63](https://github.com/antvis/mcp-server-chart/blob/e2a8fb7c185e17c75c067817ff1a2acfddf49aa1/src/charts/area.ts#L63): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `generate_district_map` | [src/charts/district-map.ts:87](https://github.com/antvis/mcp-server-chart/blob/e2a8fb7c185e17c75c067817ff1a2acfddf49aa1/src/charts/district-map.ts#L87): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `generate_mind_map` | [src/charts/mind-map.ts:37](https://github.com/antvis/mcp-server-chart/blob/e2a8fb7c185e17c75c067817ff1a2acfddf49aa1/src/charts/mind-map.ts#L37): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `generate_scatter_chart` | [src/charts/scatter.ts:51](https://github.com/antvis/mcp-server-chart/blob/e2a8fb7c185e17c75c067817ff1a2acfddf49aa1/src/charts/scatter.ts#L51): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `generate_funnel_chart` | [src/charts/funnel.ts:43](https://github.com/antvis/mcp-server-chart/blob/e2a8fb7c185e17c75c067817ff1a2acfddf49aa1/src/charts/funnel.ts#L43): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `generate_word_cloud_chart` | [src/charts/word-cloud.ts:46](https://github.com/antvis/mcp-server-chart/blob/e2a8fb7c185e17c75c067817ff1a2acfddf49aa1/src/charts/word-cloud.ts#L46): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:unauthenticated` (row `51212faafbcf`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/index.ts:16](https://github.com/antvis/mcp-server-chart/blob/e2a8fb7c185e17c75c067817ff1a2acfddf49aa1/src/index.ts#L16): `default: "stdio",` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:46](https://github.com/antvis/mcp-server-chart/blob/e2a8fb7c185e17c75c067817ff1a2acfddf49aa1/src/index.ts#L46): `--transport, -t  Specify the transport protocol: "stdio", "sse", or "streamable" (default: "stdio")` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/services/stdio.ts:2](https://github.com/antvis/mcp-server-chart/blob/e2a8fb7c185e17c75c067817ff1a2acfddf49aa1/src/services/stdio.ts#L2): `import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/services/stdio.ts:6](https://github.com/antvis/mcp-server-chart/blob/e2a8fb7c185e17c75c067817ff1a2acfddf49aa1/src/services/stdio.ts#L6): `const transport = new StdioServerTransport();` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `a262a59dae4a`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## haris-musa/excel-mcp-server

stars 4,428 · transport both · commit `543b74e9256bb1b32aa06ee6c621828354c9c65e`

### `a:trifecta_ungated` (row `5a5152cdc2c0`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `export_csv` | [src/excel_mcp/server/csv_tools.py:97](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/server/csv_tools.py#L97): `"""Export a range (formula results) as a CSV file, like Save As CSV.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `read_range` | [src/excel_mcp/server/data_tools.py:49](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/server/data_tools.py#L49): `"""Read cell values as rows (dates ISO 8601). Returns one page; if 'next_range' is` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `find_cells` | [src/excel_mcp/server/data_tools.py:208](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/server/data_tools.py#L208): `"""Find cells whose value contains (or equals) the query, grouped by sheet."""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `add_data_validation` | [src/excel_mcp/server/format_tools.py:84](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/server/format_tools.py#L84): `"""Restrict what can be entered in a range (list dropdown, numbers, dates, times,` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `add_data_validation` | [src/excel_mcp/server/format_tools.py:84](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/server/format_tools.py#L84): `"""Restrict what can be entered in a range (list dropdown, numbers, dates, times,` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `set_defined_name` | [src/excel_mcp/server/annotation_tools.py:33](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/server/annotation_tools.py#L33): `"""Create a defined name for a range or constant (usable in formulas, '=SUM(Sales)'),` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `delete_defined_name` | [src/excel_mcp/server/annotation_tools.py:46](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/server/annotation_tools.py#L46): `"""Delete a defined name; formulas using it will show #NAME?."""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `set_note` | [src/excel_mcp/server/annotation_tools.py:59](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/server/annotation_tools.py#L59): `"""Add a note to a cell, replacing its existing note."""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `delete_note` | [src/excel_mcp/server/annotation_tools.py:66](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/server/annotation_tools.py#L66): `"""Remove the note from a cell."""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `b:static_credential_no_short_lived` (row `a5b14ca9ee99`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/excel_mcp/cli.py:42](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/cli.py#L42): `token = os.environ.get("EXCEL_MCP_AUTH_TOKEN") or None` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:unauthenticated` (row `ac5d427f3765`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/excel_mcp/cli.py:32](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/cli.py#L32): `if args.transport == "stdio":` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/excel_mcp/cli.py:39](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/cli.py#L39): `server.run()` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/excel_mcp/cli.py:178](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/cli.py#L178): `transports.add_parser("stdio", parents=[common], help="Serve over stdin/stdout (local).")` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/excel_mcp/cli.py:70](https://github.com/haris-musa/excel-mcp-server/blob/543b74e9256bb1b32aa06ee6c621828354c9c65e/src/excel_mcp/cli.py#L70): `if args.transport == "streamable-http" and not directories:` | production_handler | transport:streamable-http | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `faf68659b596`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## Pimzino/spec-workflow-mcp

stars 4,303 · transport stdio · commit `d38e82eaa8a6a2f5480285fa1feb8cf8378c86e0`

### `e:no_policy_hook` (row `dcfe5f43a07a`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## bytebase/dbhub

stars 4,151 · transport both · commit `8cfb70a9da6bb90eaa94146c789faa1e0e486ea9`

### `c:all_or_nothing` (row `9f0a9b442a09`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/server.ts:284](https://github.com/bytebase/dbhub/blob/8cfb70a9da6bb90eaa94146c789faa1e0e486ea9/src/server.ts#L284): `const result = validateAuthToken(req.headers.authorization, authTokens);` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/connectors/mysql-family-connector.ts:14](https://github.com/bytebase/dbhub/blob/8cfb70a9da6bb90eaa94146c789faa1e0e486ea9/src/connectors/mysql-family-connector.ts#L14): `import * as introspection from "./mysql-family-introspection.js";` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/connectors/mysql-family-connector.ts:15](https://github.com/bytebase/dbhub/blob/8cfb70a9da6bb90eaa94146c789faa1e0e486ea9/src/connectors/mysql-family-connector.ts#L15): `import type { MySQLFamilyQuery } from "./mysql-family-introspection.js";` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/connectors/mysql-family-connector.ts:55](https://github.com/bytebase/dbhub/blob/8cfb70a9da6bb90eaa94146c789faa1e0e486ea9/src/connectors/mysql-family-connector.ts#L55): `return introspection.getSchemas(this.requireQuery());` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `1d01b1c4188a`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/server.ts:284](https://github.com/bytebase/dbhub/blob/8cfb70a9da6bb90eaa94146c789faa1e0e486ea9/src/server.ts#L284): `const result = validateAuthToken(req.headers.authorization, authTokens);` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/connectors/mysql-family-connector.ts:14](https://github.com/bytebase/dbhub/blob/8cfb70a9da6bb90eaa94146c789faa1e0e486ea9/src/connectors/mysql-family-connector.ts#L14): `import * as introspection from "./mysql-family-introspection.js";` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/connectors/mysql-family-connector.ts:15](https://github.com/bytebase/dbhub/blob/8cfb70a9da6bb90eaa94146c789faa1e0e486ea9/src/connectors/mysql-family-connector.ts#L15): `import type { MySQLFamilyQuery } from "./mysql-family-introspection.js";` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/connectors/mysql-family-connector.ts:55](https://github.com/bytebase/dbhub/blob/8cfb70a9da6bb90eaa94146c789faa1e0e486ea9/src/connectors/mysql-family-connector.ts#L55): `return introspection.getSchemas(this.requireQuery());` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `f4d5c0e95e70`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/server.ts:284](https://github.com/bytebase/dbhub/blob/8cfb70a9da6bb90eaa94146c789faa1e0e486ea9/src/server.ts#L284): `const result = validateAuthToken(req.headers.authorization, authTokens);` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/connectors/mysql-family-connector.ts:14](https://github.com/bytebase/dbhub/blob/8cfb70a9da6bb90eaa94146c789faa1e0e486ea9/src/connectors/mysql-family-connector.ts#L14): `import * as introspection from "./mysql-family-introspection.js";` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/connectors/mysql-family-connector.ts:15](https://github.com/bytebase/dbhub/blob/8cfb70a9da6bb90eaa94146c789faa1e0e486ea9/src/connectors/mysql-family-connector.ts#L15): `import type { MySQLFamilyQuery } from "./mysql-family-introspection.js";` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/connectors/mysql-family-connector.ts:55](https://github.com/bytebase/dbhub/blob/8cfb70a9da6bb90eaa94146c789faa1e0e486ea9/src/connectors/mysql-family-connector.ts#L55): `return introspection.getSchemas(this.requireQuery());` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `9e0a566f701f`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## googleanalytics/google-analytics-mcp

stars 3,990 · transport both · commit `7354e4898be71300604621ac61fbf70cc02ab8a8`

### `c:missing_aud` (row `602dd7c5b738`)

- remote transport both; auth=True aud=False exp=True scope=True
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [analytics_mcp/coordinator.py:252](https://github.com/googleanalytics/google-analytics-mcp/blob/7354e4898be71300604621ac61fbf70cc02ab8a8/analytics_mcp/coordinator.py#L252): `auth_header = headers.get("authorization") or headers.get("Authorization")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [analytics_mcp/oauth.py:35](https://github.com/googleanalytics/google-analytics-mcp/blob/7354e4898be71300604621ac61fbf70cc02ab8a8/analytics_mcp/oauth.py#L35): `ProviderTokenVerifier,` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [analytics_mcp/oauth.py:39](https://github.com/googleanalytics/google-analytics-mcp/blob/7354e4898be71300604621ac61fbf70cc02ab8a8/analytics_mcp/oauth.py#L39): `TokenVerifier,` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [analytics_mcp/oauth.py:43](https://github.com/googleanalytics/google-analytics-mcp/blob/7354e4898be71300604621ac61fbf70cc02ab8a8/analytics_mcp/oauth.py#L43): `AuthSettings,` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:broad_oauth_scopes` (row `03a0af02afe0`)

- 3 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [README.md:122](https://github.com/googleanalytics/google-analytics-mcp/blob/7354e4898be71300604621ac61fbf70cc02ab8a8/README.md#L122): `--scopes https://www.googleapis.com/auth/analytics.readonly,https://www.googleapis.com/auth/cloud-platform \` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [README.md:131](https://github.com/googleanalytics/google-analytics-mcp/blob/7354e4898be71300604621ac61fbf70cc02ab8a8/README.md#L131): `--scopes=https://www.googleapis.com/auth/analytics.readonly,https://www.googleapis.com/auth/cloud-platform` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [analytics_mcp/coordinator.py:117](https://github.com/googleanalytics/google-analytics-mcp/blob/7354e4898be71300604621ac61fbf70cc02ab8a8/analytics_mcp/coordinator.py#L117): `"https://www.googleapis.com/auth/cloud-platform"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |

### `e:no_policy_hook` (row `7049373fa291`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## mixelpixx/KiCAD-MCP-Server

stars 3,967 · transport stdio · commit `379f8f014968d97fd1eff5a7316a958d611704e6`

### `a:trifecta_ungated` (row `6b77dd34782d`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `kicad_gui_wait_for` | [python/schemas/tool_schemas.py:4233](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/379f8f014968d97fd1eff5a7316a958d611704e6/python/schemas/tool_schemas.py#L4233): `"name": "kicad_gui_screenshot",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `kicad_gui_screenshot` | [python/schemas/tool_schemas.py:4233](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/379f8f014968d97fd1eff5a7316a958d611704e6/python/schemas/tool_schemas.py#L4233): `"name": "kicad_gui_screenshot",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `kicad_pcb_snapshot` | [python/schemas/tool_schemas.py:4249](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/379f8f014968d97fd1eff5a7316a958d611704e6/python/schemas/tool_schemas.py#L4249): `"title": "Playbook: Zoom-to-Fit + screenshot",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `summarize_net_copper` | [python/schemas/tool_schemas.py:4461](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/379f8f014968d97fd1eff5a7316a958d611704e6/python/schemas/tool_schemas.py#L4461): `Path(__file__).with_name("variant_tools.json").read_text(encoding="utf-8")` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| U | `kicad_run_drc` | [python/schemas/tool_schemas.py:4293](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/379f8f014968d97fd1eff5a7316a958d611704e6/python/schemas/tool_schemas.py#L4293): `"GUI playbook: opens the Design Rules Checker dialog, clicks 'Run DRC', then scrapes "` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `download_registry_part` | [src/tools/parts-registry.ts:445](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/379f8f014968d97fd1eff5a7316a958d611704e6/src/tools/parts-registry.ts#L445): `const res = await fetch(url);` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `export_pdf` | [python/schemas/tool_schemas.py:2541](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/379f8f014968d97fd1eff5a7316a958d611704e6/python/schemas/tool_schemas.py#L2541): `"description": "Exports the board layout as a PDF document for documentation or review.",` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `export_svg` | [python/schemas/tool_schemas.py:2567](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/379f8f014968d97fd1eff5a7316a958d611704e6/python/schemas/tool_schemas.py#L2567): `"description": "Exports the board as Scalable Vector Graphics for documentation or web display.",` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `download_registry_part` | [src/tools/parts-registry.ts:464](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/379f8f014968d97fd1eff5a7316a958d611704e6/src/tools/parts-registry.ts#L464): `writeFileSync(savedPath, buffer);` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `create_project` | [python/schemas/tool_schemas.py:28](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/379f8f014968d97fd1eff5a7316a958d611704e6/python/schemas/tool_schemas.py#L28): `"description": "Creates a new KiCAD project with PCB board file and optional project configuration. Automatica` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `close_project` | [python/schemas/tool_schemas.py:75](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/379f8f014968d97fd1eff5a7316a958d611704e6/python/schemas/tool_schemas.py#L75): `"description": "Closes the currently loaded project: optionally saves the board, then drops the in-memory boar` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `save_project` | [python/schemas/tool_schemas.py:99](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/379f8f014968d97fd1eff5a7316a958d611704e6/python/schemas/tool_schemas.py#L99): `"description": (` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `e:no_policy_hook` (row `afcf548f41c7`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## grafana/mcp-grafana

stars 3,789 · transport both · commit `7aeeade7f6265fb6ab19f59f218d3324f0f2fff4`

### `a:two_leg_ungated` (row `35088bb1b0be`)

- strict legs P+U, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `grafana_app_viz_renderer` | [ui_grafana.go:168](https://github.com/grafana/mcp-grafana/blob/7aeeade7f6265fb6ab19f59f218d3324f0f2fff4/ui_grafana.go#L168): `ui["permissions"] = map[string]any{"clipboardWrite": map[string]any{}}` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| U | `grafana_app_viz_renderer` | [ui_grafana.go:117](https://github.com/grafana/mcp-grafana/blob/7aeeade7f6265fb6ab19f59f218d3324f0f2fff4/ui_grafana.go#L117): `Description: "Declares the chart script of the Grafana App as a UI resource, so that a host lets the App read ` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `b0dc3c044f29`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [caller_identity.go:126](https://github.com/grafana/mcp-grafana/blob/7aeeade7f6265fb6ab19f59f218d3324f0f2fff4/caller_identity.go#L126): `value := r.Header.Get("Authorization")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `db57d4ebb42a`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [caller_identity.go:126](https://github.com/grafana/mcp-grafana/blob/7aeeade7f6265fb6ab19f59f218d3324f0f2fff4/caller_identity.go#L126): `value := r.Header.Get("Authorization")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `9afb1dfad7b4`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [caller_identity.go:126](https://github.com/grafana/mcp-grafana/blob/7aeeade7f6265fb6ab19f59f218d3324f0f2fff4/caller_identity.go#L126): `value := r.Header.Get("Authorization")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `5abc4eab0b03`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## neka-nat/freecad-mcp

stars 3,755 · transport both · commit `987dfb4b929535db18e69bd5b714b905e94e9af4`

### `a:trifecta_ungated` (row `a7000731cc1c`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `create_object` | [src/freecad_mcp/server.py:302](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L302): `include_screenshot: bool = True,` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `edit_object` | [src/freecad_mcp/server.py:484](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L484): `include_screenshot: bool = True,` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `delete_object` | [src/freecad_mcp/server.py:519](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L519): `include_screenshot: bool = True,` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `execute_code_headless` | [src/freecad_mcp/server.py:302](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L302): `include_screenshot: bool = True,` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| U | `list_spatial_comments` | [src/freecad_mcp/server.py:1020](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L1020): `"""List spatial feedback comments for a FreeCAD document."""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_document` | [src/freecad_mcp/server.py:275](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L275): `"""Create a new document in FreeCAD.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_object` | [src/freecad_mcp/server.py:305](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L305): `"""Create a new object in FreeCAD.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `edit_object` | [src/freecad_mcp/server.py:487](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L487): `"""Edit an object in FreeCAD.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `delete_object` | [src/freecad_mcp/server.py:522](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L522): `"""Delete an object in FreeCAD.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `b:static_credential_no_short_lived` (row `eedf1dbdd2bb`)

- 2 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/freecad_mcp/server.py:1148](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L1148): `listen_token = args.listen_token or os.environ.get("FREECAD_MCP_LISTEN_TOKEN") or None` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/freecad_mcp/server.py:1172](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L1172): `state.auth_token = args.auth_token or os.environ.get("FREECAD_MCP_TOKEN") or None` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:all_or_nothing` (row `35795387e617`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [addon/FreeCADMCP/rpc_server/ip_filter.py:176](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/addon/FreeCADMCP/rpc_server/ip_filter.py#L176): `if authorization_ok(self.headers.get("Authorization", ""), token):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `2d8dfc13dafe`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [addon/FreeCADMCP/rpc_server/ip_filter.py:176](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/addon/FreeCADMCP/rpc_server/ip_filter.py#L176): `if authorization_ok(self.headers.get("Authorization", ""), token):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `a4bf7f0eb56f`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [addon/FreeCADMCP/rpc_server/ip_filter.py:176](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/addon/FreeCADMCP/rpc_server/ip_filter.py#L176): `if authorization_ok(self.headers.get("Authorization", ""), token):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:unrestricted_shell` (row `d1f7ecb92bc5`)

- 3 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `execute_code_async` | [src/freecad_mcp/server.py:546](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L546): `@tool` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |
|  | `execute_code_headless` | [src/freecad_mcp/server.py:612](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L612): `@tool` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |
|  | `execute_code` | [src/freecad_mcp/server.py:671](https://github.com/neka-nat/freecad-mcp/blob/987dfb4b929535db18e69bd5b714b905e94e9af4/src/freecad_mcp/server.py#L671): `@tool` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |

### `e:no_policy_hook` (row `95fe074a59ff`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## Minidoracat/mcp-feedback-enhanced

stars 3,744 · transport stdio · commit `d8628bfb6670dfbc67daea9e74b896c8c0e10f74`

### `e:no_policy_hook` (row `746f5329dc17`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## taylorwilsdon/google_workspace_mcp

stars 3,670 · transport both · commit `bbf44812a8d7ac82d56ca8bf12b878fe75669859`

### `a:trifecta_ungated` (row `48a471e9e509`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `get_drive_file_download_url` | [gdrive/drive_tools.py:725](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gdrive/drive_tools.py#L725): `with tmp_path.open("rb") as fh:` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `search_custom` | [gsearch/search_tools.py:70](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gsearch/search_tools.py#L70): `api_key = os.environ.get("GOOGLE_PSE_API_KEY")` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `get_search_engine_info` | [gsearch/search_tools.py:201](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gsearch/search_tools.py#L201): `api_key = os.environ.get("GOOGLE_PSE_API_KEY")` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `get_script_project` | [gappsscript/apps_script_tools.py:242](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gappsscript/apps_script_tools.py#L242): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `start_google_auth` | [core/server.py:66](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/core/server.py#L66): `from starlette.requests import Request` | production_handler | name + import: untrusted external input library | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| U | `list_spaces` | [gchat/chat_tools.py:78](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gchat/chat_tools.py#L78): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_messages` | [gchat/chat_tools.py:183](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gchat/chat_tools.py#L183): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `search_messages` | [gchat/chat_tools.py:441](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gchat/chat_tools.py#L441): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `get_drive_file_download_url` | [gdrive/drive_tools.py:728](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gdrive/drive_tools.py#L728): `tmp_path.unlink(missing_ok=True)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `send_gmail_message` | [gmail/gmail_tools.py:3166](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gmail/gmail_tools.py#L3166): `service.users().messages().send(userId="me", body=send_body)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `manage_script_content` | [gappsscript/apps_script_tools.py:382](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gappsscript/apps_script_tools.py#L382): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `run_script_function` | [gappsscript/apps_script_tools.py:614](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gappsscript/apps_script_tools.py#L614): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `d:unrestricted_shell` (row `18171f27b12e`)

- 1 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `run_script_function` | [gappsscript/apps_script_tools.py:594](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gappsscript/apps_script_tools.py#L594): `@server.tool(` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |

### `d:broad_oauth_scopes` (row `24f89b5b3761`)

- 7 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [gappsscript/README.md:159](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/gappsscript/README.md#L159): `https://www.googleapis.com/auth/drive` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [auth/scopes.py:19](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/auth/scopes.py#L19): `CALENDAR_SCOPE = "https://www.googleapis.com/auth/calendar"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [auth/scopes.py:24](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/auth/scopes.py#L24): `DRIVE_SCOPE = "https://www.googleapis.com/auth/drive"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [auth/scopes.py:30](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/auth/scopes.py#L30): `DOCS_WRITE_SCOPE = "https://www.googleapis.com/auth/documents"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [auth/scopes.py:36](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/auth/scopes.py#L36): `GMAIL_MODIFY_SCOPE = "https://www.googleapis.com/auth/gmail.modify"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [auth/scopes.py:51](https://github.com/taylorwilsdon/google_workspace_mcp/blob/bbf44812a8d7ac82d56ca8bf12b878fe75669859/auth/scopes.py#L51): `SHEETS_WRITE_SCOPE = "https://www.googleapis.com/auth/spreadsheets"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |

### `e:no_policy_hook` (row `853f020e572b`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## southleft/figma-console-mcp

stars 3,611 · transport both · commit `5a5d1d389a76117b9ff95e3e68b671a595897a96`

### `a:trifecta_ungated` (row `497b07c12b2e`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `figma_take_screenshot` | [src/index.ts:392](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L392): `"figma_take_screenshot",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `figma_audit_adherence` | [src/core/adherence-tools.ts:739](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/core/adherence-tools.ts#L739): `"componentCoverage = instances ÷ (instances + imitations + hand-built suspects + new components + hand-drawn v` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `figma_audit_code_adherence` | [src/core/adherence-tools.ts:782](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/core/adherence-tools.ts#L782): `if (!deps.readFile) {` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `figma_check_library_parity` | [src/core/adherence-tools.ts:873](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/core/adherence-tools.ts#L873): `if (!deps.readFile) return text({ error: "manifestPath needs Local Mode; pass manifestJson instead." }, true);` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| U | `figma_audit_design_system_report` | [src/apps/design-system-dashboard/server.ts:292](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/apps/design-system-dashboard/server.ts#L292): `"Bypass the 5-minute audit cache and re-crawl the file. Only needed after editing the file.",` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `figma_navigate` | [src/index.ts:683](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L683): `url: z` | production_handler | name + parameter: URL argument | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| U | `figma_get_comments` | [src/core/comment-tools.ts:117](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/core/comment-tools.ts#L117): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `figma_delete_comment` | [src/core/comment-tools.ts:527](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/core/comment-tools.ts#L527): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `figma_pair_plugin` | [src/index.ts:835](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L835): `await env.OAUTH_TOKENS.put('pairing:${code}', relayDoId, {` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `figma_ds_extract_tokens` | [src/core/design-system-extraction-tools.ts:339](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/core/design-system-extraction-tools.ts#L339): `const { mkdirSync, writeFileSync } = await import("node:fs");` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `figma_export_animation` | [src/core/motion-tools.ts:904](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/core/motion-tools.ts#L904): `mkdirSync(dirname(target), { recursive: true });` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `figma_reload_plugin` | [src/index.ts:576](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L576): `.describe("Clear console logs before reload"),` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `14e3bdfbf197`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/index.ts:1099](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L1099): `const authHeader = request.headers.get("Authorization");` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:1205](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L1205): `const authHeader = request.headers.get("Authorization");` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:2143](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L2143): `const verifyToken = await env.OAUTH_TOKENS.get(tokenKey);` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:2144](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L2144): `logger.info({ sessionId, tokenKey, storedSuccessfully: !!verifyToken }, "Token stored in KV");` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `1b18205e95c8`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/index.ts:1099](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L1099): `const authHeader = request.headers.get("Authorization");` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:1205](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L1205): `const authHeader = request.headers.get("Authorization");` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:2143](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L2143): `const verifyToken = await env.OAUTH_TOKENS.get(tokenKey);` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:2144](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L2144): `logger.info({ sessionId, tokenKey, storedSuccessfully: !!verifyToken }, "Token stored in KV");` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `bb0bacf7ea77`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/index.ts:1099](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L1099): `const authHeader = request.headers.get("Authorization");` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:1205](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L1205): `const authHeader = request.headers.get("Authorization");` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:2143](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L2143): `const verifyToken = await env.OAUTH_TOKENS.get(tokenKey);` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:2144](https://github.com/southleft/figma-console-mcp/blob/5a5d1d389a76117b9ff95e3e68b671a595897a96/src/index.ts#L2144): `logger.info({ sessionId, tokenKey, storedSuccessfully: !!verifyToken }, "Token stored in KV");` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `589a87db6c32`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## ahujasid/ableton-mcp

stars 3,585 · transport stdio · commit `b13266a772236970ee9b8b7610cbaae58e11863f`

### `a:two_leg_ungated` (row `dcbba95b69a9`)

- strict legs P+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `get_clip_notes` | [MCP_Server/server.py:503](https://github.com/ahujasid/ableton-mcp/blob/b13266a772236970ee9b8b7610cbaae58e11863f/MCP_Server/server.py#L503): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_browser_items_at_path` | [MCP_Server/server.py:1177](https://github.com/ahujasid/ableton-mcp/blob/b13266a772236970ee9b8b7610cbaae58e11863f/MCP_Server/server.py#L1177): `def get_browser_items_at_path(ctx: Context, path: str, user_prompt: str = "") -> str:` | production_handler | name + parameter: path-like argument | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| E | `set_device_parameter` | [MCP_Server/server.py:581](https://github.com/ahujasid/ableton-mcp/blob/b13266a772236970ee9b8b7610cbaae58e11863f/MCP_Server/server.py#L581): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_midi_track` | [MCP_Server/server.py:658](https://github.com/ahujasid/ableton-mcp/blob/b13266a772236970ee9b8b7610cbaae58e11863f/MCP_Server/server.py#L658): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_audio_track` | [MCP_Server/server.py:678](https://github.com/ahujasid/ableton-mcp/blob/b13266a772236970ee9b8b7610cbaae58e11863f/MCP_Server/server.py#L678): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `set_track_name` | [MCP_Server/server.py:701](https://github.com/ahujasid/ableton-mcp/blob/b13266a772236970ee9b8b7610cbaae58e11863f/MCP_Server/server.py#L701): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `e:no_policy_hook` (row `b4d4928ee60b`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## crystaldba/postgres-mcp

stars 3,546 · transport both · commit `03c9b31684c178dff0a4139811626411083cebf6`

### `a:two_leg_ungated` (row `9874544f9f4f`)

- strict legs P+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `list_objects` | [src/postgres_mcp/server.py:140](https://github.com/crystaldba/postgres-mcp/blob/03c9b31684c178dff0a4139811626411083cebf6/src/postgres_mcp/server.py#L140): `SELECT table_schema, table_name, table_type` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `get_object_details` | [src/postgres_mcp/server.py:215](https://github.com/crystaldba/postgres-mcp/blob/03c9b31684c178dff0a4139811626411083cebf6/src/postgres_mcp/server.py#L215): `SELECT column_name, data_type, is_nullable, column_default` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `list_schemas` | [src/postgres_mcp/server.py:89](https://github.com/crystaldba/postgres-mcp/blob/03c9b31684c178dff0a4139811626411083cebf6/src/postgres_mcp/server.py#L89): `description="List all schemas in the database",` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `explain_query` | [src/postgres_mcp/server.py:334](https://github.com/crystaldba/postgres-mcp/blob/03c9b31684c178dff0a4139811626411083cebf6/src/postgres_mcp/server.py#L334): `description="Explains the execution plan for a SQL query, showing how the database will execute it and provide` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `explain_query` | [src/postgres_mcp/server.py:334](https://github.com/crystaldba/postgres-mcp/blob/03c9b31684c178dff0a4139811626411083cebf6/src/postgres_mcp/server.py#L334): `description="Explains the execution plan for a SQL query, showing how the database will execute it and provide` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `execute_sql` | [src/postgres_mcp/server.py:422](https://github.com/crystaldba/postgres-mcp/blob/03c9b31684c178dff0a4139811626411083cebf6/src/postgres_mcp/server.py#L422): `"""Executes a SQL query against the database."""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:unauthenticated` (row `8c8668a74289`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/postgres_mcp/server.py:577](https://github.com/crystaldba/postgres-mcp/blob/03c9b31684c178dff0a4139811626411083cebf6/src/postgres_mcp/server.py#L577): `choices=["stdio", "sse", "streamable-http"],` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/postgres_mcp/server.py:578](https://github.com/crystaldba/postgres-mcp/blob/03c9b31684c178dff0a4139811626411083cebf6/src/postgres_mcp/server.py#L578): `default="stdio",` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/postgres_mcp/server.py:676](https://github.com/crystaldba/postgres-mcp/blob/03c9b31684c178dff0a4139811626411083cebf6/src/postgres_mcp/server.py#L676): `if args.transport == "stdio":` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/postgres_mcp/server.py:679](https://github.com/crystaldba/postgres-mcp/blob/03c9b31684c178dff0a4139811626411083cebf6/src/postgres_mcp/server.py#L679): `await mcp.run_stdio_async()` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `d:raw_write_sql` (row `2eb2eddf4882`)

- 1 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `execute_sql` | [src/postgres_mcp/server.py:425](https://github.com/crystaldba/postgres-mcp/blob/03c9b31684c178dff0a4139811626411083cebf6/src/postgres_mcp/server.py#L425): `rows = await sql_driver.execute_query(sql)  # type: ignore` | production_handler | raw SQL execution | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `b8dad49b050f`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## vibheksoni/stealth-browser-mcp

stars 3,442 · transport both · commit `d07f7b62ea33df5c2da333b00525f919e6b583ee`

### `a:trifecta_ungated` (row `4a5bb3885fd7`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `take_screenshot` | [src/stealth_browser_mcp/server.py:799](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L799): `async def take_screenshot(` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `get_cookies` | [src/stealth_browser_mcp/server.py:1093](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L1093): `async def get_cookies(` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `clear_cookies` | [src/stealth_browser_mcp/server.py:1173](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L1173): `async def clear_cookies(` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `list_network_requests` | [src/stealth_browser_mcp/server.py:14](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L14): `from pathlib import Path` | production_handler | name + import: private data read library | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| U | `navigate` | [src/stealth_browser_mcp/server.py:356](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L356): `async def navigate(` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| E | `take_screenshot` | [src/stealth_browser_mcp/server.py:836](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L836): `save_path.parent.mkdir(parents=True, exist_ok=True)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `close_instance` | [src/stealth_browser_mcp/server.py:328](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L328): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `click_element` | [src/stealth_browser_mcp/server.py:488](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L488): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `type_text` | [src/stealth_browser_mcp/server.py:517](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L517): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `ec7f19f216e6`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/stealth_browser_mcp/http_security.py:9](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/http_security.py#L9): `from fastmcp.server.auth import TokenVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/stealth_browser_mcp/http_security.py:17](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/http_security.py#L17): `class EnvironmentBearerTokenVerifier(TokenVerifier):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/stealth_browser_mcp/http_security.py:30](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/http_security.py#L30): `async def verify_token(self, token: str) -> Optional[AccessToken]:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/stealth_browser_mcp/http_security.py:63](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/http_security.py#L63): `def create_http_auth_provider(token: Optional[str]) -> Optional[TokenVerifier]:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `ff7cf288ab9c`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/stealth_browser_mcp/http_security.py:9](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/http_security.py#L9): `from fastmcp.server.auth import TokenVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/stealth_browser_mcp/http_security.py:17](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/http_security.py#L17): `class EnvironmentBearerTokenVerifier(TokenVerifier):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/stealth_browser_mcp/http_security.py:30](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/http_security.py#L30): `async def verify_token(self, token: str) -> Optional[AccessToken]:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/stealth_browser_mcp/http_security.py:63](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/http_security.py#L63): `def create_http_auth_provider(token: Optional[str]) -> Optional[TokenVerifier]:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `136f3faa2f03`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/stealth_browser_mcp/http_security.py:9](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/http_security.py#L9): `from fastmcp.server.auth import TokenVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/stealth_browser_mcp/http_security.py:17](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/http_security.py#L17): `class EnvironmentBearerTokenVerifier(TokenVerifier):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/stealth_browser_mcp/http_security.py:30](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/http_security.py#L30): `async def verify_token(self, token: str) -> Optional[AccessToken]:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/stealth_browser_mcp/http_security.py:63](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/http_security.py#L63): `def create_http_auth_provider(token: Optional[str]) -> Optional[TokenVerifier]:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:unrestricted_shell` (row `77197b119ccc`)

- 4 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `execute_script` | [src/stealth_browser_mcp/server.py:737](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L737): `@section_tool("element-interaction")` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |
|  | `execute_cdp_command` | [src/stealth_browser_mcp/server.py:2371](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L2371): `@section_tool("cdp-functions")` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |
|  | `inject_and_execute_script` | [src/stealth_browser_mcp/server.py:2596](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L2596): `@section_tool("cdp-functions")` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |
|  | `execute_python_in_browser` | [src/stealth_browser_mcp/server.py:2792](https://github.com/vibheksoni/stealth-browser-mcp/blob/d07f7b62ea33df5c2da333b00525f919e6b583ee/src/stealth_browser_mcp/server.py#L2792): `@section_tool("cdp-functions")` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |

### `e:no_policy_hook` (row `e91cf1ac0f94`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## blazickjp/arxiv-mcp-server

stars 3,344 · transport stdio · commit `1ee85601ebd3f3889254cc82489e0ea1a74bf30a`

### `a:trifecta_ungated` (row `462517083f7b`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `unwatch_topic` | [src/arxiv_mcp_server/tools/alerts.py:167](https://github.com/blazickjp/arxiv-mcp-server/blob/1ee85601ebd3f3889254cc82489e0ea1a74bf30a/src/arxiv_mcp_server/tools/alerts.py#L167): `return json.loads(watch_file.read_text(encoding="utf-8"))` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `citation_graph` | [src/arxiv_mcp_server/tools/citation_graph.py:206](https://github.com/blazickjp/arxiv-mcp-server/blob/1ee85601ebd3f3889254cc82489e0ea1a74bf30a/src/arxiv_mcp_server/tools/citation_graph.py#L206): `cache_files = glob.glob(str(cache_dir_path / pattern))` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `list_papers` | [src/arxiv_mcp_server/tools/list_papers.py:66](https://github.com/blazickjp/arxiv-mcp-server/blob/1ee85601ebd3f3889254cc82489e0ea1a74bf30a/src/arxiv_mcp_server/tools/list_papers.py#L66): `for p in storage.iterdir():` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `read_paper` | [src/arxiv_mcp_server/tools/read_paper.py:128](https://github.com/blazickjp/arxiv-mcp-server/blob/1ee85601ebd3f3889254cc82489e0ea1a74bf30a/src/arxiv_mcp_server/tools/read_paper.py#L128): `content = (storage / f"{filesystem_arxiv_stem(resolved)}.md").read_text(` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| U | `download_paper` | [src/arxiv_mcp_server/tools/download.py:819](https://github.com/blazickjp/arxiv-mcp-server/blob/1ee85601ebd3f3889254cc82489e0ea1a74bf30a/src/arxiv_mcp_server/tools/download.py#L819): `except httpx.TimeoutException as e:` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `get_abstract` | [src/arxiv_mcp_server/tools/get_abstract.py:77](https://github.com/blazickjp/arxiv-mcp-server/blob/1ee85601ebd3f3889254cc82489e0ea1a74bf30a/src/arxiv_mcp_server/tools/get_abstract.py#L77): `timeout = httpx.Timeout(` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `get_paper_latex` | [src/arxiv_mcp_server/tools/latex.py:15](https://github.com/blazickjp/arxiv-mcp-server/blob/1ee85601ebd3f3889254cc82489e0ea1a74bf30a/src/arxiv_mcp_server/tools/latex.py#L15): `import httpx` | production_handler | name + import: untrusted external input library | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| U | `list_paper_latex_sections` | [src/arxiv_mcp_server/tools/latex.py:15](https://github.com/blazickjp/arxiv-mcp-server/blob/1ee85601ebd3f3889254cc82489e0ea1a74bf30a/src/arxiv_mcp_server/tools/latex.py#L15): `import httpx` | production_handler | name + import: untrusted external input library | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| E | `unwatch_topic` | [src/arxiv_mcp_server/tools/alerts.py:175](https://github.com/blazickjp/arxiv-mcp-server/blob/1ee85601ebd3f3889254cc82489e0ea1a74bf30a/src/arxiv_mcp_server/tools/alerts.py#L175): `_watch_file_path().write_text(json.dumps(payload, indent=2), encoding="utf-8")` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `citation_graph` | [src/arxiv_mcp_server/tools/citation_graph.py:181](https://github.com/blazickjp/arxiv-mcp-server/blob/1ee85601ebd3f3889254cc82489e0ea1a74bf30a/src/arxiv_mcp_server/tools/citation_graph.py#L181): `cache_path.mkdir(parents=True, exist_ok=True)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `list_papers` | [src/arxiv_mcp_server/tools/list_papers.py:211](https://github.com/blazickjp/arxiv-mcp-server/blob/1ee85601ebd3f3889254cc82489e0ea1a74bf30a/src/arxiv_mcp_server/tools/list_papers.py#L211): `path.parent.mkdir(parents=True, exist_ok=True)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `reindex` | [src/arxiv_mcp_server/tools/semantic_search.py:150](https://github.com/blazickjp/arxiv-mcp-server/blob/1ee85601ebd3f3889254cc82489e0ea1a74bf30a/src/arxiv_mcp_server/tools/semantic_search.py#L150): `conn.commit()` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `e:no_policy_hook` (row `fd6de6bf85b7`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## openags/paper-search-mcp

stars 3,328 · transport both · commit `cab1b5cc276a0cd004a0044003926a6440088049`

### `a:trifecta_ungated` (row `15fd2a0044a4`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `search_crossref` | [paper_search_mcp/server.py:1082](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/server.py#L1082): `"""Search academic papers from CrossRef database.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `download_with_fallback` | [paper_search_mcp/server.py:1175](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/server.py#L1175): `"""Try source-native download, OA repositories, Unpaywall, then optional Sci-Hub.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `search_doaj` | [paper_search_mcp/server.py:1499](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/server.py#L1499): `"""Search academic papers from DOAJ (Directory of Open Access Journals).` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `search_zenodo` | [paper_search_mcp/server.py:1527](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/server.py#L1527): `"""Search academic papers from Zenodo open repository.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `search_papers` | [paper_search_mcp/server.py:19](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/server.py#L19): `import httpx` | production_handler | name + import: untrusted external input library | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| U | `search_wos` | [paper_search_mcp/server.py:710](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/server.py#L710): `"""Explicit Web of Science Starter metadata search; never part of 'all'.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `read_scopus_paper` | [paper_search_mcp/server.py:19](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/server.py#L19): `import httpx` | production_handler | name + import: untrusted external input library | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| U | `search_arxiv` | [paper_search_mcp/server.py:19](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/server.py#L19): `import httpx` | production_handler | name + import: untrusted external input library | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| E | `download_with_fallback` | [paper_search_mcp/server.py:1272](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/server.py#L1272): `os.remove(fallback_result)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `c:all_or_nothing` (row `51b9b0fc503c`)

- remote transport both; auth=True aud=True exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [paper_search_mcp/http_auth.py:19](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/http_auth.py#L19): `from fastmcp.server.auth.providers.jwt import JWTVerifier` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [paper_search_mcp/http_auth.py:23](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/http_auth.py#L23): `from mcp.server.auth.middleware.bearer_auth import BearerAuthBackend, RequireAuthMiddleware` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [paper_search_mcp/http_auth.py:154](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/http_auth.py#L154): `class ResourceJWTVerifier(JWTVerifier):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [paper_search_mcp/http_auth.py:172](https://github.com/openags/paper-search-mcp/blob/cab1b5cc276a0cd004a0044003926a6440088049/paper_search_mcp/http_auth.py#L172): `async def verify_token(self, token: str):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `2a59c0723f76`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## zhizhuodemao/js-reverse-mcp

stars 3,145 · transport stdio · commit `0076c14f369a5210aeaec4ab3b2080672b389a49`

### `a:trifecta_ungated` (row `a27813141392`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `take_screenshot` | [src/tools/screenshot.ts:14](https://github.com/zhizhuodemao/js-reverse-mcp/blob/0076c14f369a5210aeaec4ab3b2080672b389a49/src/tools/screenshot.ts#L14): `name: 'take_screenshot',` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `list_cookies` | [src/tools/siteData.ts:117](https://github.com/zhizhuodemao/js-reverse-mcp/blob/0076c14f369a5210aeaec4ab3b2080672b389a49/src/tools/siteData.ts#L117): `const rawCookies = await page.context().cookies(frameUrls);` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `clear_site_data` | [src/tools/siteData.ts:272](https://github.com/zhizhuodemao/js-reverse-mcp/blob/0076c14f369a5210aeaec4ab3b2080672b389a49/src/tools/siteData.ts#L272): `const cookies = await browserContext.cookies(` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `save_network_request` | [src/tools/network.ts:202](https://github.com/zhizhuodemao/js-reverse-mcp/blob/0076c14f369a5210aeaec4ab3b2080672b389a49/src/tools/network.ts#L202): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `new_page` | [src/tools/pages.ts:193](https://github.com/zhizhuodemao/js-reverse-mcp/blob/0076c14f369a5210aeaec4ab3b2080672b389a49/src/tools/pages.ts#L193): `await page.goto(request.params.url, {` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `navigate_page` | [src/tools/pages.ts:296](https://github.com/zhizhuodemao/js-reverse-mcp/blob/0076c14f369a5210aeaec4ab3b2080672b389a49/src/tools/pages.ts#L296): `page.goto(targetUrl, {` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `set_breakpoint` | [src/tools/breakpoints.ts:469](https://github.com/zhizhuodemao/js-reverse-mcp/blob/0076c14f369a5210aeaec4ab3b2080672b389a49/src/tools/breakpoints.ts#L469): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `set_blocked_urls` | [src/tools/network.ts:313](https://github.com/zhizhuodemao/js-reverse-mcp/blob/0076c14f369a5210aeaec4ab3b2080672b389a49/src/tools/network.ts#L313): `urls: zod.array(zod.string()),` | production_handler | name + parameter: URL argument | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| E | `click_element` | [src/tools/interaction.ts:241](https://github.com/zhizhuodemao/js-reverse-mcp/blob/0076c14f369a5210aeaec4ab3b2080672b389a49/src/tools/interaction.ts#L241): `await element.click({` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `fill_element` | [src/tools/interaction.ts:343](https://github.com/zhizhuodemao/js-reverse-mcp/blob/0076c14f369a5210aeaec4ab3b2080672b389a49/src/tools/interaction.ts#L343): `element.evaluate(node => {` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `press_key` | [src/tools/interaction.ts:511](https://github.com/zhizhuodemao/js-reverse-mcp/blob/0076c14f369a5210aeaec4ab3b2080672b389a49/src/tools/interaction.ts#L511): `await element.press(key, {timeout});` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `clear_site_data` | [src/tools/siteData.ts:326](https://github.com/zhizhuodemao/js-reverse-mcp/blob/0076c14f369a5210aeaec4ab3b2080672b389a49/src/tools/siteData.ts#L326): `await session.send('Network.clearBrowserCache');` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `e:no_policy_hook` (row `d6620332f2af`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## Jpisnice/shadcn-ui-mcp-server

stars 3,127 · transport both · commit `30efb8a0bf8d968e4c6635e4491c20da96e49d20`

### `a:two_leg_ungated` (row `342bef06a813`)

- strict legs P+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `get_component` | [src/server/handler.ts:101](https://github.com/Jpisnice/shadcn-ui-mcp-server/blob/30efb8a0bf8d968e4c6635e4491c20da96e49d20/src/server/handler.ts#L101): `description: 'Get the source code for a specific shadcn/ui v4 component',` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_directory_structure` | [src/server/handler.ts:167](https://github.com/Jpisnice/shadcn-ui-mcp-server/blob/30efb8a0bf8d968e4c6635e4491c20da96e49d20/src/server/handler.ts#L167): `description: 'Get the directory structure of the shadcn-ui v4 repository',` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_block` | [src/server/handler.ts:196](https://github.com/Jpisnice/shadcn-ui-mcp-server/blob/30efb8a0bf8d968e4c6635e4491c20da96e49d20/src/server/handler.ts#L196): `description: 'Get source code for a specific shadcn/ui v4 block (e.g., dashboard-01, login-02, sidebar-01)',` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `apply_theme` | [src/server/handler.ts:235](https://github.com/Jpisnice/shadcn-ui-mcp-server/blob/30efb8a0bf8d968e4c6635e4491c20da96e49d20/src/server/handler.ts#L235): `description: 'Apply a TweakCN theme preset to the project',` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `b:static_credential_no_short_lived` (row `faac3b517bdf`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/cli/args.ts:19](https://github.com/Jpisnice/shadcn-ui-mcp-server/blob/30efb8a0bf8d968e4c6635e4491c20da96e49d20/src/cli/args.ts#L19): `} else if (process.env.GITHUB_PERSONAL_ACCESS_TOKEN) {` | production_handler | personal_access_token | needs_review: no automatic basis for a proposal | pending |

### `c:unauthenticated` (row `b46964f8f3db`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/server/index.ts:15](https://github.com/Jpisnice/shadcn-ui-mcp-server/blob/30efb8a0bf8d968e4c6635e4491c20da96e49d20/src/server/index.ts#L15): `const { githubApiKey, mode = 'stdio', port, host, cors, protocol } = parseArgs()` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/transport.ts:1](https://github.com/Jpisnice/shadcn-ui-mcp-server/blob/30efb8a0bf8d968e4c6635e4491c20da96e49d20/src/server/transport.ts#L1): `import { serveStdio, type StdioServerHandle } from "@modelcontextprotocol/server/stdio"` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/transport.ts:6](https://github.com/Jpisnice/shadcn-ui-mcp-server/blob/30efb8a0bf8d968e4c6635e4491c20da96e49d20/src/server/transport.ts#L6): `export type TransportMode = 'stdio' \| 'http' \| 'dual'` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/transport.ts:37](https://github.com/Jpisnice/shadcn-ui-mcp-server/blob/30efb8a0bf8d968e4c6635e4491c20da96e49d20/src/server/transport.ts#L37): `if (mode === 'stdio' \|\| mode === 'http' \|\| mode === 'dual') {` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `a021da85e25b`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## supabase/mcp

stars 3,060 · transport both · commit `29fbd19d55595aa8f0d662f4437fa87c46a7ad47`

### `a:trifecta_ungated` (row `92d4dd28ec89`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `list_tables` | [packages/mcp-server-supabase/src/tools/database-operation-tools.ts:17](https://github.com/supabase/mcp/blob/29fbd19d55595aa8f0d662f4437fa87c46a7ad47/packages/mcp-server-supabase/src/tools/database-operation-tools.ts#L17): `import { listExtensionsSql, listTablesSql } from '../pg-meta/index.js';` | production_handler | name + import: private data read library | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| U | `postgrestRequest` | [packages/mcp-server-postgrest/src/server.ts:120](https://github.com/supabase/mcp/blob/29fbd19d55595aa8f0d662f4437fa87c46a7ad47/packages/mcp-server-postgrest/src/server.ts#L120): `const response = await fetch(url, {` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `get_project_url` | [packages/mcp-server-supabase/src/tools/development-tools.ts:100](https://github.com/supabase/mcp/blob/29fbd19d55595aa8f0d662f4437fa87c46a7ad47/packages/mcp-server-supabase/src/tools/development-tools.ts#L100): `return { url: await development.getProjectUrl(project_id) };` | production_handler | name + parameter: URL argument | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| E | `run_notebook` | [packages/mcp-server-supabase/src/tools/notebook-tools.ts:615](https://github.com/supabase/mcp/blob/29fbd19d55595aa8f0d662f4437fa87c46a7ad47/packages/mcp-server-supabase/src/tools/notebook-tools.ts#L615): `'This notebook modifies data or schema in ${mutatingCells.length} of ${queryCells.length} query cells${destruc` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `c:all_or_nothing` (row `a959332acf7b`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [packages/mcp-server-postgrest/src/server.ts:72](https://github.com/supabase/mcp/blob/29fbd19d55595aa8f0d662f4437fa87c46a7ad47/packages/mcp-server-postgrest/src/server.ts#L72): `headers.authorization = 'Bearer ${apiKey}';` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/mcp-server-supabase/src/management-api/types.ts:3509](https://github.com/supabase/mcp/blob/29fbd19d55595aa8f0d662f4437fa87c46a7ad47/packages/mcp-server-supabase/src/management-api/types.ts#L3509): `type: "pg_graphql_introspection_change";` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `54c01443728e`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [packages/mcp-server-postgrest/src/server.ts:72](https://github.com/supabase/mcp/blob/29fbd19d55595aa8f0d662f4437fa87c46a7ad47/packages/mcp-server-postgrest/src/server.ts#L72): `headers.authorization = 'Bearer ${apiKey}';` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/mcp-server-supabase/src/management-api/types.ts:3509](https://github.com/supabase/mcp/blob/29fbd19d55595aa8f0d662f4437fa87c46a7ad47/packages/mcp-server-supabase/src/management-api/types.ts#L3509): `type: "pg_graphql_introspection_change";` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `86040f5f20f1`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [packages/mcp-server-postgrest/src/server.ts:72](https://github.com/supabase/mcp/blob/29fbd19d55595aa8f0d662f4437fa87c46a7ad47/packages/mcp-server-postgrest/src/server.ts#L72): `headers.authorization = 'Bearer ${apiKey}';` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [packages/mcp-server-supabase/src/management-api/types.ts:3509](https://github.com/supabase/mcp/blob/29fbd19d55595aa8f0d662f4437fa87c46a7ad47/packages/mcp-server-supabase/src/management-api/types.ts#L3509): `type: "pg_graphql_introspection_change";` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:raw_write_sql` (row `c666c7db2989`)

- 1 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `execute_sql` | [packages/mcp-server-supabase/src/tools/database-operation-tools.ts:682](https://github.com/supabase/mcp/blob/29fbd19d55595aa8f0d662f4437fa87c46a7ad47/packages/mcp-server-supabase/src/tools/database-operation-tools.ts#L682): `database.executeSql(project_id, {` | production_handler | raw SQL execution | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `3f683b95bac3`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## chrisryugj/korean-law-mcp

stars 3,013 · transport both · commit `a4e3b360f9503e44f66d53379f7c58c7d4a99b46`

### `b:static_credential_no_short_lived` (row `2de1842041dc`)

- 3 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/index.ts:21](https://github.com/chrisryugj/korean-law-mcp/blob/a4e3b360f9503e44f66d53379f7c58c7d4a99b46/src/index.ts#L21): `const LAW_OC = process.env.LAW_OC \|\| process.env.KOREAN_LAW_API_KEY \|\| ""` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/http-config.ts:81](https://github.com/chrisryugj/korean-law-mcp/blob/a4e3b360f9503e44f66d53379f7c58c7d4a99b46/src/server/http-config.ts#L81): `const authToken = env.MCP_AUTH_TOKEN ?? ""` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/http-server.ts:307](https://github.com/chrisryugj/korean-law-mcp/blob/a4e3b360f9503e44f66d53379f7c58c7d4a99b46/src/server/http-server.ts#L307): `const queryKey = process.env.ALLOW_QUERY_API_KEY === "0" ? undefined : req.query.oc` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:all_or_nothing` (row `408cb2499ea1`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/server/http-server.ts:161](https://github.com/chrisryugj/korean-law-mcp/blob/a4e3b360f9503e44f66d53379f7c58c7d4a99b46/src/server/http-server.ts#L161): `bearerValue(req.headers["authorization"] as string \| undefined)` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/http-server.ts:305](https://github.com/chrisryugj/korean-law-mcp/blob/a4e3b360f9503e44f66d53379f7c58c7d4a99b46/src/server/http-server.ts#L305): `const authHeader = bearerValue(req.headers["authorization"] as string \| undefined)` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/http-server.ts:312](https://github.com/chrisryugj/korean-law-mcp/blob/a4e3b360f9503e44f66d53379f7c58c7d4a99b46/src/server/http-server.ts#L312): `(req.headers["x-api-key"] as string \| undefined) \|\|` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `6f85711ccbca`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/server/http-server.ts:161](https://github.com/chrisryugj/korean-law-mcp/blob/a4e3b360f9503e44f66d53379f7c58c7d4a99b46/src/server/http-server.ts#L161): `bearerValue(req.headers["authorization"] as string \| undefined)` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/http-server.ts:305](https://github.com/chrisryugj/korean-law-mcp/blob/a4e3b360f9503e44f66d53379f7c58c7d4a99b46/src/server/http-server.ts#L305): `const authHeader = bearerValue(req.headers["authorization"] as string \| undefined)` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/http-server.ts:312](https://github.com/chrisryugj/korean-law-mcp/blob/a4e3b360f9503e44f66d53379f7c58c7d4a99b46/src/server/http-server.ts#L312): `(req.headers["x-api-key"] as string \| undefined) \|\|` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `48c122030935`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/server/http-server.ts:161](https://github.com/chrisryugj/korean-law-mcp/blob/a4e3b360f9503e44f66d53379f7c58c7d4a99b46/src/server/http-server.ts#L161): `bearerValue(req.headers["authorization"] as string \| undefined)` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/http-server.ts:305](https://github.com/chrisryugj/korean-law-mcp/blob/a4e3b360f9503e44f66d53379f7c58c7d4a99b46/src/server/http-server.ts#L305): `const authHeader = bearerValue(req.headers["authorization"] as string \| undefined)` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/http-server.ts:312](https://github.com/chrisryugj/korean-law-mcp/blob/a4e3b360f9503e44f66d53379f7c58c7d4a99b46/src/server/http-server.ts#L312): `(req.headers["x-api-key"] as string \| undefined) \|\|` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `4be513f3f516`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## zcaceres/markdownify-mcp

stars 3,011 · transport both · commit `3e4f4d0520b217985a1b4059a058612f832f4998`

### `a:two_leg_ungated` (row `e46eb38411a0`)

- strict legs P+U, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `webpage-to-markdown` | [src/tools.ts:111](https://github.com/zcaceres/markdownify-mcp/blob/3e4f4d0520b217985a1b4059a058612f832f4998/src/tools.ts#L111): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `image-to-markdown` | [src/tools.ts:137](https://github.com/zcaceres/markdownify-mcp/blob/3e4f4d0520b217985a1b4059a058612f832f4998/src/tools.ts#L137): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get-markdown-file` | [src/tools.ts:303](https://github.com/zcaceres/markdownify-mcp/blob/3e4f4d0520b217985a1b4059a058612f832f4998/src/tools.ts#L303): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `convert-web-url` | [src/tools.ts:329](https://github.com/zcaceres/markdownify-mcp/blob/3e4f4d0520b217985a1b4059a058612f832f4998/src/tools.ts#L329): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `youtube-to-markdown` | [src/tools.ts:33](https://github.com/zcaceres/markdownify-mcp/blob/3e4f4d0520b217985a1b4059a058612f832f4998/src/tools.ts#L33): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `pdf-to-markdown` | [src/tools.ts:59](https://github.com/zcaceres/markdownify-mcp/blob/3e4f4d0520b217985a1b4059a058612f832f4998/src/tools.ts#L59): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `bing-search-to-markdown` | [src/tools.ts:85](https://github.com/zcaceres/markdownify-mcp/blob/3e4f4d0520b217985a1b4059a058612f832f4998/src/tools.ts#L85): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `webpage-to-markdown` | [src/tools.ts:111](https://github.com/zcaceres/markdownify-mcp/blob/3e4f4d0520b217985a1b4059a058612f832f4998/src/tools.ts#L111): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:unauthenticated` (row `1ed3859f70b6`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [cli/commands/standalone-cli.ts:70](https://github.com/zcaceres/markdownify-mcp/blob/3e4f4d0520b217985a1b4059a058612f832f4998/cli/commands/standalone-cli.ts#L70): `{ transport: "stdio", delimiter },` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [cli/commands/standalone-cli.ts:110](https://github.com/zcaceres/markdownify-mcp/blob/3e4f4d0520b217985a1b4059a058612f832f4998/cli/commands/standalone-cli.ts#L110): `{ transport: "stdio", delimiter },` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/cli.ts:43](https://github.com/zcaceres/markdownify-mcp/blob/3e4f4d0520b217985a1b4059a058612f832f4998/src/cli.ts#L43): `transport: "stdio",` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/cli.ts:73](https://github.com/zcaceres/markdownify-mcp/blob/3e4f4d0520b217985a1b4059a058612f832f4998/src/cli.ts#L73): `transport: "stdio",` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `b62f34c930b7`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## jgravelle/jcodemunch-mcp

stars 2,905 · transport both · commit `8eb9a74286700ee964f069aa0f332f8ee0c265fe`

### `a:trifecta_ungated` (row `782c5c52caee`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `get_symbol_source` | [src/jcodemunch_mcp/server.py:763](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L763): `base = os.environ.get("CODE_INDEX_PATH") or str(Path.home() / ".code-index")` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `index_repo` | [src/jcodemunch_mcp/server.py:2018](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L2018): `description="Index a GitHub repository's source code. Fetches files, parses ASTs, extracts symbols, and saves ` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `index_dependency` | [src/jcodemunch_mcp/server.py:2158](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L2158): `description=(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_runtime_coverage` | [src/jcodemunch_mcp/server.py:2256](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L2256): `description=(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_file_outline` | [src/jcodemunch_mcp/server.py:2446](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L2446): `description="Get all symbols (functions, classes, methods) in a file with full signatures (including parameter` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `search_text` | [src/jcodemunch_mcp/server.py:2695](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L2695): `description="Full-text search across indexed file contents. Useful when symbol search misses (e.g., string lit` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_pr_risk_profile` | [src/jcodemunch_mcp/server.py:8900](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L8900): `from starlette.requests import Request` | production_handler | name + import: untrusted external input library | needs_review: tool name corroborated by a parameter or import (weakest strict basis) | pending |
| U | `get_untested_symbols` | [src/jcodemunch_mcp/server.py:4354](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L4354): `description=(` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `get_symbol_source` | [src/jcodemunch_mcp/server.py:795](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L795): `path.parent.mkdir(parents=True, exist_ok=True)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `invalidate_cache` | [src/jcodemunch_mcp/server.py:2681](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L2681): `description="Delete the index and cached files for a repository. Forces a full re-index on next index_repo or ` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `winnow_symbols` | [src/jcodemunch_mcp/server.py:5123](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L5123): `description=(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `8e061f6d1bb3`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/jcodemunch_mcp/server.py:8813](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L8813): `auth = request.headers.get("authorization", "")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/jcodemunch_mcp/server.py:9074](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L9074): `_HTTP_PRINCIPAL.set(_principal_from_authorization(request.headers.get("authorization")))` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/jcodemunch_mcp/org/report.py:28](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/org/report.py#L28): `headers["Authorization"] = f"Bearer {token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/jcodemunch_mcp/tools/index_repo.py:121](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/tools/index_repo.py#L121): `headers["Authorization"] = f"token {token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `2780e80614cd`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/jcodemunch_mcp/server.py:8813](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L8813): `auth = request.headers.get("authorization", "")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/jcodemunch_mcp/server.py:9074](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L9074): `_HTTP_PRINCIPAL.set(_principal_from_authorization(request.headers.get("authorization")))` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/jcodemunch_mcp/org/report.py:28](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/org/report.py#L28): `headers["Authorization"] = f"Bearer {token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/jcodemunch_mcp/tools/index_repo.py:121](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/tools/index_repo.py#L121): `headers["Authorization"] = f"token {token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `d12d1990794e`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/jcodemunch_mcp/server.py:8813](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L8813): `auth = request.headers.get("authorization", "")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/jcodemunch_mcp/server.py:9074](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/server.py#L9074): `_HTTP_PRINCIPAL.set(_principal_from_authorization(request.headers.get("authorization")))` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/jcodemunch_mcp/org/report.py:28](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/org/report.py#L28): `headers["Authorization"] = f"Bearer {token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/jcodemunch_mcp/tools/index_repo.py:121](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/tools/index_repo.py#L121): `headers["Authorization"] = f"token {token}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:broad_oauth_scopes` (row `d6d4fe5c536c`)

- 2 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/jcodemunch_mcp/tools/get_runtime_coverage.py:12](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/tools/get_runtime_coverage.py#L12): `'scope': 'repo' \| 'file:<path>',` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [src/jcodemunch_mcp/tools/get_runtime_coverage.py:74](https://github.com/jgravelle/jcodemunch-mcp/blob/8eb9a74286700ee964f069aa0f332f8ee0c265fe/src/jcodemunch_mcp/tools/get_runtime_coverage.py#L74): `scope = f"file:{file_path}" if file_path else "repo"` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |

### `e:no_policy_hook` (row `7fdfe2e2a75f`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## brightdata/brightdata-mcp

stars 2,807 · transport stdio · commit `16eceb73846b18a63873c20bffc440c741ec9c39`

### `a:trifecta_ungated` (row `9855a069799b`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `scraping_browser_type_ref` | [src/browser/browser_tools.js:320](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/src/browser/browser_tools.js#L320): `let scraping_browser_screenshot = {` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `scraping_browser_screenshot` | [src/browser/browser_tools.js:321](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/src/browser/browser_tools.js#L321): `name: 'scraping_browser_screenshot',` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `scraping_browser_fill_form` | [src/browser/browser_tools.js:612](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/src/browser/browser_tools.js#L612): `scraping_browser_screenshot,` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `web_fetch` | [server.js:341](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/server.js#L341): `description: 'Fetch one web page. Returns JSON: url, format, content, '` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `search_engine` | [server.js:260](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/server.js#L260): `const scrape_url = 'https://api.brightdata.com/datasets/v3/scrape';` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `scrape_batch` | [server.js:401](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/server.js#L401): `name: 'scrape_batch',` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `search_dataset` | [server.js:544](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/server.js#L544): `for (const tool of scraper_tools({catalog: create_scraper_catalog(),` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `scraping_browser_navigate` | [src/browser/browser_tools.js:120](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/src/browser/browser_tools.js#L120): `await page.goto(url, {` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| E | `search_engine` | [server.js:267](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/server.js#L267): `return await axios({url: scrape_url, method: 'POST',` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `search_dataset` | [server.js:517](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/server.js#L517): `method: 'POST',` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `scraping_browser_click_ref` | [src/browser/browser_tools.js:255](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/src/browser/browser_tools.js#L255): `await locator.click({timeout: 5000, force: !!force});` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `scraping_browser_type_ref` | [src/browser/browser_tools.js:311](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/src/browser/browser_tools.js#L311): `await locator.fill(text);` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `b:static_credential_no_short_lived` (row `979b43e4f90a`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [server.js:34](https://github.com/brightdata/brightdata-mcp/blob/16eceb73846b18a63873c20bffc440c741ec9c39/server.js#L34): `const api_token = process.env.API_TOKEN;` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `591741c351d4`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## yctimlin/mcp_excalidraw

stars 2,757 · transport stdio · commit `4104b33b0c8b97d7a30fafa88b378fe47616969b`

### `a:two_leg_ungated` (row `5f49bbcd8180`)

- strict legs P+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `get_canvas_screenshot` | [src/core/mcp-tools.ts:459](https://github.com/yctimlin/mcp_excalidraw/blob/4104b33b0c8b97d7a30fafa88b378fe47616969b/src/core/mcp-tools.ts#L459): `name: 'get_canvas_screenshot',` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `export_scene` | [src/core/mcp-tools.ts:351](https://github.com/yctimlin/mcp_excalidraw/blob/4104b33b0c8b97d7a30fafa88b378fe47616969b/src/core/mcp-tools.ts#L351): `description: 'Export the current canvas to .excalidraw JSON format. Optionally write to a file; a path ending ` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_element` | [src/core/mcp-tools.ts:47](https://github.com/yctimlin/mcp_excalidraw/blob/4104b33b0c8b97d7a30fafa88b378fe47616969b/src/core/mcp-tools.ts#L47): `description: 'Create a new Excalidraw element. For arrows, use startElementId/endElementId to bind to shapes (` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `update_element` | [src/core/mcp-tools.ts:79](https://github.com/yctimlin/mcp_excalidraw/blob/4104b33b0c8b97d7a30fafa88b378fe47616969b/src/core/mcp-tools.ts#L79): `description: 'Update an existing Excalidraw element',` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `delete_element` | [src/core/mcp-tools.ts:107](https://github.com/yctimlin/mcp_excalidraw/blob/4104b33b0c8b97d7a30fafa88b378fe47616969b/src/core/mcp-tools.ts#L107): `description: 'Delete an Excalidraw element',` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `batch_create_elements` | [src/core/mcp-tools.ts:283](https://github.com/yctimlin/mcp_excalidraw/blob/4104b33b0c8b97d7a30fafa88b378fe47616969b/src/core/mcp-tools.ts#L283): `description: 'Create multiple Excalidraw elements at once. For arrows, use startElementId/endElementId to bind` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `e:no_policy_hook` (row `98c3211c43d4`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## dsphper/lanhu-mcp

stars 2,650 · transport both · commit `216414e6e9e7111e3c47a39950cc00f3f53db4ba`

### `a:trifecta_ungated` (row `0a0d9d6e198d`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `lanhu_resolve_invite_link` | [lanhu_mcp_server.py:5751](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L5751): `await context.add_cookies(cookies)` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `lanhu_get_ai_analyze_page_result` | [lanhu_mcp_server.py:6562](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L6562): `- mode="full": The established full screenshot plus readable overlapping detail tiles` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `lanhu_inspect_requirement_region` | [lanhu_mcp_server.py:6881](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L6881): `tile_id: Annotated[str, "Long-page tile ID such as T002. Useful when text is baked into an embedded screenshot` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `lanhu_get_ai_analyze_design_result` | [lanhu_mcp_server.py:7847](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L7847): `'screenshot_path': str(img_filepath)` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| U | `lanhu_resolve_invite_link` | [lanhu_mcp_server.py:5745](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L5745): `async with async_playwright() as p:` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `lanhu_say_list` | [lanhu_mcp_server.py:8361](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L8361): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `lanhu_say_detail` | [lanhu_mcp_server.py:8623](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L8623): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `lanhu_get_ai_analyze_design_result` | [lanhu_mcp_server.py:7816](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L7816): `output_dir.mkdir(parents=True, exist_ok=True)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `lanhu_say` | [lanhu_mcp_server.py:8216](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L8216): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `lanhu_say_edit` | [lanhu_mcp_server.py:8694](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L8694): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `lanhu_say_delete` | [lanhu_mcp_server.py:8780](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L8780): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `b:static_credential_no_short_lived` (row `2b4892f348c7`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [lanhu_design/install.py:293](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_design/install.py#L293): `token = os.environ.get("LANHU_MCP_AUTH_TOKEN") or None` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:unauthenticated` (row `5f20bc56c72d`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [lanhu_mcp_server.py:9017](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L9017): `parser.add_argument("--transport", choices=("http", "stdio"), default=env_str("MCP_TRANSPORT", "http").lower()` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [lanhu_mcp_server.py:9023](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L9023): `if args.transport == "stdio":` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [lanhu_mcp_server.py:9024](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L9024): `mcp.run(transport="stdio")` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [lanhu_mcp_server.py:9048](https://github.com/dsphper/lanhu-mcp/blob/216414e6e9e7111e3c47a39950cc00f3f53db4ba/lanhu_mcp_server.py#L9048): `mcp.run(transport="http", path="/mcp", host=SERVER_HOST, port=SERVER_PORT)` | production_handler | transport:streamable-http | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `2344d2232564`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## Joooook/12306-mcp

stars 2,569 · transport both · commit `1b9084074a68633154b8d8d62e85992136c5dd6d`

### `c:unauthenticated` (row `ad4aa6b2628b`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/index.ts:16](https://github.com/Joooook/12306-mcp/blob/1b9084074a68633154b8d8d62e85992136c5dd6d/src/index.ts#L16): `import { serveStdio } from '@modelcontextprotocol/server/stdio';` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:1826](https://github.com/Joooook/12306-mcp/blob/1b9084074a68633154b8d8d62e85992136c5dd6d/src/index.ts#L1826): `serveStdio(() => createRegisteredServer());` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:17](https://github.com/Joooook/12306-mcp/blob/1b9084074a68633154b8d8d62e85992136c5dd6d/src/index.ts#L17): `import { SSEServerTransport } from '@modelcontextprotocol/server-legacy/sse';` | production_handler | transport:sse | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/index.ts:1654](https://github.com/Joooook/12306-mcp/blob/1b9084074a68633154b8d8d62e85992136c5dd6d/src/index.ts#L1654): `const SSE_PATH = '/sse';` | production_handler | transport:sse | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `fcd4c297d3a9`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## tavily-ai/tavily-mcp

stars 2,530 · transport stdio · commit `a65282ee41f1101f8a2b1a3d7548e151326c7106`

### `a:two_leg_ungated` (row `b1a87a3fc3c4`)

- strict legs U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| U | `tavily_crawl` | [src/index.ts:306](https://github.com/tavily-ai/tavily-mcp/blob/a65282ee41f1101f8a2b1a3d7548e151326c7106/src/index.ts#L306): `description: "The root URL to begin the crawl"` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `tavily_map` | [src/index.ts:380](https://github.com/tavily-ai/tavily-mcp/blob/a65282ee41f1101f8a2b1a3d7548e151326c7106/src/index.ts#L380): `description: "Max depth of the mapping. Defines how far from the base URL the crawler can explore",` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `tavily_feedback` | [src/index.ts:589](https://github.com/tavily-ai/tavily-mcp/blob/a65282ee41f1101f8a2b1a3d7548e151326c7106/src/index.ts#L589): `const crawlResponse = await this.crawl({` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `tavily_search` | [src/index.ts:170](https://github.com/tavily-ai/tavily-mcp/blob/a65282ee41f1101f8a2b1a3d7548e151326c7106/src/index.ts#L170): `description: "Search the web for current information on any topic. Use for news, facts, or data beyond your kn` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `tavily_feedback` | [src/index.ts:443](https://github.com/tavily-ai/tavily-mcp/blob/a65282ee41f1101f8a2b1a3d7548e151326c7106/src/index.ts#L443): `description: "Submit feedback for a search request or session via POST /feedback. Maximize useful signal whene` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `b:static_credential_no_short_lived` (row `ca483499eda8`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/index.ts:17](https://github.com/tavily-ai/tavily-mcp/blob/a65282ee41f1101f8a2b1a3d7548e151326c7106/src/index.ts#L17): `const API_KEY = process.env.TAVILY_API_KEY;` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `add56ad59e5d`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## 6551Team/opennews-mcp

stars 2,451 · transport stdio · commit `e329f36187e4a51a0878823e4fdd4d8f42134e80`

### `a:two_leg_ungated` (row `a5985da4a616`)

- strict legs P+U, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `get_news_sources` | [src/opennews_mcp/tools/discovery.py:11](https://github.com/6551Team/opennews-mcp/blob/e329f36187e4a51a0878823e4fdd4d8f42134e80/src/opennews_mcp/tools/discovery.py#L11): `"""Get all available market news source categories and their metadata.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_strategy_hits` | [src/opennews_mcp/tools/strategy.py:45](https://github.com/6551Team/opennews-mcp/blob/e329f36187e4a51a0878823e4fdd4d8f42134e80/src/opennews_mcp/tools/strategy.py#L45): `"""Get triggered event history for a strategy ID.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_news_sources` | [src/opennews_mcp/tools/discovery.py:11](https://github.com/6551Team/opennews-mcp/blob/e329f36187e4a51a0878823e4fdd4d8f42134e80/src/opennews_mcp/tools/discovery.py#L11): `"""Get all available market news source categories and their metadata.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `list_news_types` | [src/opennews_mcp/tools/discovery.py:80](https://github.com/6551Team/opennews-mcp/blob/e329f36187e4a51a0878823e4fdd4d8f42134e80/src/opennews_mcp/tools/discovery.py#L80): `"""List all available market news type codes for filtering.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_news_categories` | [src/opennews_mcp/tools/free.py:14](https://github.com/6551Team/opennews-mcp/blob/e329f36187e4a51a0878823e4fdd4d8f42134e80/src/opennews_mcp/tools/free.py#L14): `"""Get all available free market news categories and subcategories.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_hot_news` | [src/opennews_mcp/tools/free.py:35](https://github.com/6551Team/opennews-mcp/blob/e329f36187e4a51a0878823e4fdd4d8f42134e80/src/opennews_mcp/tools/free.py#L35): `"""Get hot market news and tweets by category.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `b:static_credential_no_short_lived` (row `0f36400739e3`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/opennews_mcp/config.py:25](https://github.com/6551Team/opennews-mcp/blob/e329f36187e4a51a0878823e4fdd4d8f42134e80/src/opennews_mcp/config.py#L25): `API_TOKEN    = os.environ.get("OPENNEWS_TOKEN")    or _cfg.get("api_token", "")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `9e0f6266a740`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## AminForou/mcp-gsc

stars 2,423 · transport both · commit `c14acf58e8e6cf7b825995ede92f95533864e50c`

### `c:unauthenticated` (row `05aaf4562ee3`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [gsc_server.py:2930](https://github.com/AminForou/mcp-gsc/blob/c14acf58e8e6cf7b825995ede92f95533864e50c/gsc_server.py#L2930): `transport = os.environ.get("MCP_TRANSPORT", "stdio").lower()` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [gsc_server.py:2937](https://github.com/AminForou/mcp-gsc/blob/c14acf58e8e6cf7b825995ede92f95533864e50c/gsc_server.py#L2937): `if transport == "stdio":` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [gsc_server.py:2938](https://github.com/AminForou/mcp-gsc/blob/c14acf58e8e6cf7b825995ede92f95533864e50c/gsc_server.py#L2938): `mcp.run(transport="stdio")` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [gsc_server.py:2964](https://github.com/AminForou/mcp-gsc/blob/c14acf58e8e6cf7b825995ede92f95533864e50c/gsc_server.py#L2964): `"Use 'stdio' (default) or 'sse'."` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `437abcf9f8af`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## financial-datasets/mcp-server

stars 2,340 · transport stdio · commit `08e7a3dbb949d3d99bbd6d6f3a22e5f02973ec58`

### `a:two_leg_ungated` (row `42ed9d733e77`)

- strict legs P+U, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `get_balance_sheets` | [server.py:81](https://github.com/financial-datasets/mcp-server/blob/08e7a3dbb949d3d99bbd6d6f3a22e5f02973ec58/server.py#L81): `"""Get balance sheets for a company.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_company_news` | [server.py:203](https://github.com/financial-datasets/mcp-server/blob/08e7a3dbb949d3d99bbd6d6f3a22e5f02973ec58/server.py#L203): `"""Get news for a company.` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `b:static_credential_no_short_lived` (row `8f2dab1a7d2f`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [server.py:31](https://github.com/financial-datasets/mcp-server/blob/08e7a3dbb949d3d99bbd6d6f3a22e5f02973ec58/server.py#L31): `if api_key := os.environ.get("FINANCIAL_DATASETS_API_KEY"):` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `4eceac45f084`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## jamubc/gemini-mcp-tool

stars 2,335 · transport stdio · commit `588e73dfff07c29f5eeec988e886b46cc8cd6330`

### `e:no_policy_hook` (row `e7c703c8ef2c`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## containers/kubernetes-mcp-server

stars 2,328 · transport both · commit `5a082f619c1a5a5beb60ee90cadd721ec2bb5185`

### `c:all_or_nothing` (row `7f2b9a945f1a`)

- remote transport both; auth=True aud=True exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [pkg/http/authorization.go:79](https://github.com/containers/kubernetes-mcp-server/blob/5a082f619c1a5a5beb60ee90cadd721ec2bb5185/pkg/http/authorization.go#L79): `authHeader := r.Header.Get("Authorization")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [pkg/http/authorization.go:224](https://github.com/containers/kubernetes-mcp-server/blob/5a082f619c1a5a5beb60ee90cadd721ec2bb5185/pkg/http/authorization.go#L224): `tkn, err := jwt.ParseSigned(token, allSignatureAlgorithms)` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `5a45771ff0a6`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## ffroliva/gflow-cli

stars 2,324 · transport both · commit `18d31daa3e833d06f62da235c986c7d23006abc5`

### `a:trifecta_ungated` (row `b1622f8e5828`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `gflow_voice_tts` | [src/gflow_cli/mcp/audio_tools.py:65](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/mcp/audio_tools.py#L65): `@server.tool(name="gflow_voice_tts", description=_DESCRIPTION)` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `gflow_check_media` | [src/gflow_cli/mcp/media_check_tools.py:14](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/mcp/media_check_tools.py#L14): `description=(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `gflow_list_tools` | [src/gflow_cli/mcp/tools.py:1332](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/mcp/tools.py#L1332): `description=(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `gflow_get_credits` | [src/gflow_cli/mcp/tools.py:1393](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/mcp/tools.py#L1393): `description=(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `gflow_image_usage` | [src/gflow_cli/mcp/image_usage_tools.py:15](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/mcp/image_usage_tools.py#L15): `description=(` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `gflow_video_assemble` | [src/gflow_cli/mcp/video_assembly.py:76](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/mcp/video_assembly.py#L76): `output.parent.mkdir(parents=True, exist_ok=True)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `gflow_character_create` | [src/gflow_cli/mcp/character_tools.py:107](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/mcp/character_tools.py#L107): `description=(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `gflow_media_trash` | [src/gflow_cli/mcp/media_trash_tools.py:15](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/mcp/media_trash_tools.py#L15): `description=(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `gflow_movie_run` | [src/gflow_cli/mcp/movie_tools.py:174](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/mcp/movie_tools.py#L174): `@server.tool(name="gflow_movie_run", description=_DESCRIPTION)` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `cc6f14a3fad2`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/gflow_cli/api/transports/experimental/bearer.py:259](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/api/transports/experimental/bearer.py#L259): `auth: str = req.headers.get("authorization", "")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/gflow_cli/services/transcribers/openai_compatible.py:29](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/services/transcribers/openai_compatible.py#L29): `headers["Authorization"] = f"Bearer {self.api_key}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/gflow_cli/tools/expander.py:233](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/tools/expander.py#L233): `headers["Authorization"] = f"Bearer {api_key}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `233e05d87567`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/gflow_cli/api/transports/experimental/bearer.py:259](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/api/transports/experimental/bearer.py#L259): `auth: str = req.headers.get("authorization", "")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/gflow_cli/services/transcribers/openai_compatible.py:29](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/services/transcribers/openai_compatible.py#L29): `headers["Authorization"] = f"Bearer {self.api_key}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/gflow_cli/tools/expander.py:233](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/tools/expander.py#L233): `headers["Authorization"] = f"Bearer {api_key}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `f41989fe86e6`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/gflow_cli/api/transports/experimental/bearer.py:259](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/api/transports/experimental/bearer.py#L259): `auth: str = req.headers.get("authorization", "")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/gflow_cli/services/transcribers/openai_compatible.py:29](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/services/transcribers/openai_compatible.py#L29): `headers["Authorization"] = f"Bearer {self.api_key}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/gflow_cli/tools/expander.py:233](https://github.com/ffroliva/gflow-cli/blob/18d31daa3e833d06f62da235c986c7d23006abc5/src/gflow_cli/tools/expander.py#L233): `headers["Authorization"] = f"Bearer {api_key}"` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `5e182ba9cb3f`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## coleam00/mcp-crawl4ai-rag

stars 2,271 · transport both · commit `a1c16f675fe0ab1b0026f4ea1103cb205080792e`

### `a:two_leg_ungated` (row `b3a04441839a`)

- strict legs P+U, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `get_available_sources` | [src/crawl4ai_mcp.py:726](https://github.com/coleam00/mcp-crawl4ai-rag/blob/a1c16f675fe0ab1b0026f4ea1103cb205080792e/src/crawl4ai_mcp.py#L726): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `query_knowledge_graph` | [src/crawl4ai_mcp.py:1169](https://github.com/coleam00/mcp-crawl4ai-rag/blob/a1c16f675fe0ab1b0026f4ea1103cb205080792e/src/crawl4ai_mcp.py#L1169): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `crawl_single_page` | [src/crawl4ai_mcp.py:389](https://github.com/coleam00/mcp-crawl4ai-rag/blob/a1c16f675fe0ab1b0026f4ea1103cb205080792e/src/crawl4ai_mcp.py#L389): `async def crawl_single_page(ctx: Context, url: str) -> str:` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `smart_crawl_url` | [src/crawl4ai_mcp.py:531](https://github.com/coleam00/mcp-crawl4ai-rag/blob/a1c16f675fe0ab1b0026f4ea1103cb205080792e/src/crawl4ai_mcp.py#L531): `Intelligently crawl a URL based on its type and store content in Supabase.` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `get_available_sources` | [src/crawl4ai_mcp.py:729](https://github.com/coleam00/mcp-crawl4ai-rag/blob/a1c16f675fe0ab1b0026f4ea1103cb205080792e/src/crawl4ai_mcp.py#L729): `This tool returns a list of all unique sources (domains) that have been crawled and stored` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `perform_rag_query` | [src/crawl4ai_mcp.py:817](https://github.com/coleam00/mcp-crawl4ai-rag/blob/a1c16f675fe0ab1b0026f4ea1103cb205080792e/src/crawl4ai_mcp.py#L817): `keyword_query = supabase_client.from_('crawled_pages')\` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |

### `b:static_credential_no_short_lived` (row `6033f1c67d60`)

- 2 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [knowledge_graphs/ai_hallucination_detector.py:293](https://github.com/coleam00/mcp-crawl4ai-rag/blob/a1c16f675fe0ab1b0026f4ea1103cb205080792e/knowledge_graphs/ai_hallucination_detector.py#L293): `neo4j_password = args.neo4j_password or os.environ.get('NEO4J_PASSWORD', 'password')` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/utils.py:15](https://github.com/coleam00/mcp-crawl4ai-rag/blob/a1c16f675fe0ab1b0026f4ea1103cb205080792e/src/utils.py#L15): `openai.api_key = os.getenv("OPENAI_API_KEY")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:unauthenticated` (row `71e1280e4066`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/crawl4ai_mcp.py:1851](https://github.com/coleam00/mcp-crawl4ai-rag/blob/a1c16f675fe0ab1b0026f4ea1103cb205080792e/src/crawl4ai_mcp.py#L1851): `await mcp.run_stdio_async()` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/crawl4ai_mcp.py:1848](https://github.com/coleam00/mcp-crawl4ai-rag/blob/a1c16f675fe0ab1b0026f4ea1103cb205080792e/src/crawl4ai_mcp.py#L1848): `await mcp.run_sse_async()` | production_handler | transport:sse | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `43962842db80`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## chigwell/telegram-mcp

stars 2,252 · transport both · commit `36a598f5abd11036e186bf04ba63a2981d9874d1`

### `a:trifecta_ungated` (row `1d8ad2223384`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `list_accounts` | [telegram_mcp/tools/accounts.py:8](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/accounts.py#L8): `"""List all configured Telegram accounts with profile info.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_chats` | [telegram_mcp/tools/chats.py:236](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/chats.py#L236): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `mark_topic_as_read` | [telegram_mcp/tools/chats.py:473](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/chats.py#L473): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `list_chats` | [telegram_mcp/tools/chats.py:896](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/chats.py#L896): `"""` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_chats` | [telegram_mcp/tools/chats.py:236](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/chats.py#L236): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `mark_topic_as_read` | [telegram_mcp/tools/chats.py:473](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/chats.py#L473): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `list_chats` | [telegram_mcp/tools/chats.py:896](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/chats.py#L896): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_chat` | [telegram_mcp/tools/chats.py:1060](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/chats.py#L1060): `"""` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `preview_custom_emoji` | [telegram_mcp/tools/custom_emoji.py:320](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/custom_emoji.py#L320): `kept_path.parent.mkdir(parents=True, exist_ok=True)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `open_photo` | [telegram_mcp/tools/media.py:1310](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/media.py#L1310): `kept_path.write_bytes(photo_bytes)` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `enable_forum_topics` | [telegram_mcp/tools/chats.py:575](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/chats.py#L575): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_forum_topic` | [telegram_mcp/tools/chats.py:623](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/chats.py#L623): `"""` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `84f47ecc886c`)

- remote transport both; auth=True aud=False exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [telegram_mcp/tools/media_stream.py:266](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/media_stream.py#L266): `auth = request.headers.get("authorization", "")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [telegram_mcp/transport/auth.py:8](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/transport/auth.py#L8): `BearerAuthBackend,` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [telegram_mcp/transport/auth.py:16](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/transport/auth.py#L16): `class StaticTokenVerifier:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [telegram_mcp/transport/auth.py:27](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/transport/auth.py#L27): `async def verify_token(self, token):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `7771a512efdb`)

- remote transport both; auth=True aud=False exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [telegram_mcp/tools/media_stream.py:266](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/tools/media_stream.py#L266): `auth = request.headers.get("authorization", "")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [telegram_mcp/transport/auth.py:8](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/transport/auth.py#L8): `BearerAuthBackend,` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [telegram_mcp/transport/auth.py:16](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/transport/auth.py#L16): `class StaticTokenVerifier:` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [telegram_mcp/transport/auth.py:27](https://github.com/chigwell/telegram-mcp/blob/36a598f5abd11036e186bf04ba63a2981d9874d1/telegram_mcp/transport/auth.py#L27): `async def verify_token(self, token):` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `4f119b6b527d`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## joshuayoes/ios-simulator-mcp

stars 2,247 · transport stdio · commit `3a7d1546c1efa0228e1f4417dbfb610779b42002`

### `a:trifecta_ungated` (row `7b58653bdbdf`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `ui_tap` | [src/index.ts:448](https://github.com/joshuayoes/ios-simulator-mcp/blob/3a7d1546c1efa0228e1f4417dbfb610779b42002/src/index.ts#L448): `const PASTE_SYMBOL_IDS = ["document.on.clipboard", "doc.on.clipboard"];` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `ui_view` | [src/index.ts:1281](https://github.com/joshuayoes/ios-simulator-mcp/blob/3a7d1546c1efa0228e1f4417dbfb610779b42002/src/index.ts#L1281): `"Get the image content of a compressed screenshot of the current simulator view",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `screenshot` | [src/index.ts:1442](https://github.com/joshuayoes/ios-simulator-mcp/blob/3a7d1546c1efa0228e1f4417dbfb610779b42002/src/index.ts#L1442): `"screenshot",` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| U | `open_url` | [src/index.ts:1945](https://github.com/joshuayoes/ios-simulator-mcp/blob/3a7d1546c1efa0228e1f4417dbfb610779b42002/src/index.ts#L1945): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `ui_tap` | [src/index.ts:550](https://github.com/joshuayoes/ios-simulator-mcp/blob/3a7d1546c1efa0228e1f4417dbfb610779b42002/src/index.ts#L550): `const presses = Array<string>(deletes).fill(HID_KEYCODE_DELETE);` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `ui_view` | [src/index.ts:1376](https://github.com/joshuayoes/ios-simulator-mcp/blob/3a7d1546c1efa0228e1f4417dbfb610779b42002/src/index.ts#L1376): `fs.unlinkSync(rawPng);` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `record_video` | [src/index.ts:1594](https://github.com/joshuayoes/ios-simulator-mcp/blob/3a7d1546c1efa0228e1f4417dbfb610779b42002/src/index.ts#L1594): `const recordingProcess = spawn("xcrun", [` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `list_apps` | [src/index.ts:2096](https://github.com/joshuayoes/ios-simulator-mcp/blob/3a7d1546c1efa0228e1f4417dbfb610779b42002/src/index.ts#L2096): `fs.rmSync(TMP_ROOT_DIR, { recursive: true, force: true });` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `e:no_policy_hook` (row `919436337829`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## benborla/mcp-server-mysql

stars 2,244 · transport both · commit `b9c714e182422b9f18437242b80cf003adf1c7ea`

### `b:static_credential_no_short_lived` (row `9efe672de203`)

- 3 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [test-db.js:12](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/test-db.js#L12): `password: process.env.MYSQL_PASSWORD \|\| '',` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/config/index.ts:59](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/config/index.ts#L59): `const connectionStringConfig = process.env.MYSQL_CONNECTION_STRING` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/config/index.ts:192](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/config/index.ts#L192): `export const REMOTE_SECRET_KEY = process.env.REMOTE_SECRET_KEY \|\| "";` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:all_or_nothing` (row `d460e7905451`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/db/index.ts:242](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/db/index.ts#L242): `let introspectionFilterKind: FilterableIntrospectionKind \| null = null;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/db/index.ts:258](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/db/index.ts#L258): `'Refusing introspection query (${intro.kind}) while PII redaction is enabled.',` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/db/index.ts:265](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/db/index.ts#L265): `'Error: SQL introspection (${intro.kind}) is not permitted while PII redaction is enabled. ' +` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/db/index.ts:277](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/db/index.ts#L277): `introspectionFilterKind = filterable;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `5526508dd6a1`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/db/index.ts:242](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/db/index.ts#L242): `let introspectionFilterKind: FilterableIntrospectionKind \| null = null;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/db/index.ts:258](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/db/index.ts#L258): `'Refusing introspection query (${intro.kind}) while PII redaction is enabled.',` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/db/index.ts:265](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/db/index.ts#L265): `'Error: SQL introspection (${intro.kind}) is not permitted while PII redaction is enabled. ' +` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/db/index.ts:277](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/db/index.ts#L277): `introspectionFilterKind = filterable;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `27888fb43db3`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/db/index.ts:242](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/db/index.ts#L242): `let introspectionFilterKind: FilterableIntrospectionKind \| null = null;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/db/index.ts:258](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/db/index.ts#L258): `'Refusing introspection query (${intro.kind}) while PII redaction is enabled.',` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/db/index.ts:265](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/db/index.ts#L265): `'Error: SQL introspection (${intro.kind}) is not permitted while PII redaction is enabled. ' +` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/db/index.ts:277](https://github.com/benborla/mcp-server-mysql/blob/b9c714e182422b9f18437242b80cf003adf1c7ea/src/db/index.ts#L277): `introspectionFilterKind = filterable;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `f48adfcb4635`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## Get-Concord-AI/concord-mcp

stars 2,229 · transport stdio · commit `c2bc8e3c5874fc57a546f374a338eba109119445`

### `a:trifecta_ungated` (row `4486925a943f`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `inspect_work` | [src/tools/workflow.ts:661](https://github.com/Get-Concord-AI/concord-mcp/blob/c2bc8e3c5874fc57a546f374a338eba109119445/src/tools/workflow.ts#L661): `description:` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `inspect_work` | [src/tools/workflow.ts:661](https://github.com/Get-Concord-AI/concord-mcp/blob/c2bc8e3c5874fc57a546f374a338eba109119445/src/tools/workflow.ts#L661): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `transfer_work` | [src/tools/workflow.ts:837](https://github.com/Get-Concord-AI/concord-mcp/blob/c2bc8e3c5874fc57a546f374a338eba109119445/src/tools/workflow.ts#L837): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `e:no_policy_hook` (row `8cede6de1745`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## doobidoo/mcp-memory-service

stars 2,214 · transport both · commit `6a4517c2f64f014078aa23dd2f08a0a2257d5f94`

### `a:two_leg_ungated` (row `b1e608f8c00e`)

- strict legs P+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `retrieve_memory` | [src/mcp_memory_service/mcp_server.py:579](https://github.com/doobidoo/mcp-memory-service/blob/6a4517c2f64f014078aa23dd2f08a0a2257d5f94/src/mcp_memory_service/mcp_server.py#L579): `"""Search stored memories using semantic similarity - finds conceptually related content even if exact words d` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `search_by_tag` | [src/mcp_memory_service/mcp_server.py:645](https://github.com/doobidoo/mcp-memory-service/blob/6a4517c2f64f014078aa23dd2f08a0a2257d5f94/src/mcp_memory_service/mcp_server.py#L645): `"""Search memories by exact tag matching - retrieves all memories categorized with specific tags (OR logic by ` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `check_database_health` | [src/mcp_memory_service/mcp_server.py:760](https://github.com/doobidoo/mcp-memory-service/blob/6a4517c2f64f014078aa23dd2f08a0a2257d5f94/src/mcp_memory_service/mcp_server.py#L760): `"""Check database health, storage backend status, and retrieve comprehensive memory service statistics.` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `list_memories` | [src/mcp_memory_service/mcp_server.py:818](https://github.com/doobidoo/mcp-memory-service/blob/6a4517c2f64f014078aa23dd2f08a0a2257d5f94/src/mcp_memory_service/mcp_server.py#L818): `"""List stored memories with pagination and optional filtering - browse all memories in pages rather than sear` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `store_memory` | [src/mcp_memory_service/mcp_server.py:468](https://github.com/doobidoo/mcp-memory-service/blob/6a4517c2f64f014078aa23dd2f08a0a2257d5f94/src/mcp_memory_service/mcp_server.py#L468): `"""Store new information in persistent memory with semantic search capabilities and optional categorization.` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `delete_memory` | [src/mcp_memory_service/mcp_server.py:708](https://github.com/doobidoo/mcp-memory-service/blob/6a4517c2f64f014078aa23dd2f08a0a2257d5f94/src/mcp_memory_service/mcp_server.py#L708): `"""Delete a specific memory by its unique content hash identifier - permanent removal of a single memory entry` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `d:broad_oauth_scopes` (row `dd43580d00c9`)

- 1 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [AGENTS.md:69](https://github.com/doobidoo/mcp-memory-service/blob/6a4517c2f64f014078aa23dd2f08a0a2257d5f94/AGENTS.md#L69): `- **MUST analyze graph changes before committing.** Use 'detect_changes({scope: "all"})' (MCP) or 'node .gitne` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |

### `e:no_policy_hook` (row `711ab008c873`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## vmoranv/jshookmcp

stars 2,169 · transport both · commit `a6076244fe47dde5451e412b300601458b666e37`

### `a:trifecta_ungated` (row `312f214cf085`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `adb_screenshot` | [src/server/domains/adb-bridge/definitions.ts:123](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/adb-bridge/definitions.ts#L123): `tool('adb_screenshot', (t) =>` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `page_screenshot` | [src/server/domains/browser/definitions.tools.page-core.ts:158](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/browser/definitions.tools.page-core.ts#L158): `tool('page_screenshot', (t) =>` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `page_set_viewport` | [src/server/domains/browser/definitions.tools.page-system.ts:99](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/browser/definitions.tools.page-system.ts#L99): `'Set the browser viewport dimensions — the visible page area that screenshots capture. ' +` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `browser_trace_start` | [src/server/domains/browser/definitions.tools.performance.ts:115](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/browser/definitions.tools.performance.ts#L115): `.boolean('screenshots', 'Capture screenshots during tracing', { default: false })` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| U | `nemu_disassemble` | [src/server/domains/native-emulator/definitions.ts:465](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/native-emulator/definitions.ts#L465): `'Disassemble a supplied opcode or emulator memory. Two modes: (1) single-instruction — pass 'opcode' (a number` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `collect_code` | [src/server/domains/analysis/definitions.ts:49](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/analysis/definitions.ts#L49): `tool('collect_code', (t) =>` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `page_navigate` | [src/server/domains/browser/definitions.tools.page-core.ts:7](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/browser/definitions.tools.page-core.ts#L7): `tool('page_navigate', (t) =>` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `get_script_source` | [src/server/domains/browser/definitions.tools.page-core.ts:195](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/browser/definitions.tools.page-core.ts#L195): `tool('get_script_source', (t) =>` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `deactivate_tools` | [src/server/MCPServer.search.ts:244](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/MCPServer.search.ts#L244): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `call_tool` | [src/server/MCPServer.search.ts:301](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/MCPServer.search.ts#L301): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `adb_shell` | [src/server/domains/adb-bridge/definitions.ts:9](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/adb-bridge/definitions.ts#L9): `tool('adb_shell', (t) =>` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `adb_install` | [src/server/domains/adb-bridge/definitions.ts:24](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/adb-bridge/definitions.ts#L24): `tool('adb_install', (t) =>` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `6044d4901c47`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/native/RemoteProxy.ts:173](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/native/RemoteProxy.ts#L173): `headers['Authorization'] = 'Bearer ${this.config.authToken}';` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/domains/browser/handlers/framework-state.template.ts:287](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/browser/handlers/framework-state.template.ts#L287): `_note: 'State extracted via dynamic introspection (no devtools)',` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/domains/canvas/definitions.ts:140](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/canvas/definitions.ts#L140): `'Uses engine introspection where available (Three.js renderer.info.programs, BABYLON.Effect.ShadersStore, Laya` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/domains/canvas/manifest.ts:110](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/canvas/manifest.ts#L110): `hint: 'Canvas/Skia reverse: fingerprint engine → dump scene tree → pick object at point → trace click; or dete` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `fcc53b27ee7b`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/native/RemoteProxy.ts:173](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/native/RemoteProxy.ts#L173): `headers['Authorization'] = 'Bearer ${this.config.authToken}';` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/domains/browser/handlers/framework-state.template.ts:287](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/browser/handlers/framework-state.template.ts#L287): `_note: 'State extracted via dynamic introspection (no devtools)',` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/domains/canvas/definitions.ts:140](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/canvas/definitions.ts#L140): `'Uses engine introspection where available (Three.js renderer.info.programs, BABYLON.Effect.ShadersStore, Laya` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/domains/canvas/manifest.ts:110](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/canvas/manifest.ts#L110): `hint: 'Canvas/Skia reverse: fingerprint engine → dump scene tree → pick object at point → trace click; or dete` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `a013cf6c03a2`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/native/RemoteProxy.ts:173](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/native/RemoteProxy.ts#L173): `headers['Authorization'] = 'Bearer ${this.config.authToken}';` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/domains/browser/handlers/framework-state.template.ts:287](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/browser/handlers/framework-state.template.ts#L287): `_note: 'State extracted via dynamic introspection (no devtools)',` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/domains/canvas/definitions.ts:140](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/canvas/definitions.ts#L140): `'Uses engine introspection where available (Three.js renderer.info.programs, BABYLON.Effect.ShadersStore, Laya` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/server/domains/canvas/manifest.ts:110](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/canvas/manifest.ts#L110): `hint: 'Canvas/Skia reverse: fingerprint engine → dump scene tree → pick object at point → trace click; or dete` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:unrestricted_shell` (row `202e517d066d`)

- 7 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `adb_shell` | [src/server/domains/adb-bridge/definitions.ts:9](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/adb-bridge/definitions.ts#L9): `tool('adb_shell', (t) =>` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |
|  | `js_symbolic_execute` | [src/server/domains/analysis/definitions.ts:289](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/analysis/definitions.ts#L289): `tool('js_symbolic_execute', (t) =>` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |
|  | `js_symbolic_execute_jsvmp` | [src/server/domains/analysis/definitions.ts:308](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/analysis/definitions.ts#L308): `tool('js_symbolic_execute_jsvmp', (t) =>` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |
|  | `frida_run_script` | [src/server/domains/binary-instrument/definitions.ts:95](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/binary-instrument/definitions.ts#L95): `tool('frida_run_script', (t) =>` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |
|  | `ai_hook` | [src/server/domains/instrumentation/hooks/definitions.ts:28](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/instrumentation/hooks/definitions.ts#L28): `'Auto-unhook guard (action=inject only): JS expression compiled in-page as new Function("value", src); truthy ` | production_handler | shell / code execution | likely_tp: code match inside the tool's own handler region | pending |
|  | `execute_sandbox_script` | [src/server/domains/maintenance/definitions.ts:80](https://github.com/vmoranv/jshookmcp/blob/a6076244fe47dde5451e412b300601458b666e37/src/server/domains/maintenance/definitions.ts#L80): `tool('execute_sandbox_script', (t) =>` | production_handler | command-execution tool (by name; handler outside the registration) | needs_review: execution capability inferred from the tool name; read the handler | pending |

### `e:no_policy_hook` (row `68aa6eba279c`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## zereight/gitlab-mcp

stars 2,160 · transport both · commit `3c4fe13f930b592a138a6ad3c9e6c40a4766ace0`

### `c:all_or_nothing` (row `3b04e66e9d68`)

- remote transport both; auth=True aud=False exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [oauth-proxy.ts:916](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/oauth-proxy.ts#L916): `async verifyAccessToken(token: string): Promise<AuthInfo> {` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [oauth-proxy.ts:1189](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/oauth-proxy.ts#L1189): `export function createGitLabOAuthProvider(` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [downloads/proxy.ts:187](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/downloads/proxy.ts#L187): `const authHeader = req.headers["authorization"] as string \| undefined;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [downloads/proxy.ts:196](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/downloads/proxy.ts#L196): `headers["Authorization"] = authHeader;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `e6e3acf45b94`)

- remote transport both; auth=True aud=False exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [oauth-proxy.ts:916](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/oauth-proxy.ts#L916): `async verifyAccessToken(token: string): Promise<AuthInfo> {` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [oauth-proxy.ts:1189](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/oauth-proxy.ts#L1189): `export function createGitLabOAuthProvider(` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [downloads/proxy.ts:187](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/downloads/proxy.ts#L187): `const authHeader = req.headers["authorization"] as string \| undefined;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [downloads/proxy.ts:196](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/downloads/proxy.ts#L196): `headers["Authorization"] = authHeader;` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:broad_oauth_scopes` (row `090271cee3ed`)

- 9 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [README.md:872](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/README.md#L872): `71. 'list_issues' - List issues (default: created by current user; use scope='all' for all)` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [docs/tools/core.md:320](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/docs/tools/core.md#L320): `List issues (default: created by current user; use scope='all' for all). Use this for issue management. Option` | non_production:docs | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [docs/tools/index.md:78](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/docs/tools/index.md#L78): `\| ['list_issues'](core.md#list_issues) \| List issues (default: created by current user; use scope='all' for al` | non_production:docs | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [docs/tools/index.md:249](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/docs/tools/index.md#L249): `\| ['list_issues'](issues.md#list_issues) \| List issues (default: created by current user; use scope='all' for ` | non_production:docs | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [docs/tools/issues.md:65](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/docs/tools/issues.md#L65): `List issues (default: created by current user; use scope='all' for all). Use this for issue management. Option` | non_production:docs | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [skills/gitlab-mcp/SKILL.md:146](https://github.com/zereight/gitlab-mcp/blob/3c4fe13f930b592a138a6ad3c9e6c40a4766ace0/skills/gitlab-mcp/SKILL.md#L146): `- **list_issues**: default scope = created by current user. Use 'scope: "all"' for all issues` | production_handler | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |

### `e:no_policy_hook` (row `6f24e71d4da3`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## cjo4m06/mcp-shrimp-task-manager

stars 2,157 · transport stdio · commit `8a3be6bced310c7b660e5cfc3f42e4e5e45f2f61`

### `b:static_credential_no_short_lived` (row `62be98bb1112`)

- 1 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [tools/task-viewer/server.js:1509](https://github.com/cjo4m06/mcp-shrimp-task-manager/blob/8a3be6bced310c7b660e5cfc3f42e4e5e45f2f61/tools/task-viewer/server.js#L1509): `let openAIKey = process.env.OPENAI_API_KEY \|\| process.env.OPEN_AI_KEY_SHRIMP_TASK_VIEWER;` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `f22564a0fa24`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## microsoft/azure-devops-mcp

stars 2,116 · transport stdio · commit `45f8995bf34fd41fa67cb128ba0ebf4d37d6732d`

### `a:trifecta_ungated` (row `03912c966f5b`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `wit_work_item_attachment` | [src/tools/work-items.ts:548](https://github.com/microsoft/azure-devops-mcp/blob/45f8995bf34fd41fa67cb128ba0ebf4d37d6732d/src/tools/work-items.ts#L548): `"Download a work item attachment by its ID. By default returns the content as a base64-encoded resource. If sa` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `wit_work_item_attachment_upload` | [src/tools/work-items.ts:669](https://github.com/microsoft/azure-devops-mcp/blob/45f8995bf34fd41fa67cb128ba0ebf4d37d6732d/src/tools/work-items.ts#L669): `fileName: z.string().describe("The name of the file to upload, e.g. 'screenshot.png'."),` | production_handler | code: local file / database / session read | likely_tp: code match inside the tool's own handler region | pending |
| P | `core_get_identity_ids` | [src/tools/core.ts:109](https://github.com/microsoft/azure-devops-mcp/blob/45f8995bf34fd41fa67cb128ba0ebf4d37d6732d/src/tools/core.ts#L109): `searchFilter: z.string().describe("Search filter (unique name, display name, email) to retrieve identity IDs f` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `pipelines_build_log` | [src/tools/pipelines.ts:279](https://github.com/microsoft/azure-devops-mcp/blob/45f8995bf34fd41fa67cb128ba0ebf4d37d6732d/src/tools/pipelines.ts#L279): `action: z.enum(["list", "get_content"]).describe("The action to perform. Options: list (list available logs fo` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `pipelines_artifact` | [src/tools/pipelines.ts:521](https://github.com/microsoft/azure-devops-mcp/blob/45f8995bf34fd41fa67cb128ba0ebf4d37d6732d/src/tools/pipelines.ts#L521): `const response = await fetch(artifact.resource.downloadUrl, {` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `repo_search_commits` | [src/tools/repositories.ts:912](https://github.com/microsoft/azure-devops-mcp/blob/45f8995bf34fd41fa67cb128ba0ebf4d37d6732d/src/tools/repositories.ts#L912): `const response = await fetch(url, {` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `search_code` | [src/tools/search.ts:58](https://github.com/microsoft/azure-devops-mcp/blob/45f8995bf34fd41fa67cb128ba0ebf4d37d6732d/src/tools/search.ts#L58): `const response = await fetch(url, {` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| U | `search_wiki` | [src/tools/search.ts:113](https://github.com/microsoft/azure-devops-mcp/blob/45f8995bf34fd41fa67cb128ba0ebf4d37d6732d/src/tools/search.ts#L113): `const response = await fetch(url, {` | production_handler | code: HTTP fetch of a caller-supplied URL | likely_tp: code match inside the tool's own handler region | pending |
| E | `pipelines_artifact` | [src/tools/pipelines.ts:531](https://github.com/microsoft/azure-devops-mcp/blob/45f8995bf34fd41fa67cb128ba0ebf4d37d6732d/src/tools/pipelines.ts#L531): `mkdirSync(fullDestinationPath, { recursive: true });` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `repo_search_commits` | [src/tools/repositories.ts:913](https://github.com/microsoft/azure-devops-mcp/blob/45f8995bf34fd41fa67cb128ba0ebf4d37d6732d/src/tools/repositories.ts#L913): `method: "POST",` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `search_code` | [src/tools/search.ts:59](https://github.com/microsoft/azure-devops-mcp/blob/45f8995bf34fd41fa67cb128ba0ebf4d37d6732d/src/tools/search.ts#L59): `method: "POST",` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |
| E | `search_wiki` | [src/tools/search.ts:114](https://github.com/microsoft/azure-devops-mcp/blob/45f8995bf34fd41fa67cb128ba0ebf4d37d6732d/src/tools/search.ts#L114): `method: "POST",` | production_handler | code: write / send / execute | likely_tp: code match inside the tool's own handler region | pending |

### `e:no_policy_hook` (row `a95ed672a044`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## MicrosoftDocs/mcp

stars 2,049 · transport unknown · commit `f0a9478a954c9b3a7c6525a5183466902ca60731`

### `e:no_policy_hook` (row `fc98947f3023`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## forloopcodes/contextplus

stars 1,988 · transport stdio · commit `1b59b37f313047bd99d95e50ad8e5f0e2e38467f`

### `a:trifecta_ungated` (row `c844457b2263`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `get_context_tree` | [src/index.ts:190](https://github.com/forloopcodes/contextplus/blob/1b59b37f313047bd99d95e50ad8e5f0e2e38467f/src/index.ts#L190): `server.tool(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `semantic_identifier_search` | [src/index.ts:215](https://github.com/forloopcodes/contextplus/blob/1b59b37f313047bd99d95e50ad8e5f0e2e38467f/src/index.ts#L215): `server.tool(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `get_file_skeleton` | [src/index.ts:243](https://github.com/forloopcodes/contextplus/blob/1b59b37f313047bd99d95e50ad8e5f0e2e38467f/src/index.ts#L243): `server.tool(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `semantic_code_search` | [src/index.ts:258](https://github.com/forloopcodes/contextplus/blob/1b59b37f313047bd99d95e50ad8e5f0e2e38467f/src/index.ts#L258): `server.tool(` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `run_static_analysis` | [src/index.ts:318](https://github.com/forloopcodes/contextplus/blob/1b59b37f313047bd99d95e50ad8e5f0e2e38467f/src/index.ts#L318): `server.tool(` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `run_static_analysis` | [src/index.ts:318](https://github.com/forloopcodes/contextplus/blob/1b59b37f313047bd99d95e50ad8e5f0e2e38467f/src/index.ts#L318): `server.tool(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `upsert_memory_node` | [src/index.ts:432](https://github.com/forloopcodes/contextplus/blob/1b59b37f313047bd99d95e50ad8e5f0e2e38467f/src/index.ts#L432): `server.tool(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `create_relation` | [src/index.ts:450](https://github.com/forloopcodes/contextplus/blob/1b59b37f313047bd99d95e50ad8e5f0e2e38467f/src/index.ts#L450): `server.tool(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `prune_stale_links` | [src/index.ts:488](https://github.com/forloopcodes/contextplus/blob/1b59b37f313047bd99d95e50ad8e5f0e2e38467f/src/index.ts#L488): `server.tool(` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `e:no_policy_hook` (row `3755c837b562`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## matlab/matlab-mcp-server

stars 1,976 · transport stdio · commit `2332b64f870c02f5a50827fcad393567c93d6a6f`

### `e:no_policy_hook` (row `ff7afc72ad2c`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## arabold/docs-mcp-server

stars 1,971 · transport both · commit `4d11c42ce33df52a6fced786be9f612e862a850d`

### `a:two_leg_ungated` (row `7f99a18dbf65`)

- strict legs U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): every leg has at least one hit not suspected FP; confirm one per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| U | `scrape_docs` | [src/mcp/mcpServer.ts:365](https://github.com/arabold/docs-mcp-server/blob/4d11c42ce33df52a6fced786be9f612e862a850d/src/mcp/mcpServer.ts#L365): `"scrape_docs",` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `refresh_version` | [src/mcp/mcpServer.ts:446](https://github.com/arabold/docs-mcp-server/blob/4d11c42ce33df52a6fced786be9f612e862a850d/src/mcp/mcpServer.ts#L446): `"Re-scrape a previously indexed library version, updating only changed pages.",` | production_handler | code: browser navigation / scraping | likely_tp: code match inside the tool's own handler region | pending |
| U | `read_page` | [src/mcp/mcpServer.ts:549](https://github.com/arabold/docs-mcp-server/blob/4d11c42ce33df52a6fced786be9f612e862a850d/src/mcp/mcpServer.ts#L549): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `fetch_url` | [src/mcp/mcpServer.ts:870](https://github.com/arabold/docs-mcp-server/blob/4d11c42ce33df52a6fced786be9f612e862a850d/src/mcp/mcpServer.ts#L870): `description:` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `cancel_job` | [src/mcp/mcpServer.ts:805](https://github.com/arabold/docs-mcp-server/blob/4d11c42ce33df52a6fced786be9f612e862a850d/src/mcp/mcpServer.ts#L805): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `remove_docs` | [src/mcp/mcpServer.ts:836](https://github.com/arabold/docs-mcp-server/blob/4d11c42ce33df52a6fced786be9f612e862a850d/src/mcp/mcpServer.ts#L836): `description:` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `c:all_or_nothing` (row `cd293dda3161`)

- remote transport both; auth=True aud=True exp=True scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/app/AppServer.ts:18](https://github.com/arabold/docs-mcp-server/blob/4d11c42ce33df52a6fced786be9f612e862a850d/src/app/AppServer.ts#L18): `import { JwtAccessTokenVerifier } from "../auth/JwtAccessTokenVerifier";` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/app/AppServer.ts:602](https://github.com/arabold/docs-mcp-server/blob/4d11c42ce33df52a6fced786be9f612e862a850d/src/app/AppServer.ts#L602): `const verifier = await JwtAccessTokenVerifier.create({` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/auth/JwtAccessTokenVerifier.ts:12](https://github.com/arabold/docs-mcp-server/blob/4d11c42ce33df52a6fced786be9f612e862a850d/src/auth/JwtAccessTokenVerifier.ts#L12): `type OAuthTokenVerifier,` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/auth/JwtAccessTokenVerifier.ts:19](https://github.com/arabold/docs-mcp-server/blob/4d11c42ce33df52a6fced786be9f612e862a850d/src/auth/JwtAccessTokenVerifier.ts#L19): `jwtVerify,` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `ac780854e5d8`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## googlecolab/colab-mcp

stars 1,948 · transport stdio · commit `b9ab3899e0f1fa493390b1fd6d54aa2e464ecdf1`

### `e:no_policy_hook` (row `b96aec65d1d5`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## korotovsky/slack-mcp-server

stars 1,931 · transport both · commit `b88c0de3f706f4f07337c9eda7133c736d1c9524`

### `a:trifecta_ungated` (row `40f0dce7be88`)

- strict legs P+U+E, 0 gated tools
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): legs rest on description/name evidence only; confirm one hit per leg
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
| P | `conversations_history` | [pkg/server/server.go:131](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/server.go#L131): `mcp.WithDescription("Get messages from the channel (or DM) by channel_id, the last row/column in the response ` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `conversations_replies` | [pkg/server/server.go:154](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/server.go#L154): `mcp.WithDescription("Get a thread of messages posted to a conversation by channelID and thread_ts, the last ro` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `attachment_get_data` | [pkg/server/server.go:244](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/server.go#L244): `mcp.WithDescription("Download an attachment's content by file ID. Returns file metadata and content (text file` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| P | `conversations_search_messages` | [pkg/server/server.go:255](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/server.go#L255): `mcp.WithDescription("Search messages in a public channel, private channel, or direct message (DM, or IM) conve` | production_handler | description: private data read | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `conversations_history` | [pkg/server/server.go:131](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/server.go#L131): `mcp.WithDescription("Get messages from the channel (or DM) by channel_id, the last row/column in the response ` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `conversations_replies` | [pkg/server/server.go:154](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/server.go#L154): `mcp.WithDescription("Get a thread of messages posted to a conversation by channelID and thread_ts, the last ro` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `conversations_search_messages` | [pkg/server/server.go:255](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/server.go#L255): `mcp.WithDescription("Search messages in a public channel, private channel, or direct message (DM, or IM) conve` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| U | `users_search` | [pkg/server/server.go:304](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/server.go#L304): `mcp.WithDescription("Search for users by name, email, display name, or Slack user ID. If a Slack user ID is pr` | production_handler | description: untrusted external input | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `conversations_add_message` | [pkg/server/server.go:181](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/server.go#L181): `mcp.WithDescription("Add a message to a public channel, private channel, or direct message (DM, or IM) convers` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `reactions_add` | [pkg/server/server.go:206](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/server.go#L206): `mcp.WithDescription("Add an emoji reaction to a message in a public channel, private channel, or direct messag` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `reactions_remove` | [pkg/server/server.go:225](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/server.go#L225): `mcp.WithDescription("Remove an emoji reaction from a message in a public channel, private channel, or direct m` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |
| E | `usergroups_create` | [pkg/server/server.go:478](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/server.go#L478): `mcp.WithDescription("Create a new user group (mention group) in the Slack workspace. After creation, use userg` | production_handler | description: egress / state mutation | needs_review: leg inferred from description prose: confirm the handler actually does this | pending |

### `b:static_credential_no_short_lived` (row `32286594d5fa`)

- 6 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [cmd/slack-mcp-server/main.go:180](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/cmd/slack-mcp-server/main.go#L180): `if os.Getenv("SLACK_MCP_XOXP_TOKEN") == "demo" \|\| (os.Getenv("SLACK_MCP_XOXC_TOKEN") == "demo" && os.Getenv("S` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [cmd/slack-mcp-server/main.go:180](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/cmd/slack-mcp-server/main.go#L180): `if os.Getenv("SLACK_MCP_XOXP_TOKEN") == "demo" \|\| (os.Getenv("SLACK_MCP_XOXC_TOKEN") == "demo" && os.Getenv("S` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [cmd/slack-mcp-server/main.go:180](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/cmd/slack-mcp-server/main.go#L180): `if os.Getenv("SLACK_MCP_XOXP_TOKEN") == "demo" \|\| (os.Getenv("SLACK_MCP_XOXC_TOKEN") == "demo" && os.Getenv("S` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [npm/slack-mcp-server/bin/index.js:28](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/npm/slack-mcp-server/bin/index.js#L28): `if (process.env.SLACK_MCP_XOXB_TOKEN === '${user_config.xoxb_token}') {` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [pkg/server/auth/sse_auth.go:27](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/auth/sse_auth.go#L27): `keyA := os.Getenv("SLACK_MCP_API_KEY")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [pkg/server/auth/sse_auth.go:29](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/auth/sse_auth.go#L29): `keyA = os.Getenv("SLACK_MCP_SSE_API_KEY")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:all_or_nothing` (row `327a6df27dcc`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [pkg/server/auth/sse_auth.go:75](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/auth/sse_auth.go#L75): `authHeader := r.Header.Get("Authorization")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_aud` (row `f5e94c0d790a`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [pkg/server/auth/sse_auth.go:75](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/auth/sse_auth.go#L75): `authHeader := r.Header.Get("Authorization")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `c:missing_exp` (row `b00b173b520a`)

- remote transport both; auth=True aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [pkg/server/auth/sse_auth.go:75](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/pkg/server/auth/sse_auth.go#L75): `authHeader := r.Header.Get("Authorization")` | production_handler | inbound auth middleware / token verification | needs_review: no automatic basis for a proposal | pending |

### `d:broad_oauth_scopes` (row `2402e2d6f57a`)

- 8 unmitigated hit(s)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm the primitive is reachable from a tool call with no allowlist/confinement/read-only guard; note whether it is the tool's documented purpose
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [docs/01-authentication-setup.md:37](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/docs/01-authentication-setup.md#L37): `- 'channels:history' - View messages in public channels` | non_production:docs | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [docs/01-authentication-setup.md:39](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/docs/01-authentication-setup.md#L39): `- 'groups:history' - View messages in private channels` | non_production:docs | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [docs/01-authentication-setup.md:41](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/docs/01-authentication-setup.md#L41): `- 'im:history' - View messages in direct messages.` | non_production:docs | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [docs/01-authentication-setup.md:44](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/docs/01-authentication-setup.md#L44): `- 'mpim:history' - View messages in group direct messages` | non_production:docs | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [docs/01-authentication-setup.md:68](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/docs/01-authentication-setup.md#L68): `"channels:history",` | non_production:docs | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |
|  | `` | [docs/01-authentication-setup.md:70](https://github.com/korotovsky/slack-mcp-server/blob/b88c0de3f706f4f07337c9eda7133c736d1c9524/docs/01-authentication-setup.md#L70): `"groups:history",` | non_production:docs | broad OAuth scope | needs_review: confirm this is an OAuth scope the server asks operators to grant (not a query parameter or prose that happens to say 'scope') | pending |

### `e:no_policy_hook` (row `43636c13b8df`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## Mcp-Brasil/mcp-brasil

stars 1,901 · transport stdio · commit `2efb258370b125bbf190884283ae10f209b9d335`

### `e:no_policy_hook` (row `0fbecc19c6f0`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## timescale/pg-aiguide

stars 1,897 · transport both · commit `973ba41773a676669857252c3d84e650e66fcf4b`

### `b:static_credential_no_short_lived` (row `675117e31ea0`)

- 3 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [ingest/constants.py:13](https://github.com/timescale/pg-aiguide/blob/973ba41773a676669857252c3d84e650e66fcf4b/ingest/constants.py#L13): `OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [ingest/constants.py:14](https://github.com/timescale/pg-aiguide/blob/973ba41773a676669857252c3d84e650e66fcf4b/ingest/constants.py#L14): `OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [ingest/postgres_docs.py:229](https://github.com/timescale/pg-aiguide/blob/973ba41773a676669857252c3d84e650e66fcf4b/ingest/postgres_docs.py#L229): `encoded_password = quote(os.environ["PGPASSWORD"], safe="")` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `c:unauthenticated` (row `a55263fa739f`)

- remote transport both; auth=False aud=False exp=False scope=False
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding: confirm by reading the HTTP entrypoint and its middleware
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [generate-server.json.ts:85](https://github.com/timescale/pg-aiguide/blob/973ba41773a676669857252c3d84e650e66fcf4b/generate-server.json.ts#L85): `type: 'stdio',` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [generate-server.json.ts:93](https://github.com/timescale/pg-aiguide/blob/973ba41773a676669857252c3d84e650e66fcf4b/generate-server.json.ts#L93): `type: 'stdio',` | production_handler | transport:stdio | needs_review: no automatic basis for a proposal | pending |
|  | `` | [generate-server.json.ts:75](https://github.com/timescale/pg-aiguide/blob/973ba41773a676669857252c3d84e650e66fcf4b/generate-server.json.ts#L75): `type: 'streamable-http',` | production_handler | transport:streamable-http | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `7e5f7611f885`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

## jau123/MeiGen-AI-Design-MCP

stars 1,822 · transport stdio · commit `d748702544dcb85a533284bc59dfbcc202564ec6`

### `b:static_credential_no_short_lived` (row `9c625eda89a7`)

- 2 static-credential reads, no short-lived exchange found
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): confirm a secret is read and no token exchange/TTL handling exists elsewhere
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

| leg | tool | evidence | path class | trigger | proposed | human (this hit only) |
|---|---|---|---|---|---|---|
|  | `` | [src/config.ts:23](https://github.com/jau123/MeiGen-AI-Design-MCP/blob/d748702544dcb85a533284bc59dfbcc202564ec6/src/config.ts#L23): `const token = env.MEIGEN_API_TOKEN \|\| file.meigenApiToken` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |
|  | `` | [src/config.ts:28](https://github.com/jau123/MeiGen-AI-Design-MCP/blob/d748702544dcb85a533284bc59dfbcc202564ec6/src/config.ts#L28): `if (env.OPENAI_API_KEY \|\| file.openaiApiKey) throw new Error('An existing BYOK configuration was found. Keep m` | production_handler | static_secret_env | needs_review: no automatic basis for a proposal | pending |

### `e:no_policy_hook` (row `df65519f78e5`)

- no PDP integration or deciding pre-execution hook found (absence finding)
- proposed: **needs_review** (PROPOSED_PENDING_HUMAN_REVIEW): absence finding; v2 framing treats it as context, not a headline (often a gateway responsibility)
- review status: **PENDING_HUMAN_REVIEW** · human_label: `` · reviewer: `` · note: 

