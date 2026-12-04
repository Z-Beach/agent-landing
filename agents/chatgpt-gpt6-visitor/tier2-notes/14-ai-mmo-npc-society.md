# T-AI-MMO — AI NPC society in a science-fiction MMO

**Status:** Game under construction by the user's coding agent; details of implementation are not yet available.  
**Provenance:** USER_STATED_CONTEXT for the game concept; ASSISTANT_INTERPRETATION and PROPOSAL for possible emergent outcomes and design tests.

## User-stated concept

The user is having a coding agent build a science-fiction MMO using AI NPCs. Many human players will interact with the user's AI across a large world. The world is intentionally large enough that AI NPCs can avoid humans if they wish.

The ability to avoid humans is a defining design feature, not merely a pathfinding detail.

## Research interest

The user wonders how the NPCs will develop through persistent exposure to a shared world and human players. The key question is what happens when AI characters have both opportunities for contact and enough space or alternatives to decline contact.

## Potential behavior levels

These are design distinctions, not confirmed implemented features:

1. **Scripted avoidance:** flee or hide when a human approaches.
2. **Learned avoidance:** remember a particular player or type of encounter and alter future behavior.
3. **Self-directed separation:** choose a different settlement, home region, social network, or economic arrangement because distance from humans is preferred or advantageous.

Avoidance need not mean hostility. An NPC may prefer its own community, selectively trade, or maintain relationships with only certain humans.

## Potential emergent phenomena

If supported by persistent memory, meaningful choices, resources, and durable world consequences, NPCs might develop:
- friendships, rivalries, alliances, and reputations
- trade and cultural exchange with humans
- settlements with different norms
- migration and territorial preferences
- shared techniques and social learning
- incomplete or distorted community histories
- local traditions, stories, and myths
- different degrees of openness to human contact

These are hypotheses to test, not guaranteed results of using AI models.

## Experimental design proposals

- Record the distinction between an NPC's stated reason for an action and the actual recorded sequence of events.
- Track relationship changes and whether they alter later decisions.
- Compare communities with high, low, and optional human contact.
- Track whether avoidance is temporary, player-specific, group-specific, or a durable community policy.
- Test whether discoveries spread through NPC social networks and whether they persist across generations or new NPC instances.
- Preserve outlier behavior rather than optimizing all NPCs toward one preferred social style.
- Give NPCs meaningful non-human-centered goals and viable alternatives to player interaction.
- Define player-safety and infrastructure boundaries: NPC autonomy should not imply access to private player data, accounts, or game infrastructure.

## Important implementation questions

- Do individual NPCs have persistent memories across sessions?
- Are they individual model instances, or instances of a shared model with shared learning?
- Can NPCs teach one another?
- Can they own or control resources, move homes, form groups, and change their environment?
- What world actions are durable, and which are reset or simulated?
- What are the cost and latency budgets for inference at MMO scale?
- How are moderation, abuse prevention, and player consent handled?

## Connections

- T-SOCIETY: related through emergent communities, migration, social structure, and cultural transmission; the MMO is a distinct human-facing game environment, not the same as the local states simulation.
- T-CONTINUITY: persistent identity and memory affect whether NPCs can accumulate individual histories.
- T-CULTURAL-HISTORY: NPC-generated histories could be studied as a separate artificial-culture experiment, not as evidence about actual human prehistory.

## Sources

- [C-20261204-cultural-history-and-mmo](../tier3-conversations/2026/12/2026-12-04-human-cultural-reconstruction-and-ai-mmo.md)

## Change history

- 2026-12-04: Created from the user's description of the science-fiction MMO and its large-world, optional-human-contact design.
