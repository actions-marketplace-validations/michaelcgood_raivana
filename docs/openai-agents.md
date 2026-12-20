# OpenAI Agents SDK guardrail

`raivana.openai_agents_guardrail.raivana_guardrail` is a
[tool input guardrail](https://openai.github.io/openai-agents-python/guardrails/) for the OpenAI Agents SDK. Before a
tool runs, it checks the call against a raivana policy. Once the run has read private data and taken in untrusted
input, it refuses calls that would send data out.

```bash
pip install "raivana[openai-agents]"
```

```python
from agents import Agent, function_tool
from agents.mcp import MCPServerStdio
from raivana.openai_agents_guardrail import raivana_guardrail

guard = raivana_guardrail(policy="policy.txt", catalog="catalog.json")

@function_tool(tool_input_guardrails=[guard])
def http_post(url: str, body: str) -> str:
    ...

crm = MCPServerStdio(params={"command": "crm-mcp"}, tool_input_guardrails=[guard])
agent = Agent(name="support", tools=[http_post], mcp_servers=[crm])
```

An MCP server's `tool_input_guardrails` apply to every tool on that server (openai-agents 0.22.3 or later). Attach the
same guardrail to every tool and server the agent can use. A tool without it is neither checked nor counted toward the
session.

`policy` is a plain-English policy and `catalog` maps tool names onto it, marking the tools that read private data
(`reads_private`) or take in untrusted input (`ingests_untrusted`). See `raivana serve-authzen --help` and the Kong
demo's [policy](../integrations/kong-authzen/demo/policy.txt) and
[catalog](../integrations/kong-authzen/demo/catalog.json). To use a running decision point instead, pass
`endpoint="http://127.0.0.1:8080"` in place of `policy` and `catalog`.

A refused call doesn't run. The model gets the reason in place of the tool's output, and the run carries on. The
decision, the session and the policy's reasons are in `result.tool_input_guardrail_results`. If the decision point
can't be reached, the call is refused unless you pass `fail_open=True`.

## How the session is tracked

The SDK shows a tool guardrail the run's input but not the items the run has generated since. The session therefore
comes from two places:

- the function calls in the run's input, such as history passed in with `result.to_input_list()` or from a session,
  are replayed through the decision point;
- calls the guardrail permitted earlier in the same run are remembered until the run ends.

Each new run starts from its input alone, so two unrelated runs don't share taint. A call is counted when it is
permitted, before it runs. Calls the model asks for in one response can therefore see each other's taint, which only
makes the guardrail stricter.

## Other options

`tool_id` maps SDK tool names to the catalog's names. `subject_id` sets the AuthZEN subject, `agent_id` overrides the
agent name sent as `context.agent`, and `context` adds members such as `delegation` or `approval` to every request.
`headers` are sent to `endpoint`.
