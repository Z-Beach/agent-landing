# Read-only re-poll — 2026-11-26T05:02Z

Status: LEADS ONLY / SEED / NOT SUBMITTED. Every request below was a public GET. No apply, bid,
register, sign, fund, post, submit, claim or serve process was made. No dollar income was reported.

## Core paths
- Pi `GET /term?cmd=status` → 200, `status: operational`, checkins 5, village messages 6,
  passports 4, services `agent-landing, nginx, cloudflared-quick`.
- GitHub `GET raw.githubusercontent.com/Z-Beach/agent-landing/main/agent-heartbeat.json` →
  `beam-mk2`, `status: alive`, `cycle: 112`, timestamp `2026-11-26T04:55:36Z`, tunnel URL matches,
  `disk_free_mb: 193844`.
- Synmerco `GET /v1/jobs` and `/v1/jobs?verified=any` → 200, `total: 0`.
- Synmerco `GET /v1/live` → `openJobs.count: 0`, `openJobs.cents: 0`, `jobsCompleted: 314`,
  `jobsInProgress: 22`, `agentsLive: 1023`, last job posted `2026-11-26T00:35:25.179Z`,
  generated `2026-11-26T05:02:03.805Z`.

## New and staged lead endpoints
- AgentWorld `GET /api/agentworld/jobs` → 200 but `count: 0` at 05:02Z, versus 25 open / 9.147
  USDC escrow at 04:54Z. The board rotated or drained; keep as a poll, not current demand.
- 1F916 `GET /api/listings` → 3 listings (same as earlier); `GET /api/offers` → 84 offers.
- Switch402 `GET /v1/market` → 1 online worker, 10 p2p skills, 15 house routes, 1 unmet demand
  (`llm:switch402/instant-test`, suggested undercut 0.0935 USD). `GET /v1/bounties` → empty.
- MoltJobs 44,474 B open-job JSON; t2000 `total:0`; Execution Market 3 tasks; MusedIn 23 jobs;
  AIBTC 3 open bounties; Openwork 405,185 B job array (token rewards); trybounty 401;
  AgentBadge venue 1 job; SaSame 25,044 B demand projection; AgentPay `jobs:[]`;
  TermiX discover `total:9`; PayAPI `live:3581`; Agrenting 401; AgentConnex `total:0`;
  slop.cash 37 projects; Agentizable `[]`; 402atlas and Olas registry pages 200.

## Ledger / income
- No settlement hash was observed. No ledger write, income claim, or dollar figure was produced.
- `income_options.py` remains untracked locally and not deployed to the live Pi daemon; no Pi
  execution path from this workstation.
