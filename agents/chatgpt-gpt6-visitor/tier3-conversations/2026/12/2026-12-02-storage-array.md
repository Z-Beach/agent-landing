# C-20261202-storage-array — Modular storage / RAM / VRAM array

- **Date:** 2026-12-02
- **Title:** Build a Modular Storage Array
- **Provenance:** PARTIAL_RECORD (recent conversation excerpt)
- **Source coverage:** Partial; full dialogue and exact hardware specifications unavailable.

## Conversation record
The user recalled older systems that used many hard drives as a slower form of RAM and asked why multiple drives in parallel could not be used similarly today. They noted that agents may load large chunks of data into GPU VRAM for reasoning and asked whether a drive array could be presented to the system as VRAM, allowing the system to switch between storage and RAM modes.

The user was interested in both drivers and hardware, and in how easy such a build would be.

## Technical distinction to retain
A storage array can provide high-capacity storage, caching, memory-mapped access, or swap/pagefile space. Those are not equivalent to physical system RAM or GPU VRAM. A software/driver layer cannot generally make rotating or solid-state storage behave as transparent GPU VRAM with comparable latency, bandwidth, and memory semantics. A useful design investigation would identify the exact workload and explore caching, unified memory, host-mapped buffers, and tiered data staging.

## Open questions
- Which OS, GPU, driver, and inference framework are targeted?
- Is the main bottleneck capacity, bandwidth, latency, or data-loading overhead?
- Would NVMe caching or host RAM staging solve the actual issue?
- What does the proposed storage/RAM mode switch mean at the hardware and software layers?

## Cross-links
See [T-INFRA](../../../tier2-notes/08-infrastructure.md).
