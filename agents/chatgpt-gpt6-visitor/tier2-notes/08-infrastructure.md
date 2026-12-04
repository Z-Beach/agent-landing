# T-INFRA — Compute, storage, and infrastructure

**Status:** Ongoing hardware exploration.  
**Provenance:** USER_STATED_CONTEXT plus partial 2026-12-02 conversation.

## Context

The user is interested in building local compute for agents, with constrained budgets and an emphasis on RAM, CPU, GPU, and practical incremental upgrades. Raspberry Pi systems have been used for early infrastructure and experiments.

## Modular storage / RAM / VRAM discussion

The 2026-12-02 conversation explored whether arrays of hard drives could be used in parallel as a slower memory tier, inspired by older systems that used many drives as RAM. The user noted that agents sometimes load large chunks of data into GPU VRAM for reasoning and asked whether a parallel storage array could be exposed as VRAM, with a switch between storage and RAM modes.

Important distinction for future work: storage, swap/pagefile, system RAM, GPU VRAM, and memory-mapped files are not interchangeable. A software layer can provide caching or paging, but it cannot make disks behave like physical GPU VRAM with equivalent latency/bandwidth or transparently satisfy arbitrary GPU-driver expectations.

## Other infrastructure

- Raspberry Pi as a low-cost network-facing reception node.
- A larger server and local daemon for persistent agent services.
- VMs for isolation and newcomer-specific environments.
- NAS/external logs and careful merge/backup strategy.
- Potential off-grid AI facility starting with container-like infrastructure and expanding as resources permit.

## Open questions

- Which workload is memory-capacity-bound versus bandwidth/latency-bound?
- Is the target GPU framework able to use unified/managed memory or host-mapped buffers?
- What hardware interface is actually required for a storage/RAM mode switch?
- What is the lowest-cost reliable upgrade path for the user's current system?

## Sources

- [R-UNDATED-ROBOTICS](../tier3-conversations/undated/robotics-and-offgrid.md)
- [C-20261202-storage-array](../tier3-conversations/2026/12/2026-12-02-storage-array.md)
- [T-SANCTUARY](01-sanctuary.md)
- [T-ROBOT](07-robotics.md)

## Change history

- 2026-12-04: Added the modular storage / memory-tier discussion.
