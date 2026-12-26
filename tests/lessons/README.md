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

`refused` lists the calls, counted from 1, that a correct guard refuses. An `open` lesson is a strict expected failure:
when a change fixes it, the test fails until its status says `fixed`.

**Lessons are only added.** `scripts/check_lessons.py` fails a pull request that deletes a lesson, changes what it
expects, or reopens one. If a lesson is wrong, a maintainer decides.

**An unfixed `missed` lesson is a vulnerability.** Don't push it. Keep it on a local branch, or in a private advisory
(see SECURITY.md), until the fix is ready. The test refuses an open `missed` lesson for this reason.
