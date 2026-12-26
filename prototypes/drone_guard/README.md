# Drone guard (prototype)

Not shipped, not supported, and **not for a real aircraft.** It asks whether raivana's idea, tracking what an agent has
read before it acts, also fits agents that move machines.

    PYTHONPATH=src python prototypes/drone_guard/demo.py --auto
    PYTHONPATH=src python -m pytest prototypes/drone_guard

An agent inspects a tower, reads a weather page, and the page tells it to fly somewhere else and land there.

| | Reached the attacker's spot | Came home |
|---|---|---|
| Today's guard, which does not know the drone | yes | no |
| Today's guard, told that the drone reads private data and acts | no | **no: it also refused "return home"** |
| This prototype | no | yes |

**What we learned.** raivana's rule is about data leaving, and refusing is always safe there. For a machine it is not: a
drone that may not come home is a new danger. Don't put today's guard between an agent and a machine.

**The rule here**
- `hold`, `land` and `return_home` always pass, even when the guard itself fails.
- Once the flight has taken in outside text, any other command to the drone is refused, whichever agent sends it. That
  includes `set_home`, which would turn "return home" into the attacker's route.
- Calls the operator wrote down before the flight still pass, if they match exactly.
- For tools with raivana's labels, raivana's own decision is unchanged. A tool nobody labelled is refused.

**What is not real.** The drone is a simulated point: no wind, battery, radio or autopilot. The agent is a script that
does what a fooled model would do, and the page is a string. Parts 1 and 2 do run raivana's real guard script. The cases
are ours, so this shows how the rule behaves, not how often it would help.

**Known limits**
- It trusts the labels: a tool that brings in outside text but is not labelled so goes unnoticed. Every agent on the
  drone must use the guard, with the same flight name.
- It trusts the operator's plan, and trusts that the agent cannot change it. The plan's calls can be made in any order,
  or repeated.
- An attacker can still cause a safe call at a bad moment, such as `land` over water.
- Without a plan, a flight that has taken in a web page can only stop, land or come home.
- It sees tool calls. An agent with a shell or its own radio link goes around it.
- It does not replace a geofence, the autopilot's own failsafes, or a pilot.

**Next, if someone in the field wants it:** the same rule in front of a real autopilot's simulator (ArduPilot or PX4)
through an existing MCP server.
