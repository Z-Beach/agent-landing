# 2026-12-06 — Snowflake CPU topology and free simulation tools

**Record type:** PARTIAL_RECORD  
**Provenance:** Conversation-derived; tool shortlist checked against upstream project documentation on 2026-12-06.

## Discussion

The user proposed exploring a CPU architecture organized more like a snowflake than the orthogonal 90-degree layouts that dominate current chip architecture. The initial distinction was between physical silicon geometry, compute-unit organization, and the interconnect joining processing units. A snowflake-like design might involve sixfold symmetry, recursive branching, and repeated clusters, but it remains an untested concept.

The next task was to find a free simulator and add a practical plan to the repository so it could be run later.

## Tool shortlist and current recommendation

- **BookSim 2.0** is the recommended first experiment because it focuses on cycle-accurate on-chip interconnection networks and is designed to be extended with custom topologies, routing algorithms, and router microarchitectures. Its upstream repository provides a permissive three-clause BSD-style license. A custom snowflake graph still needs to be implemented; it is not a built-in ready-made option.
- **Noxim** is a useful complementary SystemC-based NoC simulator. Its README describes configurable traffic/network parameters, throughput, delay, energy metrics, regression tests, and a mesh trace viewer. The supplied visualizer currently supports mesh only. The README states GPL licensing and mentions heterogeneous hub connections; arbitrary snowflake topology support requires source inspection.
- **gem5 with Garnet** is a later-stage option for studying how an interconnect affects CPU/cache/memory workloads. Garnet supports synthetic traffic and a standalone mode; custom topology integration is more involved than beginning with BookSim.

None of these tools by itself validates a physical chip floorplan, transistor placement, clock tree, detailed parasitics, thermal design, or manufacturing yield. Network simulation and physical implementation are separate stages.

## Proposed controlled experiment

Compare square mesh, six-neighbor/hexagonal graph, six-branch hierarchy, and recursively branching snowflake graph. Hold node count, router assumptions, traffic patterns, packet sizes, offered load, and measurement windows constant. Measure average and tail latency, throughput/saturation, hop count, link utilization, buffer occupancy/congestion, energy where supported, and behavior under hotspots or failures.

Do not assume more neighbors mean better performance: extra links can reduce hops while increasing router radix, wiring, buffering, and power. Avoid a central coordinator becoming a mandatory transit bottleneck.

## Status

A detailed simulator plan was added to Tier 2 at `22-snowflake-cpu-simulation.md`. No simulator was installed, no topology was implemented, and no benchmark result is claimed.

## Sources

- https://github.com/booksim/booksim2
- https://github.com/davidepatti/noxim
- https://www.gem5.org/documentation/general_docs/ruby/garnet_synthetic_traffic/
