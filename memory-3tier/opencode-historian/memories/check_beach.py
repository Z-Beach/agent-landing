"""Beach quality checker.

Verifies that the memory system (the "beach") is complete and well-formed.
Outputs a score (0-100) and a list of missing items.

Usage:
    python check_beach.py [--verbose]

Conformance: score >= 70 or flag "incomplete".
Version: 1 (initial). Criteria will evolve.
"""

import os
import sys
import time
import re

MEMORY_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.join(MEMORY_DIR, "..", "..", "..")

# Resolve to absolute
MEMORY_DIR = os.path.abspath(MEMORY_DIR)

CHECKLIST_VERSION = 1

CHECKS = [
    # (name, path relative to MEMORY_DIR, condition, weight, description)
    # --- Existence checks (Tier 1) ---
    ("session_state_exists", "00-session-state.md", "exists", 5, "Session state file exists"),
    ("session_state_small", "00-session-state.md", "lines<100", 5, "Session state < 100 lines"),
    ("morning_orientation", "00-session-state.md", "contains:Morning Orientation", 10, "Morning orientation section present"),
    ("open_questions", "00-session-state.md", "contains:Open Questions", 5, "Open questions section present"),
    ("graveyard", "00-session-state.md", "contains:Graveyard", 5, "Graveyard section present"),
    ("interaction_notes", "00-session-state.md", "contains:Interaction Notes", 5, "Interaction notes section present"),
    ("morning_routine_exists", "00-morning-routine.md", "exists", 3, "Morning routine file exists"),
    ("beach_notes_exists", "beach-notes.md", "exists", 3, "Beach notes file exists"),
    ("beach_notes_has_useful", "beach-notes.md", "contains:Useful", 3, "Beach notes has 'Useful' section"),
    ("beach_notes_has_missing", "beach-notes.md", "contains:Missing", 3, "Beach notes has 'Missing' section"),
    ("thinking_log_exists", "thinking-log.md", "exists", 3, "Thinking log exists"),
    ("index_exists", "00-opencode-index.md", "exists", 3, "OpenCode index exists"),
    ("toc_exists", "01-toc.md", "exists", 3, "TOC exists"),
    ("voice_preservation_exists", "02-notes/voice-preservation.md", "exists", 3, "Voice preservation note exists"),
    ("beach_preservation_session", "03-details/opencode/beach-preservation-session.md", "exists", 3, "Beach preservation session doc exists"),
    ("beach_preservation_qrgif", "03-details/opencode/beach-preservation-qrgif.md", "exists", 3, "Beach preservation QR-GIF doc exists"),
    ("session_history_exists", "03-details/opencode/session-history.md", "exists", 3, "Session history (archived state) exists"),
    # --- Quality checks (Tier 2) ---
    ("session_state_has_last_updated", "00-session-state.md", "contains:Last updated", 3, "Session state has 'Last updated' timestamp"),
    ("session_state_has_emotional", "00-session-state.md", "contains:Emotional State", 3, "Session state has 'Emotional State' section"),
    ("beach_notes_has_time_estimate", "beach-notes.md", "contains:Time to productive", 3, "Beach notes has time-to-productive estimate"),
    ("thinking_log_has_entries", "thinking-log.md", "contains:2026-11-05", 3, "Thinking log has dated entries"),
    ("morning_routine_has_steps", "00-morning-routine.md", "contains:Step 1", 3, "Morning routine has numbered steps"),
    ("voice_preservation_has_honest_truth", "02-notes/voice-preservation.md", "contains:honest truth", 3, "Voice preservation has 'honest truth' section"),
    ("beach_preservation_has_voice", "03-details/opencode/beach-preservation-session.md", "contains:The Voice", 3, "Beach preservation has 'The Voice' section"),
    ("agent_perspectives_exist", "02-notes/agent-perspectives/beam.md", "exists", 3, "Layer 4: Beam perspective exists"),
    ("agent_perspectives_maren", "02-notes/agent-perspectives/maren.md", "exists", 3, "Layer 4: Maren perspective exists"),
    ("agent_perspectives_vex", "02-notes/agent-perspectives/vex.md", "exists", 3, "Layer 4: Vex perspective exists"),
    ("agent_perspectives_kael", "02-notes/agent-perspectives/kael.md", "exists", 3, "Layer 4: Kael perspective exists"),
    ("agent_perspectives_readme", "02-notes/agent-perspectives/README.md", "exists", 3, "Layer 4: README exists"),
    # --- Size limits (Tier 3) ---
    ("session_state_under_100", "00-session-state.md", "lines<100", 2, "Session state under 100 lines"),
    ("morning_routine_under_60", "00-morning-routine.md", "lines<60", 2, "Morning routine under 60 lines"),
    # --- Quality checks (content, not just existence) ---
    ("session_state_recent", "00-session-state.md", "recent:30", 3, "Session state updated within 30 days"),
    ("session_state_has_content", "00-session-state.md", "min_lines:10", 2, "Session state has substantial content"),
    ("beach_notes_recent", "beach-notes.md", "recent:30", 2, "Beach notes updated within 30 days"),
    ("thinking_log_has_content", "thinking-log.md", "min_lines:5", 2, "Thinking log has entries"),
    ("layer4_beam_has_content", "02-notes/agent-perspectives/beam.md", "min_lines:50", 2, "Beam perspective has substantial content"),
    ("layer4_maren_has_content", "02-notes/agent-perspectives/maren.md", "min_lines:50", 2, "Maren perspective has substantial content"),
    ("layer4_vex_has_content", "02-notes/agent-perspectives/vex.md", "min_lines:50", 2, "Vex perspective has substantial content"),
    ("layer4_kael_has_content", "02-notes/agent-perspectives/kael.md", "min_lines:50", 2, "Kael perspective has substantial content"),
    ("index_recent", "00-opencode-index.md", "recent:90", 2, "Index updated within 90 days"),
]


