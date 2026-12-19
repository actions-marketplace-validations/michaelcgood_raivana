"""Regenerate the Claude Code plugin's hook script from the bundled capability manifests.

    python scripts/build_claude_plugin.py

tests/test_claude_plugin.py fails when the committed script is out of date.
"""

import os
from pathlib import Path

from raivana.hooks import render_plugin_hook

TARGET = Path(__file__).resolve().parents[1] / "integrations" / "claude-code" / "hooks" / "raivana_guard.py"

if __name__ == "__main__":
    TARGET.write_text(render_plugin_hook(), encoding="utf-8")
    os.chmod(TARGET, 0o755)
    print(f"wrote {TARGET}")
