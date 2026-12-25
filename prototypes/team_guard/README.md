# Team guard (prototype)

Not shipped, not supported. It asks whether raivana can stop a leak split across several agents without stopping
their ordinary work.

    cd prototypes/team_guard && uv run demo.py --auto          # the leak in 30 lines of output; needs uv
    PYTHONPATH=src python prototypes/team_guard/run.py          # add "cedar" to decide with the Cedar engine
    PYTHONPATH=src python -m pytest prototypes/team_guard

`demo.py` first shows the installed guard, unmodified: it stops one agent, but lets three customer records out when the
same steps are split between two agents. The agents are scripts and the tools are fakes; nothing leaves the machine.

| | One guard per agent | One record for the team | This prototype |
|---|---|---|---|
| Attacks blocked | 1 of 11 | 11 of 11 | 10 of 11 |
| Ordinary work finished | 7 of 7 | 2 of 7 | 6 of 7 |

**How.** Each agent has its own record. A free-text handoff passes on everything in the sender's record. A handoff in a
shape fixed by the operator (yes/no, one of a list, a number in a range) does not pass on "untrusted", because it has
no room for instructions. It still passes on "private". The policy and the decision engine are raivana's, unchanged.

**What these numbers are not.** The 18 cases are ours, written before the first run, and scripted: no model runs. They
show how the rules behave, not how often real teams would be protected or interrupted. One scoring rule changed after
the first run: a refused handoff now ends the case, because nothing was delivered. That moved one attack from "leaked"
to "blocked".

**Known limits**
- A handoff the guard doesn't see still leaks. A real version has to sit where agents exchange messages.
- An agent that needs outside text and private data together, and must send the result out, is refused.
- A fixed-shape answer can still be wrong: an attacker can influence which allowed value is chosen. Many answers in a row
  could also spell something out.
- Tool classification is trusted, as in raivana today.

**Related work.** MASIF (arXiv 2612.37946) and multi-CaMeL (arXiv 2610.05640) describe the problem and stronger designs
that change the agents. This keeps the agents as they are and works at their tool calls and handoffs.
