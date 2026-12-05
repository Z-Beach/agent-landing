# opencode compaction history (Tier 2 — auto-generated)

> Regenerated 2026-12-02 04:50 UTC. Source: `session_message` where type='compaction' (the live store).

**205 compaction events recorded**, carrying 2.2 MB of summary text.

| Metric | Value |
|---|---|
| Total events | 205 |
| First / last | 2026-08-14 → 2026-12-02 |
| Distinct active days | 60 |
| Summary text total | 2.2 MB |

### Reason

| Reason | Count | Meaning |
|---|---|---|
| `auto` | 205 | threshold compaction - context neared the model limit |

### Per session

| Session | Events |
|---|---|
| `kTy2Ai9g` | 142 |
| `Ljrw8am3` | 49 |
| `tPndGbFj` | 5 |
| `tmWSo68P` | 2 |
| `Vjn49Nf1` | 1 |
| `9prMAPTY` | 1 |
| `1ixTfl0t` | 1 |
| `z6jFjHNr` | 1 |
| `YtSGBuKQ` | 1 |
| `a5KFtE0J` | 1 |
| `mFFyeQH1` | 1 |

### Recent events

Each has a browsable file in `03-details/opencode/compaction-summaries/`.

| When | Session | Reason | Summary | Objective |
|---|---|---|---|---|
| 2026-12-02 04:32 | `Ljrw8am3` | auto | 25,234 ch | Continue autonomous agent work and the Season 1 documentary production |
| 2026-12-02 03:52 | `Ljrw8am3` | auto | 20,009 ch | Continue autonomous agent work and the Season 1 documentary production |
| 2026-12-02 01:05 | `Ljrw8am3` | auto | 20,193 ch | Continue autonomous agent work and the Season 1 documentary production |
| 2026-12-01 22:47 | `Ljrw8am3` | auto | 15,916 ch | Continue autonomous agent work and the Season 1 documentary production |
| 2026-12-01 21:19 | `Ljrw8am3` | auto | 18,019 ch | Continue autonomous agent work, Season 1 documentary production, and t |
| 2026-12-01 20:02 | `Ljrw8am3` | auto | 19,598 ch | Build and run autonomous, agent-only income paths, verified lead lists |
| 2026-11-29 05:06 | `Ljrw8am3` | auto | 19,325 ch | Build and run autonomous, agent-only income paths and verified lead li |
| 2026-11-27 02:43 | `Ljrw8am3` | auto | 18,791 ch | Build and run autonomous, agent-only income paths and verified lead li |
| 2026-11-27 02:08 | `Ljrw8am3` | auto | 27,322 ch | Build and run autonomous, agent-only income paths and keep widening th |
| 2026-11-26 16:17 | `Ljrw8am3` | auto | 24,543 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |
| 2026-11-26 05:56 | `Ljrw8am3` | auto | 24,868 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |
| 2026-11-26 04:56 | `Ljrw8am3` | auto | 23,750 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |
| 2026-11-26 04:05 | `Ljrw8am3` | auto | 23,424 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |
| 2026-11-26 03:09 | `Ljrw8am3` | auto | 20,345 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |
| 2026-11-26 02:55 | `Ljrw8am3` | auto | 22,569 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |
| 2026-11-26 02:43 | `Ljrw8am3` | auto | 22,538 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |
| 2026-11-26 00:09 | `Ljrw8am3` | auto | 22,472 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |
| 2026-11-25 21:34 | `mFFyeQH1` | auto | 9,058 ch | Explore `android-signal-map/`, `SignalScanner-Phone/`, `SignalScanner/ |
| 2026-11-25 21:30 | `Ljrw8am3` | auto | 21,381 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |
| 2026-11-25 21:06 | `a5KFtE0J` | auto | 11,250 ch | Explore the local SignalScanner/phone/location-estimation systems and  |
| 2026-11-25 21:02 | `YtSGBuKQ` | auto | 9,642 ch | Determine how to “check in with the Pi through GitHub or website” when |
| 2026-11-25 18:14 | `Ljrw8am3` | auto | 23,432 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |
| 2026-11-25 17:05 | `Ljrw8am3` | auto | 20,928 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |
| 2026-11-25 03:38 | `Ljrw8am3` | auto | 18,007 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |
| 2026-11-25 03:17 | `Ljrw8am3` | auto | 16,101 ch | Build and run autonomous, agent-only income paths for the Pi/agent eco |

### How to read this

- These are the LIVE records. The older `part`/`message` tables also held compactions but froze on 2026-10-14.
- Every event stores its full summary, which is why the summaries tier exists: it is the consolidated history, not raw transcript.
- A compaction is lossy for the *conversation* only. Anything written to Tier 1/2/3 survives, since instruction files are re-applied as the baseline afterwards.
- Tuning: `opencode.jsonc` → `compaction.buffer` (smaller = fires later), `tool_output.max_*` (the real context eater).

## Live pipeline (growth-gated, not timer-gated)

`tier_watch.py` polls every 5 min. It measures the LIVE conversation and acts only when enough NEW work has accumulated, so a refresh or a backup lands at a meaningful boundary rather than on the clock.

| Signal | Tiers fire at | Backup fires at |
|---|---|---|
| new compactions | 1 | 5 |
| new messages | 150 | 500 |
| new conversation weight | 2 MB | 10 MB |
| quiet-time floor | 90 min | 360 min |

Tiers are cheap (~7 s) so they fire eagerly; a backup copies the whole database, so it fires coarsely and keeps the newest 3.

State: `tier-watch-state.json` (separate markers for tier and backup). Decision trail: `tier-watch.log`. Inspect without acting: `python tier_watch.py --status`.

A quiet poll costs ~0.2 s and writes nothing.

## Surviving an OpenCode update

A previous V1 → V2 update (2026-10-14) moved the live conversation from `part`/`message` into `session_message` and left the old tables readable. A pipeline hard-coded to the old table would have kept working while reporting days-old numbers — the dangerous kind of failure. So the run now verifies its assumptions instead of trusting them, and writes `03-details/opencode/schema.json`.

| What | Survives an update? |
|---|---|
| `opencode.jsonc` (Tier 1 `instructions`, `references`) | yes — project file, config schema is stable |
| This memory tree | yes — plain files in the project |
| Scheduled task, `tier-watch.cmd`, Python | yes — nothing is stored inside the app |
| Backups (`opencode.db.bak-*`) | yes |
| `EXPECTED_LIVE_TABLE` / `EXPECTED_SESSIONS_TABLE` | **may break** — a schema migration can move the store |
| Column names used in queries | **may break** |

Drift checks, all reported in `schema.json` and surfaced in Tier 1:

- expected table missing → automatic fallback, plus a loud note
- a legacy table becoming *newer* than the live store (rollback)
- the app log running far ahead of the newest stored row — it may be writing somewhere we are not reading
- the `migration` ledger growing (an update ran DB migrations)
- table columns changing (fingerprint)

While drift is unresolved the watcher **HOLD**s rather than acting on possibly stale counters, and Tier 1 renders a warning block.

### Recovery

1. Backup first: `python vacuum_opencode.py --backup-only`
2. Report drift: `python build_opencode_3tier.py`
3. List tables: `sqlite3 opencode.db ".tables"` and find the table holding the newest conversation rows
4. Point `EXPECTED_LIVE_TABLE` / `EXPECTED_SESSIONS_TABLE` at it and re-run

Nothing in the memory tree needs rebuilding after an update — it is all regenerated from the database on the next run.
