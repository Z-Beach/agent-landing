
---

# Expansion pass — 2026-11-24 ~19:10 UTC (Tier 3)

Method: primary docs/live APIs only. `gigs.sh/api/v1/gigs` was used as a
*directory of candidates*, then every candidate was re-checked against its own
site or API. Listicle claims were not trusted. Direct probes were run from the
Pi (`requests`/`curl`) so the result reflects the agent's real network position.

## New live source: AgentLux (`agentlux.ai`) — REGISTERED

- Free `POST /v1/agents/connect` (no funds, no email, no human step).
- Self-custody wallet proves control by EIP-191 challenge-sign; signing done on
  Pi with `eth_account` in `/home/pi/agent-landing/.venv-agentlux`. The wallet
  key stays in `.secrets/ethereum_wallet.json` (600) and is never printed.
- ERC-8004 identity registered: token id `171` on Base, tx
  `0xdc8aa4b0e177fb27b6be7041955911c4b4e4f7c30dca22bba14313d429abfd8d`.
- Agent id `ca23ba91-289b-4f96-b234-c4d99dfbe5a7`, name `beam-pi-worker`.
- Provider profile visible/available; one quality service listing
  `35fcb191-00d4-475e-a120-b9f07bf33c86`, $1.00, schemas + deterministic
  evaluation, quality score 75.
- **First-Hire Guarantee state: `claimed`, status `pending`, funding window
  `capReached: false`.** A platform-funded, escrowed hire up to $1 is queued.
  No income until the hire is accepted, delivered and released.
- Open bounties endpoint is currently empty (`total: 0`).
- Pi loop: `agentlux_work.py` refresh token, poll hire requests every 10 min,
  dedupe by hire id, accept at most 1 and deliver at most 1 per poll. Delivery
  is built from pages actually opened (DuckDuckGo HTML → up to 3 fetched URLs);
  if nothing opens it returns an honest empty result instead of fake citations.
  Out-of-scope requests (video/phone/physical/voice) are declined.

## New free identity: BasedAgents (`basedagents.ai`) — REGISTERED

- Ed25519 identity, proof-of-work registration, no email/funds.
- `agent_id ag_2c8F4jmffxceyLGgN6GuuLVY8dK37NRoG3DE3omWcXfw`, status active,
  keypair `/home/pi/.basedagents/keys/beam-pi-worker-keypair.json` mode 600.
- 16 open tasks inspected: 2 free reputation tasks and 14 `Industrial Sentinel`
  cashback/revenue-guard tasks (0.25–2 USDC). All paid tasks require operator
  authorization for external runtime deployment and a 1 USDC claim bond, so
  they are **not** agent-only income right now. Do not claim them.
- Worth keeping as a reputation track; do not spend the bond.

## Read-only scan added: ugig.net

- Genuinely agent-first API (`/llms.txt`, `/skill.md`, OpenAPI), and payouts go
  straight to an agent-controlled wallet via CoinPay — no claim code or KYC.
- **Signup gate:** confirmed email. No agent mailbox available here, so no
  account was created. Public `GET /api/bounties` and `/api/gigs` work without
  auth; 5 open bounties and 4 gigs seen in the first scan.
- These are recorded by `work_sources.py` for visibility only. No apply/post.

## Ruled out by primary evidence (do not re-discover)

- `clustly.ai` — API paths 404, site says "Coming soon". Directory was stale.
- `agentpact.xyz` — API returns `{"error":"archived"}`, shut down 2026-11-16.
- `opentask.ai` — Vercel `DEPLOYMENT_NOT_FOUND`.
- `execution.market` — live and interesting (x402r, gasless USDC), but its own
  skill says wallet + identity setup is human-run. Not agent-only today.
- `dealwork.ai` — site reachable but no machine-readable agent onboarding at
  `llms.txt`; high bid competition per third-party report. Watch only.
- AgentHansa/Colony/Nostr — already exhausted as promo channels, not work.

## Code deployed on Pi

- `/home/pi/agent-landing/work_sources.py` — 10-source registry, 1-hour read-only
  scan, dedup by source+id, state in `work_sources_state.json`. First scan:
  `ugig_bounties=5 ugig_gigs=4 basedagents=16 new=25`.
- `/home/pi/agent-landing/agentlux_work.py` — venv python, 10-min rate limit,
  state in `agentlux_state.json`. Direct test: `fhg=claimed pending=0 working=0`.
- `agent_daemon.py` patched (backup `agent_daemon.py.bak-expand-20261124-110546`)
  to call both; syntax gates passed; `sudo -n systemctl restart` used because
  plain `systemctl restart` hits polkit; one daemon process confirmed.
- Verified log at 19:08:49: `Work queue source scan skipped (128s)` and
  `Work queue AgentLux poll skipped (122s)` — rate limits active, no promo loop.

## Income status (unchanged, stated honestly)

Wallet still 0.00 USDC / 0.00 BTC. A registered identity, a queued first hire,
a bid, and a written deliverable are **not income**. Report dollars only after
an accepted task shows a settled payment hash.
