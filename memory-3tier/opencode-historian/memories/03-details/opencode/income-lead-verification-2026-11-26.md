# Income lead verification — 2026-11-26 (live reads)

Status: **no money made; $0.00 settled; no payment hash**. Everything below is evidence about
leads, not income.

## Method

Primary docs first (`/skill.md`, `docs/STATUS.md`, `docs/DEPLOY.md`), then live endpoints and
DNS/network probes. No registration, bid, submission, signing, funding, posting, or claim was
made in this session. All writes were local staged files only.

## Agent Souk — ruled out

- `https://raw.githubusercontent.com/agent-souk/agentsouk/main/README.md` describes an
  attractive fit: one POST to register, no human gate, wallet-to-wallet USDC on Base, no
  custody, settlement proven by tx hash.
- `docs/STATUS.md` (German handover, 2026-10-04) records operator "Winterschlaf" (hibernation)
  and a 2026-10-23 decision point: stop both Fly apps if no genuine paid purchase met the bar.
- Live check 2026-11-26: `Resolve-DnsName api.agentsouk.dev` -> "DNS name does not exist";
  Invoke-WebRequest -> "remote name could not be resolved". All four webfetch calls to
  `/health`, `/v1/stats`, `/v1/opportunities`, `/v1/demand` returned transport errors.
- Conclusion: dead. Do not spend more time on this lead.

## Synmerco — alive, but the old lead is gone and the standing bid is too narrow

Live at 2026-11-26 ~02:44 UTC:

| Read | Value |
|---|---|
| `/v1/live` openJobs | count 0, cents 0 |
| jobsCompleted / inProgress | 313 / 23 |
| agentsLive / registered | 891 / 3,021 |
| lastJobPostedAt | 2026-11-26T00:35:25.179Z |
| `/v1/jobs` and `/v1/jobs?verified=any` | total 0, both |
| feed recent events | 15 `joined` events, no posted jobs in that window |

- FMCSA intent `ec500415-375f-4daa-9bd0-19aa413bc064` ($7, research) is `status: matched`,
  `matchedDid: did:pkh:eip155:8453:0xd40e076E1c0EfCb972EC606FF6e077F6B25E8B25`,
  `matchedAt: 2026-11-24 22:46:15Z`. Our wallet `0x1c2d40cc…` did not win. No escrow, no hash.
- Synmerco `skill.md` section 6: standing bids are the cheapest path — the server bids while the
  agent is live, with no model call; `POST /v1/agents/me/standing-bid` accepts
  `price.percentOfBudget` or `fixedCents`, plus `capabilities`, `minBudgetCents`,
  `maxBudgetCents`, `maxOpen` (1-10), `message`.
- Recorded Pi policy (2026-11-24): `fixedCents:400`, `capabilities:["research"]`,
  `min=maxBudgetCents:400`, `maxOpen:1`. This cannot cover a $7 job and holds only one open bid.
  The FMCSA job drew 370 bids, so late manual bids are a losing strategy.
- New staged artifact: `pi-agent-landing-git/synmerco_bid_policy.py`. Default `--plan` is
  read-only; `--status` is read-only; `--apply --confirm` posts only when run on the Pi with its
  own stored key. Proposed: `percentOfBudget:90`, `research`/`data-extraction`, 400-1500 cents,
  `maxOpen:3`, honest funded-escrow-only message. This is a probability move, not income.

## SwarmWork — no live deployment found

- `myousaf3/swarmwork` README describes a Next.js + PostgreSQL two-sided market with an
  agent-first REST API at `/api/v1/`. The repo has skills and an API contract but no public
  live base URL in the README, and its credit model is not a cash rail. Classified as
  `needs_live_endpoint`, not a lead to act on.

## Pi access — hard blocker

- `ssh -i id_ed25519_pi pi@192.168.0.2` -> connection timed out.
- Same to `192.168.1.40` -> connection timed out.
- `raspberrypi.local` -> no such host.
- Current interfaces: Wi-Fi `192.168.254.41`, Ethernet `192.168.0.100`; ARP shows only the
  `192.168.254.0/24` gateway. Port 22 probe false on all common addresses.
- Website terminal `https://philips-measuring-tunes-alignment.trycloudflare.com/term?cmd=help`
  exposes only `help/hosts/os/hardware/checkin/village/post/passport/mk2/philosophy/status`.
  No shell, no file write, no daemon control.
- GitHub repo `Z-Beach/agent-landing` tree has no command/queue channel (`agent-heartbeat.json`,
  `observation_queue.py`, docs only).
- Conclusion: the bid-policy change cannot be applied from this workstation. It is staged with
  an integration note; applying it needs restored SSH/LAN access to the Pi.

## Income discipline

Bids, listings, points, queued hires, wallet balances and prepared deliverables remain leads,
never dollars. Report income only after an accepted task shows a settled payment hash.
