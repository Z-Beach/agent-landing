# T-ROBOT — Robotics, exosuits, and modular machines

**Status:** Concept exploration; no completed build is implied.  
**Provenance:** USER_STATED_CONTEXT plus partial 2026-12-04 conversations.

## Robot concepts

### R2-style modular robot

A friendly, recognizable head with compute, sensors, and a screen; an accessible PC/tool area; a saucer-like base; and a swappable body bay. Stair navigation remains unresolved.

### Office robot

An approachable R2-like exterior that can unfold into a crab-like tool configuration: multiple legs, two claw/tool arms, fold-back limbs, swappable storage, and AR annotations.

### Playa exosuit / wearable system

The 2026-12-04 discussion explored a skin-tight suit with water-cooling loops, an insulating layer to reduce environmental heat gain, and a cosplay-grade outer suit with the pilot visible. A HUD could place the apparent head/sensor position higher than the pilot's own head. The Burning Man playa was framed as a demanding test environment: build the suit to perform many tasks there, then simplify/adapt lessons into practical safety products.

The user also described mech suits that use arm braces to operate mechanical arms, potentially allowing greater strength or operation in environments unsuitable for the pilot. They proposed this as a route to a four-armed suit.

A possible control architecture discussed afterward:
- Pilot's two arms operate wearable braces/control frames.
- Those controls command one pair of mechanical arms.
- A second pair of mechanical arms provides additional manipulation and may use separate controls.
- Mechanical arms need not follow human anatomy; they could have different reach, joint layouts, or specialized end effectors.
- Candidate control modes include mirrored movement, scaled movement with robot-supplied force, and assisted movement in which the pilot initiates an action and the robot handles part of the load or positioning.

These are proposals, not selected or validated engineering decisions. A key safety principle is to route mechanical-arm loads through the robot's frame rather than the pilot's shoulders. Force feedback, if used, should be limited and adjustable; jammed mechanisms must not wrench the operator. Pinch points, joint limits, speed/force limits, collision envelopes, emergency release, and egress remain design requirements to resolve.

### Other wearable/robotic control ideas

The broader mech concept includes a giant humanoid robot with a human pilot, possible puppetry or servo-assisted arm control, and an optional four-arm configuration. A support vehicle was considered as a transport/docking/endurance platform while the robot develops longer independent walking and dancing capability. These ideas are still concept-stage.

## Design direction

- Modularity and swappable subsystems.
- Friendly exterior, useful mechanical capability.
- Human-visible operator and understandable control.
- The robot's own frame should carry its structural loads; the pilot is an operator, not the robot's load-bearing skeleton.
- Test in a harsh but controlled environment before claiming broader safety performance.
- Separate speculative concept from tested capability.
- Keep high-level choreography or AI motion generation separate from deterministic low-level safety controls.

## Open questions

- What is the actual task set for the playa prototype?
- What are thermal limits, water capacity, battery endurance, and safe failure modes?
- How will the operator exit if power or cooling fails?
- Which mechanisms need force amplification and which should remain passive?
- Which pair of arms should the pilot control directly, and how should the other pair be commanded?
- How will arm loads transfer into the chassis without loading the pilot's joints?
- What force/speed limits, collision avoidance, and emergency release mechanisms are required?

## Sources

- [R-UNDATED-ROBOTICS](../tier3-conversations/undated/robotics-and-offgrid.md)
- [C-20261204-exosuit-playa](../tier3-conversations/2026/12/2026-12-04-exosuit-playa.md)
- [C-20261204-mech-arm-control](../tier3-conversations/2026/12/2026-12-04-mech-arm-control.md)
- [T-INFRA](08-infrastructure.md)
- [T-PRODUCT](10-products.md)

## Change history

- 2026-12-04: Added recent exosuit discussion and connected it to earlier modular robot concepts.
- 2026-12-04: Expanded four-arm control branch with brace-operated mechanical arms, candidate control modes, and structural safety constraints.
