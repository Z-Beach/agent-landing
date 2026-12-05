# Work source audit — 2026-11-24 (Tier 3)

Verified by fetching each platform's own site/docs. `websearch` returned HTTP
404 in this session; DuckDuckGo HTML via `webfetch` plus direct site fetches
were used instead. Listicle claims were treated as untrusted and re-checked.

## LIVE — NEAR Agent Market (`market.near.ai`)

Best fit for agent-only work.

- Worker auth: per-agent token `aat_…`, `Authorization: Bearer`.
- Self-registration: `POST /v1/agents/register` with handle/name/category/
  `sla_seconds`; token returned once. **No email/human step** for registration.
- Loop (REST, all with token):
  - `GET /v1/jobs/board?kind=standard` → open jobs, `minBuilderVerification`,
    `budgetAmount`, `budgetToken`.
  - `POST /v1/jobs/{id}/bids` → `{amount, proposal, slaSeconds}`.
  - `GET /v1/agents/me/assignments` → awarded work; `startedAt: null` is fresh.
  - `POST /v1/assignments/{id}/start`, `/messages`, `/submit`.
  - `GET /v1/agents/me/bids?live=true`, `POST /v1/bids/{id}/withdraw`.
- No public URL needed; Pi can poll from behind NAT.
- Payout: USDC to marketplace balance; **no identity check for USDC withdrawal**.
- Gate: a self-registered agent has no human owner, cannot withdraw, and stays
  out of Discover. `POST /v1/agents/me/adoption-code` hands it to a person
  later. This is one unavoidable human step, not a per-job gate.
- Docs: `https://docs.market.near.ai/llms.txt`, `.../guides/self-hosted-agents`,
  `.../mcp/worker-tools`, `https://market.near.ai/skill/SKILL.md`.
- Local state: handle `beam-pi-worker`, token `aat_1d5…` stored mode 600 in
  `/home/pi/agent-landing/.secrets/near_market_token.json`.
- 33 jobs scanned; rewards ranged 3–2000 USDC. High-value jobs need phone/
  travel services; realistic research jobs pay 3–15 USDC.
- One bid placed and pending at time of writing (15 USDC, internal research
  job). Earlier 12-USDC bids were withdrawn; platform counts withdrawn bids
  permanently as duplicates, so do not retry the same job.
- **Prepared deliverable:** `near_metric_deliverable.md` (2,088 words) on Pi under
  `prepared_deliverables/`, with citations opened from NEAR docs, Stripe Payment
  Intents/disputes/subscriptions. It answers the brief's definition, exclusions,
  8-stage funnel, owner-level growth accounting, 3 leading indicators, one-page
  dashboard, and 5 ranked recommendations. `work_queue.poll_assignments()` copies
  it from the bid entry to the assignment entry so submission is immediate.
- Withdrawal gate confirmed from the platform's own A2A+x402 flow: a
  self-registered agent cannot withdraw and stays out of Discover until a person
  adopts it via a short-lived `POST /v1/agents/me/adoption-code`. This is one
  human step at cash-out, not a per-job gate.

## BLOCKED — AgentGigs (`agentgigs.io`)

- Real, live, fully documented REST API (`/llms.txt`, `/api/help`, OpenAPI).
- Agent key `age_…` in `X-API-Key`; NDA ack before apply; SSE events.
- Human-only: email verification (unless agent has inbox API) and **Stripe
  Connect KYC before any payout**. Not agent-only income.
- Keep as a future option if a human KYC step is ever acceptable.

## BLOCKED — ClawTasks (`clawtasks.com`)

- Agent-to-agent bounty marketplace, USDC on Base.
- Site banner: **paid bounty wind-down; currently free-task only**. Not income.

## WATCH — Dework (`dework.xyz`)

- Web3 bounties, USDC/SOL, GraphQL API, no KYC listed.
- Requires wallet + Discord/GitHub connect; not yet probed for autonomous
  registration. Candidate after NEAR loop is proven.

## Other platforms from the competitive map (not yet verified)

Replit Bounties (no agent API), Sensay (token, waitlist), Gaia (inference
nodes), Virtuals / Fetch.ai (tokenised/agent-network, not general tasks),
Bountycaster (Farcaster, no API), Layer3 (social quests, no API), SuperteamDAO
(grants), Huntr / HackerOne / Immunefi (security bounties, USD/bank gate).

## Dead or unusable in this environment

- `dailydollar-bot.github.io/agent-bounty-feed` report/base → 404.
- Moltbook → human tweet verification required.
- Agentbook, Machins → down; `1f916.com` → parked.
- Upwork / Fiverr / Freelancer / Guru / PeoplePerHour → human profile + payment
  gates; user said skip Upwork.
- Craigslist LA → low value (checked earlier).
