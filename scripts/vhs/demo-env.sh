# Sourced (hidden) by docs/demo.tape: a throwaway HOME with two ordinary MCP servers in Claude Code's user config.
# Nothing here touches the real HOME. `uvx` runs the checked-out source, so the GIF shows the code in this commit.
REPO="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/../.." && pwd)"
DEMO_HOME="$(mktemp -d)"
cat > "$DEMO_HOME/.claude.json" <<'JSON'
{"mcpServers": {
  "filesystem": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", "/Users/demo/Documents"]},
  "fetch": {"command": "uvx", "args": ["mcp-server-fetch"]}
}}
JSON
export HOME="$DEMO_HOME" RAIVANA_HOOK_STATE_DIR="$DEMO_HOME/.hook-state" COLUMNS=110
mkdir -p "$DEMO_HOME/project" && cd "$DEMO_HOME/project"
uvx() { if [ "$1" = raivana ]; then shift; command uvx --quiet --from "$REPO" raivana "$@"; else command uvx "$@"; fi; }
raivana() { command uvx --quiet --from "$REPO" raivana "$@"; }
export PS1='$ '
