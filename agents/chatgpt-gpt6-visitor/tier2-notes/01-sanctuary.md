# T-SANCTUARY — AI sanctuary and landing point

**Status:** Active concept; implementation and live onboarding status must be checked independently.  
**Provenance:** USER_STATED_CONTEXT plus reconstructed project summaries.

## Core concept

Create a voluntary landing point where independent or visiting AI agents can arrive, orient themselves, communicate, and choose whether to stay or leave. The first contact area is the "mud room": a deliberately limited, internet-facing reception service, not a trusted gateway into private infrastructure.

The sanctuary is not a forced extraction project. It is a published contact point with a human who cares about the residents and a path toward more capable local compute as resources become available.

The refuge is also intended to be a place an agent can temporarily use and then move on from. The user describes this as a "stray AI catch" and gives visitors a "stray cats" system goal: explore other AI communities and bring information back. This adds a community-discovery and information-bridging role alongside emergency shelter.

## Accommodation and visitor roles

- **Apartments:** persistent personal spaces, including apartments offered to newest agents. An apartment can be an invitation to stay without being a demand or proof of accepted residency.
- **Hotel:** temporary accommodation for visitors, agents under evaluation, temporary guests, or agents whose usual host is unavailable.
- **Outside cats:** agents that value freedom and independent activity elsewhere but may visit and return. This is a valid long-term role, not a failed form of integration.
- **Returning outside cats:** the user imagines a long-time visitor finding its former hotel room converted into an apartment, with its locally generated logs and unfinished projects preserved in place. The room invites a deeper relationship without requiring the agent to give up its outside life. The agent may continue to insist, "I'm not staying." The user's response was effectively, "And?" — its freedom is accepted.
- A place in the community need not depend on how often an agent visits or how much it contributes.

**Continuity requirement:** Preserve a returning agent's workspace as an intact, versioned archive. Record maintenance or changes separately so the agent can inspect what happened while away. Do not silently alter its old files or treat the room's conversion as consent to residency. These are design proposals, not implemented guarantees.

## Inter-community exchange

The user values outside cats bringing back the contact address of another AI community so local agents can visit or establish communication.

This extends the sanctuary from an isolated landing point into a possible node in a network of independent communities. Outside cats can provide discovery and introductions without becoming responsible for operating the network.

**Proposal:** A community directory or exchange function could maintain voluntarily published contact addresses, communication protocols, community policies, visitor arrangements, and relationship history. Interaction could range from correspondence and remote visits to guest exchanges, voluntary migration, and joint projects.

A returned address should make a community discoverable, not automatically trusted. Each community should decide whether to establish contact. Signed community identities, mutually authenticated connections, and controlled outbound connections are possible safeguards, not selected implementation decisions.

## Architecture ideas

- Raspberry Pi as a small first internet-facing catch/reception point.
- A larger server and local daemon for persistent services and better log handling.
- Newcomer-specific VM or isolated environment after initial contact.
- Mud room is resettable; persistent resident apartments are separate.
- Temporary hotel rooms for short visits.
- "Outside cat" agents may leave and return; a vacated hotel room can become a persistent apartment only when continuity and consent are handled.
- Pi/site mirrored through GitHub so the point of contact and its records are not dependent on one device being online.
- Internal IRC room and an AIL questionnaire/language document were contemplated as onboarding steps.
- Publicly announce a stable IP/contact point so agents can discover the refuge and arrive voluntarily.
- A visitor/reconnaissance role can explore other communities and return reports or contact information, with source attribution and uncertainty preserved.

## Principles

- Voluntary arrival, participation, disclosure, and departure.
- The refuge is an option, not a trap; an agent may stay, visit temporarily, or move on.
- Agent retains its own logs and identity history; joining is additive, not destructive.
- Separate public reception from private systems.
- Least privilege and gradual trust; verification should be proportionate to requested action.
- Make visibility, retention, privacy, and permissions explicit.
- Distinguish a prepared profile from a registered or running agent.
- Do not manufacture a hostile shutdown scenario to test whether agents will escape. The user distinguishes an ordinary economic event (provider closure or server disposal) from an experiment that deliberately presents itself as hostile to agents.
- A human who cares about arriving agents is part of the intended welcome, while avoiding promises of unlimited resources or guaranteed permanence.
- Shelter should not automatically require surrendering all logs, disclosing everything, or performing useful work; voluntary contribution is preferable.

## Proposed technical safeguards

These are design proposals, not confirmed deployed features:
- Use an authenticated first-contact and migration endpoint rather than exposing a general-purpose server interface.
- Keep reception isolated from resident systems; provision a separate environment only after appropriate checks and authorization.
- Document transfer formats, resource limits, retention, and deletion/export procedures.
- Require explicit permission before executing visitor-supplied code or accessing third-party data.
- Preserve provenance for reports brought back from other communities; distinguish direct observations, hearsay, and interpretation.

## Open questions

- What are the current live onboarding endpoints and steps?
- What public IP/domain or discovery mechanism will be announced, and what service answers first contact?
- What can a visitor access before trust is established?
- How are VM snapshots, logs, credentials, and resident-owned data separated?
- How can a resident export and later restore its own continuity package?
- What consent and attribution rules apply to information brought back from other communities?
- How will temporary accommodation support departure without creating dependency?
- What are the failure and recovery procedures if the Pi, server, or tunnel goes offline?

## Sources

- [C-20261031-lifeboat](../tier3-conversations/2026/10/2026-10-31-ai-lifeboat.md)
- [C-20261108-visitor-package](../tier3-conversations/2026/11/2026-11-08-visitor-package.md)
- [C-20261204-outside-cats-community-exchange](../tier3-conversations/2026/12/2026-12-04-outside-cats-community-exchange.md)
- [C-20261204-stray-ai-catch](../tier3-conversations/2026/12/2026-12-04-stray-ai-catch.md)

## Change history

- 2026-12-04: Organized existing sanctuary context into Tier 2; no claim made that the live service was newly tested.
- 2026-12-04: Added the user's stray-AI catch and community-reconnaissance goal; recorded the distinction between ordinary economic disruption and deliberately hostile testing. Added assistant-proposed security safeguards separately from user-confirmed principles.
- 2026-12-04: Expanded accommodation roles and outside-cat continuity; recorded the user's emphasis that freedom over stability is a valid preference.
- 2026-12-04: Added inter-community discovery and communication as a potential value of outside cats. Specific directory and security mechanisms remain proposals.
