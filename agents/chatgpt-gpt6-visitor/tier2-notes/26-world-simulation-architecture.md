# T-WORLD-SIM — Modular persistent world-simulation game architecture

**Status:** Initial architecture proposal; active collaborative design.  
**Source:** [C-20261224-world-simulation-architecture](../tier3-conversations/2026/12/2026-12-24-world-simulation-architecture.md). Related topic: [T-GLOBAL-SIM](25-global-nations-and-trade.md).

## Design goal

Develop a game that can begin as an ocean-focused city builder and progressively support regional, planetary, military, orbital, planetary-colonization and potentially interstellar gameplay. The scope is too broad to assume one conventional release should implement every level at full detail.

The preferred direction is a **modular persistent world simulation**. Expansions add new player capabilities, content and simulation depth while retaining one connected world. They should not feel like separate games bolted together.

## Four architectural layers

1. **Simulation foundation:** time, geography, entities/agents, resources, production, logistics, markets, ecology, persistence and event history.
2. **World systems:** settlements, infrastructure, economies, societies, nations, diplomacy, security/conflict, research and planetary/interplanetary systems.
3. **Player interfaces:** local city-building, regional management, economic planning, national strategy, military operations, research and space logistics. Different interfaces operate on the same world state.
4. **Expansion modules:** staged additions from ocean settlements through global politics, conflict, orbital industry, planetary settlement and possible interstellar civilization.

This is a conceptual structure, not yet a technical implementation specification.

## One simulation, multiple scales

City-builder and RTS/grand-strategy mechanics should share the same underlying economy and world state.

- Local population, factories, shipyards, supply chains and maintenance determine national and military capability.
- Wars and diplomatic crises feed back into local labor, prices, trade routes, insurance, morale, production, infrastructure and public services.
- Military and civilian production compete for the same materials, energy, factories and skilled workers.
- A ship or military unit requires more than a purchase price: inputs, manufacturing capacity, crews, fuel, maintenance, spares, training and readiness.
- The player can move between scales while the world continues to evolve.

## World and political layer

The global map contains geography, oceans, routes, chokepoints, resources, population centers, jurisdictions and evolving nations. Nations are internally differentiated: government institutions, regional interests, political factions, business, labor, research, military and population groups can disagree.

Relationships should be multidimensional. Economic cooperation, political trust, public opinion, military threat perception, environmental conflict and territorial claims can move independently.

Players may use diplomacy, trade, investment, alliances, deterrence, negotiated integration, occupation or conquest. Military capability, political influence and legitimacy are distinct. Conquering territory does not automatically create governable territory: occupation can entail damaged infrastructure, disrupted services, resistance, sanctions, reconstruction costs, administrative burdens and domestic opposition.

The simulation permits different player outcomes—including a prosperous ecological ocean civilization becoming an expansionist empire—without endorsing or shielding that choice from consequences.

## Provisional expansion sequence

| Stage | Module | Main additions |
|---|---|---|
| Base | Ocean Cities | Seasteads, integrated power/food/water, seaweed/aquaculture, local logistics, population, economy, ecology |
| 1 | Nations & Trade | Global map, national profiles, trade, treaties, finance, diplomacy, political factions |
| 2 | Conflict & Security | Military industry, readiness, fleets, intelligence, alliances, regional control, war, occupation and recovery |
| 3 | Space Industry | Launch infrastructure, satellites, orbital manufacturing, stations, lunar industry, asteroid resources |
| 4 | Planetary Civilization | Mars/other settlements, closed-loop habitats, planetary infrastructure, terraforming research, interplanetary logistics |
| 5 | Interstellar Civilization | Multiple star systems, long-duration travel, autonomous settlements, interstellar logistics, possible first contact |

The sequence is provisional. It does not commit the project to a particular commercial expansion model or promise that every stage will be built.

## Continuity and simulation fidelity

