# raivana plugin for Claude Code

Two commands:

- `/raivana:scan [path]` runs `raivana scan` and explains each finding: which MCP servers, loaded together, give a
  session private data, untrusted input and a way to send data out.
- `/raivana:protect <finding id>` installs raivana's PreToolUse hook for that finding after you confirm, then checks
  that your Claude Code version enforces it.

The plugin itself ships no hook. The hook is generated from your own MCP configs when you run `/raivana:protect`,
so it only knows about the servers you have.

## Install

```
/plugin marketplace add michaelcgood/raivana
/plugin install raivana@raivana
```

Needs [uv](https://docs.astral.sh/uv/). The commands run a pinned raivana release with `uvx`.

## What the hook does

It tracks each session. Once the session has read private data and taken in untrusted input, it refuses the next
tool call that would send data out. It exits with status 2 on a deny and on any internal error, and its settings
entry uses `"onFailure": "block"`. Remove it with `uvx raivana hook uninstall`.
