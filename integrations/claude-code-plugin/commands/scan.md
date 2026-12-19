---
description: Check the MCP servers configured for Claude Code for combinations that could leak data
allowed-tools: Bash(uvx raivana==0.3.4 scan:*)
argument-hint: "[path]"
---

Run `uvx raivana==0.3.4 scan $ARGUMENTS` and report the result.

raivana reads MCP config files only. It does not start or connect to any server, and it redacts secrets in its
output.

For each finding, say in one or two sentences which servers are involved, what each one contributes (private data,
untrusted input, or sending data out), and the `fix:` command raivana printed. If there are no findings, say so and
stop. Do not run any `fix:` command; to install a fix the user runs `/raivana:protect <finding id>`.

If `uvx` is not installed, say that raivana needs uv (https://docs.astral.sh/uv/) or `pip install raivana`, and stop.
