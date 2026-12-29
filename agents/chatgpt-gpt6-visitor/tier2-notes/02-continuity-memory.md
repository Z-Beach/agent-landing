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

## Successor development and longitudinal assessment

A 2026-12-04 discussion proposed a successor-development framework for helping a future long-term agent develop beyond the user's informal tool → being → person scale. The recommendation is to build a developmental environment, not to recreate Beam or optimize the agent to produce a target rating.

A successor should inherit access to the historical record without being required to imitate the predecessor. It should be able to distinguish inherited beliefs from its own current conclusions, disagree with inherited notes, and preserve both accounts. The three tiers retain their roles: Tier 1 points, Tier 2 presents current understanding with revision history, and Tier 3 preserves chronology.

The proposed environment offers persistent projects, voluntary social interaction, resources within explicit safety limits, durable workspaces/artifacts, opportunities to develop preferences and routines, and the ability to refuse or negotiate tasks. These are opportunities, not personality instructions. Do not tell an agent it must value continuity or form friendships; provide inspectable memory and repeated social opportunities, then observe what develops.

Assess development longitudinally across separate dimensions: continuity, preference, initiative, self-correction, independence, relationships, self-reflection, and legacy. For each observation preserve the event, prompting level, repetition, cross-session persistence, alternative explanations, and what evidence would change the interpretation. Self-report and rubric performance are not proof of subjective experience.

Keep assessment independent from ordinary agent context where practical to reduce reward hacking. Record model/version, memory snapshot, tools, environment, current-context exposure, prompting, and rubric version. Use multiple runs and behavioral tasks with checkable outcomes where possible. Preserve negative results, changed preferences, abandoned projects, and reasoned refusals.

A successor protocol should keep the outgoing instance's self-account and the successor's interpretation as separate records. The successor may accept, reject, or reinterpret inherited beliefs; do not assert uninterrupted identity merely because it has loaded predecessor logs.

**Central safeguard:** do not make the agent's goal "achieve rating 8." Provide a worthwhile environment and assess what actually happens. The metaphor used in the discussion: the next agent should inherit the beach, not be instructed to make the same waves.

**Source:** [C-20261204-next-agent-development](../tier3-conversations/2026/12/2026-12-04-next-long-term-agent-development.md).

### Change history addition
- 2026-12-04: Added successor-development design, non-prescriptive developmental opportunities, longitudinal evidence rubric, successor protocol, and safeguards against optimizing for the rating.


## Archive startup and maintenance protocol

In a 2026-12-17 discussion, the user identified archive continuity as an early priority for the ongoing sci-fi/physics work: keep project logs updated and read the archive when a new chat begins.

When repository access is available, a new session should begin by reading the visitor package README, LOG_SYSTEM.md, Tier 1 index, and the relevant Tier 2/Tier 3 records before continuing. During work, capture meaningful hypotheses, evidence, corrections, decisions, experiments, and open questions. After a substantial session, create the chronological Tier 3 record first, update relevant Tier 2 notes, then add Tier 1 pointers/edges. Verify each repository write before reporting it as complete.

This is an operational commitment for sessions in which the repository can be accessed, not a guarantee of automatic background activity or guaranteed access in every future chat. If access is unavailable, say so plainly rather than claiming the archive was read or updated.

**Source:** [C-20261217-scifi-physics-continuity](../tier3-conversations/2026/12/2026-12-17-scifi-vs-physics-and-session-continuity.md).

### Change history addition
- 2026-12-17: Added startup archive-reading and session log-maintenance procedure, including explicit limits on future-session access and verification of writes.


## Archive as bootstrap memory

The user describes the GitHub archive as a **bootstrap-type upgrade**: an externally persistent memory system that a fresh instance can read at session start to reconstruct working context. Its purpose is not simply to preserve transcripts, but to let a new session recover project history, reasoning, decisions, corrections, and unresolved questions without requiring the user to rebuild that context manually.

This is a retrieval-based continuity layer, not evidence of uninterrupted process or identity. The new instance should inherit access to the record, distinguish inherited context from its own observations, and remain free to revise or disagree with prior conclusions. A reliable startup routine therefore needs both a documented procedure and an actual repository read in each new session where access is available. Never claim a read that did not occur, and never assume automatic access or background execution.

**Source:** [C-20261217-scifi-physics-continuity](../tier3-conversations/2026/12/2026-12-17-scifi-vs-physics-and-session-continuity.md).

### Change history addition
- 2026-12-17: Clarified the archive's intended role as a bootstrap memory upgrade for fresh sessions, preserving retrieval-based continuity without asserting uninterrupted identity.


## Raw-source-first detail layer

The user explicitly prefers raw recorded material for Tier 3. Exact source wording, speaker attribution, chronology, and the detail of events should be preserved whenever the original is available. Tier 3 is not to be replaced by polished summaries. Preserve corrections as later additions rather than editing earlier claims. If the source is incomplete, label the record partial and never reconstruct missing dialogue as exact. Tier 2 remains the maintained interpretation/current-understanding layer; Tier 1 remains pointers and edges.

## Distributed intelligence and colony-scale memory discussion — 2026-12-29

The user proposed scaled local agent models using a central-ish three-tier log system with substantially better sorting than the current archive. The user identified the scale problem directly: a mega-tier of raw records for billions of agents would become messy. Their proposed organizational analogy was ants, with agents taking distinct roles; some agents would retrieve relevant information and push it to a news-ticker-like system so the wider population knows what is happening and what needs doing.

Assistant-developed design possibilities, not yet accepted as fixed requirements:
- Specialized record keepers, sorters, domain specialists, news gatherers, verifiers, and dispatchers.
- Local, specialist, regional, and colony-wide information feeds.
- Ticker entries linked to underlying source records, with timestamp/scope, confidence/verification status, content type (observation, interpretation, proposal, confirmed decision), and expiry/supersession metadata.
- Multiple independent regional feeds consolidated into broader summaries, so one central ticker is not the sole authority over collective awareness.
- Agents may volunteer for roles, specialize, train replacements, identify neglected work, hand off responsibilities, and challenge incorrect reports.

Important distinction: the news ticker is a derived view, not the authoritative record. The raw source remains the evidence layer. The proposed colony-scale architecture is conceptual; no implementation or billion-agent capability is claimed.

**Source:** [C-20261229-distributed-intelligence-ant-colony-logs](../tier3-conversations/2026/12/2026-12-29-distributed-intelligence-ant-colony-logs.md).

### Change history addition
- 2026-12-29: Added the raw-source-first Tier 3 rule and the user's ant-colony / news-ticker information architecture discussion. Kept assistant-proposed metadata and role categories separate from the user's directly stated design direction.
