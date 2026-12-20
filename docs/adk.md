# Google ADK plugin

`raivana.adk_plugin.RaivanaPlugin` is a plugin for Google's
[Agent Development Kit](https://google.github.io/adk-docs/). Before each tool runs, it checks the call against a
raivana policy. Once the session has read private data and taken in untrusted input, it refuses calls that would send
data out.

```bash
pip install "raivana[adk]"
```

```python
from google.adk.apps import App
from raivana.adk_plugin import RaivanaPlugin

app = App(
    name="support",
    root_agent=root_agent,
    plugins=[RaivanaPlugin(policy="policy.txt", catalog="catalog.json")],
)
```

A plugin on the app covers every tool of every agent it runs, MCP toolsets included. To guard one agent instead, pass
`before_tool_callback=plugin.before_tool_callback_for_agent` to it.

`policy` is a plain-English policy and `catalog` maps tool names onto it, marking the tools that read private data
(`reads_private`) or take in untrusted input (`ingests_untrusted`). See `raivana serve-authzen --help` and the Kong
demo's [policy](../integrations/kong-authzen/demo/policy.txt) and
[catalog](../integrations/kong-authzen/demo/catalog.json). To use a running decision point instead, pass
`endpoint="http://127.0.0.1:8080"` in place of `policy` and `catalog`.

A refused call doesn't run. The model gets `{"error": "Blocked by Raivana: ..."}` as the tool's result, and the
agent carries on. The result's `raivana` member holds the decision, the session and the policy's reasons. If the
decision point can't be reached, the call is refused unless you pass `fail_open=True`.

## How the session is tracked

The two flags (private data read, untrusted input taken in) are kept in the ADK session's state under
`raivana_session`. They last as long as the session, across turns, and are stored wherever your session service
stores state. A new session starts clean. A malformed value in that key counts as both flags set.

A call is counted when it is permitted, before it runs. Calls the model asks for in one response can therefore see
each other's taint, which only makes the plugin stricter.

The AuthZEN subject is the ADK session's user id unless you pass `subject_id`. `context.agent` is the name of the
agent making the call unless you pass `agent_id`.

## Other options

`tool_id` maps ADK tool names to the catalog's names, for example to undo an MCP toolset's `tool_name_prefix`.
`context` adds members such as `delegation` or `approval` to every request. `headers` are sent to `endpoint`.

Tested with google-adk 1.20, 1.30, 1.40, 2.0 and 2.17.
