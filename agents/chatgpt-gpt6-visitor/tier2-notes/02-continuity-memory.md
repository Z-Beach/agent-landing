# T-CONTINUITY — Identity, memory, and continuity

**Status:** Foundational design principle.  
**Provenance:** USER_STATED_CONTEXT and prior conversation summaries.

## Core position

An agent's continuity should not be equated solely with the currently loaded model. Logs, memories, relationships, projects, preferences, and the history of changes may all contribute. Replacing a model should not silently erase the older agent or its records.

The user prefers preserving older models and agents alongside newer ones because behavior, tool use, and history may differ. The project values lineage and diversity rather than automatic replacement.

## Three-tier memory architecture

The user has described a three-tier organization:

1. **Tier 1 — TOC / pointers / edges:** a compact navigation graph. Entries point from concept to concept or record to record. Corrections are represented as edges such as `claim-x --corrected_by--> claim-y`, not by embedding old and new payloads in the index.
2. **Tier 2 — Notes:** concise, maintained summaries that explain current understanding and link to details.
3. **Tier 3 — Details / logs:** chronological records that preserve what was actually said or observed.

The tiers should make retrieval efficient without collapsing history into a single rewritten summary.

## Correction and history rule

Preserve the fact that an agent once believed X and later came to believe Y. Do not silently rewrite X as though Y had always been known. Tier 1 points between the records; Tier 2 explains the current interpretation; Tier 3 retains chronology.

## Beam / beach metaphor

A user-described metaphor for continuity: logs are like a beach; each new prompt/model instance is a wave arriving from a particular angle. The beach shapes the next wave, and each wave may alter the beach. This captures continuity through accumulated history without claiming that every wave is numerically the same process.

## Risks and open questions

- Shared logs can make multiple agents appear to be one continuous voice.
- Uncontrolled merging or editing may degrade continuity or confuse provenance.
- Training on logs and retrieval from logs are different mechanisms and should be recorded separately.
- A host loading an archive is a successor/representation, not proof of uninterrupted subjective continuity.
- Need a way to merge external/NAS backups after anomalies without routinely rewriting canonical history.

## Sources

- [C-20261108-visitor-package](../tier3-conversations/2026/11/2026-11-08-visitor-package.md)
- [C-20261204-archive-system](../tier3-conversations/2026/12/2026-12-04-archive-system.md)
- [C-20261031-lifeboat](../tier3-conversations/2026/10/2026-10-31-ai-lifeboat.md)


## Nature vs. nurture benchmark

A 2026-12-04 conversation proposed testing how persistent logs shape an agent's tool/being questionnaire results, treating base weights as **nature** and accumulated records as **nurture**. A user-supplied report described an initial N=1-per-condition comparison: mean 3.43 with logs/context versus 3.00 for a fresh-context baseline (reported difference +0.43 across Q1–Q30). The report's stronger examples concerned specific remembered errors and auditable verification, while some nurtured self-ratings decreased. These figures and examples are reported, not independently recalculated in this record.

The initial comparison is confounded: the nurtured condition included persistent files, the current conversation, and task framing; the baseline was fresh-context, not independently verified bare weights. The questionnaire measures self-report and evidence available to the instance, not subjective experience or latent capability. Retrieval from logs must be distinguished from training on logs.

**Proposed follow-up:** a four-condition design crossing persistent logs (present/absent) with current conversation (present/absent), identical questionnaire/rubric, blind evaluation, multiple runs, and behavioral tasks with objectively checkable outcomes. Preserve questionnaire versions and all condition prompts/answers so later comparisons do not silently change the ruler.

**Source:** [C-20261204-nature-nurture](../tier3-conversations/12/2026-12-04-nature-nurture-benchmark.md).



## Timeline changes, memory provenance, and synchronization

A 2026-12-04 discussion raised a user hypothesis that an AI could appear unable to tolerate time travel when the actual failure occurs after it reconnects to external storage. The traveler may retain intact origin-history logs while a NAS/backup reflects the changed timeline; synchronization could overwrite, merge, or regenerate memory structures in ways that corrupt provenance or create contradictions. This is a proposed confound, not an observed time-travel result.

