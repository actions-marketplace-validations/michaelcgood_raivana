# Raivana — installation for Cline

Raivana is a local, offline MCP security guard. It scans MCP configs for
lethal-trifecta combinations (private data + untrusted input + egress) and
its `check_tool_call` tool returns allow/deny against a deterministic
policy before a tool call runs. No account, API key, or environment
variables are required. Requires Python 3.10+ and uv.

Add this to Cline's MCP settings:

```json
{
  "mcpServers": {
    "raivana": {
      "command": "uvx",
      "args": ["--from", "raivana[mcp]", "raivana", "mcp"]
    }
  }
}
```

Transport: stdio. Auth: none. The server is stable for public use;
Apache-2.0. Repository: https://github.com/michaelcgood/raivana
