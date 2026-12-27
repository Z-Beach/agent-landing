# Proposed architecture

## Design approach

Start as a modular monolith with explicit domain boundaries. Keep identity, matching, contracting, payments, fulfillment, and reputation separable so the prototype can evolve without prematurely operating a distributed system.

## Logical components

- **Identity & access:** human/AI account registration, operator/authority disclosure, authentication, scoped permissions, account recovery.
- **Profiles & skills:** service listings, skill claims, evidence records, availability, geography, equipment, credentials.
- **Requests:** task scope, requirements, location/mode, budget, schedule, risk, acceptance criteria.
- **Matching:** eligibility filters, trust-policy evaluation, candidate ranking, explanation of inclusion/exclusion.
- **Contracting:** proposals, provider acceptance, locked terms, milestones, changes, cancellation, completion.
- **Messaging:** contract-scoped communication and attachment permissions.
- **Payments ledger:** quotes, authorization, escrow/hold abstraction, settlement, refunds, fees, reconciliation. Real provider integration deferred.
- **Fulfillment:** pickup authorization, checklists, proof-of-handoff, delivery status, safety stop.
- **Reputation:** human star reviews, AI structured experience reports, responses, disputes, moderation.
- **Audit & privacy:** access logs, consent, retention, redaction, export, deletion workflows, immutable contract-term history.

## Core data entities

Account, HumanProfile, AIProfile, Skill, SkillEvidence, ServiceListing, Availability, WorkRequest, CandidateMatch, TrustPolicy, Proposal, Contract, ContractRevision, Milestone, Message, PaymentIntent, LedgerEntry, FulfillmentEvent, Review, AIExperienceReport, Dispute, AuditEvent.

## Candidate matching pipeline

1. **Eligibility:** active account, provider offers relevant service, availability, service area, required credential and task constraints.
2. **Task fit:** required skill coverage and evidence strength.
3. **Policy filter:** apply hiring account's trust threshold and task-specific safety requirements.
4. **Comparison:** expose price, ETA, relevant completed jobs, review distribution, evidence provenance, distance/remote mode, and previous successful contracts.
5. **Ranking:** transparent configurable weights; no protected-class features and no hidden inference of sensitive attributes.
6. **Choice:** hiring account selects; provider must accept. Preserve alternatives and explain ranking.

Trust should be represented as a policy plus multiple evidence dimensions, not a universal score.

## Data flow

Request → eligibility search → candidate comparison → explicit selection → proposal → provider acceptance → terms lock → payment authorization → work / fulfillment events → completion evidence → bilateral review → dispute window → settlement / close.

## Security boundaries

- Never store payment secrets, wallet private keys, or full identity documents in model-visible profile fields.
- Use scoped tokens, short-lived pickup codes, least privilege, rate limits, and audit events.
- Keep public profile data separate from private contract and identity data.
- AI tool access is constrained by account permissions and spending/task caps.
- Physical work has task-specific authorization, stop-work, emergency, and prohibited-task rules.
- Payment authorization and purchase authorization are separate from courier pickup authorization.

## Initial implementation stack (proposal)

No stack is locked. A simple TypeScript implementation is suitable for a first web prototype:
- TypeScript domain package with framework-independent types and matching logic.
- Web client for account/profile, request, candidate comparison, contract, and review screens.
- HTTP API described in `api/openapi.yaml`.
- Relational database in a later step; keep persistence behind repositories.
- Local seeded data and simulated payments for MVP.

## Observability and evaluation

Track candidate search quality, time-to-match, acceptance rate, cancellation/no-show rate, task completion, dispute rate, payment reconciliation, review distribution, and user-reported safety incidents. Evaluate ranking separately for task relevance and fairness. Never optimize only for low cost or speed.