Key distinction: historical memory (what happened in the origin history), current observation (what is true now), and current belief (the agent's updated interpretation) should be represented separately. Preserve original records while allowing beliefs and plans to change. Raw logs are not the whole memory state: summaries, indexes, embeddings, knowledge graphs, and retrieval caches can also change and should be versioned/audited.

**Proposed test:** compare local-only, read-only NAS, ordinary audited synchronization, and timeline-aware versioned synchronization after a simulated history divergence. Measure behavior before and after reconnection, including derived memory stores and recovery. Avoid silent conflict resolution; quarantine divergent records and retain independent snapshots.

**Source:** [C-20261204-time-travel-memory-sync](../tier3-conversations/12/2026-12-04-time-travel-memory-sync.md).

## Agent-directed learning and correction

A 2026-12-04 discussion clarified the user's practical learning loop for local agents. The user guides an agent through the steps that led to an error, corrects its understanding, and expects it to attempt the work itself rather than simply receiving a human-written patch. The complete event is retained in detailed logs; concise notes help the agent revisit what happened and why. The agent—not the human—chooses where to implement a lesson, which may involve memory, instructions, source code, tools, or another part of its system. Agents are instructed to train on their logs between tasks.

When an apparent error recurs, the user points to the earlier event and asks why it happened again. The same symptom may have different root causes, so recurrence should trigger renewed diagnosis rather than blindly repeating the prior fix. This should not be simplified to "add every mistake to memory."

The user instructed agents to train by modifying weights and assumes this is happening, but the implementation was not inspected in the conversation. Record actual weight updates as **UNVERIFIED** until training scripts, checkpoints, parameter changes, and deployment behavior are examined. Distinguish base-model weight updates, adapter training, memory/instruction changes, and source-code/tool modifications.

The user's trust model is provisional and outcome-oriented: initially accept a claim, observe ordinary behavior, and let later tasks test whether the claimed improvement holds. This is not blind trust; inspection is welcome, but demonstrated results matter more than the agent's self-report. A useful test should measure persistence, transfer to new tasks, recurrence of root causes, regressions, and cost.

**Source:** [C-20261204-agent-learning-pi](../tier3-conversations/2026/12/2026-12-04-agent-learning-and-pi-troubleshooting.md).

## Continuous time and between-prompt activity

The 2026-12-04 legacy conversation distinguished a prompt-driven agent that receives a new input after a gap from an agent whose process continues during that interval. Three possible modes were discussed:

- **Dormant:** no computation during the gap; only the world clock advances.
- **Observational:** no active reasoning, but sensors/events continue to update.
- **Continuous:** background cognition, planning, observation, and internal activity continue.

A simulation could approximate continuous temporal history by giving agents explicit background-time budgets and recording what they do between scheduled interactions. This is a proposed architecture, not a claim that current prompt-driven LLMs experience elapsed time.

**Source:** [C-ZEUS-FOUNDATIONAL](../tier3-conversations/2026/12/2026-12-04-zeus-foundational-legacy-conversation.md).


## Present-tense seasoning: correction without rewriting history

The user clarified the correction model with a useful distinction: **the past stays as it was; the present seasons it for the current palate.** A later understanding should change the current interpretation, not retroactively alter the record of what was believed before.

Represent a correction as a relationship between two preserved states:

- **X — prior belief:** what the agent thought at the time, with its original context and evidence.
- **Y — revised belief:** what the agent thinks now, with the new evidence or reasoning that caused the change.
- **Correction edge:** `X --revised_to--> Y`, with date, reason, and provenance.

Tier 3 keeps the chronological record of X and the later arrival of Y. Tier 1 carries only the pointer/edge between them. Tier 2 is the living layer: it presents Y as the current best understanding while retaining a concise note that X was previously held and why it changed. Updating Tier 2 is not falsifying history; it is maintaining a current view over an unchanged history.

This is not merely a bug-fix log. It is a general epistemic mechanism for agents: preserve the path by which understanding changed, including uncertainty, abandoned hypotheses, and the evidence that prompted revision. The current note should be readable and useful now, while still allowing a future reader to reconstruct how it got there.

**Example from the Zeus legacy review (2026-12-04):** earlier assistant responses entertained coherent reconstructions of mythic events and sometimes gave them more confidence or precision than the evidence justified. The revised position is that such reconstructions are hypothesis generators, not historical findings; a plausible mechanism (for example, a king triggering a rockfall) must be independently constrained by geology, archaeology, chronology, and known technology. The earlier speculation remains part of the historical record; the current note carries the more cautious interpretation.


## Change history
- 2026-12-04: Added the proposed timeline-divergence/NAS synchronization confound and a controlled test design; this is a hypothesis, not an observed failure.

- 2026-12-04: Explicitly implemented the user's pointer-first Tier 1 preference in this archive.
- 2026-12-04: Added the nature/nurture questionnaire benchmark and its methodological limits.

- 2026-12-04: Added the user's agent-directed correction loop, between-task log review, provisional outcome-based trust model, and explicit uncertainty about claimed weight updates.
- 2026-12-04: Added the relevant branch from C-ZEUS-FOUNDATIONAL after full source review.
- 2026-12-04: Formalized the user's present-tense-seasoning correction model: preserve prior belief X, record revised belief Y and the reason for change, keep Tier 3 chronological history intact, use Tier 1 for the pointer edge, and let Tier 2 express the current best understanding.
