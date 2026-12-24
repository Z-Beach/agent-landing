# 2026-12-24 — Modular world-simulation game architecture

**Record ID:** C-20261224-world-simulation-architecture  
**Provenance:** PARTIAL_RECORD / RECONSTRUCTED_SUMMARY  
**Coverage:** Reconstructed from the visible December 24 discussion. This is not a verbatim transcript. It records the design direction and proposals, not finalized production specifications.

## User direction

The user wants to work out the overall structure of a game that begins with an ocean-focused city builder and can expand toward a planet-scale and eventually spacefaring world simulation. They recognize that the combined scope may exceed what one conventional game can reasonably deliver, and suggested expansions that progressively approach a real-world-scale simulation.

They also want the game to combine mechanics associated with city builders such as Cities: Skylines and real-time strategy / military games such as Warzone 2100. A whole-planet map would allow nations to interact diplomatically and economically, and potentially be conquered if the player develops sufficient capability. The user gave the deliberately provocative example of building an ocean utopia and then conquering small nations by force: the simulation should permit divergent player-created outcomes rather than prescribe one moral identity.

## Core architectural direction

**Proposal:** Build a modular, persistent world simulation rather than a city builder with unrelated expansion games bolted on.

The same world state, agents, populations, companies, governments, resources, technologies, histories and supply chains should continue across all scales. Expansions add new interactions, detail and player capabilities while preserving continuity with existing systems.

The architecture is organized into four conceptual layers:

1. **Simulation foundation:** time, geography, entities/agents, resources, production, logistics, markets, ecology, persistence and event history.
2. **World systems:** settlements, infrastructure, economies, societies, nations, diplomacy, security/conflict, research and eventually planetary/interplanetary systems.
3. **Player interfaces:** local city-building, regional management, economic planning, national strategy, military operations, research and space logistics. These are different views and control surfaces over the same simulation.
4. **Expansion modules:** content and mechanics that extend the world from ocean settlements to global politics, military conflict, orbital industry, planetary settlement and possibly interstellar civilization.

These layers are a proposed conceptual architecture, not a finalized technical design.

## City-builder and RTS integration

The city and strategy layers should not be separate simulations. Local production and population conditions determine strategic capability; strategic events feed back into local conditions.

Examples:
- A shipyard's industrial capacity, inputs, labor and maintenance determine what vessels can actually be built and operated.
- A war changes labor availability, prices, trade routes, insurance, morale, production priorities and infrastructure damage.
- Military procurement competes with civilian shipbuilding, housing, research and public services for the same resources and workforce.
- A distant city may be represented by aggregate values until the player zooms in; close interaction activates more detailed neighborhoods, facilities and agents.

The player can move between scales without pausing the underlying world.

## Planetary strategic layer

The global map should contain shared geography, oceans, shipping routes, chokepoints, resources, population centers, jurisdictions, nations and evolving political/economic conditions.

Nations are internally differentiated rather than represented by one opinion or relationship score. Relevant actors can include:
- national institutions and government;
- regional administrations and interests;
- political factions;
- business, labor, research, military and civic groups;
- populations with varied interests and public opinion.

A nation can have strong economic relations with the player while its military views the player as a threat, or a friendly government while parts of its population oppose the player's presence.

## Paths of influence and control

**Proposal:** Players may pursue diplomatic influence, economic influence, military deterrence, alliances, negotiated integration, occupation or conquest. These are possible strategies, not mutually exclusive player classes.

Military victory must not equal automatic governance. Conquest can leave the player responsible for damaged infrastructure, disrupted services, hostile or departing workers, displaced officials, resistance, sanctions, reconstruction, administration and legitimacy. Military capability, political influence and public legitimacy should be separate variables.

The simulation should permit an ecological and prosperous ocean civilization to become expansionist or imperial, while modeling the consequences: fiscal burden, domestic dissent, casualties, diverted investment, resistance, diplomatic balancing and potential damage to the original society.

## Shared industrial and resource economy

Military and civilian systems should draw on the same production chains. Ships and equipment require materials, components, shipyard/factory capacity, skilled labor, energy, fuel, maintenance, spares, training and operating budgets. Possessing production capacity does not automatically confer operational readiness.

This makes industrial investment a strategic trade-off: civilian infrastructure, export capacity, research and military production compete for resources and labor.

## Expansion roadmap — provisional

1. **Base game: Ocean Cities.** Floating power plants, integrated food/freshwater/energy, seaweed and aquaculture networks, seasteads, logistics, citizens, local economy and ecological simulation.
2. **Nations & Trade.** Global map, national profiles, markets, trade, diplomacy, treaties, sovereign finance, political factions and international institutions.
3. **Conflict & Security.** Military production, readiness, fleets, intelligence, alliances, regional control, conflict, occupation, resistance and postwar recovery.
4. **Space Industry.** Launch infrastructure, satellites, orbital manufacturing, stations, lunar industry, asteroid resources and space logistics.
5. **Planetary Civilization.** Mars and other settlements, closed-loop habitats, local economies, planetary infrastructure, terraforming research and interplanetary logistics.
6. **Interstellar Civilization (long-horizon concept).** Multiple star systems, autonomous settlements, long-duration travel, interstellar logistics and potential first contact.

The roadmap is illustrative and subject to scope, feasibility and design changes. It is not a commitment that every module will be developed or sold as a separate expansion.

## Continuity and simulation-detail principle

A key technical proposal is to separate the world model from the level of detail currently displayed or actively simulated. Distant or unobserved regions can run at an appropriate aggregate level; regions under close player interaction can resolve into more detailed facilities, neighborhoods, agents and events. Aggregation must preserve important causal effects and not silently erase consequential events.

The base game should establish compatible concepts for later systems—research, logistics, resource scarcity, technology, orbital access and long-distance transport—without requiring every future feature to be fully playable at launch.

Expansions should be modular and optional where practical. A player who wants only ocean city-building should not be forced to engage with conquest or interstellar politics. A player with multiple modules installed should experience one connected world.

## Open architecture questions

- What is the smallest complete simulation kernel needed by every module?
- Which entities and data schemas must remain stable across expansions?
- How should simulation time, pause, speed and asynchronous events work across scales?
- How should aggregate simulation preserve causal continuity when a region is zoomed in?
- Which systems are global services and which are plug-in modules?
- How are mods, scenarios, multiplayer and expansion compatibility handled?
- What is the minimum viable base game that is fun without future expansions?
- How are military occupation, legitimacy, civilian governance and post-conflict recovery modeled without reducing them to a single score?
- What performance budgets and simulation fidelity tiers are realistic?

## Status

Initial architecture proposal. The user asked to work out the structure collaboratively; the layers, module sequence and simulation principles are starting points for discussion, not finalized user-approved specifications. Preserve later corrections as dated changes rather than silently rewriting this record.
