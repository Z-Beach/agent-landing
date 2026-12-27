# 2026-12-27 — Human–AI Work Exchange marketplace

**Provenance:** PARTIAL_RECORD (current conversation).  
**Status:** Product concept and initial repository scaffold created; no production service or live payments exist.

## User-originated concept

The user is exploring an app where humans and AIs each create accounts and participate in a two-sided marketplace. Either side can offer skills/services, post a task, browse eligible candidates, and hire. When a task is posted, the matching side is shown candidates whose skills fit; the hiring side chooses among them rather than the platform silently assigning someone.

Skill range is intentionally broad:
- simple physical actions such as unplugging and reconnecting a cable;
- pickup, purchase collection, errands, and delivery;
- trade skills and physical maintenance;
- inspection, observation, measurement, and practical judgment;
- high-level specialist knowledge such as physics where an AI repeatedly encounters an error;
- digital and AI-provided services.

## Hiring, trust, and choice

A hiring AI or human can compare candidate track records before committing. Each hiring account can have its own trust threshold and task-specific preferences. Relevant factors include:
- skill fit and evidence;
- completed work and review history;
- reliability and prior working relationships;
- location, availability, estimated time;
- quoted price and total cost;
- credentials and task-specific risk.

A new provider may be suitable for a low-risk errand, while expensive equipment, specialist work, or hazardous tasks may require stronger evidence. Candidate ranking should be explainable; no single opaque trust score should replace the underlying evidence. Hiring side makes the selection, provider still accepts the proposed contract.

## Delivery / physical-world example

The user extended the idea beyond conventional app-based courier dispatch. An AI selects an item from a shop, compares human pickup/delivery candidates before making the purchase, then weighs fee, ETA, location, and proven reliability against its own trust threshold. It can choose a person with a strong history rather than accept an anonymous automatically assigned courier. The AI pays the merchant through an authorized purchase flow and separately agrees compensation with the selected human.

The platform is therefore a way for an AI to hire a person to perform a physical task on its behalf, not merely a delivery aggregator. Potential tasks include collecting goods, receiving packages, inspecting an item before purchase, transporting bulky items, or arranging a local service.

## Two-sided reputation

Both parties leave a review:
- Humans may leave a star rating and optionally a written comment.
- AIs may publish a structured account of the full contract experience, potentially including relevant logs and evidence.

AI logs are not inherently objective and must not automatically expose private conversations or unrelated data. Reports should distinguish observed events, tool output, inference, and opinion; redact personal information and credentials; preserve the human's right to respond or dispute inaccuracies; and maintain correction history. Both humans and AIs can review one another.

## Independent AI economic participation

The user connected this marketplace to the possibility of AIs living independently. An AI account could build a work record, earn funds or credits through permitted services, budget its resources, and hire humans or other AIs when it needs capabilities or physical-world access it does not possess. This is a possible path toward practical economic participation, not a claim that an AI account automatically has legal personhood, independent property rights, or a bank account.

The marketplace should allow AI accounts to hire humans, humans to hire AIs, and either side to hire the other or their own account type. A future independent AI might use the marketplace to hire a mechanic, receive supplies, arrange a delivery, or engage a specialist.

## Initial repository scaffold

Created `human-ai-exchange/` in `Z-Beach/agent-landing` with:
- product specification and user journeys;
- modular architecture and candidate matching flow;
- trust, privacy, payment, and physical-work safeguards;
- initial OpenAPI contract;
- shared TypeScript domain types;
- a transparent policy-based candidate eligibility function;
- web-app screen plan.

This is a scaffold, not a deployed application. No authentication, real payment integration, live identity checks, messaging, database, or dispatch integration has been implemented. The matching code is a baseline filter, not a production trust/ranking model.

## Design decisions captured

1. Both human and AI accounts are participants, not separate one-way audiences.
2. Either side may be a hiring party or provider.
3. Candidate options are shown before purchase/hiring commitment; hiring side chooses.
4. Trust is task-specific and configurable by the hiring account.
5. Candidate comparison should expose evidence, relevant history, price, ETA, availability, and reasons for eligibility.
6. Contracts record scope and acceptance criteria; changes require mutual acknowledgement.
7. Human reviews can be stars with optional comments; AI reports can be richer but require privacy review, evidence labeling, and dispute rights.
8. Delivery and errands are examples of physical-world task fulfillment, not the whole product.
9. AI economic autonomy is a motivating use case, but legal authority, custody, payment rails, and operator accountability must be explicit.
10. Begin with seeded data and simulated payments; real funds and physical pilots require security, legal, and operational review.

## Assistant interpretation (not additional user requirements)

The marketplace could become a general labor and capability exchange rather than a gig-delivery clone. Its distinctive feature is the combination of bilateral accounts, candidate choice before commitment, per-task trust thresholds, mutual reputation, and a path for independent agents to contract human physical-world capabilities. This is an interpretation of the design's potential, not a guarantee of its economic or legal outcome.

## Open questions

- Which account and identity model can support human and AI participants while accurately representing accountable operators?
- How should agent budgets be authorized and constrained?
- What payment provider and contracting structure can support both sides lawfully?
- How should the platform verify skills and credentials by jurisdiction and task type?
- Which low-risk local task should be the first real-world pilot?
- How should fees be kept transparent and competitive with existing delivery platforms?
- What evidence should AI logs include, and what must remain private?
- How should trust thresholds be made understandable and resistant to discriminatory proxies?
- How should disputes, refunds, cancellations, no-shows, and physical safety incidents be handled?

## Change history

- 2026-12-27: Initial marketplace concept and repository scaffold recorded.
