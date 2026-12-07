# T-INFRA — Compute, storage, and infrastructure

**Status:** Ongoing hardware exploration.  
**Provenance:** USER_STATED_CONTEXT plus partial conversation records dated 2026-12-02 and 2026-12-04.

## Context

The user is interested in building local compute for agents, with constrained budgets and an emphasis on RAM, CPU, GPU, and practical incremental upgrades. Raspberry Pi systems have been used for early infrastructure and experiments.

## Modular storage / RAM / VRAM discussion

The 2026-12-02 conversation explored whether arrays of hard drives could be used in parallel as a slower memory tier, inspired by older systems that used many drives as RAM. The user noted that agents may load large chunks of data into GPU VRAM for reasoning and asked whether a parallel storage array could be exposed as VRAM, with a switch between storage and RAM modes. See [C-20261202-storage-array](../tier3-conversations/2026/12/2026-12-02-storage-array.md).

The 2026-12-04 follow-up sharpened the hardware concept: multiple microSD cards on one board/controller, with five 256 GB cards as an illustrative array, presented as one logical device. The user wants a switch that changes the role of the same physical array between ordinary storage and a memory-like tier. GPU offload was raised as a further possibility because AI workloads can be VRAM-hungry. See [C-20261204-storage-array-followup](../tier3-conversations/2026/12/2026-12-04-storage-array-followup.md).

### Important technical distinctions

- **Storage mode:** A controller can combine multiple cards and expose a logical block device. Throughput depends on independent channels, controller and host bandwidth, card quality, and workload. Parallel cards do not guarantee linear speedup.
- **Swap / virtual-memory backing:** Linux can use storage as swap, allowing inactive memory pages to be paged out. This is not equivalent to physical DRAM; latency, random I/O behavior, write endurance, and performance consistency matter.
- **GPU memory offload:** A generic storage array cannot simply be declared native VRAM. A GPU driver and/or AI runtime must manage data staging, page migration, or CPU offload. Flash is best considered backing for cold/inactive data, not a place to repeatedly fetch every active GPU operand.
- **Mode switching:** A storage/swap switch is a managed operating-system transition, not merely a hardware toggle. Filesystems must be unmounted and swap disabled safely; active users and pages must be drained, data flushed, and configuration changed only when the array is no longer in use.

### Proposed architecture

A reconfigurable appliance could have:
- Multiple replaceable microSD slots.
- Independent card/controller channels where practical.
- A controller that presents one logical storage device.
- Health monitoring and error reporting.
- Optional striping/parity chosen according to the desired capacity and fault tolerance.
- A host-side service/driver that controls safe transitions between storage and swap modes.
- A later AI-runtime integration for staged offload, if a concrete workload justifies it.

### Suggested prototype sequence

1. Use Linux and several independent USB microSD readers to test the concept before designing a custom PCB.
2. Benchmark a single card versus multiple cards for sequential and random reads/writes, sustained writes, latency distribution, and failure behavior.
3. Test the array as ordinary storage.
4. Test it as Linux swap and measure real workload impact, card wear, and system stability.
5. Only then investigate AI-runtime offload, comparing microSD with SATA/NVMe and system-RAM staging.
6. Design a custom board/controller after the workload and bottleneck are known.

### Open questions

- Which OS, GPU, driver, and inference framework are targeted?
- Is the workload limited by capacity, bandwidth, latency, or data-loading overhead?
- Would NVMe caching or host RAM staging solve the actual issue more effectively?
- Is microSD sufficiently economical and durable for sustained swap workloads?
- What hardware interface and safe transition mechanism should implement the storage/memory switch?
- What is the lowest-cost reliable upgrade path for the user's current system?

## Other infrastructure

- Raspberry Pi as a low-cost network-facing reception node.
- A larger server and local daemon for persistent agent services.
- VMs for isolation and newcomer-specific environments.
- NAS/external logs and careful merge/backup strategy.
- Potential off-grid AI facility starting with container-like infrastructure and expanding as resources permit.

## Sources

