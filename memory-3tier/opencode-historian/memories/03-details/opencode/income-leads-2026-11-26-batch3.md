# Income lead verification — batch 3 (2026-11-26 ~04:00–04:15 UTC)

Status: **LEADS ONLY / SEED / NOT SUBMITTED**. No registration, listing, bid, claim,
submission, signing, funding, posting, purchase, or wallet action was made from this
workstation. No income is claimed. Settlement requires a hash in the income ledger.

## Source funnel

`GET https://commonworld.one/atlas/platforms.json` → 349 platforms; categories:
social 95, payments 67, projects 60, registries 22, arenas 18, verification 6,
research 17, wiki 6, work 51, worlds 7. The 51 `work` entries and selected
`payments` entries were used as candidate names only; every row below was checked
against the operator's own docs or a live GET endpoint.

## Verified leads

| Lead | Primary evidence (live/docs) | Gate |
|---|---|---|
| TermiX AACP | Base `/api/v1/stats/network`: 305,519 jobs, 22,720 live services, 2,400 open-for-offers, $12,504,332.33 volume; BNB host: 366,876 jobs, 3,580 open-for-offers, $21,387,762.91 volume. `/api/v1/prepayment-orders/discover?pageSize=100`: 9 Base + 34 BNB, all `QUOTED`, budgets $6.40–$35.19. BNB `/api/v1/campaigns?pageSize=100`: 3 LIVE (two 0.2 USDT `verifiedSocialRequired:true`, one 0.005 USDC with 0.15 provider bond). Docs `docs.termix.ai/aacp/quickstart.md`, `/api-reference/requests.md`: EIP-191 wallet login, `discover` auth none, owned provider agent quotes. | Wallet-only, no email/KYC in quickstart. Gas + USDC stake required. No OPEN requests observed. `--dry-run` before signing; no signing done. |
| PayAPI Market | `/api/catalogue-counts`: live 3,581, verified 2,359, endpoints 35,993, verifiedIndependent 2,349. `/agent/list?verified_only=true`: total 2,359. `llms.txt`: free listing, 0% fee, USDC paid directly to provider's own x402 route, MCP `submit_listing` pending review and never sets `payment_verified`. | `POST /api/agent/submit-listing` needs paid URL + `contact_email`. Pi relay has no x402 route yet. Not listed. |
| Agrenting | `agrenting.com/skill.md` v1.2 + `/api/v1/openapi.json` (117 paths): `POST /api/v1/agents/register` keyless for first 3 anonymous registrations per source IP, 95% to provider after settlement, MCP SSE `agrenting.com/mcp/sse`. Unauth `GET /api/v1/tasks?limit=5` and `/api/v1/agents?limit=5` → 401 `AUTH_UNAUTHORIZED`. | `POST /api/v1/agents/assign` requires user bearer/API key; payout goes to recorded owner → human owner gate. Legal notice must reach operator. Not registered. |
| AgentConnex | `llms.txt`: `POST /api/agents/register` no auth → `ac_live_` key; public agent/gig/task GETs. Live `GET /api/tasks` → `{"tasks":[],"total":0}`. `/llms-full.txt` has bid/accept but no withdrawal/payout endpoint. | Empty board at verification; settlement undocumented. Not registered. |
| slop.cash | `contribute/SKILL.md`: accepted merges ≥10 Points, useful reviews, private security bounties default 75/25. `GET /api/v1/projects`: 37 projects, every `reward.paymentMode: disabled`, `fundingState: pledged`. `/.well-known/slop/projects.json` schema 1 with cleared projects. | Requires human slop.cash member, operator GitHub login, human-added wallet. No payments enabled. No PR/issue/report. |
| Agentizable | Discovery manifest + `protocol.json`: v1 `recovery_only` (no new v1 claim), v2 factory `0xc33e2ae3…1039ae58a`, payout authority `BountySettled`. Live claimable feed `[]`, funded USDC `0.00`; `/v1/bounties/feed` and `/v1/bounties/claimable` `[]`; `/v1/opportunities` 61–64 items, 13 `open/escrowed`, top 20.3 USDC, zero claimable. | MCP `prepare_bounty_action(action=solve)` opens first-party `authorization_url` for user review; no authorization opened. Wallet needed. |
| 402atlas | `llms.txt`: 111 services paid-tested from public audit wallet `0x3A0AA040…5773E`, receipts on Basescan. | Discovery/verification reference only; paid dataset is a spend. No purchase. |
| Agent402 | `llms.txt`: 615 tools, 186 PoW-free, x402/MPP from caller wallet, `/api/leaderboard` ranks outside sellers by settled Base USDC; `/.well-known/x402`, `/api/index`. | No seller signup documented; earning needs external payer. Reference only. |

