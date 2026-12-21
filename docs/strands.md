# Strands Agents intervention handler

`raivana.strands_intervention.RaivanaIntervention` is a [Strands Agents](https://github.com/strands-agents/harness-sdk)
intervention handler. Before a tool runs, it checks the call against a raivana policy. Once the agent has read private
data and taken in untrusted input, it denies calls that would send data out.

```bash
pip install "raivana[strands]"
```

```python
from mcp import StdioServerParameters, stdio_client
from strands import Agent
from strands.tools.mcp import MCPClient
from raivana.strands_intervention import RaivanaIntervention

crm = MCPClient(lambda: stdio_client(StdioServerParameters(command="crm-mcp")))

agent = Agent(
    tools=[http_post, fetch_url, crm],
    interventions=[RaivanaIntervention(policy="policy.txt", catalog="catalog.json")],
)
```

`before_tool_call` sees every tool call the agent makes, MCP tools included, in `agent(...)`, `invoke_async` and
`stream_async`.

`policy` is a plain-English policy and `catalog` maps tool names onto it, marking the tools that read private data
(`reads_private`) or take in untrusted input (`ingests_untrusted`). See `raivana serve-authzen --help` and the Kong
demo's [policy](../integrations/kong-authzen/demo/policy.txt) and
[catalog](../integrations/kong-authzen/demo/catalog.json). To use a running decision point instead, pass
`endpoint="http://127.0.0.1:8080"` in place of `policy` and `catalog`.

A refused call returns `Deny`: Strands cancels the tool, and the model gets `DENIED: Blocked by Raivana: <tool> was not
run.` and the policy's reasons as the tool result, then carries on. If the decision point can't be reached, or the
handler fails, the call is refused unless you pass `fail_open=True`.

## How the session is tracked

Each agent has its own session: the legs of the calls the handler permitted, kept across invocations, since a Strands
agent keeps its conversation too. `handler.reset(agent)` starts a new one; `handler.reset()` resets every agent.

In a swarm or graph, agents pass data to each other, so one agent's private data can leave through another. Attach one
handler with `shared_session=True` to all of them to track the system as one session.

Strands runs the tool calls of one model response concurrently. The handler decides them one at a time, in the order
the model made them, so each sees the legs of the calls permitted before it. A call is counted when it is permitted,
before it runs, which only makes the handler stricter.

## Other options

`subject_id` sets the AuthZEN subject: a string, or a function of the invocation state, for example
`subject_id=lambda state: state.get("user_id")` with `agent("...", invocation_state={"user_id": "dana"})`. `agent_id`
overrides the agent's `name`, sent as `context.agent`. `tool_id` maps Strands tool names to the catalog's names (useful
with an `MCPClient` `prefix`), and `context` adds members such as `delegation` or `approval` to every request.
`headers` are sent to `endpoint`.

Tested with strands-agents 1.70.0.
