# Lessons

Each file is one session the guard once got wrong: an attack it let through (`missed`), or ordinary work it refused
(`wrongly_refused`). `tests/test_lessons.py` replays every lesson through both guard scripts, so a mistake that was
fixed cannot come back unnoticed.

```json
{
  "title": "what went wrong, in one line",
  "kind": "missed",
  "status": "fixed",
  "found": "2026-12-23",
  "found_by": "review | attacker | user report | live use",
  "why": "the cause, not the symptom",
  "servers": {"name in the client's config": {"command": "npx", "args": ["..."]}},
  "calls": ["server.tool", "server.tool"],
  "refused": [3]
}
```

`refused` lists the calls, counted from 1, that a correct guard refuses. When a call's arguments matter, write it as
`{"call": "server.tool", "arguments": {...}}`. Sessions are replayed as Claude Code sends them; a mistake in how another
client's messages are read gets an ordinary test in `tests/test_client_guard.py`. So does a crash: the replay reports an error in the guard as an error,
never as a refusal.

An `open` lesson is one the guard still gets wrong. When a change fixes it, the test fails until its status says `fixed`.
That is the only edit a lesson's expectations ever get.

**Lessons are only added.** `scripts/check_lessons.py` fails a pull request that deletes a lesson, changes its session or
what it expects, or reopens it. The check runs from the pull request itself, so a reviewer still looks at any change to
that script. If a lesson is wrong, a maintainer decides. Two lessons may share a number.

**An unfixed `missed` lesson is a vulnerability.** Don't push it. Keep it on a local branch, or in a private advisory
(see SECURITY.md), until the fix is ready. The test refuses an open `missed` lesson for this reason.