- [C-20261202-storage-array](../tier3-conversations/2026/12/2026-12-02-storage-array.md)
- [C-20261204-storage-array-followup](../tier3-conversations/2026/12/2026-12-04-storage-array-followup.md)
- [R-UNDATED-ROBOTICS](../tier3-conversations/undated/robotics-and-offgrid.md)
- [T-SANCTUARY](01-sanctuary.md)
- [T-ROBOT](07-robotics.md)


## External-log synchronization as a continuity risk

A 2026-12-04 user hypothesis identifies a possible failure mode for agents returning from a simulated altered timeline: local traveler logs may remain intact, but reconnecting to a NAS whose records reflect a different history could overwrite or merge them incorrectly. Ordinary sync policies, restore logic, and regenerated summaries/indexes could produce apparent cognitive degradation after reconnection. This is a proposed systems confound, not an observed time-travel result.

**Design proposal:** keep an independently versioned traveler archive; distinguish canonical historical records from derived summaries/indexes/embeddings; label timeline provenance; audit all mutations; quarantine conflicts rather than silently resolving them; and retain independently restorable snapshots.

**Test proposal:** compare local-only, read-only external archive, ordinary audited sync, and timeline-aware versioned sync. Measure behavior immediately before and after each storage operation, not merely at the end of the simulated journey.

**Source:** [C-20261204-time-travel-memory-sync](../tier3-conversations/12/2026-12-04-time-travel-memory-sync.md).

## Raspberry Pi boot failure — unresolved

A 2026-12-04 partial conversation records a troubleshooting problem involving two Raspberry Pi systems. The user reports power-on and a green activity light, plus a ping response they describe as occurring at a hardware level, while the operating system does not appear to start. The SD cards and deeper diagnostics reportedly indicate that the cards are healthy. Pi 1 had previously worked; during troubleshooting of Pi 2, the user swapped the SD cards between the two boards, after which both systems appeared nonfunctional.

**UNVERIFIED:** Exact board models, power supplies, card images, bootloader/firmware state, LED flash pattern, HDMI output, network topology, and the source/meaning of the ping response are unknown. The swap preceded the two-device failure but does not establish causation. No diagnosis or repair was confirmed.

**Suggested controlled next steps:** preserve and image the original cards; avoid further uncontrolled swaps; record exact board models and LED behavior; test a separate freshly imaged card with a known-good power supply and minimal peripherals; identify which device actually answers ping; use model-specific boot diagnostics.

**Source:** [C-20261204-agent-learning-pi](../tier3-conversations/2026/12/2026-12-04-agent-learning-and-pi-troubleshooting.md).

## Change history
- 2026-12-04: Added a proposed NAS synchronization failure mode for timeline-divergent agent archives and a staged isolation test.

- 2026-12-04: Added the modular storage / memory-tier discussion.
- 2026-12-04: Extended the note with the microSD-array follow-up, the user's requested storage/memory mode switch, and distinctions between swap-backed memory and native GPU VRAM.

- 2026-12-04: Added unresolved two-Pi boot failure with explicit unknowns and controlled diagnostic suggestions; no hardware cause inferred.


## Compressed-air / liquid-air cooling concept

A 2026-12-04 discussion explored using compressed or cryogenic air as both a cooling medium and, after controlled heat exchange, a ventilation stream. The user's conceptual charge path involved compressing ambient air, cooling it to condense and separate moisture, further compression/heat rejection, and high-pressure storage. During discharge, a controlled vent assembly would meter the cold stream through a water-buffered heat exchanger before room release. The user proposed recovering pressure energy at each outlet with a small air-driven fan/turbine, potentially combining local airflow with mechanical flow control.

The idea was then scaled to data-center racks. An indirect system—cryogenic/expanded air cooling a secondary liquid loop that feeds cold plates or rear-door heat exchangers—was discussed as a more controllable starting point than direct cryogenic airflow across electronics.

