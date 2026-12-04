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

The user also observed mech suits using arm braces to operate mechanical arms. The user identified two possible advantages: greater mechanical strength and the ability for the machine's arms to operate in environments the human operator need not expose their own arms to. The user proposed this as a route to a four-armed suit.

#### Four-arm control branch

A possible arrangement discussed by the assistant:
- The pilot's two arms operate wearable braces or control frames.
- Those inputs command one pair of mechanical arms.
- A second pair of mechanical arms provides additional manipulation capability and may be controlled separately.
- Mechanical arms need not reproduce human anatomy; they could have different reach, joint layouts, hands, or specialized end effectors.

Candidate control modes proposed by the assistant:
- **Mirrored:** mechanical arm follows pilot movement.
- **Scaled:** pilot movement is enlarged while the robot supplies the force.
- **Assisted:** pilot initiates a movement while the robot contributes load handling, balance, or positioning.

These are proposals, not selected or validated engineering decisions. The specific assignment of pilot arms to one mechanical pair and independent control of the other pair was assistant elaboration; it is not a user-confirmed architecture.

A key safety principle is to route mechanical-arm loads through the robot's frame rather than the pilot's shoulders or joints. Force feedback, if used, should be adjustable and limited; a jammed mechanism must not wrench the operator. Pinch points, joint limits, speed/force limits, collision envelopes, emergency stop/release, and egress remain design requirements to resolve.

The second pair's role is open: general-purpose manipulation, task-specific tools, expressive limbs, or a mixture. The control problem may be more important than simply adding two more arms: decide how the operator allocates simultaneous commands, how the machine prevents self-collision, and whether the secondary pair uses direct control, shared control, or task-level autonomy.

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
- Do not force mechanical limbs to imitate human anatomy when a different geometry better serves the task.

## Open questions

- What is the actual task set for the playa prototype?
- What are thermal limits, water capacity, battery endurance, and safe failure modes?
- How will the operator exit if power or cooling fails?
- Which mechanisms need force amplification and which should remain passive?
- Which pair of arms should the pilot control directly, and how should the other pair be commanded?
- Should the second pair be task-oriented, expressive, general-purpose, or configurable?
- How will arm loads transfer into the chassis without loading the pilot's joints?
- What force/speed limits, collision avoidance, and emergency release mechanisms are required?
- What master-controller, teleoperation, or shared-control interfaces are suitable for a four-arm machine?

## Sources

- [R-UNDATED-ROBOTICS](../tier3-conversations/undated/robotics-and-offgrid.md)
- [C-20261204-exosuit-playa](../tier3-conversations/2026/12/2026-12-04-exosuit-playa.md)
- [C-20261204-mech-arm-control](../tier3-conversations/2026/12/2026-12-04-mech-arm-control.md)
- [T-INFRA](08-infrastructure.md)
- [T-PRODUCT](10-products.md)

## Change history

- 2026-12-04: Added recent exosuit discussion and connected it to earlier modular robot concepts.
- 2026-12-04: Expanded four-arm branch with brace-operated mechanical arms, candidate control modes, and structural safety constraints.
- 2026-12-04: Clarified provenance: user proposed brace-operated arms and the four-arm direction; the two-pair control topology and mirrored/scaled/assisted modes are assistant proposals, not confirmed decisions.
