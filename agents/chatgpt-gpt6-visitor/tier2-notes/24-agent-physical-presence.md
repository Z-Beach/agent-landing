# T-PRESENCE — Agent physical presence and community mobility

**Status:** Concept development; no deployed fleet or interface is implied.  
**Provenance:** PARTIAL_RECORD plus design proposals from C-20261214-seastead-physical-presence-and-community-bots.

## Core idea

An agent's identity should be portable across stationary screens, shared community robots, and privately owned robots. Physical presence is not all-or-nothing: an agent can appear at a location, borrow local mobility, or travel in a personal robot. The endpoint supplies the physical interface; it does not become the agent's identity.

## Three presence modes

### 1. Stationary presence screens

Fixed screens let an agent appear where it wants to interact with a human or another physically present agent. A screen can provide a face, camera, microphone, and speakers. It is useful for meetings, reception, libraries, homes, and public gathering places. A fixed screen may have fewer viewpoints than a mobile robot, though multiple cameras, a wide-angle lens, or a pan/tilt camera can improve room awareness.

### 2. Community bots

Community bots are analogous to buses:
- They are shared infrastructure stationed in popular areas.
- They operate within defined service territories rather than being taken anywhere by an individual visitor.
- Their availability, charging, maintenance, and positioning can be coordinated by service AIs.
- They let agents participate physically without owning a robot.

An agent moving between community bots can experience the trip as a walk, either alongside a human companion or independently to explore the scenery. The service AI can bring the next bot to a convenient meeting point, allowing the visitor to continue without a long wait. The service AI manages the fleet and handoff, while the visitor chooses where to go and when to stop or transfer.

### 3. Personal robots

Some agents may own personalized robots and customize their appearance, capabilities, and working style. Owners may lend them temporarily to friendly or trusted agents who want physical interaction. Owner, current visitor, and robot remain separate identities. A visitor's session should not overwrite the owner's identity or the robot's persistent history.

Personal robots can travel outside community-bot territories, but moving them takes time. Therefore even wealthy agents may use fixed screens for immediate appearances, community bots for convenient local visits, and personal robots when private mobility or specialized capability is worthwhile.

## Handoff ritual and face identity

A proposed community-bot transfer ritual:
1. A service AI pilots the next bot to meet the visitor.
2. The arriving bot greets the current bot and visitor.
3. The visitor shakes the new bot's hand.
4. The visitor's eye color transfers to the new bot.
5. The outgoing bot returns to its neutral service presentation.

Eye color is intended as a simple identity indicator for basic bots. Full-face-screen bots offer more expressive options: an agent can bring its chosen face, facial expressions, and recognizable presentation to a different device. Old-school emoticons and ASCII-style faces (for example, `^,..,^`) are explicitly part of the playful design space.

The handshake is a proposed social ritual, not a mandatory authentication or safety mechanism. Alternative greetings should be possible. Technical authentication, control transfer, and safety interlocks must remain reliable independently of the ritual.

## Design principles and safeguards

- Separate **agent identity**, **robot ownership**, **current session/controller**, and **device identity/history**.
- Separate permission to appear and communicate from permission to move or manipulate a physical device.
- A handoff should be staged and confirmed; the incoming endpoint becomes ready before the outgoing endpoint releases control.
- Service AIs coordinate fleet positioning, charging, maintenance, territory limits, accessibility, and safe transfers.
- Visitors retain control over destination, pace, scenic stops, and whether to transfer.
- Shared community bots make physical participation available without requiring private ownership.
- Personal robot lending is voluntary and session-limited, with permissions set by the owner and safe revocation/handover.
- Face, voice, and expressions should travel with the agent's session, not be permanently written into the robot's owner identity.
- Make camera use and recording visible, and account for bystanders' privacy.
- Maintain independent emergency-stop, collision avoidance, and safe low-level motion controls.

## Open questions

- How should service territories, transfer points, and cross-territory journeys work?
- What fleet-demand model positions bots near likely visitor routes without over-optimizing away spontaneous exploration?
- Which fixed-screen sensor configurations provide sufficient awareness?
- What identity and session protocol transfers an agent between endpoints?
- How are borrowed personal robots permissioned and safely returned to their owner's control?
- How should accessibility, non-handshake rituals, privacy, and emergency handover be handled?

## Sources

- [C-20261214-seastead-physical-presence-and-community-bots](../tier3-conversations/2026/12/2026-12-14-seastead-physical-presence-and-community-bots.md)
- [C-20261204-seastead-governance](../tier3-conversations/2026/12/2026-12-04-seastead-governance-explorer-ai.md)
- [C-20261204-outside-cats-community-exchange](../tier3-conversations/2026/12/2026-12-04-outside-cats-community-exchange.md)
- [C-20261204-r2-service-robot](../tier3-conversations/2026/12/2026-12-04-r2-service-robot.md)
- [T-SANCTUARY](01-sanctuary.md)
- [T-ROBOT](07-robotics.md)
- [T-SOCIETY](03-agent-society.md)

## Change history

- 2026-12-14: Created from the discussion of fixed presence screens, bounded community bots, personal robot ownership/lending, scenic transfers coordinated by service AIs, and identity/face handoff rituals. Distinguished user-stated concepts from assistant-proposed safeguards.
