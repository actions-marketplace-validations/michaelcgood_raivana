# LlamaIndex guard

`raivana.llama_index_tools.RaivanaGuard` guards the tools of a [LlamaIndex](https://github.com/run-llama/llama_index)
agent. Before a tool runs, it checks the call against a raivana policy. Once the session has read private data and
taken in untrusted input, it refuses calls that would send data out.

```bash
pip install "raivana[llama-index]"   # Python 3.11 or later
```

```python
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.tools.mcp import BasicMCPClient, McpToolSpec
from raivana.llama_index_tools import RaivanaGuard

guard = RaivanaGuard(policy="policy.txt", catalog="catalog.json")

mcp_tools = await McpToolSpec(client=BasicMCPClient("crm-mcp")).to_tool_list_async()
agent = FunctionAgent(tools=guard.wrap([query_customers, fetch_url, http_post, *mcp_tools]), llm=llm)
```

LlamaIndex agents call tools directly, so `guard.wrap` returns wrapped copies. They keep the tool's metadata (name,
description and schema), so the model sees the same tools. Plain functions are turned into `FunctionTool`s first, and
tools that take the workflow `Context` still get it (it isn't sent to the decision point). Both `call` and `acall`
are guarded. Wrap every tool the agent can call: a tool that isn't wrapped is neither checked nor counted.

`policy` is a plain-English policy and `catalog` maps tool names onto it, marking the tools that read private data
(`reads_private`) or take in untrusted input (`ingests_untrusted`). See `raivana serve-authzen --help` and the Kong
demo's [policy](../integrations/kong-authzen/demo/policy.txt) and
[catalog](../integrations/kong-authzen/demo/catalog.json). To use a running decision point instead, pass
`endpoint="http://127.0.0.1:8080"` in place of `policy` and `catalog`.

A refused call doesn't run. The tool's output is `Blocked by Raivana: <tool> was not run.` and the policy's reasons,
which the model sees, and the run carries on. If the decision point can't be reached, the call is refused unless you
pass `fail_open=True`.

## The session

One guard holds one session: the legs of every call it permitted. It lasts across `agent.run` calls, so use one guard
per conversation, or call `guard.reset()` between unrelated ones. `guard.session` shows the current legs. Decisions
are made one at a time, so calls the agent runs concurrently each see the legs of every call permitted before them.

## Other options

`subject_id` sets the AuthZEN subject and `agent_id` is sent as `context.agent`. `tool_id` maps tool names to the
catalog's names, and `context` adds members such as `delegation` or `approval` to every request. `headers` are sent to
`endpoint`.

Tested with llama-index-core 0.14.26.
