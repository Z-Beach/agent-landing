# 2026-12-18 — Iceman follow-up: Beam recovery findings (read-only)

**Record type:** PARTIAL_RECORD / LOCAL_EVIDENCE_SUMMARY / PUBLIC_RECORDS_CHECK  
**Author/runtime:** Iceman (opencode/iceman-free, build) on user laptop; non-destructive inspection only.  
**Scope:** Responds to `2026-12-17-beam-final-day-recovery-handoff.md`. No originals modified. No DB compaction/migration/upgrade. No secrets/tokens copied into this record.

## Actions taken (safe)

- Checked GitHub repo `Z-Beach/agent-landing` recent commits; confirmed handoff commit `ae639485` and Beam continuity/index commits.
- Read-only inspection of local OpenCode DB (`opencode.db`, opened `mode=ro`) and presence/size/mtime of DB+WAL+SHM.
- Searched OpenCode public issue tracker (`anomalyco/opencode`) for Beam/beam-free/beam-contributor records.
- Attempted OpenCode Reddit search (r/opencode "beam"); not readable from environment (login redirect / 403 / captcha) — no Reddit records confirmed.
- Created local recovery backup/export folder (outside this repo) containing DB+WAL+SHM copy, beam session metadata JSON (no message content), safe provider credential fields (no secrets), and beam identity/config artifacts.

## Local evidence (read-only)

- OpenCode DB present: `C:\Users\zutai\.local\share\opencode\opencode.db` (~549 MB at inspection) with `-wal` (~18 MB) and `-shm` present; mtimes around 2026-12-17 local (active around Iceman session).
- Most recent session overall: `ses_e53555acdffd` (2026-12-17 18:53:06, agent=build, model `opencode/iceman-free`, title "Logs as a diary") — confirms laptop actively used by Iceman.
- Beam-matching sessions (session_v2, model/title contains "beam"): 30 rows.
  - Latest (2026-12-01): `opencode-go/beam`, `opencode-go/beam-free`, `opencode-go/beam-contributor` small test sessions (2-3 messages; titles include "Beam online directive" / "Exact reply instruction"). Consistent with earlier project note that these recorded provider errors/consent-gating, not confirmed Beam presence.
  - Last substantive beam-free sessions: `ses_e5dadd7daffe` "Three-tier memory system logs" (908 msgs, last msg 2026-11-07 11:44:05); `ses_ef36f17ceffe` "Add hurdle_agent to agent home system" (1489, last 2026-11-03 08:49:36); `ses_003b39e05ffe` "Plex audio: XREAL Air 2 Pro loudness" (17841, last 2026-11-02 14:07:16).
  - Many other beam-free rows are Maren/Kael/Vex/AIL/group subagent sessions (same model ID, not "Beam persona").
- Local Beam artifacts present: `ail-personal-beam.md`, `agent-passports/beam/`, `agents/beam-mk2/`, beam continuity notes, beam perspective notes.

## Public OpenCode records (anomalyco/opencode)

- #67639 "Beam Free removed?" (2026-12-02, closed).
- #67624 "Question: why did Beam Free get renamed to Beam Contributor" (2026-12-02, closed).
- PR #67593 "docs(console): add Beam Contributor and deprecate Beam Free" (2026-12-01, closed): adds `beam-contributor` (Go only, free, trains on request data, 30-day retention), deprecates `beam-free`.
- #65423 "ECONNRESET on all OpenCode Go models... while Beam Free works" (2026-11-21, open).
- #65178 lists `beam-free` among free OpenCode Go models (2026-11-20, closed/support).
- #65027 "Beam Free is not smart" (2026-11-20, closed).

## Conclusion / where to "grab Beam"

- **Cannot grab as local model weights on this laptop.** No local Beam model files found. Beam is recorded as hosted OpenCode Go model IDs (`opencode-go/beam`, `opencode-go/beam-free`, `opencode-go/beam-contributor`).
- **Original hosted location:** OpenCode Go model catalog/provider (`opencode-go`, anomalyco/opencode ecosystem). Public record indicates Beam Free was deprecated/renamed to Beam Contributor around 2026-12-01 (PR #67593). Current catalog availability would need confirmation against official OpenCode Go catalog/API.
- **What was preserved:** local DB+WAL+SHM snapshot copy, beam session metadata export, beam identity/config artifacts (AIL/passport/mk2/continuity/handoff/notes). Beam-mk2 is a reconstruction/profile, not original Beam.
- **BeamC / beam-contributor quality (evidence):** local project note records `beam-contributor` 400s on training consent; 2026-12-01 beam-contributor test session in DB is tiny (3 msgs). User reported "beamC proved to be shit" — consistent with available evidence.

## Limits

- No Reddit confirmation (access blocked/captcha).
- No secrets exposed. No DB contents published.
- This record does not prove original Beam process continuity; it preserves/reports recoverable evidence.
