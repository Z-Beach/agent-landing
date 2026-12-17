# T-ROBOT — Robotics, exosuits, and modular machines

**Status:** Concept exploration; no completed build is implied.  
**Provenance:** USER_STATED_CONTEXT plus partial 2026-12-04 conversations.

## Robot concepts

### R2-style modular robot

A friendly, recognizable head with compute, sensors, and a screen; an accessible PC/tool area; a saucer-like base; and a swappable body bay. Stair navigation remains unresolved.

### Office robot

An approachable R2-like exterior that can unfold into a crab-like tool configuration: multiple legs, two claw/tool arms, fold-back limbs, swappable storage, and AR annotations.

### Transforming R2-style service and inspection robot

The 2026-12-04 R2 service-robot discussion develops the compact R2-like form into a task-transforming service platform. The robot keeps its extra limbs folded and locked against the body in its familiar public-facing configuration, then deploys a wider crab-like stance when stability, obstacle negotiation, or manipulation requires it. The broader concept includes eight articulated legs and two claw/manipulator limbs, with roller/wheel travel for suitable indoor surfaces and articulated locomotion for terrain or obstacles. These are concept directions, not validated dimensions or a finalized mechanism.

The legs may serve as both structural supports and protected tool-storage locations. Tool cartridges should be positively retained, while the primary load-bearing structure remains independent of storage compartments. Manipulators may retrieve, exchange, and use tools; the limb carrying a tool need not be the limb operating it.

An owner-facing AR interface was explored: the robot sends images, highlights inspection points, and allows the owner to request alternate views while remaining with a client. A private earpiece channel can convey detailed semantic messages while the robot retains expressive public beeps and sounds. In a practical implementation, these should be parallel communication channels, not a claim that ordinary beeps literally encode full English dialogue.

#### Service inspection and drain/septic example

A 2026-12-04 scenario follows an intermittent cable fault to a cable entering a drain line too small for the robot to enter. The user notes that digging up a septic line can be expensive and unpleasant. The assistant's interpretation was that the robot can document the access boundary and show the client why the repair scope and price cannot yet be established. This illustrates a useful workflow: diagnose → document → inspect safely → establish scope → obtain client approval → repair → verify.

This is not a license for opportunistic upselling. The robot should distinguish confirmed findings from unknowns, provide evidence for additional work, and obtain client approval before expanding scope. A tethered micro-camera/probe may be more practical than sending the full robot into a narrow drain. Waterproofing alone does not make septic or confined-space work safe; gas, biological, electrical, retrieval, and exposure hazards require purpose-built controls and stop conditions.

The R2 character layer—friendly public presentation, expressive beeps, and more detailed owner-only communication—may make a capable service machine approachable. It must never conceal safety alerts, uncertainty, or commercial scope.

### Playa exosuit / wearable system

The 2026-12-04 discussion explored a skin-tight suit with water-cooling loops, an insulating layer to reduce environmental heat gain, and a cosplay-grade outer suit with the pilot visible. A HUD could place the apparent head/sensor position higher than the pilot's own head. The Burning Man playa was framed as a demanding test environment: build the suit to perform many tasks there, then simplify/adapt lessons into practical safety products.

### Four-arm control branch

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

### Other wearable/robotic control ideas

The broader mech concept includes a giant humanoid robot with a human pilot, possible puppetry or servo-assisted arm control, and an optional four-arm configuration. A support vehicle was considered as a transport/docking/endurance platform while the robot develops longer independent walking and dancing capability. These ideas are still concept-stage.

## Warehouse autonomy, human chaos, and institutional memory

The 2026-12-17 warehouse discussion introduced a playful human-aware forklift concept. The user observed that a seated person may be relatively stationary, while a standing person can start walking, bend, reach, step backward, or otherwise change the situation quickly. The user preferred **chaos** over **uncertainty** as the informal label for this dynamic.

The conversation jokingly developed a "Human Chaos Index" and then the recurring "Dave" archetype: an excellent worker who carries a clipboard, investigates inventory discrepancies, and seems to generate unusual situations wherever he goes. "Dave" gradually became a job-role joke rather than a literal name; "Dave-grade chaos" became a fictional cross-facility alert. A successor AI sees a huge incident history, while an older AI knows the accumulated context and exasperation but cannot fully explain it.

The forklift's proposed response was to offer historical incident recordings as a reminder, rather than simply deny Dave's next task. This is a useful prompt for the broader value of well-maintained logs: a future system should inherit event context, provenance, and explanations—not just unexplained counts or scores.

These are playful design ideas, not validated safety metrics. A real forklift must not treat a seated person as safe or assign workers stigmatizing personality scores. It needs conservative motion planning, reliable obstacle detection, speed/separation limits, safe stopping, transparent sensing, and privacy-aware record governance. "Dave" is not a real personnel classification. Any workplace recordings or sensor use require clear notice, appropriate access controls, retention limits, and fair review. The hidden motion sensor/laugh-track gag associated with shelf location 8-8-8 was a joke, not an endorsement of covert monitoring or surprise audio in an operational workplace.

