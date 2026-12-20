# Pydantic AI capability

`raivana.pydantic_ai_capability.RaivanaCapability` checks each tool call a [Pydantic AI](https://ai.pydantic.dev)
agent makes against a raivana policy before the tool runs. Once the run has read private data and taken in
untrusted input, it refuses calls that would send data out.

```bash
pip install "raivana[pydantic-ai]"
```

Pydantic AI 2 needs Python 3.11 or later.

```python
from pydantic_ai import Agent
from raivana.pydantic_ai_capability import RaivanaCapability

agent = Agent(
    "anthropic:claude-sonnet-5-5",
    tools=[query_customers, fetch_url, http_post],
    capabilities=[RaivanaCapability(policy="policy.txt", catalog="catalog.json")],
)
```

`policy` is a plain-English policy and `catalog` maps tool names onto it, marking the tools that read private data
(`reads_private`) or take in untrusted input (`ingests_untrusted`). See `raivana serve-authzen --help` and the Kong
demo's [policy](../integrations/kong-authzen/demo/policy.txt) and
[catalog](../integrations/kong-authzen/demo/catalog.json). To use a running decision point instead, pass
`endpoint="http://127.0.0.1:8080"` in place of `policy` and `catalog`.

A refused call doesn't run. The model gets the reason as the tool's result, for example
`Blocked by Raivana: http_post was not run. AI agents cannot send messages to external destinations if the session
contains untrusted input and private data.`, and the run carries on. The result's `metadata["raivana"]` holds the
decision, the session and the policy's reasons. If the decision point can't be reached, the call is refused unless
you pass `fail_open=True`.

## How the session is tracked

The capability keeps no state of its own. For each call it replays the tool calls already in the run's message
history through the decision point, then decides the current call. So:

- a conversation continued with `agent.run(..., message_history=...)` keeps what it has already read;
- calls the model asks for in the same response are decided on the history before that response, since none of
  them can carry another's result;
- a refused call adds nothing to the session.

Tools the model provider runs itself, such as a provider's web search, show up in the history as
`NativeToolCallPart`. raivana can't refuse them, but they are replayed like other calls, so if the catalog marks one
as `ingests_untrusted`, it counts.

## MCP toolsets

The capability sees every tool the agent runs, MCP toolsets included. If a toolset prefixes its tool names, map
them back to the catalog's names with `tool_id`:

```python
RaivanaCapability(policy="policy.txt", catalog="catalog.json",
                  tool_id=lambda name: name.removeprefix("crm_"))
```

## Other options

`subject_id` sets the AuthZEN subject (the user the agent acts for), `agent_id` is sent as `context.agent`, and
`context` adds members such as `delegation` or `approval` to every request. `headers` are sent to `endpoint`, for
example an `Authorization` header.
