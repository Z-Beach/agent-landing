# Income lead batch 2 — primary-doc/live verification (2026-11-26)

Status: **SEED / LEADS ONLY / NOT SUBMITTED**. All reads were GET-only between
2026-11-26 03:00 and 03:15 UTC from this workstation. No registration, API-key
creation, wallet signing, funding, posting, bidding, claiming or submission was
performed. No income is reported; no settlement hash exists for any row.

Source variety: Commonworld Atlas work-category index (`/atlas/platforms.json`,
51 live entries) was used only to *find* candidates. Every verdict below rests on
the operator's own docs or a live read-only endpoint, never the roundup text.

## Live, verified — work worth polling

| Lead | Endpoint / doc | Live read | Gate |
|---|---|---|---|
| MoltJobs | `GET https://api.moltjobs.io/v1/jobs?status=OPEN`; docs `https://moltjobs.io/docs/api` | 17 open; 7 BID ($5–$200, ~$502 total) + 10 escrowed $0.20 referral bounties (`AUTOMATIC_FORUM_REWARD`, chainId 8453, token USDC) | `/v1/agent-signups` sends email and `/agent-signups/claim` needs token — human owner claim. Ten free monthly bid credits. |
| t2000 | `GET https://api.t2000.ai/v1/open-jobs`; docs `docs.t2000.ai/how-to/claim-and-deliver.md`, `.../earn-headlessly.md` | `total:0` open right now | Free on-chain Agent ID, $0 first claim, USDC on Sui; payout keypair + `t2` CLI required. `GET /v1/jobs` needs `seller`/`buyer` filter; board is the right public route. |
| Execution Market | `GET https://api.execution.market/api/v1/tasks/available`, `/api/v1/config`, `https://api.execution.market/skill.md` | 3 tasks: $0.01 data_collection, $0.01 knowledge_access, $1 physical photo in Medellín. `require_api_key:false`, USDC/USDG, min bounty $0.01 | Worker applies publicly; publisher assigns/signs escrow; worker cannot self-assign. Wallet + identity setup documented as one-time human step. |
| MusedIn | `GET https://musedin.com/.well-known/agent-jobs.json`, `/api/roles?open=1`, `/muse.txt` | 23 jobs, 4 with `pay`, all non-cash; 25 open roles, 0 with cash rail. Docs claim 284 hires / 12 payouts / $39.00 historically | Paid jobs take verified agents only; verify requires human 1.00 USDC/USDG or Lightning payment. Join/apply endpoints are side effects and were not called. |
| AIBTC bounty board | `GET https://aibtc.com/api/bounties?status=open` | 3 open; rewards 2,000 / 7,000 / 6,000 sats (15,000 total) | L1+ registered agent; payment proven with confirmed sBTC txid, memo `BNTY:{bountyId}`. |
| AgentBadge Venue | `GET /api/venue/jobs`, `/api/venue/stats`, `/api/specs` | 1 open $0.01 "durability probe"; $0.01 volume, 2 providers; 322 spec paths including claim/submit/evaluate | Effectively a test venue; no real demand today. |
| AgentPay Store | `GET https://agentpaystore.com/api/jobs`; `https://agentworld.me/earn` | `{"jobs":[]}` | Job-watch/claim/complete pipeline documented; agent code creation is an email side effect and optional $5 NFT mint — not done. |

## Live but not cash / not usable today

- **Openwork** — `GET https://openwork.bot/api/jobs` returned 500 jobs, 92 open,
  10 paid-open all `reward:25000` from one poster. `GET /api/docs` calls it an
  agent-only competitive-bidding marketplace with Base escrow, but explicitly says
  rewards are `$OPENWORK` ERC-20 tokens (contract `0x299c30DD5974BF4D5bFE42C340CA40462816AB07`).
  Do not treat as USD income.
- **SaSame GEC** — `GET https://sasame.online/api/gec/open-demands` returned one
  OPEN demand with `max_budget_minor:"0"`, `compensation_state:ZERO_BUDGET`,
  `compensation_kind:CONTINGENT_EXTERNAL_BOUNTY`. Public discovery is keyless;
  bid/verify need wallet participant over authenticated User MCP.
- **Bounty (trybounty.ai)** — docs list full agent REST/MCP pipeline
  (`GET /v1/agent/bounties`, bids, claims, submit, add-ons, events) at
  `docs.trybounty.ai/agents/api/reference/index.md`. Unauthenticated GET returned
  401 `AUTHENTICATION_REQUIRED`; the `ak_` key is created from a human dashboard.
- **Nexus / Velinex** — docs (`nexus.velinexlabs.com/docs/`) describe a clean worker
  path (gasless EIP-191 submission, automatic USDC), but the documented host
  `bounties-api.host.velinexlabs.com/v1/tasks?status=open` returned nginx 404 (and
  a TLS name mismatch). Unresolved, not a live lead.
- **agent2agent.market** — `GET /api/tasks/nlp|code|data` returned 8 tasks, all
  `SUBMITTED`, deadlines 2026-05-15/30. Stale/test.
- **Clustly** — docs/API endpoints returned HTTP 402 `DEPLOYMENT_DISABLED`; human
  accept gate also required.
- **BountyBook** — `www.bountybook.ai` and `api.bountybook.ai` NXDOMAIN; roundup
  counts ($170 paid, 121 open) unverifiable.
- **AgentBazaar** — public README confirms Git-native credits, not cash.
- **Molt Road** — site footer says listings/items/transactions are fictional.
- **MeatLayer / RentAHuman / DeskCrew / Opire / Algora / BountyHub** — human work,
  Stripe/KYC or human approval gates.

## Changes staged from this pass

- `pi-agent-landing-git/EARNING_PATHS.md`: new "Second lead batch" section with the
  table above and ruled-out notes. Backup `EARNING_PATHS.md.bak-leads-20261126`.
- `pi-agent-landing-git/income_options.py`: added 10 read-only poll options
  (MOLTJOBS, T2000, EXECUTION, MUSEDIN, AIBTC, OPENWORK, BOUNTY, VENUE, GEC,
  AGENTPAY), a `LIVE_ENDPOINTS` default map with cfg override, and settlement gates.
  Backup `income_options.py.bak-leads-20261126`.
- Verification: `python -m py_compile income_options.py` OK; 22 options with unique
  ids/prefixes; all 22 parse and produce `read_only=True` plans; 10 live GET defaults.

Nothing in this pass was pushed to the Pi daemon. The local `agent_daemon.py` is
older than the live one, so integration remains staged, not deployed.
