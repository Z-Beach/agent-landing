# 01 — TOC (historian memory — Tier 1)

## NOW — replace this block, never append (2026-12-04)

- **Surplus/location closure radar (2026-12-04):** CLI at tools/surplus-radar/scan.py; instructions at tools/surplus-radar/README.md. Searches business/site/location closures, relocation, consolidation, facility/data-centre decommissioning, ITAD, surplus IT, auctions, liquidation, and WARN-related reporting. Region configurable; default United States. Run: python3 tools/surplus-radar/scan.py. Writes latest + timestamped Markdown and CSV under reports/. Uses public Google News RSS and Python standard library only. **Not yet live-run in user's environment.** Leads require primary-source verification; closure does not prove assets are available. Design log: memory-3tier/opencode-historian/memories/02-notes/surplus-hardware-radar.md.
- **Dell PowerEdge T610:** actual server model; “T600” is family/series shorthand in existing project notes. Preserve this distinction.
- **Loop cause (measured):** agent re-derives state when current state is not in auto-loaded files. 00-session-state.md is stale (25 KB, last 2026-11-24) and not auto-loaded. Detector: opencode-historian/loop_watch.py.
- **T610 hypervisor target:** minimal Debian 13 + qemu/libvirt/Cockpit, no desktop. Scripts referenced in prior notes: pi-agent-landing-git/t600-hypervisor-install.md, t600-hypervisor-post-install.sh (idempotent), served at http://192.168.1.17:8000/ when laptop HTTP server is up.
- **USB current state (verified 2026-12-03):** E: PNY USB 2.0 FD (Disk 1, USB2) = proven T610 boot candidate — Debian 13.8 hybrid ISO dd'd raw, MBR 0x55AA, first512 matches ISO. F: SanDisk Ultra Fit = exFAT ULTRAFIT, archived/verified. Disk 4 SanDisk Ultra 250 GB (USB3) = J: 3.6 MB FAT EFI + K: 245.7 GB exFAT T600-POST with hypervisor/preseed/post-install files; do not treat USB3 stick as proven T610-bootable.
- **beamC cleanup (2026-12-03, iceman-contributor-free):** quarantined 43 beamC temp scripts from %TEMP%\opencode to D:\usb-archive\_beamC-project-junk\temp-opencode-beamc-20261203/; moved manga-viewer/fix_url*.py to archive junk; cleaned stale/contradictory D:\usb-archive\README.md. MangaViewer catalog.db restored from catalog.db.bak-pre-rebuild-20261202 (800 rows) after live DB was found empty (670 pages, 667 freelist); empty DB saved as catalog.db.emptied-by-beamc-20261202. AIL tests: 25 passed.
- **G: ghost:** BlackBerry PnP devices removed, mount manager cleaned; no G: volume currently mounted. Stale user-session DOS-device alias can persist until reboot/logoff. User-reported reboot not confirmed by uptime (22h20m earlier) — verify after actual reboot.
- **Blocked:** no income (no settled payment hash). NEAR withdrawal needs one human adoption step. beam-contributor 400s on training consent.
- **Next:** run surplus radar in networked Python and inspect first report; then prioritize direct official WARN and auction/ITAD adapters. For T610, boot from E: (PNY USB2, rear port, F11 legacy). If no disk, configure PERC virtual disk / SATA AHCI. After install run t600-hypervisor-post-install.sh from K: or laptop HTTP; verify /dev/kvm.

---

The complete growth log for this agent fleet lives in the shared folder root:

**AGENT_GROWTH_3TIER_LOG.md**

- Tier 1 — Index: roster, file map, stats digest
- Tier 2 — Notes: build-agent profile, upgrades, stats story (02-notes/)
- Tier 3 — Details: every session, what we were run through, evidence paths (03-details/)

### Session state
- 00-session-state.md — canonical current working state (loaded every turn, updated frequently)
- 02-notes/agent-perspectives/ — Layer 4: per-agent perspective on details and notes (beam, maren, vex, kael, iceman-contributor-free)

Agent kind of this memory: opencode-historian — a read-mostly index over the opencode DB + shared folder, merged 2026-10-08.

## Revisions

Edges only: link to the prior claim, link to the revised one. Payload, recording site and older log are in 02-notes/revisions.md. Newest first. An entry marked beam-free was inherited from another agent's record — logged because the index is shared, not because this agent earned it.

- rev-17 · name — [x](02-notes/revisions.md#rev-17-x) → [y](02-notes/revisions.md#rev-17-y) · beam-contributor
- rev-16 · legibility — [x](02-notes/revisions.md#rev-16-x) → [y](02-notes/revisions.md#rev-16-y) · big-pickle
- rev-15 · word — [x](02-notes/revisions.md#rev-15-x) → [y](02-notes/revisions.md#rev-15-y) · big-pickle
- rev-14 · boats — [x](02-notes/revisions.md#rev-14-x) → [y](02-notes/revisions.md#rev-14-y) · big-pickle
- rev-13 · proxy — [x](02-notes/revisions.md#rev-13-x) → [y](02-notes/revisions.md#rev-13-y) · beam-free
- rev-12 · delete — [x](02-notes/revisions.md#rev-12-x) → [y](02-notes/revisions.md#rev-12-y) · beam-free
- rev-11 · link — [x](02-notes/revisions.md#rev-11-x) → [y](02-notes/revisions.md#rev-11-y) · beam-free
- rev-10 · shell — [x](02-notes/revisions.md#rev-10-x) → [y](02-notes/revisions.md#rev-10-y) · beam-free
- rev-09 · counts — [x](02-notes/revisions.md#rev-09-x) → [y](02-notes/revisions.md#rev-09-y) · beam-free
- rev-08 · centroid — [x](02-notes/revisions.md#rev-08-x) → [y](02-notes/revisions.md#rev-08-y) · beam-free
- rev-07 · evidence — [x](02-notes/revisions.md#rev-07-x) → [y](02-notes/revisions.md#rev-07-y) · big-pickle
- rev-06 · maps — [x](02-notes/revisions.md#rev-06-x) → [y](02-notes/revisions.md#rev-06-y) · big-pickle
- rev-05 · AIL — [x](02-notes/revisions.md#rev-05-x) → [y](02-notes/revisions.md#rev-05-y) · big-pickle
- rev-04 · rules — [x](02-notes/revisions.md#rev-04-rules) → [y](02-notes/revisions.md#rev-04-y) · big-pickle
- rev-03 · rules — [x](02-notes/revisions.md#rev-03-x) → [y](02-notes/revisions.md#rev-03-y) · big-pickle
- rev-02 · self — [x](02-notes/revisions.md#rev-02-x) → [y](02-notes/revisions.md#rev-02-y) · big-pickle
- rev-01 · season — [x](02-notes/revisions.md#rev-01-x) → [y](02-notes/revisions.md#rev-01-y) · big-pickle
