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

## Change history

- 2026-12-04: Added the modular storage / memory-tier discussion.
- 2026-12-04: Extended the note with the microSD-array follow-up, the user's requested storage/memory mode switch, and distinctions between swap-backed memory and native GPU VRAM.
