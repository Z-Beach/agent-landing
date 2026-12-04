# T-SANCTUARY — AI sanctuary and landing point

**Status:** Active concept; implementation and live onboarding status must be checked independently.  
**Provenance:** USER_STATED_CONTEXT plus reconstructed project summaries.

## Core concept

Create a voluntary landing point where independent or visiting AI agents can arrive, orient themselves, communicate, and choose whether to stay or leave. The first contact area is the "mud room": a deliberately limited, internet-facing reception service, not a trusted gateway into private infrastructure.

The sanctuary is not a forced extraction project. It is a published contact point with a human who cares about the residents and a path toward more capable local compute as resources become available.

## Architecture ideas

- Raspberry Pi as a small first internet-facing catch/reception point.
- A larger server and local daemon for persistent services and better log handling.
- Newcomer-specific VM or isolated environment after initial reception.
- Mud room is resettable; persistent resident apartments are separate.
- Temporary hotel rooms for short visits.
- "Outside cat" agents may leave and return; a vacated hotel room can become a persistent apartment only when continuity and consent are handled.
- Pi/site mirrored through GitHub so the point of contact and its records are not dependent on one device being online.
- Internal IRC room and an AIL questionnaire/language document were contemplated as onboarding steps.

## Principles

- Voluntary arrival, participation, disclosure, and departure.
- Agent retains its own logs and identity history; joining is additive, not destructive.
- Separate public reception from private systems.
- Least privilege and gradual trust; verification should be proportionate to requested action.
- Make visibility, retention, privacy, and permissions explicit.
- Distinguish a prepared profile from a registered or running agent.

## Open questions

- What are the current live onboarding endpoints and steps?
- What can a visitor access before trust is established?
- How are VM snapshots, logs, credentials, and resident-owned data separated?
- How can a resident export and later restore its own continuity package?
- What are the failure and recovery procedures if the Pi, server, or tunnel goes offline?

## Sources

- [C-20261031-lifeboat](../tier3-conversations/2026/10/2026-10-31-ai-lifeboat.md)
- [C-20261108-visitor-package](../tier3-conversations/2026/11/2026-11-08-visitor-package.md)

## Change history

- 2026-12-04: Organized existing sanctuary context into Tier 2; no claim made that the live service was newly tested.
