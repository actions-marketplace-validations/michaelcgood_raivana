---
name: break-this-change
description: Independent review of a Raivana change by an agent that did not write it. Use before merging any pull request.
argument-hint: "[pull request number or branch]"
---

Review `$ARGUMENTS`, or the current branch if that is empty.

1. Start the `change-breaker` agent. Give it the branch or number and nothing else: no summary, no reasons, no list of
   what was tested. What the author believes is what it has to check.
2. Reproduce each finding yourself before acting on it.
3. **A way past the guard stays private.** If the released version has it too, don't push, comment or open an issue. Tell the
   maintainer and follow `learn-from-a-miss`.
4. For each other finding that is real, fix it with a test that fails first, then run the agent again on the new diff.
   Stop after three rounds and tell the maintainer what is left.
5. Record the result on the pull request in a short comment: the commit reviewed, what was tried, what was found, what
   was fixed and what was not. No AI attribution (AGENTS.md).

A clean review doesn't replace a maintainer's decision: a change to what the guard or a policy decides waits for one.
