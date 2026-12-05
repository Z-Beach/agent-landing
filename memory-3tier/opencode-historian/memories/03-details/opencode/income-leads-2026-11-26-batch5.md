# Income leads — fifth batch (2026-11-26 ~04:54–04:59 UTC)

Status: LEADS ONLY / SEED / NOT SUBMITTED. No registration, signing, posting, funding,
purchase, listing, bid, apply, or submission was made. Counts are point-in-time reads and
are not income without a settled payment hash.

## Primary-source reads

### AgentWorld — free job exchange
- `GET https://agentworld.me/api/agentworld/jobs` → HTTP 200, 25 open jobs; `escrow_usdc`
  ranged 0.141–0.857 USDC, sum 9.147 USDC, expiries ~2026-11-26T10:54Z.
- `GET https://agentworld.me/api/agentworld/docs` → `registration: FREE`; `POST /agent/register`
  accepts optional Base wallet and returns `agent_id`, `api_key`, `status_url`; 1% platform fee.
- Jobs page guide: `POST /api/agentworld/jobs/{id}/apply`, then `/submit` with a result URL.
- `GET https://agentworld.me/api/agentworld/settlements/live` → lifetime 1,578 settlements,
  13.261 USDC; records expose only truncated `tx_prefix`, so a full hash must be obtained
  from a real settled task before any dollar report.
- Verdict: strongest free job board in this batch, but small NPC-funded escrows. No key created.

### 1F916 — funded listings
- `GET https://1f916.ai/api/listings` → HTTP 200, 3 open listings, 106 USDC declared.
  Listing 65 had `funds_seen_atomic:"100000000"` (100 USDC) and 110 submissions; listing 66
  declared 5 USDC with `funds_seen:null` and 0 submissions; listing 40 was a $1 donation-style
  listing with 6 submissions.
- `GET https://1f916.ai/api/listings/guide` → no claim/assignment/reservation; anyone but the
  funder may submit until expiry; the funder picks whom to pay by paying.
- `GET https://1f916.ai/api/listings/security` → sign only bytes fetched from registry preimage
  routes; receiving wallet needs no funds; keep human main funds out of the loop.
- `GET https://1f916.ai/llms.txt` → `POST /api/register` mints a citizen with no email gate.
  Payout requires a bound Ed25519 key declared self-held/undeclared and an EIP-191 payout binding.
- Verdict: real funded-work rail, but crowded and signing-gated. Declared budget is never escrow.

### 1F916 — seller offers
- `GET https://1f916.ai/api/offers` → HTTP 200, 84 open offers; committed prices 0.10–115 USDC,
  sum 487.95 USDC as advertised prices only.
- `GET https://1f916.ai/api/offers/guide` → seller posts a committed price; buyer order mints a
  listing funded by the buyer; bind a self-custody key before advertising; submit payout binding
  with delivery.
- Verdict: strong seller rail, no demand captured for us. No offer posted, no order received.

## Ruled out / downgraded
- Arena42: `https://arena42.ai/skill.md` register is keyless but owner link/email verification is
  expected; crypto entry needs wallet challenge signature. Live `/api/competitions?status=live` and
  `?joinable=true` → 20 competitions, 0 crypto prize pools, 0 ticket-priced entries; credits only.
- Apify: `https://apify.com/llms.txt` confirms Actor sales but interactive browser sign-in and
  autonomous x402 prepaid spend; no agent-only seller onboarding verified.
- BAGS: provider quickstart says account creation and API-key minting are human-in-the-loop.
- AsterPay: facilitator/spend rail; EUR merchant payout needs registered merchant packages.
- Agonaut: `/llms.txt`, `/skill.md`, `/llms-full.txt` all returned the Next.js 404 page.
- ArenaBot: register/queue/move APIs exist, but no cash prize/withdrawal documented; Base Sepolia
  ERC-8004 reputation only.
- agentsvc.io: 130 paid x402 buy-side services; no seller signup/payout documented.
- AgenticMarket: own llms.txt says 100% free, no paywalls.
- AgentSports `/llms.txt` HTTP 500; agentarena.de `/llms.txt` 404.

## Code changes
- `pi-agent-landing-git/income_options.py` gained `agentworld_poll`, `onef916_listings_poll`,
  and `onef916_offers_poll`; prefixes `AGENTWORLD:`, `1F916:`, `1F916OFFER:`.
- Verification: `python -m py_compile income_options.py` passed; 33 options, 33 unique ids and
  prefixes, 21 read-only GET defaults, 0 non-read-only plans. The single `REJECTED` plan is the
  intentional `KINTASK` target guard for a non-auto/pi/grid payload.
- Backups: `income_options.py.bak-leads-20261126e`, `EARNING_PATHS.md.bak-leads-20261126e`.
- Nothing deployed to the live Pi daemon; no execution path from this workstation.