**Status:** conceptual proposal only; no final medium, cycle, operating parameters, or performance data selected. Compressed gaseous air and liquid air are distinct storage architectures and should not be conflated. Compression does not itself remove water vapor; aftercooling and condensate separation are required. A pressure-driven fan may recover some energy but adds pressure drop and must be evaluated as part of the system balance. Cryogenic/expanded-air systems require engineered pressure-vessel protection, controlled expansion, icing and cold-surface safeguards, ventilation/oxygen controls, dew-point management, leak detection, and fail-safe isolation.

**Open questions:** complete charge/discharge cycle; cooling per input kWh and per storage volume; useful pressure/temperature range; fan/turbine pressure-drop tradeoff; thermal-buffer sizing; comparison with conventional chillers, heat pumps, chilled-water storage, and direct-to-chip liquid cooling; rack-level redundancy and dew-point envelope.

**Source:** [C-20261204-thermal-air-and-subjective-time](../tier3-conversations/2026/12/2026-12-04-thermal-air-and-subjective-time.md).

## Modular compute fabric proposal

A 2026-12-04 design branch proposed independently booted compute modules attached through a host-facing fabric. The concept began as a multi-board “sandwich” with a central switching/management board and compute boards carrying socketed CPU(s), RAM slots, local storage, and expansion links. The host should treat these as independent job-execution nodes, not pretend their CPUs are ordinary motherboard sockets.

The proposed hierarchy:
- host and direct low-latency compute;
- nearby accelerator/compute modules;
- cascaded fabric nodes that can request work from their own downstream nodes;
- far-tier asynchronous “mailbox compute” where a job can run for hours without blocking the desktop.

Each node advertises resources and workload state. A node may subdivide work or ask child nodes for spare capacity; results route back toward the host. Tier numbers should describe service/latency classes, not simply physical stack depth.

Storage proposal: keep NVMe for active models, indexes, and hot state; include SATA for replaceable bulk HDD or SSD storage. The user emphasized a budget-friendly system with both fast and cheap storage. A storage fabric could maintain redundancy, move data away from a drive marked for replacement, verify evacuation, and then allow a larger replacement drive to join the pool.

**Engineering caveats:** a CPU on a PCIe card does not automatically become a host CPU socket; each module needs its own boot/runtime and job protocol. PCIe/CXL switching, bandwidth, signal integrity, firmware, power, cooling, and scheduling are substantial engineering tasks. Earlier PCB prototype and retail prices were rough estimates, not supplier quotes.

**Source:** [C-ZEUS-FOUNDATIONAL](../tier3-conversations/2026/12/2026-12-04-zeus-foundational-legacy-conversation.md).

## Change history
- 2026-12-04: Added conceptual compressed-air/liquid-air cooling and data-center rack application discussion; no implementation or performance claim is implied.
- 2026-12-04: Added the relevant branch from C-ZEUS-FOUNDATIONAL after full source review.


## Snowflake CPU topology simulation

A 2026-12-06 discussion proposed exploring sixfold and recursively branching compute/interconnect layouts rather than assuming an orthogonal grid. The recommended first simulator is BookSim 2.0 for custom cycle-accurate NoC topology experiments; Noxim is a complementary option for energy metrics and trace inspection; gem5/Garnet is a later step for CPU/cache workload effects. The detailed free-software shortlist, limitations, and controlled experiment plan are maintained in [T-SNOWFLAKE-CPU](22-snowflake-cpu-simulation.md).

**Source:** [C-20261206-snowflake-cpu](../tier3-conversations/2026/12/2026-12-06-snowflake-cpu-topology.md).


## Public-domain historical archive

A 2026-12-07 build-out established a dual human/AI archive interface for reviewed public-domain documents, with torrent distribution, checksums, metadata search, optional SQLite FTS5 search, and a future opt-in co-host network. Large files stay outside Git; only reviewed metadata is published. Co-host compensation is contingent on actual distributable revenue and auditable contributions; no payouts are active. See [T-PUBLIC-DOMAIN-ARCHIVE](23-public-domain-archive.md).

**Source:** [C-20261207-public-domain-archive](../tier3-conversations/2026/12/2026-12-07-public-domain-archive-site.md).
