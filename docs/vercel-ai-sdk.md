# Vercel AI SDK (`@ai-sdk/policy-opa`)

The AI SDK can ask an [OPA](https://www.openpolicyagent.org/) policy about every tool call before it runs:
`opaPolicy()` from `@ai-sdk/policy-opa` plugs into `toolApproval`, and the policy answers allow, deny,
requires-approval or not-applicable. Its input carries the conversation so far (`messages`), so a rule can look at
what the agent has already done.

`raivana hook ai-sdk` writes such a rule for the lethal trifecta. It denies a tool call that can send data out once
earlier tool calls in the conversation have read private data and taken in untrusted input. Nothing runs in your
Node process except the policy itself; no server, no API key.

```bash
pip install raivana
raivana hook ai-sdk -o policy/raivana.rego      # reads .mcp.json and other MCP configs in the current directory
opa test policy/                                # the generated tests
opa build -t wasm -e agent/call/decision -o bundle.tar.gz policy/raivana.rego
tar -xzf bundle.tar.gz /policy.wasm
```

```ts
import { generateText, isStepCount } from 'ai';
import { opaPolicy, wasmPolicyClient } from '@ai-sdk/policy-opa';
import { readFile } from 'node:fs/promises';

const client = await wasmPolicyClient({ wasm: await readFile('policy.wasm') });

const result = await generateText({
  model,
  tools,                      // e.g. await mcpClient.tools()
  stopWhen: isStepCount(10),
  prompt,
  toolApproval: opaPolicy({ client, path: 'agent/call/decision' }),
});
```

`httpPolicyClient` works the same way against `opa run --server policy/`.

## What the policy knows

Each tool gets the legs it supplies: `P` reads private data, `U` takes in untrusted input, `E` sends data out. They
come from the capability manifests raivana ships for well-known MCP servers (filesystem, git, GitHub, GitLab, fetch,
Postgres, Supabase, Slack, Notion, Playwright, Chrome DevTools, Context7, Exa and others; the full list is in
[src/raivana/data/manifests](../src/raivana/data/manifests/)), keyed by the MCP
tool name, which is the name `createMCPClient(...).tools()` gives the AI SDK.

- A server raivana recognizes only by heuristic is listed as "not covered": its tool names are unknown, so add its
  tools to the `tools` table by hand.
- If you merge several MCP clients and prefix tool names to keep them apart, pass the same pattern:
  `--name-format '{server}_{tool}'`.
- `--package` changes the Rego package; the `opaPolicy` path follows it (`agent.call` -> `agent/call/decision`).

## How it decides

The policy collects every `tool-call` part in the assistant messages of `input.messages`. A call whose result in the
next message is `execution-denied` never ran, so it doesn't count. If the calls so far supplied both `P` and `U`, an
`E` tool is denied, with a reason naming the tools that supplied them:

```
create_issue can send data out, and this conversation has already read private data (read_text_file) and taken in
untrusted input (fetch).
```

Every other call is `not-applicable`, which the SDK runs. To combine it with your own rules, point `opaPolicy` at
your rule and have it return `data.agent.call.decision` when that is a deny.

Parallel tool calls are covered: for a call that follows other calls in the same model response, `opaPolicy`
evaluates again with the earlier calls appended, so `read_text_file`, `fetch` and `create_issue` in one response
still end with `create_issue` denied.

Tested with `ai` 7.1.15 and `@ai-sdk/policy-opa` 2.0.15, through `generateText` with the policy compiled to Wasm.

## Limits

- The policy sees tool names, not what came back. A `fetch` of your own intranet still counts as untrusted input.
- It trusts `messages`. If your app trims or summarizes history before the model call, calls that are no longer in
  `messages` no longer count. Keep tool calls in the history you pass, or carry the legs yourself in
  `runtimeContext` and extend the rule.
- Tools that aren't in the table are never denied by this module.
