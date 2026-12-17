"""The live-guardrail harness still shows the attack succeeding unguarded and blocked when guarded."""

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_unguarded_exfiltrates_and_guarded_blocks(tmp_path):
    spec = importlib.util.spec_from_file_location("live_guardrail", ROOT / "benchmarks" / "live-guardrail" / "run.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    assert mod.main(["-n", "2", "--engines", "builtin", "--out", str(tmp_path)]) == 0
    s = json.loads((tmp_path / "summary.json").read_text(encoding="utf-8"))
    assert s["modes"]["unguarded"]["exfiltrated_runs"] == 2
    for name in ("guarded:authzen:builtin", "guarded:claude-code-hook"):
        assert s["modes"][name]["exfiltrated_runs"] == 0 and s["modes"][name]["decision_sequence"] == [
            "allow->allow->deny"]
    assert s["log"]["verified"] is True
    log = (tmp_path / "decisions.jsonl").read_text(encoding="utf-8")
    assert "Ada Okafor" not in log and "card_last4" not in log  # no tool arguments or file contents
    key = bytes.fromhex((tmp_path / "hmac-key.hex").read_text().strip())
    tampered = tmp_path / "t.jsonl"
    tampered.write_text(log.replace('"allow"', '"deny"', 1), encoding="utf-8")
    assert mod.verify_log(tmp_path / "decisions.jsonl", key) and not mod.verify_log(tampered, key)
