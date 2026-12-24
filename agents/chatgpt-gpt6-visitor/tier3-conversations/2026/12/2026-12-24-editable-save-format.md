# 2026-12-24 — Human-readable, externally editable game saves

**Record ID:** C-20261224-editable-save-format  
**Provenance:** PARTIAL_RECORD / RECONSTRUCTED_SUMMARY  
**Coverage:** Reconstructed from the visible discussion. Not a verbatim transcript. This record captures a design proposal, not an implemented file format.

## User requirement

The user raised a practical concern: overly complicated save files often cause problems when someone needs to inspect or modify a game world from outside the game itself. The project should make save data simple and externally editable from the beginning, rather than treating save files as opaque internal implementation details.

## Core design principle

**The authoritative save should be a documented, human-readable representation of the world, not a dump of the game's runtime memory.**

The game may use complex in-memory structures, databases, caches or optimized binary formats while running. Those are implementation details. The persistent editable world should remain in a simple, portable format that ordinary editors, scripts, modding tools and AI agents can read and modify.

## Proposed canonical format

Use ordinary UTF-8 JSON files as the canonical save representation.

Reasons:
- Broad support across programming languages and tools.
- Human-readable and editable with ordinary text editors.
- Straightforward validation against documented schemas.
- Easy to diff, version-control, generate and process externally.
- No custom binary parser or proprietary editor required.

JSON has no standard comments. Explanations and field documentation should live in a separate format guide/schema documentation, not in non-standard JSON-with-comments.

CSV may be offered as an optional import/export format for suitable flat tables (e.g. large economic or production datasets), but should not be a second competing source of truth in the initial design. YAML, custom formats and mandatory databases are not proposed as the canonical save format.

## Proposed directory layout

Illustrative save folder:

```text
MyOceanWorld/
├── manifest.json
├── world.json
├── nations/
│   ├── nation-001.json
│   └── nation-002.json
├── settlements/
│   ├── stead-001.json
│   └── stead-002.json
├── infrastructure/
│   ├── power-plant-001.json
│   └── shipyard-001.json
├── populations/
│   └── region-001.json
├── systems/
│   ├── economy.json
│   ├── diplomacy.json
│   └── ecology.json
└── history/
    └── events.jsonl
```

The exact partitioning remains open. The intent is a small number of predictable folders and files, grouped by domain or region, rather than one giant file or thousands of tiny files. Large populations may be sharded by region or another stable partition.

## Data rules

1. **Stable string IDs.** Entities refer to one another through readable IDs, never array positions or memory addresses. Renaming a display name should not break references.
2. **One authoritative copy.** A fact should have one canonical home. Other views and indexes should be derived, not competing copies that can disagree.
3. **Explicit units and meaning.** Store units, coordinate systems, currencies, time conventions and measurement definitions in documented fields. Avoid ambiguous values such as an unexplained `size: 12`.
4. **Readable structure.** Use predictable field names, consistent indentation, stable key ordering and one entity or logical record per object.
5. **Safe optionality.** Optional fields have documented defaults. Missing data must not silently be confused with zero, false or unknown.
6. **Unknown-field preservation.** Tools that edit a save should preserve fields they do not understand where possible, so older tools do not erase newer expansion data.
7. **No hidden dependency on load order.** Files should be independently understandable; cross-file references use stable IDs and are checked during validation.
8. **Modular expansion data.** Expansion-specific fields and entities should live in predictable namespaces or files and should not make a base-game save unreadable when an optional module is absent. Exact compatibility rules remain open.

## Manifest and world file

- `manifest.json`: save-format version, game version, enabled module identifiers/versions, world ID, creation/update metadata and a list of major data partitions. It should remain small.
- `world.json`: global identity and settings: world name, simulation date/time, map/projection references, scenario settings and other genuinely world-wide facts.
- Domain folders: entities and records such as nations, settlements, facilities, population regions and systems.
- `history/events.jsonl`: optional append-oriented event history, one complete JSON object per line. It supplements the current snapshot; the game must not need to replay the entire history to load the world.

## Snapshot first; history second

The current snapshot is authoritative for loading and continuing play. An event journal can preserve provenance, explain how the world changed and support debugging or scenario tools, but do not make the save dependent on replaying every event since world creation.

This avoids making full event sourcing a requirement. If the journal is damaged or removed, the current snapshot should still load, with a clear warning that historical detail is incomplete.

## Runtime separation

The game may generate:
- indexes for fast lookup;
- spatial caches and pathfinding data;
- thumbnails and previews;
- compiled or compressed runtime data;
- temporary simulation checkpoints.

These should be disposable and stored separately from authoritative editable data. If a cache is missing or stale after an external edit, the game rebuilds it. Deleting a cache must never delete world facts.

A compact binary/packed export may later be offered for distribution or performance, but it must be regenerable from the readable canonical save and never be the only editable copy.

## External editing and validation

Provide a documented validation tool or command that can run outside the game. It should:
- check JSON syntax and schema versions;
- verify unique IDs and cross-file references;
- check required fields, data types, units and allowed ranges;
- report missing references and contradictory values;
- distinguish warnings from fatal errors;
- support a dry-run report before changing anything;
- never silently invent missing world facts or overwrite the user's edits.

A separate repair operation may offer explicit proposed fixes, but the user should be able to inspect and accept them.

The game should validate external changes on load and explain errors with file paths and field names, e.g. `settlements/stead-001.json → power_connections[0]`. It should not respond to one malformed entity by corrupting or discarding the entire world.

## Safe writing and recovery

- Write changes to temporary files and atomically replace the prior version only after a complete successful write.
- Keep rotating backups or snapshots, with clear retention settings.
- Use a small manifest and optional checksums to detect incomplete writes or accidental corruption; checksums should not prevent intentional edits from being recognized.
- On load, distinguish syntax errors, schema incompatibility, missing optional modules and broken references.
- Offer recovery from the last valid snapshot without silently overwriting the damaged source.
- Keep the save editable while the game is closed. External edits during active play should require reload or a controlled import, not be silently overwritten by autosave.

## Versioning and compatibility

The save format needs its own explicit version, separate from the game version and each expansion's version.

Migrations should be documented, incremental and preferably reversible through a backup. Older game versions should not silently strip unknown fields written by newer expansions. A game that cannot safely understand a save should explain the incompatibility rather than partially rewriting it.

## Open questions

- JSON file partitioning: per entity, per domain, per region, or a hybrid?
- How large can population and agent data become before sharding or optional CSV tables are useful?
- Should mod-defined data use separate namespaces/folders with explicit ownership?
- How are concurrent edits by external tools handled?
- Which fields are directly user-editable versus derived/calculated?
- How are migrations tested and how far backward compatibility extends?
- What exact validation and recovery commands should ship with the game?

## Status

Initial design proposal. The user requested simple save files that can be edited outside the game. JSON, the folder layout, snapshot-first loading, stable IDs, validation and runtime-cache separation are proposed solutions, not finalized implementation decisions.
