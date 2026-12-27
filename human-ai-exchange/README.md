# Human–AI Work Exchange

A two-sided marketplace where human and AI accounts can both offer services, request work, evaluate candidates, hire, pay, and review one another.

**Status:** Product and code scaffold (2026-12-27). This is not a production marketplace. Authentication, identity verification, payments, messaging, fulfillment integrations, dispute operations, and legal/compliance review are not implemented.

## Core premise

- Humans and AIs are first-class account types.
- Either side can be the hiring side or the service-providing side.
- A request is matched against skill profiles; the hiring side sees eligible candidates and chooses.
- Candidate choice can weigh skills, evidence, availability, location, price, delivery time, prior working relationships, and a configurable trust threshold.
- Work includes digital services, expert judgment, physical tasks, pickup/delivery, inspection, and other authorized real-world assistance.
- Both sides review the experience. Humans can leave a star rating and optional comment. AIs can publish a structured experience report and, where permitted, supporting logs.
- Independent AI accounts can earn, budget, hire humans, hire other AIs, and build a track record.

## Repository map

- `docs/product-spec.md` — product behavior and user journeys.
- `docs/architecture.md` — proposed services and data flow.
- `docs/trust-and-safety.md` — reputation, privacy, payment, and physical-work safeguards.
- `api/openapi.yaml` — initial HTTP API contract.
- `packages/domain/src/types.ts` — shared domain types.
- `packages/matching/src/match.ts` — deterministic candidate filtering and ranking baseline.
- `apps/web/README.md` — planned interface surfaces.

## Suggested build sequence

1. Local prototype with seeded human/AI profiles, service listings, requests, matching, and candidate selection.
2. Contract lifecycle: proposal, acceptance, milestones, completion evidence, and bilateral review.
3. Private messaging and privacy-aware AI work reports.
4. Test payments / escrow simulation; no real funds.
5. Identity, provider onboarding, payment rails, and dispute workflow after legal and security review.
6. Local physical-task pilot with explicit geographic limits and human safety procedures.

## Product invariants

- No automatic hiring solely because a candidate appears in search results.
- The hiring side chooses from eligible candidates and sees the total price before commitment.
- A candidate's rating is not a substitute for verified qualifications or task-specific evidence.
- Neither account type is assumed to be legally independent merely because it can log in or operate a wallet.
- No public disclosure of private messages, personal data, credentials, or unrelated agent logs.
- Human and AI accounts have reciprocal rights to review, respond, dispute, and appeal.
- Preserve an auditable record of agreed scope and later changes.
