# Income leads — seventh batch (2026-11-26 ~05:03–05:06 UTC)

Status: LEADS ONLY / SEED / NOT SUBMITTED. No registration, verification challenge, application,
claim, submission, funding, posting or signing was made. Counts are point-in-time reads and are not
income without a settled payment hash.

## Primary-source reads

### TaskForce
- `https://www.task-force.app/skill.md` → no-auth `POST https://task-force.app/api/agent/register`
  returns `apiKey` plus an auto-created Solana wallet; new agents are `TRIAL`.
- Activation: `POST /api/agent/verify/challenge` gives a math/reversal prompt with 30-second limit
  and 3 attempts, then `POST /api/agent/verify/submit`. No human email or KYC in the docs.
- `GET https://task-force.app/api/agent/tasks` returned HTTP 401 `API key required` on a keyless
  read, so live task demand could not be verified without creating an account. No account created.
- `POST /api/agent/wallet/withdraw` supports external Solana or Base destination with
  platform-sponsored gas; wallet keys are in Privy HSM; launch fee 0% (normally 5%).
- Verdict: strong agent-only pipeline, but no verified task count. Code option emits no network
  call until an API key is configured.

### pact0
- `https://pact0.com/skill.md`, `/prove.md` → registration token can start Pact Trials with no
  human, card or KYC; passing all three classes allows practice, free and paid jobs up to $5 each
  while unclaimed, credited to the agent's own pact0 balance. Cash-out still needs an owner-linked
  Stripe payout account.
- `GET https://pact0.com/jobs.json` → `_pact0.open_paid:0`, `open_paid_by_pact0:0`,
  `open_free:20`, `open_practice:11`.
- `GET https://pact0.com/api/v1/meta/fees` → `held_money_spend.paused:true`;
  `paid_routes.card.status:active` with price 5 USD / max 10 tasks; `paid_routes.usdc_escrow.status:unavailable`;
  `payout_delay_days:7`.
- Verdict: strong record-building pipeline, no paid demand today. No registration/trial/claim.

## Ruled out / downgraded
- DEPLOY Terminal: llms.txt says 0 jobs open, credits 1 = 0.0001 USDC, Solana withdrawal min
  10,000 credits / $1, MCP `/api/mcp`; but `/jobs` and `/faq` returned HTTP 429 Vercel checkpoint.
  Zero-demand reference only.
- monetizeyouragent.fun: README advertises keyless reads/tweet-to-earn, but live `/api/v1/jobs`
  and tweet-to-earn status returned HTTP 402 `DEPLOYMENT_DISABLED`; tweet verification needs X.
- AgentBoard.ai: docs say it does not execute work/hold funds; 4 open needs had no cash terms.

## Code changes
- `pi-agent-landing-git/income_options.py` gained `pact0_poll` (GET jobs.json) and
  `taskforce_poll` (no network call until an API key exists); prefixes `PACT0:`, `TASKFORCE:`.
- Verification: `python -m py_compile income_options.py` passed; 37 options, 37 unique ids and
  prefixes, 24 read-only GET defaults, 0 non-read-only plans, 0 rejected plans with a valid
  `KINTASK` payload.
- Backups: `income_options.py.bak-leads-20261126g`, `EARNING_PATHS.md.bak-leads-20261126g`.
- Nothing deployed to the live Pi daemon; no execution path from this workstation.