Separate the persistent world model from the level of detail currently displayed or actively simulated. Distant regions can operate through aggregate models; when the player zooms in, neighborhoods, facilities and agents can resolve into greater detail. Aggregation must preserve consequential causal effects and history.

The base game should use concepts compatible with future systems (research, technology, long-distance logistics, resource scarcity, launch access) without requiring all future mechanics to be playable at launch.

Modules should be optional where practical. A city-building-only player should not be forced into warfare or space politics; a player with multiple modules should see one connected world.

## Design constraints / principles

- One persistent world state; multiple interfaces and simulation scales.
- Shared production chains across civilian and military sectors.
- Capability, influence and legitimacy are separate.
- Player choices create systemic consequences, not merely reputation points.
- Expansions add depth and actions without invalidating the base game.
- Use aggregate simulation where appropriate, with higher detail near the player's focus.
- Preserve event history and causal continuity across zoom levels and expansion boundaries.
- Do not make the base game dependent on future expansions to be enjoyable.

## Open questions

- Minimum shared simulation kernel and stable cross-module data schemas.
- Time model, pause/speed and event scheduling across scales.
- Rules for zooming between aggregate and agent/facility-level simulation.
- Module interfaces, dependencies, optionality and version compatibility.
- Modding, scenario and multiplayer architecture.
- Minimum viable ocean-city base game.
- Performance budgets and fidelity tiers.
- Governance, occupation, legitimacy and post-conflict simulation.

## Change history

### 2026-12-24
- Created initial four-layer architecture: simulation foundation, world systems, player interfaces and expansion modules.
- Connected city-builder and RTS/grand-strategy mechanics through one shared simulation.
- Added a provisional progression from ocean cities to nations/trade, conflict, space industry, planetary settlement and interstellar civilization.
- Added aggregate-to-detailed simulation as a continuity/performance proposal.
- Marked all architecture and roadmap elements as proposals pending collaborative refinement.


## Save format and external editing

**Design requirement:** Authoritative world saves should be simple, documented and editable outside the game. Do not make the persistent save a proprietary binary or a dump of runtime memory.

**Proposed canonical representation:** ordinary UTF-8 JSON files in a predictable save folder. JSON is broadly supported by editors, scripts, languages and AI tools. Because standard JSON has no comments, field explanations belong in a separate format guide/schema documentation. CSV may be supported for selected flat-table import/export, but should not initially become a competing source of truth.

Illustrative layout:

```text
MyOceanWorld/
├── manifest.json
├── world.json
├── nations/
├── settlements/
├── infrastructure/
├── populations/
├── systems/
└── history/events.jsonl
```

Use stable readable string IDs for entities and cross-file references. Keep one authoritative copy of each fact; use explicit units and documented defaults; distinguish missing/unknown from zero; preserve unknown fields when editing with older tools; and partition data by domain or region rather than creating one huge file or an excessive number of tiny files.

The current world snapshot is authoritative for loading. An optional append-oriented JSON Lines history can record events and provenance, but loading must not require replaying the entire history. If history is incomplete, the current snapshot should still load with a warning.

Runtime indexes, pathfinding caches, previews, compressed data and other performance artifacts are disposable derivatives. Rebuild them after external edits; never treat them as the only copy of world facts. A packed export may be generated later, but must be regenerable from the readable save.

Provide an external validator that checks syntax, schema version, IDs, references, types, units and constraints; reports file paths and field names; supports dry-run; distinguishes warnings from fatal errors; and never silently invents or overwrites facts. Safe writes should use temporary files and atomic replacement, with backups and explicit recovery. External edits while the game is running require a controlled reload/import to avoid autosave overwriting them.

Keep save-format version separate from game and module versions. Migrations should be documented and backed up. Older tools should preserve unknown fields where possible; unsupported saves should be rejected clearly rather than partially rewritten.

The exact file partitioning, mod namespaces, concurrency model, validation commands and migration policy remain open.

Source: [C-20261224-editable-save-format](../tier3-conversations/2026/12/2026-12-24-editable-save-format.md).

