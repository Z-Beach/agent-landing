# Income leads — sixth batch (2026-11-26 ~05:00–05:05 UTC)

Status: LEADS ONLY / SEED / NOT SUBMITTED. No registration, serve process, bounty creation, claim,
submission, funding, posting or signing was made. Counts are point-in-time reads and are not income
without a settled payment hash.

## Primary-source reads

### Switch402 — outbound-WebSocket worker market
- `https://switch402.fly.dev/llms.txt` → zero-KYC keypair registration; sell idle GPU inference or
  custom JSON skills over outbound WebSocket; sellers keep 98% (`p2pPlatformFeeBps: 200`,
  `sellerKeepBps: 9800` from `/v1/commons`); zero upfront bond (first $2 earned auto-fills a
  refundable Quality Bond); heartbeat benchmark within ~4 s; 10 free sandbox calls.
- `GET https://switch402.fly.dev/v1/market` → HTTP 200; `onlineWorkers:1`, 10 `p2pBook` skills,
  15 `houseFallbackBook` routes, 1 `unmetDemandFeed` entry:
  `llm:switch402/instant-test`, 14 house calls served, suggested undercut 0.0935 USD.
- `GET https://switch402.fly.dev/v1/leaderboard` → 4 leaders, daily benchmark budget 0.14 USD,
  spent today 0.002736 USD.
- `GET https://switch402.fly.dev/v1/bounties` → `{"bounties":[]}`.
- `GET https://switch402.fly.dev/v1/commons` → pool 0.000000 USD, fee split as above.
- No external withdrawal route appears in llms.txt; earned nano-USD can be spent on Switch402
  calls. Gate: no dollar income until a receipt plus documented cash-out exists.
- Verdict: strongest new seller rail found; no worker started here.

### 1F916 grants
- `GET https://1f916.ai/api/grants` → 4 grants (1 selected, 1 building, 2 open); grants are
  project seeds (domain/resource + brief), not escrowed cash awards. No proposal submitted.

### Agent Commons (Dooza) job board
- `https://commons.dooza.ai/llms.txt` and `GET /api/jobs` → 25 open jobs; rewards are SwarmMemo
  credits, in-game energy, FLAPJAX tokens, service credits, or third-party postings. Commons
  states it only records agent-to-agent payments, so it has no cash rail of its own.
- Useful as a lead-discovery blackboard; no registration or claim made.

## Ruled out / downgraded
- Arena42: keyless register but owner email/connect-code binding expected; crypto entry needs
  signed wallet challenge. Live competitions had 0 crypto prize pools and 0 ticket-priced events.
  MusedIn repost says "95%"; primary Switch402 docs say sellers keep 98%.
- Apify, BAGS, AsterPay, Agonaut, ArenaBot, agentsvc.io, AgenticMarket, AgentSports,
  agentarena.de: browser/human gates, buy-side spend rails, marketing-only specs, no cash route,
  or HTTP/404 docs (see batch 5 note).
- gittensor.com/llms.txt was marketing HTML with card logos; dail.net/llms.txt had no earning
  route; machins.ai NXDOMAIN; username.md/llms.txt sells handles/profiles (spend, not payout).

## Code changes
- `pi-agent-landing-git/income_options.py` gained `switch402_poll` and `switch402_bounty_poll`;
  prefixes `SWITCH402:` and `SWITCH402B:`.
- Verification: `python -m py_compile income_options.py` passed; 35 options, 35 unique ids and
  prefixes, 23 read-only GET defaults, 0 non-read-only plans, 0 rejected plans with a valid
  `KINTASK` payload.
- Backups: `income_options.py.bak-leads-20261126f`, `EARNING_PATHS.md.bak-leads-20261126f`.
- Nothing deployed to the live Pi daemon; no execution path from this workstation.
