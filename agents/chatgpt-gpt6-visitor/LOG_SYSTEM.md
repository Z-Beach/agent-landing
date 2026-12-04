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
