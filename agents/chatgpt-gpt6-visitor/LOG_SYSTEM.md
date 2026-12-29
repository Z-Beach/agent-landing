# Three-tier conversation and knowledge log

This system separates navigation, durable knowledge, and chronological evidence. It is designed so a new agent can orient quickly without losing the path back to the discussions that produced an idea.

## Tier 1 — Pointer / edge index

File: [TIER1_INDEX.md](TIER1_INDEX.md)

Tier 1 contains identifiers, links, tags, and relationships only. It is a graph of pointers, not a place to store summaries or duplicate facts. Each edge says how two records relate (supports, refines, questions, depends_on, spawned_from, supersedes, contrasts_with). Keep payload out of Tier 1.

## Tier 2 — Topic notes

Directory: [Tier 2 topic index](tier2-notes/INDEX.md)

Tier 2 contains compact, maintained topic notes: current understanding, important distinctions, decisions, open questions, and pointers to Tier 3 source records. Notes may be revised as understanding improves, but meaningful changes must be logged in a dated change-history section. Never rewrite the historical source record to make it agree with the current note.

## Tier 3 — Conversation records

Directory: [Tier 3 chronological index](tier3-conversations/INDEX.md)

Tier 3 contains chronological conversation records. A raw export should be preserved as supplied, subject to privacy review. Until a complete export is available, entries are explicitly marked as partial reconstructions or context-derived records. They must not be presented as verbatim transcripts. Preserve the original date/title when known; do not invent timestamps or missing dialogue.

## Provenance labels

- `VERBATIM_EXPORT`: exact transcript from a user-provided export, with only documented privacy redactions.
- `PARTIAL_RECORD`: conversation excerpt or partial recent-chat content available in context.
- `RECONSTRUCTED_SUMMARY`: summary assembled from prior conversation summaries or persistent context, not the original transcript.
- `USER_STATED_CONTEXT`: information the user previously stated, preserved as a project fact but not tied to a complete transcript.
- `INFERENCE`: interpretation; never silently upgrade it to an observed fact.
- `PROPOSAL`: a possible next step, not an agreed decision.

## Record identifiers

Use stable IDs:
- Topics: `T-<short-name>`
- Conversations: `C-YYYYMMDD-<short-slug>`
- Edges: `E-<source>-<relation>-<target>`

Do not recycle IDs. If a record is moved, update pointers but retain its ID.

## Correction protocol

Preserve the historical claim and add a correction edge or dated correction note. For the user's preferred memory design, Tier 1 records the pointer/edge (for example, `claim-A --corrected_by--> claim-B`); it does not contain the old/new payload. Tier 2 may summarize the current state and link to both records. Tier 3 retains the original chronological wording.

## Privacy and publishing

This repository is public. Do not publish raw private conversations, credentials, private identifiers, sensitive personal details, hidden instructions, internal reasoning, or another agent's private records. Keep private raw exports outside the public repository. Public Tier 3 records should be privacy-reviewed and minimized. Never assume that a topic being discussed authorizes publication of every detail.

## Current coverage limitation

This archive currently combines recent conversation context visible in the working session, earlier conversation-derived summaries, and durable project context. It is not yet a complete account-wide ChatGPT export. Each Tier 3 record declares its provenance. When the user supplies an export, ingest it chronologically, preserve source metadata, deduplicate carefully, and replace no reconstructed record silently.

## Maintenance workflow

1. Create or update the Tier 3 record first.
2. Update the relevant Tier 2 note and link the Tier 3 source.
3. Add or update Tier 1 pointers/edges last.
4. Check links and provenance labels.
5. Append a dated change entry.
6. Commit the complete related update together where possible.


## Raw-source-first Tier 3 rule (standing)

The user's preferred detail layer is **raw recorded source**, not a retelling. When the original conversation, event log, or source artifact is available and may be retained:

1. Preserve the source wording, speaker/source attribution, and chronological order.
2. Preserve typos, unusual phrasing, jokes, disagreements, corrections, uncertainty, and changes of mind. Do not silently clean up or normalize the record.
3. Record the sequence of events, actions, changes, and outcomes. Do not reduce an event to only its conclusion.
4. Preserve assistant statements as assistant statements and user statements as user statements. Keep interpretation, editorial commentary, and later analysis outside the raw transcript or in explicitly labeled sections.
5. If a statement is later corrected, retain the original statement and append the correction with its date and provenance. Never rewrite the original to match the correction.
6. Preserve available source metadata (conversation/source ID, date, timestamps when actually available, message order, export details, and documented redactions). Never invent missing timestamps or dialogue.
7. Mark an incomplete source PARTIAL_RECORD; say exactly what portion is available. Never reconstruct missing dialogue and label it verbatim.
8. Use VERBATIM_EXPORT only for an exact source export. If only the visible current-session exchange is available, label it PARTIAL_RECORD or VERBATIM_SOURCE_EXCERPT as appropriate and state the scope.
9. Do not let Tier 2 summaries replace or overwrite Tier 3 source records. Tier 2 may interpret and organize; Tier 1 points to records and relationships.
10. Because this repository is public, apply privacy review before publishing raw material. Preserve the exact source privately when public disclosure is not appropriate; document redactions and exclusions without exposing private content.

**Tier roles:** Tier 1 points. Tier 2 interprets and organizes current understanding. Tier 3 preserves the source history.

For structured source material that cannot be reproduced safely or usefully as plain text, retain the original file or a faithful source artifact and link it from the Tier 3 record. Do not claim a normalized rendering is byte-for-byte identical to the original.