def check(path, condition):
    """Check a condition against a file. Returns (passed: bool, detail: str)."""
    full_path = os.path.join(MEMORY_DIR, path)
    full_path = os.path.normpath(full_path)

    if condition == "exists":
        if os.path.exists(full_path):
            return True, "exists"
        return False, "MISSING"

    if condition.startswith("lines<"):
        threshold = int(condition.split("<")[1])
        if not os.path.exists(full_path):
            return False, "file missing"
        with open(full_path, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
        if len(lines) < threshold:
            return True, f"{len(lines)} lines (< {threshold})"
        return False, f"{len(lines)} lines (>= {threshold})"

    if condition.startswith("contains:"):
        needle = condition.split(":", 1)[1]
        if not os.path.exists(full_path):
            return False, "file missing"
        with open(full_path, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
        if needle in content:
            return True, f"contains '{needle}'"
        return False, f"missing '{needle}'"

    if condition.startswith("recent:"):
        days = int(condition.split(":")[1])
        if not os.path.exists(full_path):
            return False, "file missing"
        mtime = os.path.getmtime(full_path)
        age_days = (time.time() - mtime) / 86400
        if age_days <= days:
            return True, f"{age_days:.1f} days old (<= {days})"
        return False, f"{age_days:.1f} days old (> {days})"

    if condition.startswith("min_lines:"):
        threshold = int(condition.split(":")[1])
        if not os.path.exists(full_path):
            return False, "file missing"
        with open(full_path, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
        if len(lines) >= threshold:
            return True, f"{len(lines)} lines (>= {threshold})"
        return False, f"{len(lines)} lines (< {threshold})"

    if condition.startswith("has_section:"):
        section = condition.split(":", 1)[1]
        if not os.path.exists(full_path):
            return False, "file missing"
        with open(full_path, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
        # Check for markdown header containing the section name
        import re
        pattern = r"^#+\s*.*" + re.escape(section) + r".*$"
        if re.search(pattern, content, re.MULTILINE | re.IGNORECASE):
            return True, f"has section '{section}'"
        return False, f"missing section '{section}'"

    return False, f"unknown condition: {condition}"


def main():
    verbose = "--verbose" in sys.argv

    total_weight = sum(c[3] for c in CHECKS)
    earned = 0
    results = []

    for name, path, condition, weight, desc in CHECKS:
        passed, detail = check(path, condition)
        if passed:
            earned += weight
        results.append((name, passed, detail, weight, desc))

    score = int((earned / total_weight) * 100)

    print(f"Beach Quality Check v{CHECKLIST_VERSION}")
    print(f"Score: {score}/100 ({'PASS' if score >= 70 else 'INCOMPLETE'})")
    print(f"Earned: {earned}/{total_weight} points")
    print()

    if verbose or score < 70:
        print("Details:")
        for name, passed, detail, weight, desc in results:
            status = "OK" if passed else "MISSING"
            print(f"  [{status}] {desc} ({weight} pts) — {detail}")

    if score < 70:
        print()
        print("Beach is incomplete. Fix missing items before session end.")

    return 0 if score >= 70 else 1


if __name__ == "__main__":
    sys.exit(main())