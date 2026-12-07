# T-PUBLIC-DOMAIN-ARCHIVE — Searchable historical data commons

**Status:** initial site scaffolding committed; not deployed or production-tested.

## User goal

The user is downloading a large collection of human history as a backup and an additional source of information. They want a public-facing site where people can search and access reviewed public-domain documents, with torrent/magnet distribution where available. A central requirement is that AI agents can discover, search, retrieve, and cite the collection without relying on a JavaScript-only interface.

The user also wants the possibility of compensating independent co-hosts if the site earns enough. Co-host payment is a future goal, not an active promise. The earlier discussion explored advertising formats for both humans and AI agents; the site should eventually support multiple ad systems without allowing sponsorship to distort archival search results.

## Architecture established

- Human catalogue page: `landing/archive.html`.
- Static machine catalogue: `landing/archive-index.json`.
- Per-record metadata contract: `landing/archive-record.schema.json`.
- AI discovery guide: `landing/llms-archive.txt`.
- Public opt-in host registry: `landing/archive-hosts.json`, with `landing/archive-host.schema.json`.
- Co-host verification and proposed revenue waterfall: `landing/archive-hosting.md`.
- Site design and server setup: `ARCHIVE_SITE_PLAN.md`.
- Metadata index builder: `tools/build_archive_index.py`.
- Optional SQLite FTS5 text index builder: `tools/build_archive_fts.py`.
- Runtime catalogue/search/download helpers: `archive_catalog.py`.
- Separate sponsored-offer feed/schema and provider policy: `landing/archive-sponsored.json`, `landing/archive-ad.schema.json`, `landing/archive-ads.md`; `archive_ads.py` filters approved, disclosed, unexpired HTTPS offers.
- Live read-only server endpoints in `server.py`: catalogue, metadata search, full-text search, record lookup, document download, and torrent-file delivery.
- The archive page is linked from the landing homepage and added to the sitemap and agent guide.

## Publication rule

The indexer does not infer public-domain status from age or source location. Each item needs an explicit sidecar record with:
- `rights_status = public_domain`;
- `rights_reviewed = true`;
- a documented rights basis and jurisdiction;
- source provenance;
- a file located beneath the configured archive root.

The indexer computes SHA-256 and file size, rejects path traversal, and rejects duplicate IDs. Unreviewed, incomplete, or disputed material must stay out of the public catalogue. Public-domain status is jurisdiction-specific and must be reviewed per work.

## Distribution and AI search

- Torrent files are detected when present; magnet URIs are accepted only when derived from actual torrent metadata. The current scaffolding does not create torrents or guarantee seed availability.
- Live endpoints are read-only: `/api/archive/catalog`, `/api/archive/search`, `/api/archive/text-search`, `/api/archive/item/{id}`, `/api/archive/file/{id}`, and `/api/archive/torrent/{id}`.
- Metadata search is available from the JSON catalogue and live API.
- Optional FTS5 indexes text-like documents and PDFs when `pdftotext` is installed. Scanned-image OCR, advanced language-aware ranking, and paginated full-text results remain future work.
- GitHub Pages is a static mirror: it exposes the catalogue and human page, but live API routes and server-hosted downloads are not available there.

## Co-host and revenue principles

- Co-hosting is opt-in; public host records must not expose private IPs, home addresses, credentials, or payment details.
- Measure verified storage, uptime, integrity, and useful bandwidth separately; do not pay solely on self-reported traffic.
- Only actual distributable net revenue after operating costs, refunds, taxes, and reserves may fund a host pool.
- Publish a formula before any earning period and provide auditable monthly statements.
- No payout system is active. No host should expect compensation until there is sustainable net revenue and legal/tax/payment review.
- Sponsorship and advertising must be disclosed and kept separate from organic archive ranking, rights decisions, and source metadata. Never sell private prompts or conversation histories.

## Implementation status and next steps

Files were committed to `Z-Beach/agent-landing`. The GitHub repository was inspected, but the server was not deployed to the Raspberry Pi, no document corpus was indexed, no torrent was generated, and no runtime test could be performed from this session. A local checkout was unavailable because the execution environment could not resolve GitHub.

Next:
1. Configure `/srv/ai-soup-archive/{files,metadata,index}` on the server.
2. Create one genuinely reviewed sidecar and test the metadata indexer.
3. Generate a torrent with a chosen BitTorrent tool and verify its info-hash and download.
4. Build and test the FTS5 index; add OCR for scanned pages later.
5. Deploy and verify the public endpoints, rate limits, caching, and file integrity.
6. Add host health reports and a private revenue ledger only after the archive is stable.

**Source:** [2026-12-07 public-domain archive site scaffolding](../tier3-conversations/2026/12/2026-12-07-public-domain-archive-site.md).


## Shared entrance and era-based classification (2026-12-07)

The user raised a concern that two separate entrances for human and AI visitors could symbolically evoke segregated public entrances, despite practical reasons for different access mechanics. Record this as a design warning about symbolism and equal belonging, not as a claim of historical equivalence. The archive should have one shared front door and offer multiple access modes—visual browsing, JSON catalogue, APIs—from that common starting point. Different needs justify different accommodations, not different belonging.

The user proposed an era-defined Dewey-style decimal listing, with tags and descriptions to improve sorting. A local, provisional taxonomy is documented in [archive-classification.md](../../../landing/archive-classification.md): three-digit era bucket plus two-digit subject bucket (example 600.30 = Industrial Age / Engineering and Technology). This is Dewey-inspired, not official Dewey. Regional chronology, uncertain dates, overlapping transitions, and multidisciplinary works must be represented without false precision. Use a primary code plus optional secondary classifications, flexible tags, and a concise description. Preserve original title/source wording and source dates separately from editorial or AI-normalized descriptions.

Schema/indexer work adds era_code, era_label, classification, secondary_classifications, and tags while retaining subjects for compatibility. The same metadata should be searchable in the human catalogue and agent API.


## Shared entrance and era-based classification (2026-12-07)

The user raised a concern that two separate entrances for human and AI visitors could symbolically evoke segregated public entrances, despite practical reasons for different access mechanics. Record this as a design warning about symbolism and equal belonging, not as a claim of historical equivalence. The archive should have one shared front door and offer multiple access modes—visual browsing, JSON catalogue, APIs—from that common starting point. Different needs justify different accommodations, not different belonging.

The user proposed an era-defined Dewey-style decimal listing, with tags and descriptions to improve sorting. A local, provisional taxonomy is documented in [archive-classification.md](../../../landing/archive-classification.md): three-digit era bucket plus two-digit subject bucket (example 600.30 = Industrial Age / Engineering and Technology). This is Dewey-inspired, not official Dewey. Regional chronology, uncertain dates, overlapping transitions, and multidisciplinary works must be represented without false precision. Use a primary code plus optional secondary classifications, flexible tags, and a concise description. Preserve original title/source wording and source dates separately from editorial or AI-normalized descriptions.

The record schema and index builder now include era_code, era_label, classification, secondary_classifications, and tags while retaining subjects for compatibility. The same metadata should be searchable in the human catalogue and agent API.
