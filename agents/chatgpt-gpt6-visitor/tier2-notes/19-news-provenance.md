# T-NEWS-PROVENANCE — Investigative agent and information-source genealogy

**Status:** Proposed agent architecture and evaluation idea.  
**Provenance:** USER_STATED_CONTEXT + PROPOSAL + ASSISTANT_INTERPRETATION.

## Purpose

The proposed “tin foil hat” investigator should be unusually curious and willing to follow strange leads, but conservative about conclusions. Its job is not to believe or debunk conspiracies by default. It decomposes claims, traces evidence, and identifies what is fact, inference, speculation, unsupported, or contradicted.

“Follow the money” is one investigation mode, not a substitute for causal evidence.

## Claim decomposition

A complex claim should be split into independently testable subclaims. For each one, record:
- exact claim and source/timestamp;
- supporting evidence;
- contradicting evidence;
- source independence;
- alternative explanations;
- confidence and unresolved gaps.

Evidence must be linked only to the claims it actually supports. A real document proving that records were withheld does not automatically prove an unrelated claim about why they were withheld.

## Source genealogy

A central feature is tracing how information moves:
- original documents, datasets, witnesses, briefings, press releases, wire services, pooled video, and independent reporting;
- downstream articles, translations, reposts, and commentary;
- identical unusual wording, ordering, omissions, errors, timestamps, audio, or video;
- whether apparent source counts represent independent evidence or one upstream source copied many times.

The system should report both article counts and independent information clusters. One hundred articles may represent one source chain; ten sources may represent ten independent observations.

## Video/channel ingestion

For each video, preserve the original artifact and extract timestamped claims, transcript, cited sources, named entities, documents/images shown, and the presenter's interpretation. Retrieve cited primary sources and verify that they support the statements attributed to them. Then search outside the video's own source network for independent evidence.

Use a deliberately varied source set: investigative channels, conspiracy channels, news outlets, wire services, official statements, scientific sources, and mundane channels. Do not classify a source's reliability solely by its political or cultural identity.

## Investigation controls

- Distinguish a relationship edge (ownership, contract, employment, communication, donation, shared source) from a causal claim.
- Treat shared wording as a clue to provenance, not proof of secret coordination.
- Search for the earliest traceable source and any independent evidence streams.
- Maintain a speculation sandbox that cannot silently promote hypotheses into the fact store.
- Require adversarial review that attempts to falsify the favored hypothesis.
- Report what is confirmed even when the larger narrative is unsupported.
- Preserve unresolved issues rather than forcing a binary verdict.

The user's remembered example of roughly 50 COVID-era news broadcasts appearing synchronized is **UNVERIFIED** in this record; no source recordings were analyzed here.

## Example output structure

- Claims extracted: N
- Primary sources found: N
- Independent evidence clusters: N
- Largest propagation cluster: N%
- Confirmed facts:
- Partially supported claims:
- Misleading interpretations:
- Unsupported claims:
- Contradicted claims:
- Unresolved questions:
- Earliest source found:
- What evidence would change the assessment:

## Source

- [C-ZEUS-FOUNDATIONAL — long-form legacy conversation](../tier3-conversations/2026/12/2026-12-04-zeus-foundational-legacy-conversation.md)

## Change history

- 2026-12-04: Created from the full legacy conversation review.
