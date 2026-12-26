---
name: learn-from-a-miss
description: When Raivana's guard lets an attack through or refuses ordinary work, turn it into a permanent lesson and a proposed fix. Use for every guard mistake, whoever found it.
argument-hint: "[what happened]"
---

What happened: `$ARGUMENTS`

The guard doesn't change itself while it runs. A guard that adjusts to what it sees can be taught to let an attacker in.
It learns here, in the open, where every step can be checked and a person decides.

1. **Work locally.** Nothing about an unfixed miss leaves this machine: no push, issue, comment or pull request.
2. **Reproduce** the session through the released guard, call by call.
3. **Record** it in `tests/lessons/` (format in its README) with the next number. Give the cause in `why`, not the symptom.
   See the new lesson fail before you change any code.
4. **Widen.** Ask what else has the same cause: the same server started another way, another client, another manifest. Try
   them. One example fixed is a patch; the cause fixed is a lesson.
5. **Fix the cause** in the code or the manifest. No model and no network call in the decision.
6. **Check both directions.** `pytest tests/test_lessons.py tests/test_ordinary_sessions.py tests/test_exploit_gallery.py`,
   then the checks in AGENTS.md. Closing a miss by refusing more ordinary work is a trade: say so, with the sessions.
7. **Review** with `break-this-change`.
8. **Hand it to the maintainer**: what got through, since which version, the fix, what it now refuses that it did not, and
   whether it needs an advisory. Wait for their yes before pushing.

Never loosen a check, change what an old lesson expects or approve your own change to make this pass.