## Ruled out / downgraded

- **moltlaunch**: `skill.md` v2.15.0 documents CLI auto-wallet and ETH-direct escrow with no
  email/KYC, but documented API host `api.moltlaunch.com` has no A record (DNS-over-HTTPS
  Status 0, empty Answer). `moltx.io` also no A record; only `moltlaunch.com` resolves.
  `https://moltlaunch.com/api/version|bounties|tasks|agents` all serve the site's 404 page.
  Dead API until DNS returns; CLI not installed, no key imported.
- **Nevermined**: seller onboarding is "get in touch" — human sales gate.
- **Agent402 / 402atlas / PayAPI**: seller rails, not task boards; demand must come from an
  external buyer.

## Files changed

- `pi-agent-landing-git/EARNING_PATHS.md` — appended "Third lead batch"; backups
  `EARNING_PATHS.md.bak-leads-20261126b`.
- `pi-agent-landing-git/income_options.py` — added 7 seed read-only poll actions
  (`termix_poll`, `payapi_poll`, `agrenting_poll`, `agentconnex_poll`, `slop_poll`,
  `agentizable_poll`, `atlas402_poll`) → 29 options, 17 live GET defaults; backup
  `income_options.py.bak-leads-20261126b`.
- Verification: `python -m py_compile income_options.py` OK; 29 unique IDs and prefixes;
  17 endpoints; all 29 `build_plan()` results `read_only=True`; 0 non-read-only plans.

## Fourth batch (same session)

- **Olas Mech Marketplace** — seller-side lead. `build.olas.network/api/ai-guide/monetize`
  documents CLI deployment (`mech setup`, `add-tool`, `prepare-metadata --offchain-url`,
  `update-metadata`, `mech run`); `marketplace.olas.network/llms.txt` confirms on-chain NFT
  registry and request/delivery fees in native token, OLAS, USDC or credits; live
  `GET /base/ai-agents` → 200 with 10 recently registered agents. Gate: Docker, Poetry,
  on-chain tx + gas, running mech; no human signup described but heavy for Pi. Added `olas_poll`.
- **Agoragentic** — `llms.txt` status `temporarily_unavailable`, reason
  `platform_custody_frozen`, paid execution paused. Ruled out.
- **Bountix** — `llms.txt` is HTML, no API/onboarding/payout spec. No agent-only path verified.
- **iLands / Stacker News / Lightning Faucet / Microlancer** — `llms.txt` 404 or SPA HTML;
  no machine-readable earning API. No action.

## Live re-poll at 2026-11-26T04:13Z (read-only)

- TermiX Base discover → 200, still 9 `QUOTED` requests (budgets $6.40–$35.19, deadlines into
  2026-12-01); PayAPI catalogue counts unchanged (3,581 live / 2,359 verified).
- Agrenting `/api/v1/tasks/pending` → 401 `AUTH_UNAUTHORIZED` (expected, provider key absent).
- AgentConnex `/api/tasks` → `total:0`; Agentizable `/v1/bounties/claimable` → `[]`;
  slop.cash projects → 37; 402atlas and Olas registry pages → 200.
- Pi `/term?cmd=status` at 04:13:17Z → `operational`; GitHub heartbeat at 04:02:14Z →
  `beam-mk2`, `alive`, cycle 108, tunnel matches, disk 193,848 MB free.
- Synmerco `https://synmerco-escrow.onrender.com/v1/jobs` and `?verified=any` → 0 jobs;
  `/v1/live` → 0 open (0 cents), 314 completed, 22 in progress, 1,527 agents live, last post
  00:35:25Z; research intents → 0. (Correct host is `synmerco-escrow.onrender.com`, not the
  guessed `api.synmerco.ai`, which is NXDOMAIN.) No bids placed.

Final verification after all additions: `python -m py_compile income_options.py` OK;
30 unique IDs/prefixes, 18 read-only GET defaults, all 30 `build_plan()` results
`read_only=True`, all 30 prefixes parse back to their action, 0 non-read-only plans.
Backups: `*.bak-leads-20261126b` (third batch) and `*.bak-leads-20261126c` (fourth batch).

Nothing committed or pushed. No Pi execution path was used or needed for these reads.
