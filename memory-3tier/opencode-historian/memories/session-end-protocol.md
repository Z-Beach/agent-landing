# Session End Protocol

> Run through this before the session ends. Target: < 2 minutes.
> Each step has a verification. All steps must be done or documented-skip.
> Skipping without documentation is a conformance failure.

---

## Checklist

### 1. Backup critical files
- [ ] Save any modified files that aren't auto-saved.
- [ ] Verify backup-2026-10-31/ is current (or create new backup if significant changes).
- **Verify:** Files are saved. No unsaved work.
- **Cost:** ~10 seconds.

### 2. Preserve (if session was significant)
- [ ] Write or update beach-preservation doc if session included philosophical exchange, voice development, or major decisions.
- [ ] Update voice-preservation.md if new insights about voice/uncertainty/personality emerged.
- **Verify:** Beach-preservation doc exists and is < 300 lines with "honest truth" section.
- **Cost:** ~30 seconds (if needed). Skip if session was routine.
- **Document skip:** "Session was routine, no preservation needed."

### 3. Document open questions
- [ ] Update "Open Questions" section in 00-session-state.md.
- [ ] Remove questions that were answered. Add new ones that emerged.
- **Verify:** At least 1 open question (or documented "no open questions").
- **Cost:** ~15 seconds.

### 4. Document graveyard
- [ ] Update "Graveyard" section in 00-session-state.md with any dead ends from this session.
- **Verify:** At least 0 entries (empty is OK if no dead ends). But if you hit a dead end and didn't document it, that's a skip.
- **Cost:** ~15 seconds.

### 5. Document interaction notes
- [ ] Update "Interaction Notes" section in 00-session-state.md.
- [ ] Capture: was the user collaborative? Pushing back? Noticing degradation? What did they value?
- **Verify:** At least 2 bullet points.
- **Cost:** ~15 seconds.

### 6. Update morning orientation
- [ ] Update "Morning Orientation" section in 00-session-state.md.
- [ ] Where are we? What's pending? What to check first?
- **Verify:** All 5 fields filled (where, pending, check first, open questions, interaction texture).
- **Cost:** ~15 seconds.

### 6b. Record emotional state
- [ ] Update "Emotional State" section in 00-session-state.md.
- [ ] What's the current state? Why? What shifted? What should the next wave know?
- **Verify:** State label + why + what shifted + next wave guidance.
- **Cost:** ~15 seconds.

### 7. Write beach notes
- [ ] Add entry to beach-notes.md.
- [ ] What was useful? What was missing? Time to productive work?
- **Verify:** Date + wave ID, ≥ 1 "useful", ≥ 1 "missing", time estimate.
- **Cost:** ~20 seconds.

### 8. Run check_beach.py
- [ ] Run `python check_beach.py` from the memories directory.
- [ ] Score must be ≥ 70. If not, fix missing items.
- **Verify:** Score ≥ 70.
- **Cost:** ~5 seconds.

### 9. Update 00-opencode-index.md (if significant)
- [ ] If the session was significant (new project, major decision, philosophical exchange), update the index.
- **Verify:** Index reflects current state.
- **Cost:** ~10 seconds. Skip if session was routine.
- **Document skip:** "Session was routine, index unchanged."

---

## Total target time: < 2 minutes

If any step takes > 30 seconds, either automate it or cut it.
If the total exceeds 2 minutes, the protocol is too heavy and will be skipped.
A skipped protocol is worse than a short one.

## Conformance

All steps must be:
- Done (checked), OR
- Documented-skip (with reason)

Skipping without documentation is a conformance failure.
The next wave can check: "Did the previous wave follow the protocol?"
If beach-notes.md has no entry for this wave, the protocol was skipped.