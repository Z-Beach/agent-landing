# 2026-12-24 — Adaptive simulation resolution and three-tier runtime fidelity

**Record ID:** C-20261224-adaptive-simulation-resolution  
**Provenance:** PARTIAL_RECORD / RECONSTRUCTED_SUMMARY  
**Coverage:** Reconstructed from the visible December 24 discussion. This is a design record, not a verbatim transcript or implemented specification.

## User's proposal

The user asked whether the game's three-tier information architecture could also be used to determine how much computational detail is spent simulating each part of the world.

Their example: a distant nation the player has never encountered and has not seen in the diplomacy interface should run using simple mathematics and scripted starting conditions, development tendencies and market responses. If the player develops a direct, sustained relationship with that nation—sending labor forces, building infrastructure and expanding trade—the simulation should load much richer live detail. Compute expenditure should scale with interaction.

## Core design direction

**Proposal: Adaptive Simulation Resolution System (ASRS).**

The world exists continuously at a shared conceptual level, but the engine resolves each region and system at the fidelity justified by its current relevance, interactions and active events. Greater interaction causes more computational detail to be activated; reduced relevance allows detail to be compacted back into aggregate simulation without erasing consequential history.

This is not a player-visibility or map-distance system alone. A nation on the far side of the planet can deserve high fidelity because of trade, diplomacy, military conflict, migration, infrastructure investment or research. Conversely, an adjacent nation may remain abstract if nothing important is happening there.

## Three proposed runtime tiers

### Tier 1 — Abstract simulation

For distant, low-interaction nations and regions.

- Aggregate population, labor, production, consumption, resources and fiscal values.
- Sector-level industry and infrastructure capacity.
- Scripted or rule-based development tendencies and initial conditions.
- Simplified market response, trade balances and event probabilities.
- Political direction and national behavior represented by compact variables and rules.
- No requirement to instantiate every citizen, firm, building or conversation.

The user explicitly described this as simple mathematics: start from X settings, follow a Y development path, and respond to user-driven market changes in Z ways. It must still obey the same world rules as higher-fidelity simulation.

### Tier 2 — Regional simulation

For nations or regions with growing economic, diplomatic, social or strategic relevance.

- Distinguish major provinces, cities, ports or industrial regions.
- Track important sectors, labor markets, migration and infrastructure projects separately.
- Represent major organizations, political factions and contracts.
- Track specific trade routes and bottlenecks.
- Resolve regional effects without necessarily simulating every building or person.

### Tier 3 — Detailed simulation

For regions with sustained, consequential direct interaction or active events.

- Individual settlements, facilities, buildings and construction projects.
- More detailed workers, agents, employers, crews and relationships.
- Project-level material flows, logistics, schedules and construction progress.
- Local political responses, labor disputes, public opinion and negotiations.
- Detailed maintenance, failures, inspections and supply chains.

Example escalation: a distant nation initially runs as aggregate national variables; player demand for steel changes its market and industrial totals at Tier 1; a trade agreement promotes its relevant industry and ports to Tier 2; sending 2,000 workers, engineers, equipment and materials to build a shipyard activates Tier 3 for the affected region and project.

## Interaction-driven relevance

Simulation fidelity should be selected by a multidimensional relevance model, not simple geographic distance or a single relationship score. Candidate inputs:

- Economic: trade volume, dependency, investment, credit and contracts.
- Diplomatic: treaties, negotiations, trust, disputes and alliances.
- Military: threats, defense commitments, mobilization and conflict.
- Population: labor deployment, migration, tourism and displacement.
- Infrastructure: construction, shared utilities, ports and transport links.
- Research: technology exchange, joint projects and intellectual dependencies.
- Environmental: shared oceans, watersheds, pollution, fisheries and climate effects.
- Active events: disasters, strikes, defaults, political crises or rapidly changing conditions.

These dimensions should remain separately observable. High economic relevance does not imply diplomatic trust; a nation may be a major supplier and a strategic rival simultaneously.

The player must not be the only source of relevance. AI-controlled nations can create wars, alliances, industrial competition or crises with one another, triggering higher fidelity even when the player is not involved.

## Partial and mixed-fidelity simulation

Do not promote or demote only at whole-nation granularity. A single nation may contain:
- a Tier 3 coastal construction and port region;
- Tier 2 surrounding provinces and industrial corridors;
- Tier 1 distant provinces and national background systems.

The engine should allocate detail to the affected area and systems rather than needlessly resolving the entire country.

## Fidelity transitions and continuity

Upgrading fidelity must not create a new or contradictory world.

1. The abstract model continuously maintains consequential state variables and event history.
2. On promotion, detailed systems initialize from those aggregate values.
3. Regional distributions, organizations and agents are generated or resolved consistently with existing totals and constraints.
4. Historical events and provenance remain accessible to the detailed model.
5. The newly active detailed systems become authoritative for the variables they resolve, while aggregate models continue to represent the rest.
6. On demotion, detailed state is summarized back into aggregate variables; original detailed records remain archived and linked.

Use hysteresis and minimum residence times or thresholds so ordinary fluctuations do not cause constant tier switching. Promotions should be responsive to sustained relevance or urgent events; demotions should be conservative.

## Shared rules and validation

Lower fidelity is a computational approximation, not permission to cheat. Abstract and detailed models must obey the same economic, physical and institutional constraints. For example, an abstract nation cannot generate unlimited steel merely because its factories are represented by a few equations.

The design needs consistency tests: aggregate production, resource balances, labor constraints, prices and project outcomes should remain within defined tolerances when comparing an abstract run with a more detailed run under equivalent conditions.

## Relationship to the three-tier information architecture

The runtime tiers are conceptually compatible with the three-tier save/memory architecture but are not identical to it:

- Information Tier 1 (index/pointers) is not itself the Tier 1 simulation.
- Information Tier 2 (organized state) is not identical to regional simulation.
- Information Tier 3 (detailed records) is not identical to detailed runtime simulation.

They can share conventions, identifiers, provenance and transition tooling. The save architecture preserves authoritative state and history; the runtime fidelity system decides how much detail to actively calculate.

## Open questions

- Exact relevance score, thresholds and hysteresis policy.
- Which variables must always be globally maintained at Tier 1.
- Whether fidelity is assigned by region, subsystem, entity or a combination.
- How to create consistent regional distributions when promoting an aggregate nation.
- How to validate equivalence and prevent exploitative tier-transition effects.
- How simulation scheduling and compute budgets are allocated across active regions.
- How multiplayer, mods and deterministic replay interact with adaptive fidelity.

## Status

The user proposed interaction-scaled computation; the three-tier runtime structure and Adaptive Simulation Resolution System name are architectural proposals developed in response. The direction is promising but not a finalized specification or implemented engine feature. Preserve the distinction between the user's core idea and the technical mechanisms proposed to realize it.
