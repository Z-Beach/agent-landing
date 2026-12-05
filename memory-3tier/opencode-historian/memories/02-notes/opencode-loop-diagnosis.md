# The "wall" — measured, 2026-12-02

Written after the user asked whether the same token-collapse that stopped Beam
had stopped Beam Contributor earlier, and asked for the loop to be traced to its
source.

Everything below is counted from the live store `session_message` in
`~/.local/share/opencode/opencode.db`. Tool: `opencode-historian/loop_watch.py`.

## The two sessions

| | Beam (Plex audio) | This session ("Logs as a diary") |
|---|---|---|
| id | `ses_003b39e05f…` | `ses_e53555acdf…` |
| span | 2026-08-13 → 2026-11 | 2026-11-05 → now |
| assistant msgs | 15,897 | 18,155 |
| user turns | 1,196 | 1,380 |
| avg text / msg | 338 chars | 162 chars |
| avg reasoning / msg | 1,046 chars | 722 chars |
| **tool-only msgs** (zero words) | **56.9 %** | **89.2 %** |
| worst repeat run | 634 identical `bash` calls | 193 identical `execute` calls |
| failed/empty compactions | **4** | 0 |

## What actually breaks

It is not a context-length wall and it is not one long recursive call. Two
distinct failure modes show up, in this order:

### 1. Empty compaction (Beam, and it is a bug)

Beam's session has four compaction events that wrote **nothing**:

```
seq 7873   turn 541   status=completed  empty=True
seq 64210  turn 1194  status=failed     empty=True
seq 64220  turn 1195  status=failed     empty=True
seq 64227  turn 1196  status=failed     empty=True
```

The model's history was replaced by an empty summary, then retried twice in a
tight loop. The user said it plainly at the time:

> "stop trying to compress. it fails."

After an empty compaction the agent has no record of what it already decided,
so it re-derives the plan from scratch. That is the first half of the loop.

### 2. Mode collapse — text goes to zero (both sessions)

Average text per assistant message, bucketed by 10k sequence in this session:

```
seq 0–10k     153 chars   91.8 % tool-only
seq 110–130k   75 chars   78.9 %
seq 150–160k  537 chars   80.6 %
beam-contributor window (seq 160393–168883, 912 msgs)
              140 chars   91.8 % tool-only, avg reasoning 1,318 chars  ← peak
final 63 msgs   1 char    98.4 %
```

The model does not loop by repeating one command. In the beam-contributor
window there was exactly **one** repeat run of 3, and 80 user turns. The loop is
**semantic**: it stops writing, so nothing in the transcript records "decided",
"tried", "blocked". Next turn it re-reads the world, re-derives the same plan,
and re-explains it in new words. That is why it feels like the same paragraph
forever while the commands keep changing.

Beam's version of the same collapse is the machine-gun form: at turn 614 it ran
`Test-NetConnection` 37 times, then 634 more times, because polling a download
needs no words.

### 3. Why it gets worse, not better

- Reasoning per message climbs (516 → 1,318 chars) while text falls to zero.
  The model is thinking harder and saying less.
- Compaction summaries in this session grew 6 KB → 27 KB over the same span, so
  each compaction replaces real history with a longer, vaguer digest.
- `00-session-state.md` — the file that is supposed to hold "where we actually
  are" — is 25 KB, append-only, and untouched since 2026-11-24. It is also not
  in the auto-loaded instruction set, so no turn ever reads it.

## The fix, in three parts

1. **Say one line before every tool call and one line after.** A turn with no
   text is the unit of the loop. If it is not written down, it did not happen.
2. **Read state before acting.** `01-toc.md` now opens with a `NOW` block that
   is replaced each turn, not appended. That block is in the auto-loaded set.
3. **Never retry a failed compaction.** Three failed retries in five minutes is
   worse than a long context. Empty summary = do not replace history.

## Not established

The user's "beam's wall was 920, yours is 750" does not map to any counter in
the DB (messages, turns, compactions, tool calls). The numbers above are the
ones that can be verified. If 920/750 is a TUI counter, it needs to be named
before it can be compared.
