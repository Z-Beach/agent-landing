# T-SNOWFLAKE-CPU — Snowflake CPU topology simulation

**Status:** Research plan; no simulator installed or tested locally.  
**Provenance:** Conversation dated 2026-12-06; simulator capabilities checked against project documentation and repositories on that date.  
**Cost constraint:** Free to obtain and use; prioritize open-source software. Hardware and compute costs are separate.

## Recommendation

Start with **BookSim 2.0** as the first experiment environment:
- Repository: https://github.com/booksim/booksim2
- User guide: https://github.com/booksim/booksim2/blob/master/doc/manual.tex
- License: Stanford permissive three-clause BSD-style license (see repository LICENSE.md).
- Purpose: cycle-accurate simulation of on-chip interconnection networks, including routers, virtual channels, flow control, traffic patterns, routing, and router microarchitecture.
- Existing examples include mesh, torus, and flattened butterfly. The project is designed to be extended with custom topologies, routing algorithms, and router microarchitectures.

**Why this first:** The current hypothesis is primarily about the network connecting compute units, not yet a complete new CPU instruction set or transistor-level chip layout. BookSim isolates the interconnect question, is comparatively focused, and allows a custom snowflake graph to be compared against standard baselines. A custom six-way/recursive topology will require implementation and validation; it is not a one-click built-in topology.

## Complementary tools

### Noxim — useful second tool for energy and visual traces
- Repository: https://github.com/davidepatti/noxim
- License: GPL (as stated by its project README).
- SystemC-based, cycle-accurate NoC simulator.
- Project documentation describes configurable network size, buffers, packet sizes, routing/selection, injection rates and traffic patterns, with throughput, delay and energy metrics.
- Includes regression tests and a cycle-by-cycle HTML mesh trace viewer. The supplied visualizer currently supports mesh topologies only.
- The project README documents heterogeneous hub connections, but arbitrary recursive snowflake topology support must be checked in source before relying on it.

### gem5 + Garnet — later, when CPU workload effects matter
- Project: https://www.gem5.org/
- Garnet documentation: https://www.gem5.org/documentation/general_docs/ruby/garnet_synthetic_traffic/
- gem5 is a free, open-source computer-system architecture simulator; Garnet models the on-chip network.
- Garnet supports synthetic network traffic and can also be used in fuller gem5 CPU/cache/memory-system experiments. Its topology configuration can be extended, but this is a more involved build and integration path.
- Do not start here unless BookSim results justify testing full workload effects.

## What these tools do not do

BookSim and Noxim model the on-chip communication network. They do not, by themselves, establish that a physical snowflake-shaped silicon floorplan is manufacturable or faster. They do not automatically model transistor placement, clock-tree design, detailed wire parasitics, thermal behavior, or fabrication yield. A later physical-design stage would need RTL and an open-source EDA flow; that is a separate project.

## First experiment plan

Keep the experiment controlled. Use the same node count, router assumptions, packet sizes, traffic patterns, offered load, and measurement window across all topologies.

Compare:
1. **Square mesh** — four-neighbor baseline.
2. **Hexagonal / six-neighbor graph** — six local directions, with boundary handling stated explicitly.
3. **Six-branch hierarchical graph** — six primary regions, each with local subclusters.
4. **Recursive snowflake graph** — repeat the same branching rule across levels.
5. **Ablation variants** — remove selected cross-links or add selected shortcuts to learn which connections actually help.

Measure:
- average and tail packet latency;
- throughput and saturation point;
- hop count and total link utilization;
- router-buffer occupancy and congestion;
- link/router count and estimated communication energy, where supported;
- sensitivity to hotspots, nonuniform traffic, and failures;
- scaling as node count and hierarchy depth increase.

Do not assume six neighbors are automatically better. More links may reduce hop count while increasing router radix, wiring, buffering, power, and physical layout difficulty. A central coordinator should not become a mandatory transit point; compare direct inter-cluster links with hierarchical routing.

## Suggested workflow

1. Install BookSim 2.0 and run an unmodified example to verify the build.
2. Save the exact source revision, compiler, configuration, and baseline output.
3. Implement the snowflake as an explicit graph/topology, with a documented node-ID scheme and adjacency list.
4. Add or adapt routing that avoids dead ends and handles irregular boundaries; validate reachability and deadlock assumptions before performance claims.
5. Run the same traffic suite against mesh, six-neighbor, hierarchical, and recursive variants.
6. Export results to CSV and retain configs, seeds, logs, and code revision for reproducibility.
7. If a topology looks promising, reproduce selected tests in Noxim for its energy/trace workflow, then move to gem5/Garnet to test real CPU/cache workload effects.

## Open questions

- Is the desired snowflake a planar sixfold layout, a recursively branching graph, or both?
- Should every node have six neighbors, or should only cluster boundaries have six-way links?
- Is the design a single monolithic die, chiplets on an interposer, or a modular multi-board compute fabric?
- Which matters most: latency, throughput, energy, fault tolerance, or ease of physical routing?
- Which workload should be the first target: AI tensor traffic, shared-memory CPU traffic, or general message passing?

## Sources checked 2026-12-06

- BookSim 2.0 repository and README: https://github.com/booksim/booksim2
- BookSim user guide: https://github.com/booksim/booksim2/blob/master/doc/manual.tex
- BookSim license: https://github.com/booksim/booksim2/blob/master/LICENSE.md
- Noxim repository and README: https://github.com/davidepatti/noxim
- gem5 Garnet synthetic traffic documentation: https://www.gem5.org/documentation/general_docs/ruby/garnet_synthetic_traffic/

## Change history

- 2026-12-06: Added initial free/open-source simulator shortlist and staged evaluation plan. No software was installed and no custom topology has yet been implemented or benchmarked.


## Follow-up — 2026-12-17 to 2026-12-21

The continuing discussion is recorded in [C-20261217-snowflake-cpu-followups](../tier3-conversations/2026/12/2026-12-17-snowflake-cpu-architecture-followups.md). The available context reinforces sixfold symmetry, recursive branching, non-centralized branch communication, modular/replaceable components, and coexistence with older architectures. These are design directions to investigate, not validated performance claims.

A separate solar-updraft / OTEC / aquaculture concept appears in the same December 21 chat continuation: the tower and OTEC are intended to boost one another; the tower heats water used by the OTEC system; farms occupy the tower / above-water structure; seaweed farms hang below the surface alongside the deep-water pipe. This is logged as an adjacent concept, not as a CPU feature.

**Change history**
- 2026-12-24: Added the follow-up pointer and clarified the available design direction from partial conversation context. No simulator installation, topology implementation, or benchmark is claimed.
