"""Every `raivana ...` command in the docs exists, with every option it is shown with."""

from __future__ import annotations

import re
import shlex
from pathlib import Path

import click
import pytest

from raivana.cli import main

ROOT = Path(__file__).resolve().parents[1]
# CHANGELOG.md is history: it may name an option that was removed since.
SKIP = {"CHANGELOG.md"}
DOCS = sorted(
    p
    for pattern in ("*.md", "docs/**/*.md", "examples/**/*.md", "integrations/**/*.md", "commands/**/*.toml")
    for p in ROOT.glob(pattern)
    if p.name not in SKIP and "node_modules" not in p.parts
)
FENCE = re.compile(r"^[ \t]*(```+|~~~+)[^\n]*\n(.*?)^[ \t]*\1[ \t]*$", re.M | re.S)
SPAN = re.compile(r"(?<!`)`([^`]+)`(?!`)")
SHELL_INJECTION = re.compile(r"!\{([^}]*)\}")  # Gemini CLI command files
# the start of a command: an optional prompt, variables and runner, then raivana (with a version or an extra)
CALL = re.compile(
    r"^(?:[$>!] ?)?(?:\w+=\S+ +)*(?:(?:uvx|uv run|pipx run|docker run [^|;&]*?)(?: --from \S+)? +)?"
    r"raivana(?:\[[\w,-]+\])?(?:(?:==|@)[\w.]+)?(?: +(?P<args>.*))?$"
)
END = {"|", "||", "&&", ";", "&", ">", ">>", "<", "2>", "2>&1"}


def calls(text: str) -> list[str]:
    """The arguments of every raivana command in a document's code."""
    blocks = [m.group(2) for m in FENCE.finditer(text)]
    prose = FENCE.sub("", text)
    lines = [line for b in blocks for line in re.sub(r"\\\n\s*", " ", b).splitlines()]
    lines += [re.sub(r"\s+", " ", s) for s in SPAN.findall(prose)] + SHELL_INJECTION.findall(prose)
    parts = [p for line in lines for p in re.split(r"\s(?:&&|\|\|?|;)\s", line)]
    return [m.group("args") or "" for p in parts if (m := CALL.match(p.strip()))]


def problem(args: str) -> str | None:
    try:
        words = shlex.split(args, comments=True)
    except ValueError:  # an unbalanced quote: a fragment, not a command
        words = args.split()
    command: click.Command = main
    for word in words:
        if word in END:
            break
        if word.startswith("-") and len(word) > 1:
            name = word.split("=", 1)[0]
            known = {o for p in command.params for o in (*p.opts, *p.secondary_opts)} | {"-h", "--help"}
            if re.fullmatch(r"--?[A-Za-z][\w-]*", name) and name not in known:
                return f"`{command.name}` has no option {name}"
        elif isinstance(command, click.Group):
            if not re.fullmatch(r"[a-z][a-z0-9-]*", word):  # a placeholder such as <command> or ...
                return None
            if word not in command.commands:
                return f"`{command.name}` has no command {word}"
            command = command.commands[word]
    return None


@pytest.mark.parametrize("doc", DOCS, ids=lambda p: p.relative_to(ROOT).as_posix())
def test_documented_commands_exist(doc):
    found = [(args, why) for args in calls(doc.read_text(encoding="utf-8")) if (why := problem(args))]
    assert not found, "\n".join(f"raivana {args}\n    {why}" for args, why in found)


def test_the_check_reads_real_commands_and_catches_drift():
    if not (ROOT / "README.md").is_file():
        pytest.skip("docs are not part of this checkout")
    assert len(calls((ROOT / "README.md").read_text(encoding="utf-8"))) >= 10
    doc = "Run `raivana scna`.\n\n```bash\n$ uvx raivana==0.1.0 scan . \\\n    --no-such-option | cat\nraivana hook sync --nope\n```\n"
    assert [problem(a) for a in calls(doc)] == [
        "`scan` has no option --no-such-option",
        "`sync` has no option --nope",
        "`main` has no command scna",
    ]
    assert problem("scan . --fail-on high # --not-an-option") is None


def test_command_names_do_not_depend_on_the_click_version():
    # Click before 8.2 names a function `generate_cmd` "generate-cmd"; later versions drop the suffix.
    source = (ROOT / "src" / "raivana" / "cli.py").read_text(encoding="utf-8")
    unnamed = re.compile(r"\.(?:command|group)\(\)\n(?:(?!def ).*\n)*?def (\w+_(?:command|cmd|group|grp))\(")
    assert unnamed.findall(source) == []
