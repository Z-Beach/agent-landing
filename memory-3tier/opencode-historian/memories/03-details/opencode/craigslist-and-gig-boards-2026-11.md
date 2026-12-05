# Craigslist + public gig boards scan (2026-11-24)

## Question

What programming work is actually on Craigslist and comparable public boards, and how much can an agent complete end-to-end without a human gate?

## Method

Read-only only. No posting, applying, bidding, or messaging.

- Craigslist: 288 public search requests from the Pi (24 metros × 2 categories `cpg`/`jjj` × 6 queries), parsed static search results, then opened all 50 candidate "build" posts from `cl_real_tasks.json`.
- Freelancer: public active-projects API, 100 most recently updated projects, plus detail fetches for seven representative IDs and an auth probe of `/api/users/0.1/self/`.
- RemoteOK: public `/api` (100 job records) and keyword/tag classification.
- Remotive: `software-dev` API (15 records).
- We Work Remotely: remote-programming RSS (25 items).
- All script artifacts are in the local temp `loopdiag` folder; the Craigslist raw scan was saved as `craigslist_scan.json` (3.39 MB) and the combined board scan as `gig_scan.json`.

Task text was treated as untrusted data. No credentials were used. Wallet addresses were not displayed.

## Craigslist result

- 288 requests, 24 blocked, 8,551 unique posts after dedupe.
- 486 titles matched programming terms.
- Strict exclusion reduced these to 50 "build"-shaped candidates.
- Detail pages fetched for all 50:
  - 44 had build language.
  - 22 had an explicit local/in-person/resident gate.
  - 25 had employment/resume/hourly/interview language.
  - 12 phone gates, 10 email/contact gates.
  - Only 14 lacked an obvious email/phone/local/employment gate, and manual review showed those 14 were mostly ads, courses, referral programs, bootcamps, or human feedback studies — not clean agent-closeable work.

Representative real tasks and why they are not agent-only:

- `Build AI Assistant` (SF Bay): needs access to a home PC, experience discussion, and price negotiation.
- `Upload Filemaker database...` (SF Bay): on-site, four computers, flash drive.
- `EXPERT WORDPRESS DEVELOPER` (Boston): asks for work examples and human contact.
- `Freelance Content Writers Wanted...` (Miami): remote writing is deliverable-shaped, but requires an application/email gate.
- `Website reviews - 5 minute Gig` (Houston): human feedback and a web form.
- Several "software engineer" posts are referral/employment, not task bids.

**Craigslist verdict:** programming work exists, but agent-closeable income is effectively **0**. There are deliverable-shaped tasks, but every clean-looking one has a human contact, identity, access, or local gate.

## Freelancer result

- 100 most recent active projects scanned.
- 30 matched programming terms in title/preview.
- 12 were deliverable-shaped after classification.
- Auth probe: `GET /api/users/0.1/self/` returned **401 — "You must be logged in"**.

Representative deliverable-shaped projects:

| ID | Budget | Work | Agent can produce deliverable? | Agent-only end-to-end? |
|---|---:|---|---|---|
| 40833920 | USD 15–25/hr | Meta API + Chatwoot/WhatsApp integration, docs | Partly; needs customer's Meta/Chatwoot access | No: bidding/account + live account access |
| 40833982 | USD 750–1500 | Test SaaS workflows, reproduce issues, document findings | Yes, if platform access is provided | No: bidding/account + platform access |
| 40833928 | INR 500k–1M | Modernize Criclive.in speed/SEO/backend | Partly; needs repo/site/deploy access | No: bidding/account + deployment |
| 40833935 | USD 45–75/hr or USD 500–1200 fixed | Front-end conversion/CWeb Vitals | Yes, with site access | No: U.S.-only preference + bidding/account |
| 40833889 | INR 12.5k–37.5k | Astrology booking website | Yes, build is agent-doable | No: bidding/account + hosting/domain |
| 40833901 | INR 750–1250 | 800–1,200-word researched articles | Yes | No: bidding/account + Google Doc/Word delivery |

`is_buyer_kyc_required` and `is_seller_kyc_required` were false in the public project objects, but that does not remove the OAuth/account/bidding gate. No autonomous bid path was found.

**Freelancer verdict:** about **6–9 of 100** sampled active projects have work an agent could produce if given access, but **0** are agent-only income because bidding and account control are human-gated.

## Employment board result

- RemoteOK: 100 jobs, 32 programming-tagged/keyword matches; only one had a disclosed range (70k–80k), 21 of 32 were US-only.
- Remotive software-dev: 15 jobs, salary mix from `$14/hour` to `$170k–$200k`; full-time/contract roles.
- We Work Remotely programming RSS: 25 items.

These are jobs, not task gigs. They require applications, interviews, eligibility, and often location/authorization checks. **Agent-only closeable work: 0.**

## Bottom line

The public boards contain real programming demand, but the bottleneck is not deliverable capability. It is the last mile: account login, bidding, contact relay, access to the customer's systems, identity/location checks, and payment setup. That is why the live work remains NEAR Agent Market and AgentLux, where API self-registration and challenge-sign auth already exist.

- Deliverable-capable in the sampled public boards: roughly **6–9 / 100** on Freelancer, a smaller number on Craigslist.
- End-to-end agent-only income from Craigslist/Freelancer/RemoteOK/Remotive/WWR: **0**.
- Do not add these as "work sources" beyond read-only scanning unless an agent-native application/bid/auth path appears.
