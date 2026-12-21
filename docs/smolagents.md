# smolagents guard

`raivana.smolagents_tools.RaivanaGuard` guards the tools of a [smolagents](https://github.com/huggingface/smolagents)
agent. Before a tool runs, it checks the call against a raivana policy. Once the session has read private data and
taken in untrusted input, it refuses calls that would send data out.

```bash
pip install "raivana[smolagents]"
```

```python
from smolagents import CodeAgent, ToolCallingAgent, ToolCollection
from raivana.smolagents_tools import RaivanaGuard

guard = RaivanaGuard(policy="policy.txt", catalog="catalog.json")

agent = ToolCallingAgent(tools=guard.wrap([query_customers, fetch_url, http_post]), model=model)

with ToolCollection.from_mcp(server_parameters, trust_remote_code=True) as mcp:
    agent = CodeAgent(tools=guard.wrap(mcp.tools), model=model)
```

smolagents has no hook that runs before a tool call, so `guard.wrap` returns wrapped copies of the tools. They keep
their name, description and inputs, so the model sees the same tools, and they work in both `ToolCallingAgent` and
`CodeAgent` (including positional arguments in generated code). Wrap every tool the agent can call: a tool that isn't
wrapped is neither checked nor counted.

`policy` is a plain-English policy and `catalog` maps tool names onto it, marking the tools that read private data
(`reads_private`) or take in untrusted input (`ingests_untrusted`). See `raivana serve-authzen --help` and the Kong
demo's [policy](../integrations/kong-authzen/demo/policy.txt) and
[catalog](../integrations/kong-authzen/demo/catalog.json). To use a running decision point instead, pass
`endpoint="http://127.0.0.1:8080"` in place of `policy` and `catalog`.

A refused call doesn't run. The tool returns `Blocked by Raivana: <tool> was not run.` and the policy's reasons, which
the model sees as the observation, and the run carries on. If the decision point can't be reached, the call is
refused unless you pass `fail_open=True`.

## The session

One guard holds one session: the legs of every call it permitted. It lasts across `agent.run` calls, so use one guard
per conversation, or call `guard.reset()` between unrelated ones. `guard.session` shows the current legs.

Decisions are made one at a time. When `ToolCallingAgent` runs several calls from one response in parallel threads,
each decision sees the legs of every call permitted before it.

## Other options

`subject_id` sets the AuthZEN subject and `agent_id` is sent as `context.agent`. `tool_id` maps tool names to the
catalog's names, and `context` adds members such as `delegation` or `approval` to every request. `headers` are sent to
`endpoint`.

Tested with smolagents 1.26.1.
