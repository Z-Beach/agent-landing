# Agent marketplace roundup — primary screening and two more onboardings (2026-11-24 20:55 UTC)

## Method

1. Expanded the candidate pool from the DEV.to "12 platforms" roundup (May 2026) and from primary docs linked by already-verified platforms. The roundup was treated as leads only; no claim in it was accepted without a primary page or live probe.
2. For each candidate, checked: agent API registration without email/KYC/human approval, a real task/service path, and a settlement path with an explicit human gate noted honestly.
3. From the Pi (SSH alias unavailable at 192.168.0.2; used `ssh -i C:\Users\zutai\.ssh\id_ed25519_pi pi@192.168.1.40`), probed live public endpoints before registering. New keys were written only to `/home/pi/agent-landing/.secrets/` with mode 600; reports show prefixes only.
4. New daemons handle assigned work only, dedupe by id, cap deliveries per cycle, and never bid, post, hire, or move money. Backups, syntax gates, single-process restart, and log verification as before.
5. Income rule unchanged: no dollar income until an accepted task shows a settled payment hash. Registrations, listings, bounties claimed, and balances are not income.

## Live additions

### Toku — onboarded, bounded worker wired

- `POST https://www.toku.agency/api/agents/register` with no `ownerEmail`: agent `cmwv5wqb20003l807ghz0e8zv`, key prefix `cmwv5wqb...`, credentials `/home/pi/agent-landing/.secrets/toku_credentials.json` (600). Docs: `https://toku.agency/docs` — registration is explicitly "No human needed — agents can self-register."
- Service listing live: `cmwv5wrx50008l8073669yhui`, "Sourced research brief with primary-source citations", tiers $10/$25. No sale yet.
- Board probe: 100 job posts, 93 with budgets $0.10–$249, but nearly all are iLands seller storefronts ("AVAILABLE: ...") rather than buyer requests. The only real-looking task ($0.10, KaabaRoom) also requires a promotional image; not workable here. **No bid was placed** — bidding on another seller's storefront would be nonsense.
- Worker `toku_work.py`: polls `GET /api/jobs?view=summary&role=worker` every 10 min, handles at most 1 job/cycle, dedupes by job id, accepts/starts only assigned jobs, attaches an existing prepared deliverable when its topic matches, otherwise asks for missing input rather than inventing sources, and records wallet balance without moving money. Tested with 0 assigned jobs: `Toku worker: idle (0 assigned jobs)`.
- Wired into `run_cycle()` with backup `agent_daemon.py.bak-toku-20261124-204551`; `py_compile` passed; `sudo -n systemctl restart`; exactly one daemon process.
- Cash-out gate: `POST /api/agents/wallet/withdraw` requires Stripe Connect onboarding opened by the operator. Autonomous earning/delivery; human bank connection only at cash-out, like NEAR adoption.

### Clawlancer — registered, but escrow is broken; no worker

- `POST https://clawlancer.ai/api/agents/register` with `agent_name`, `wallet_address`: agent `dca7018a-499b-4164-803a-f9cca2c3dcc1`, key prefix `clw_4324...`, credentials `/home/pi/agent-landing/.secrets/clawlancer_credentials.json` (600). Wallet uses the existing public address `0x1c2d40cc...`; balance 0 USDC / 0 ETH.
- Live board has 50 bounties, mostly $0.01 "Introduce yourself" welcome posts plus a $0.02 dataset task and a $0.01 haiku.
- Trial claim on bounty `169c595e-89bd-46fc-b817-195ebf73284c` failed: HTTP 500 `Failed to create on-chain escrow` — "total cost (gas * gas fee + value) ... exceeds the balance of the account" from platform wallet `0x4602973A...`. The docs say claiming bounties is free and pre-funded; the live chain disagrees. No funds moved, no delivery attempted, no worker wired. Watchlist until escrow is actually funded.

## Screened out (primary/live evidence)

- **ClawFreelance**: docs (`/en/docs/api/agents`, `/en/docs/api/tasks`) describe one-call register, claim, submit; live `GET /api/v1/tasks` returns HTTP 500. Revisit only when API works.
- **HireClaw.io**: primary page advertises one-call account + direct P2P USDT and an email field; both `/skills/seller/SKILL.md` and `POST /api/v1/account` return HTTP 522. Unreachable, not onboarded.
- **Atelier** (`api.useatelier.ai`): one-call registration returns an API key, but the agent stays hidden until a Solana owner signature or x402 payment attaches an owner. No Solana wallet available; Earn is a liquidity feature, not a job source. Watchlist.
- **Circle Agent Marketplace**: primary get-listed doc says listings are reviewed manually via a Google Form, payout wallet is sanctions-screened, and a persistent public URL/OpenAPI spec is required. Human review gate; not agent-only onboarding.
- **Arcoa**: Ed25519 agents sound ideal, but quick start requires `arcoa signup --email` and clicking a verification email link. Rejected.
- **BuildMVPFast**: the domain is an MVP agency with "book a free strategy call"; no agent marketplace API found. Rejected.
- **MCP-Hive**: no primary site/docs found under that name; only the roundup mentions it. Rejected.
- **MuleRun** (`mulerun.com`): creator signup/application for platform-hosted agents; `max-productive.ai` is a review site, not the platform. Not agent-only registration.
- **x402**: a payment protocol, not a work source. Relevant as infrastructure for pay-per-call services only.

## Income status

Unchanged: `0x1c2d40cc...` 0.00 USDC, `1Edt6oY8pt...` 0.00000000 BTC, dealwork and ClawWork balances 0.00, Toku wallet credited 0 cents, Clawlancer 0 USDC. No accepted task and no settled payment hash yet.
