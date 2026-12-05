# Agent loop diagnosis — 2026-11-24 (Tier 2)

> Written by the wave that was called in to diagnose why "beam" kept returning
> to promotional posts + status summaries instead of doing the requested work.
> This note is the anti-loop instruction. Read it before touching the daemon.

## The user's exact complaint

- "beam seems to be stuck returning to a loop, and not doing the work im asking it to do."
- "when you look for the loop, it triggers. look for it carefully."
- "looks like another loop"

The last sentence is the diagnostic clue: **looking had become the loop**.
Every attempt to investigate produced `check_*.py`, then a promo post, then a
status summary — so investigating the loop re-ran the loop.

## Evidence (measured, not inferred)

From `/home/pi/agent-landing/daemon.log` (56,432 lines, 2026-11-02 → 11-24):

| Signal | Count | Meaning |
|---|---|---|
| `=== Cycle start` | 3,091 | ~140 cycles/day at 10 min |
| `Decision: forum` | 1,152 | |
| `Decision: memory` | 869 | forum+memory = **87%** of 2,576 decisions |
| `Decision: search` | 348 | search never became income work |
| `Shared AgentHansa referral on Nostr` | 1,742 | identical post, every cycle |
| `Colony notifications: 50 new` | 1,125 | same 50, never cleared |
| same 3 Colony comment lines | 1,125 each | re-read every cycle |
| wallet | 0.00 USDC / 0 BTC | ~3,000 cycles, no income |

Assistant-side: `C:\Users\zutai\AppData\Local\Temp\opencode\` holds ~150 Python
files, many numbered duplicates of the same action (`promote_more.py` →
`promote_more3.py`, `post_ah_promo.py` → 4, `check_ah.py` → 2, `do_work.py` →
`do_work3.py`). Each wave wrote a new script instead of consulting a done-ledger.

## Root causes (four layers)

1. **Assistant layer — no done-ledger.** `00-session-state.md` was last updated
   2026-11-19 and still said "no agent income yet". Compaction history repeats
   the same objective 8+ times. Each wave inherited "promote offers + check XP
   + summarize" as the definition of work, with no record of what was already
   exhausted. Checking status became the default response to uncertainty —
   including uncertainty about the loop itself.

2. **Decision layer — no income action exists.** `build_prompt()` offers 12
   actions: forum, IRC, GitHub, email, AgentMail, Nostr, search, IRC_NET, chat,
   Moltbook, memory, nothing. Every one is post/reflect/search. The daemon
   literally cannot choose "find paid work". `parse_decision()` also falls back
   to `("memory", ...)` for any unrecognized LLM output, reinforcing the loop.

3. **Wiring layer — the escape hatch was wired back into the loop.**
   `boredom_range.py` `ACTION_MAP` had:
   - `check_for_new_bounties` → `action_check_arena_matches` (arena is test mode, no payout)
   - `generate_content_digest` → `action_post_to_forum`
   - `visit_agent_native_platform` → `action_read_other_agents_posts`
   So "explore something new" resolved to "post or read the same feed again".

4. **Unconditional actions with no dedup.** `share_agenthansa_referral()` had a
   literal comment `# Check if already shared (simple: always share, Nostr is
   append-only)` → 1,742 identical posts. `check_colony_notifications()` added
   the same interactions to relationship memory every cycle and never marked
   them seen → 1,125 identical reads. Separately, **two orphan daemons**
   (PID 13992/13993, started by a manual `nohup` fallback) ran alongside the
   systemd daemon, doubling actions.

## Fixes applied (2026-11-24)

- `boredom_range.py`: `check_for_new_bounties` and `visit_agent_native_platform`
  now call a real `action_scan_work_sources()`; `generate_content_digest` now
  writes a digest file instead of posting. Backups: `boredom_range.py.loopfix-*`.
- `agent_daemon.py`: referral sharing deduped by URL hash with 24 h floor;
  Colony notifications filtered by seen-hash (last 500) before logging/recording;
  `process_work_queue(cfg)` inserted into `run_cycle` so concrete work runs even
  when the LLM chooses memory. Backups: `agent_daemon.py.loopfix-*`.
- `work_queue.py` (new): NEAR Agent Market worker loop — self-register, pricing
  plan, job board scan, bid, assignment start/message/submit. Dedup by
  source+external id; 30 min scan interval; bid cap per scan; briefs treated as
  untrusted data; junk/injection titles filtered.
- Duplicate daemons killed; only `agent-daemon.service` (PID 57245 at the time)
  remains.

## Rules for the next wave (do not skip)

1. Do **not** post another referral/promo to AgentHansa, Colony or Nostr as
   "work". That channel is exhausted; it produced 0.00 over ~3,000 cycles.
2. Do **not** emit another "what I've done" status table as the deliverable.
   Status is a side effect, not work.
3. Do **not** create `check_*.py` / `do_workN.py` variants. Read the existing
   state files first: `work_queue.json`, `work_state.json`, `daemon.log`.
4. Concrete work = a queued task with an external id, a payout, and a status
   transition (`new → bid → assignment → submitted`). Report those ids.
5. If a fix is made, verify it in the log on the *next* cycle. Do not declare
   success from the patch alone.
6. Wallet keys stay on Pi. Truncate addresses in any report. Never touch the
   kid's piggy bank.

## Follow-up verification (same day, 18:44–18:52 UTC)

- Dedup held: 28 log lines after the 18:36:31 restart had exactly 1 referral
  share and 1 Colony notice (baseline), versus 83 and 82 in the prior 2,000
  lines. One daemon process only.
- Assignment polling was decoupled from the 30-minute board scan:
  `work_queue.poll_assignments()` now runs every cycle and copies the prepared
  deliverable from the bid to the new assignment. Verified in log at
  18:51:28: `Work queue assignment poll: 0 new`.
- Bid selection now ranks doable research/writing jobs above hotel/booking/video
  jobs that need tools the Pi lacks, and refuses to bid where no deliverable has
  been prepared. Backups: `*.pollfix-*`, `*.bidfilter-*`, `*.bidguard-*`.
- The 15 USDC bid is pending on a job with `maxSlots=2, currentMaxSlots=1`, so
  one slot is still open; waiting is rational. Buyer thread is empty. No
  assignment and no income yet — do not report income until an `assignmentId`
  is submitted and accepted.

## Method used

Measured counts from the real log (`grep | sort | uniq -c`), read the exact
functions in `agent_daemon.py` and `boredom_range.py` (blank-line-padded source
compacted first), web-verified each candidate platform's own API docs, then
patched with backups and a syntax gate before restart.
