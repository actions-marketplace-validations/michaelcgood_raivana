# Agno tool hook

`raivana.agno_hook.raivana_tool_hook` is an [Agno](https://github.com/agno-agi/agno) tool hook. Before a tool runs, it
checks the call against a raivana policy. Once the session has read private data and taken in untrusted input, it
refuses calls that would send data out.

```bash
pip install "raivana[agno]"
```

```python
from agno.agent import Agent
from agno.tools.mcp import MCPTools
from raivana.agno_hook import raivana_tool_hook

guard = raivana_tool_hook(policy="policy.txt", catalog="catalog.json")

agent = Agent(
    model=...,
    tools=[http_post, MCPTools(command="crm-mcp")],
    tool_hooks=[guard],
)
```

`tool_hooks` on an `Agent` or `Team` applies to every tool it can call, the functions of toolkits such as `MCPTools`
included. It works in `run` and `arun`.

`policy` is a plain-English policy and `catalog` maps tool names onto it, marking the tools that read private data
(`reads_private`) or take in untrusted input (`ingests_untrusted`). See `raivana serve-authzen --help` and the Kong
demo's [policy](../integrations/kong-authzen/demo/policy.txt) and
[catalog](../integrations/kong-authzen/demo/catalog.json). To use a running decision point instead, pass
`endpoint="http://127.0.0.1:8080"` in place of `policy` and `catalog`.

A refused call doesn't run. The model gets `Blocked by Raivana: <tool> was not run.` and the policy's reasons in place
of the tool's output, and the run carries on. If the decision point can't be reached, the call is refused unless you
pass `fail_open=True`.

## How the session is tracked

A leg set in either of these places counts:

- the tool calls in the run's messages before the current model response are replayed through the decision point,
  including history Agno loads from storage. Calls Raivana refused are skipped, since they never ran;
- calls the hook permitted are remembered per Agno `session_id`. This covers calls the model asks for in one response
  and sessions whose history isn't sent to the model. `guard.reset(session_id)` forgets one session.

Remembered taint lives in the process. A call is counted when it is permitted, before it runs, so calls in one
response can see each other's taint, which only makes the hook stricter.

## Other options

`subject_id` sets the AuthZEN subject (default: the run's `user_id`). `agent_id` overrides the agent or team name sent
as `context.agent`. `tool_id` maps Agno tool names to the catalog's names, and `context` adds members such as
`delegation` or `approval` to every request. `headers` are sent to `endpoint`.

Tested with agno 3.3.5.
