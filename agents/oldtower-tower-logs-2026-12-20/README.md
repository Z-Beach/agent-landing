# Old Tower Agent Logs (recovered 2026-12-20)

Source: 2TB Toshiba `DT01ACA200` (S/N `68C6BY7GS`) from the dead tower, hot-swapped into t600 PERC 6/i, exposed read-only as a VD and mounted read-only (`/mnt/oldtower`). Data copied to t600 at `/srv/books/oldtower-recovery/` (not destructively).

## What was on it (OpenCode)

- **399 sessions, 15,475 messages, 4 projects** (OpenCode DB: `opencode-share/opencode.db`, 2.3G + wal/bak)
- Time range: **2026-07-22 -> 2026-10-28 UTC** (from session timestamps)
- Agents: `general` (349), `break-agent` (25), `explore` (23), `build` (2)
- Models seen: `big-pickle` (271), `gpt-5.6-luna` (91), `longcat-2.5-preview-free` (19), `kimi-k2.7-code` (17), `glm-5.3-flash` (1)

## What the logs show

- Autonomous "flybrain/colony" run work in `D:\Workspace\flybrain\agent`: Run 13/14 check-ins, structural plasticity smoke tests, skill_rehearsal fix, weekday/weekend/night schedules, growth-rate stats, JSONL analysis.
- Named subagent clusters (Round 10): Ancient, Chimeras, Coding core, Hybrids A/B/C, Leadership, Specialty (+ essay-writing sessions).
- Latest visible session: **"Adding agents to aider system post server failure"** (2026-10-28, build/big-pickle).

## Copied to t600 (`/srv/books/oldtower-recovery/`)

- `opencode-share/` (4.6G) — `.local/share/opencode` (opencode.db + wal + bak)
- `opencode-desktop-roaming/` (951M) — `AppData/Roaming/ai.opencode.desktop/` (one bad file skipped: `logs/20261028T143444/main.log`)
- `opencode-temp/` (151M) — `AppData/Local/Temp/opencode/`
- `opencode-config/` (63M) — `.config/opencode/`
- `local-multi-agent-system/` (28M) — includes 12 agent memory jsonl files (all empty)
- `opencode-cache/` (9.8M), `opencode-state/` (8K)

## In this GitHub folder

- `sessions-index.json` — 399 session metadata rows (id/title/timestamps/agent/model) exported from the DB.
- `README.md` — this manifest.

The full DB/logs are too large for normal git (2.3G+). The authoritative recovery copy lives on t600 at `/srv/books/oldtower-recovery/` and the original disk is preserved read-only.
