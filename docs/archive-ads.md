# AI Soup Archive — Sponsored offers and ad-provider adapters

Status: scaffolding only. No advertising network is connected and the sponsored feed is empty.

## Design
The archive has one canonical sponsored-offer contract and multiple provider adapters. Adapters translate external provider inventory into the same schema; the website and AI API do not need to know which network supplied an offer.

Initial provider types to support:
- Direct sponsor submissions.
- Affiliate network feeds.
- Research, university, and digitization sponsors.
- Hardware/compute marketplace listings.
- AI-accessible software and data services.

## Separation rules
- Sponsored offers are served separately from the archive catalogue.
- Organic search ranking, rights status, metadata, and source citations are never for sale.
- Every offer must be visibly labeled Sponsored.
- Offer URLs must use HTTPS and identify the advertiser.
- AI-facing clients receive structured terms and pricing models; they are not instructed to recommend an offer.
- Provide free/open alternatives where practical.
- Never pass visitor prompts, agent conversation histories, or personal data to advertisers.
- No fingerprinting or hidden tracking. Initial version records no click or impression events.

## Feed and API
- Static feed: landing/archive-sponsored.json.
- Schema: landing/archive-ad.schema.json.
- Live read-only endpoint: GET /api/archive/sponsored?topic=history&audience=ai.
- The empty feed is intentional. Offers appear only after review and approval.

## Provider adapter contract
Each future adapter should implement:
1. Fetch or receive provider inventory.
2. Normalize each offer into the canonical schema.
3. Validate advertiser, HTTPS destination, pricing, disclosure, evidence, and expiration.
4. Deduplicate by provider ID + offer ID.
5. Mark offers pending until reviewed; only approved, active offers are public.
6. Preserve provider attribution and terms for audit.

## Monetization and co-hosts
Track gross receipts by provider and revenue model. Any future co-host pool is calculated from actual distributable net revenue after costs, refunds, taxes, and reserves. Ad impressions alone do not create host entitlement. Publish the formula before a payout period and provide auditable statements.
