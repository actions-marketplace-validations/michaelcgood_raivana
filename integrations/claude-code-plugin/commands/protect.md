---
description: Install raivana's fail-closed PreToolUse hook for a finding from /raivana:scan
argument-hint: "<finding id, e.g. RVN-D35E78CE>"
---

The user wants to block finding `$ARGUMENTS` from `/raivana:scan`.

1. If no finding id was given, run `/raivana:scan` first and ask which finding to block.
2. Show the user the command you are about to run, and what it changes:
   `uvx raivana==0.3.4 hook export --finding $ARGUMENTS --install --scope user`
   It writes one Python hook file and adds a PreToolUse entry to `~/.claude/settings.json` (backing the file up
   first). Use `--scope project` instead if the finding's session is a single project; the scan output says which.
3. Run it only after the user agrees.
4. Then run `uvx raivana==0.3.4 doctor --claude-code` and report whether this Claude Code version enforces the hook.
5. Tell the user the hook takes effect in new sessions, and that `uvx raivana==0.3.4 hook uninstall` removes it.