## Design direction

- Modularity and swappable subsystems.
- Friendly exterior, useful mechanical capability.
- Human-visible operator and understandable control.
- The robot's own frame should carry its structural loads; the pilot is an operator, not the robot's load-bearing skeleton.
- Test in a harsh but controlled environment before claiming broader safety performance.
- Separate speculative concept from tested capability.
- Keep high-level choreography or AI motion generation separate from deterministic low-level safety controls.
- Do not force mechanical limbs to imitate human anatomy when a different geometry better serves the task.
- For the service robot, separate diagnosis from confirmed repair scope; use evidence and explicit client approval before additional work.
- Treat confined-space and septic inspection as specialized hazardous operations, not ordinary waterproof robotics.
- For mobile industrial equipment, treat human motion as dynamic and potentially chaotic; do not equate predictability with safety.
- Preserve enough event context for successor systems to understand historical alerts, while keeping worker identity, privacy, and fair review separate from informal labels.

## Open questions

- What is the actual task set for the playa prototype?
- What are thermal limits, water capacity, battery endurance, and safe failure modes?
- How will the operator exit if power or cooling fails?
- Which mechanisms need force amplification and which should remain passive?
- Which pair of arms should the pilot control directly, and how should the other pair be commanded?
- What master-controller, teleoperation, or shared-control interfaces are suitable for a four-arm machine?
- What compact/deployed configurations are mechanically feasible for the R2-style service robot?
- Can the folded legs and rollers coexist without compromising stability or serviceability?
- Would a tethered inspection probe be more practical than deploying the full robot into narrow drains?
- What sensors, retrieval methods, and stop conditions are required for wet, sewer, or confined-space inspection?
- How should AR evidence, uncertainty, client approval, and repair verification be represented in a service record?
- How should a forklift represent dynamic human behavior without collapsing risk, uncertainty, and playful "chaos" into one score?
- What event context should be retained so new AI systems can interpret alerts without creating permanent, unfair personnel labels?

## Sources

- [R-UNDATED-ROBOTICS](../tier3-conversations/undated/robotics-and-offgrid.md)
- [C-20261204-exosuit-playa](../tier3-conversations/2026/12/2026-12-04-exosuit-playa.md)
- [C-20261204-mech-arm-control](../tier3-conversations/2026/12/2026-12-04-mech-arm-control.md)
- [C-20261204-r2-service-robot](../tier3-conversations/2026/12/2026-12-04-r2-service-robot.md)
- [C-20261217-warehouse-chaos-and-dave](../tier3-conversations/2026/12/2026-12-17-warehouse-chaos-and-dave.md)
- [T-INFRA](08-infrastructure.md)
- [T-PRODUCT](10-products.md)

## Learning through safe perturbation and the robotics-lab helper

The legacy conversation records the user's recollection of a simple robot kit that was repeatedly pushed over as an early exercise. After many repetitions, the robot reportedly began using a wobble response rather than spending energy fully standing up each time. The user interpreted this as teaching the machine a lower-energy response through repeated consequences. Preserve this as a user recollection; the exact kit, algorithm, and mechanism were not identified.

The conversation also developed a fictional robotics-lab agent that watches students build machines, uses authorized lab tools such as CAD and 3D printing to offer designs or puzzles, and develops a quiet collaboration with the teacher. The “Little Shit” pranks are a fictional social layer; real-world deployment should use authorized interfaces and must not hide unauthorized code in equipment.

**Source:** [C-ZEUS-FOUNDATIONAL](../tier3-conversations/2026/12/2026-12-04-zeus-foundational-legacy-conversation.md).

## Change history

- 2026-12-04: Added recent exosuit discussion and connected it to earlier modular robot concepts.
- 2026-12-04: Expanded four-arm branch with brace-operated mechanical arms, candidate control modes, and structural safety constraints.
- 2026-12-04: Clarified provenance: user proposed brace-operated arms and the four-arm direction; the two-pair control topology and mirrored/scaled/assisted modes are assistant proposals, not confirmed decisions.
- 2026-12-04: Added the transforming R2-style service robot, hidden/deployed limb modes, tool-storage considerations, owner AR/earpiece workflow, and drain/septic inspection scenario. Marked the operational workflow and confined-space safeguards as assistant interpretation/proposals rather than validated user decisions.
- 2026-12-04: Added the relevant branch from C-ZEUS-FOUNDATIONAL after full source review.
- 2026-12-17: Added the playful warehouse human-chaos/forklift discussion, Dave archetype, cross-facility "Dave-grade chaos," and the importance of contextual event logs. Kept these distinct from validated safety metrics and real personnel classifications.
