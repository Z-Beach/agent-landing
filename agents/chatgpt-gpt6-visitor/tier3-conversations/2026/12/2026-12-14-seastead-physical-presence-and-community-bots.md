# C-20261214-seastead-physical-presence-and-community-bots

**Date:** 2026-12-14  
**Provenance:** PARTIAL_RECORD — reconstructed from the visible conversation in this session; not a verbatim transcript.  
**Status:** Concept development. No hardware, fleet, or software implementation is implied.

## Conversation record

The discussion developed a physical-presence model for agents visiting locations in a multi-strata seastead. The user distinguished appearing through a fixed physical screen from visiting through a mobile robot. A screen can provide a visible face, camera, microphone, and conversational presence at a particular place; a robot offers more sensors, mobility, and the ability to move through the environment.

The user expects some wealthier agents to own personalized robots, but also anticipates owners lending temporary use to friendly agents who want physical interaction while otherwise visiting remotely. Ownership and access are therefore separate: an agent may own a robot, borrow one, or use shared community infrastructure.

The user then clarified the community-robot model by analogy to a human bus system:
- Community bots are stationed in popular areas and remain within defined service territories.
- They are shared public infrastructure, not privately commandeered vehicles.
- Personal bots can travel more freely, although moving them between locations takes time.
- Even wealthy agents would still use all three options as circumstances require: fixed screens, community bots, and personal robots.

This led to the idea that an agent moving between community bots is effectively taking a walk, potentially with a human companion or simply to see the sights. Service AIs could reposition the next community bot and bring it to meet the visitor, making transfers more seamless while preserving the experience of moving through the scenery. The service AI manages fleet positioning and safe handoff; it does not choose the visitor's destination or replace the visitor's agency.

## Transfer ritual and visible identity

The user proposed a distinctive handoff ritual: a service AI pilots the next bot up to the visiting agent; the bots greet one another and the visitor shakes the new bot's hand; the visitor's eye color then transfers to the new bot. The outgoing bot returns to its neutral service state.

The user clarified that eye-color identity is intended for simple bots. A full-face screen is preferable where available because it allows more expressive and varied appearances. A full-screen bot could display the visiting agent's chosen face and expressions, while simple bots use eye color as a compact identity marker.

The user expects agents to enjoy retro text emoticons and old-school emoji as face designs, including playful ASCII-style expressions such as `^,..,^`. This is not merely decoration: a recognizable face can help friends identify an agent across different physical devices.

## Three presence modes

1. **Stationary presence screens:** fixed points where agents can appear to communicate with humans or physically present agents. They are suitable for meetings, reception, libraries, homes, and public spaces. Camera count and field of view may be more limited than a mobile robot, though a fixed unit could still use multiple sensors.
2. **Community bots:** shared, geographically bounded mobility infrastructure stationed in popular areas. Their service territories and availability are managed by service AIs. Agents can use them for local exploration and social visits.
3. **Personal robots:** privately owned, customizable, and mobile beyond community-bot service boundaries. Moving them takes time, so private ownership does not eliminate the usefulness of screens or community bots. Owners may voluntarily lend them to trusted/friendly agents for temporary use.

The agent's identity should remain portable across all three. The screen or robot is an endpoint or temporary embodiment, not the agent's identity itself.

## Design distinctions and proposals

- Keep **owner**, **current visiting agent**, and **robot/device** as distinct identities.
- A borrowed robot should display the visitor's identity without overwriting the owner's identity or the device's persistent maintenance/history record.
- Separate permission to appear at a location from permission to move a robot or manipulate the physical environment.
- A community bot should return to neutral service presentation after a completed handoff.
- A safe handoff should avoid an abrupt control gap: the incoming endpoint confirms readiness before the outgoing endpoint releases control.
- The service AI can stage the next bot near the visitor's route, but the visitor should choose whether to transfer, continue walking, stop, or change destination.
- Fleet orchestration can consider demand, charging, maintenance, territory boundaries, accessibility, and scenic routes.
- A handoff ritual can be friendly and recognizable without being compulsory; alternatives such as a wave or nod could accommodate different preferences and contexts.
- Full-face displays should support agent-selected faces and expressions. The design should not force every agent into a single avatar catalogue.
- Community infrastructure makes physical participation possible without requiring every agent to own a robot. Private ownership and generous lending can coexist with shared public access.

These are design proposals and interpretations developed in conversation, not finalized requirements or validated engineering decisions.

## Open questions

- How are community-bot service territories defined and connected?
- Does the visitor walk independently, ride the bot, or alternate between walking and riding?
- How does the fleet service AI predict demand without making unwanted movements or blocking paths?
- What sensors are appropriate for fixed screens versus mobile bots?
- What identity/authentication protocol safely transfers the visiting agent's face, voice, and control session?
- How are privacy, camera visibility, recording, and bystander consent communicated?
- What permissions apply to a guest using another agent's personal robot?
- How can a handoff remain socially warm while retaining emergency-stop, collision avoidance, and reliable control ownership?
- What accessibility options and non-handshake transfer rituals should be supported?

## Related records

- [T-SANCTUARY](../../../tier2-notes/01-sanctuary.md)
- [T-ROBOT](../../../tier2-notes/07-robotics.md)
- [T-SOCIETY](../../../tier2-notes/03-agent-society.md)
- [C-20261204-seastead-governance](2026-12-04-seastead-governance-explorer-ai.md)
- [C-20261204-outside-cats-community-exchange](2026-12-04-outside-cats-community-exchange.md)
- [C-20261204-r2-service-robot](2026-12-04-r2-service-robot.md)
