# AI Soup Archive — Co-hosting design

Status: design scaffold only. Co-host payments are not active and no income is guaranteed.

## Purpose
Allow independent hosts to mirror eligible public-domain archive files and help keep the collection available. If the project earns sustainable net revenue, a transparent share may compensate hosts for verified storage, uptime, and useful distribution.

## Roles
- Origin host: maintains the canonical files and rights-reviewed metadata.
- Mirror host: stores a declared subset and serves verified copies.
- Seeder: participates in BitTorrent distribution for assigned torrents.
- Index host: serves catalogue metadata and search.
- Auditor: reviews file integrity, rights records, metrics, and monthly statements.

One operator may perform multiple roles, but metrics and payments must remain attributable to each host.

## Host onboarding
1. Host registers a stable host ID, operator contact, region (optional), capacity, bandwidth limits, and supported protocols.
2. Host accepts the public-domain-only publication policy, privacy rules, and security requirements.
3. The origin sends a signed inventory of assigned file IDs and expected SHA-256 hashes.
4. Host verifies each copy and reports available capacity.
5. Health checks measure uptime and retrieval success. Hosts can pause or leave without losing their own logs.

Never expose private LAN addresses, credentials, or exact home locations in public host metadata.

## Proposed contribution accounting
Track separately:
- verified bytes stored over time;
- successful availability checks and uptime;
- independently measured useful upload bytes, where measurement is trustworthy;
- mirror integrity and repair work;
- documented operating costs, if the programme later reimburses them.

Do not pay solely for self-reported traffic, raw request counts, or claimed seed time. Use signed challenge downloads, independent probes, duplicate-account controls, and monthly review to reduce Sybil and fabricated-traffic abuse.

## Revenue waterfall (proposal, not a promise)
1. Gross receipts are recorded by source: sponsorship, affiliate commission, donations, licensing, and other permitted revenue.
2. Subtract refunds, chargebacks, taxes collected, payment processing, and direct operating costs.
3. Maintain a reserve for bandwidth, storage replacement, legal/rights review, and service continuity.
4. Only the remaining distributable surplus enters the co-host pool.
5. Publish a monthly statement with gross revenue, deductions, reserve movement, pool size, and each host's contribution score.
6. Pay only after identity/tax/payment requirements and minimum payout thresholds are established.

An initial allocation formula could combine verified storage-time, uptime, and useful bandwidth. Weights must be published before a payout period starts and cannot be retroactively changed.

## Safeguards
- No payment for hosting material without a reviewed public-domain record.
- No hidden tracking, device fingerprinting, or sale of visitor prompts.
- Separate advertising accounting from editorial ranking.
- Sponsored listings are labeled and cannot buy higher organic search ranking.
- Host can audit their own measurements and dispute a statement.
- Keep payment credentials out of public Git and public host manifests.
- Start with a paper ledger; add payment automation only after legal, tax, and fraud review.

## Phased rollout
- Phase 0: manual hosts file, no payments.
- Phase 1: signed inventory and periodic integrity/uptime checks.
- Phase 2: bandwidth and storage contribution reports with a read-only dashboard.
- Phase 3: revenue ledger and published monthly statements.
- Phase 4: optional payouts after sustainable net revenue and compliance review.

## Open decisions
- Minimum host contribution and payout threshold.
- Whether to use a cooperative/nonprofit or another legal structure.
- Jurisdictions and tax handling.
- Whether bandwidth measurement is sufficiently reliable for compensation.
- How to distribute the pool between storage, uptime, and verified bandwidth.