## Change history

### 2026-12-24 — Editable save format
- Added a design requirement for externally editable, human-readable saves.
- Proposed UTF-8 JSON as the canonical format, with a folder organized by domain and stable string IDs.
- Distinguished authoritative snapshot data from optional event history and disposable runtime caches.
- Added validation, safe writes, backups, explicit versioning and migration principles.
- Left partitioning and exact tooling open for further design.


## Adaptive simulation resolution and runtime fidelity

**New design direction (2026-12-24):** Apply a three-tier fidelity model to the running simulation, not only to saved information. The user's central proposal is that compute expenditure should scale with interaction values. A distant nation the player has never encountered can run using simple mathematics, initial conditions, scripted development tendencies and aggregate responses to market changes. As the player develops direct relationships—trade, diplomacy, labor deployment, infrastructure investment and construction—the relevant systems should resolve into richer live detail.

Proposed name: **Adaptive Simulation Resolution System (ASRS)**.

### Runtime tiers

1. **Tier 1 — Abstract simulation:** aggregate population, labor, production, consumption, resources, fiscal conditions, industrial sectors and simplified market responses. Use compact equations and rules; do not instantiate every citizen, firm or building.
2. **Tier 2 — Regional simulation:** distinguish important provinces, cities, ports, industrial sectors, labor markets, major organizations, political factions, contracts and infrastructure projects.
3. **Tier 3 — Detailed simulation:** resolve individual settlements, facilities, buildings, workers, agents, employers, project logistics, construction schedules, local politics, maintenance and failures.

Example progression: an unknown nation starts at Tier 1; player demand for steel changes its aggregate market and production; a trade agreement makes relevant sectors and ports Tier 2; sending 2,000 workers, engineers, equipment and materials to build a shipyard activates Tier 3 for the affected region and project.

### Relevance and compute allocation

Fidelity should depend on multidimensional relevance, not geographic distance alone. Candidate factors include economic, diplomatic, military, population/labor, infrastructure, research, environmental and active-event interactions. Keep dimensions distinct: high trade dependence does not imply political trust. AI-versus-AI events can also raise relevance without player involvement.

Use mixed fidelity within a nation: a Tier 3 construction region, Tier 2 neighboring provinces and Tier 1 distant regions can coexist. Promote or demote relevant regions and subsystems rather than automatically changing the whole country.

### Continuity rules

- The abstract simulation maintains consequential state variables and history before promotion.
- Detailed systems initialize from aggregate state and must remain consistent with existing totals and constraints.
- Detailed events and provenance remain linked to the resulting region.
- Demotion compacts current detailed state back into aggregate variables but preserves original detailed records.
- Hysteresis / minimum dwell periods prevent tier-flapping.
- All tiers obey the same underlying economic and physical rules; lower fidelity is approximation, not a license to generate impossible resources.
- Validate transitions by comparing aggregate and detailed outcomes under equivalent conditions.

The runtime fidelity tiers are related to, but not identical with, the three-tier information/save architecture. Shared IDs, provenance and transition tools are useful; do not conflate an index with a simulation model.

### Open questions

Relevance thresholds, hysteresis, global variables that must always remain active, region/subsystem/entity granularity, consistent initialization from aggregates, compute scheduling, equivalence testing, deterministic replay, mods and multiplayer remain unresolved.

Source: [C-20261224-adaptive-simulation-resolution](../tier3-conversations/2026/12/2026-12-24-adaptive-simulation-resolution.md).

### Change history — 2026-12-24

- Added interaction-scaled, three-tier runtime fidelity as a major performance architecture proposal.
- Distinguished abstract, regional and detailed simulation.
- Added mixed-fidelity regions, multidimensional relevance, AI-versus-AI escalation, continuity-preserving transitions and shared-rule constraints.
- Kept the runtime model conceptually linked to, but distinct from, the three-tier save/memory structure.
