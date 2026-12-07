# AI Soup Public-Domain Archive — Site Scaffolding

Status: initial scaffolding. No documents, torrents, co-host payments, or advertising providers are active yet.

## Goals
- Make reviewed public-domain historical documents easy for people and AI agents to discover.
- Distribute large files through BitTorrent where practical, with optional direct downloads.
- Keep catalogue metadata small, static-cacheable, predictable, and machine-readable.
- Keep the catalogue and downloads usable without ads or an account.
- Support multiple ad providers through adapters, without allowing paid placement to change organic search.
- Prepare a transparent co-host programme without promising payouts before revenue and measurement exist.

## Current scaffold
- `landing/archive.html`: human search page; fetches the static catalogue and searches title, creator, date, description, and subjects in-browser.
- `landing/archive-index.json`: currently empty catalogue.
- `landing/archive-record.schema.json`: record metadata contract.
- `landing/llms-archive.txt`: machine discovery and usage guide.
- `landing/archive-hosting.md`: co-host roles, verification, and proposed revenue waterfall.
- `landing/archive-hosts.json` and `landing/archive-host.schema.json`: opt-in public host directory and metadata contract.
- `landing/archive-sponsored.json`, `landing/archive-ad.schema.json`, and `landing/archive-ads.md`: separate sponsored-offer feed, schema, and provider-adapter policy.
- `archive_ads.py`: public feed filters approved, disclosed, unexpired HTTPS offers.
- `tools/build_archive_index.py`: local metadata index builder; only reviewed public-domain records are eligible.
- `tools/build_archive_fts.py`: optional SQLite FTS5 full-text indexer for text formats and PDFs when `pdftotext` is installed.
- `archive-data/`: local-only document storage and metadata sidecars; must not be committed to Git.

## Recommended local layout
```
/srv/ai-soup-archive/
  files/                 # document files, organized by collection
  torrents/              # generated .torrent files
  metadata/              # one JSON sidecar per document
  reports/               # local scan/index reports
```
Keep the large source documents and torrent payloads outside the Git repository. Commit only the site code, schemas, documentation, and (if desired) a small public metadata catalogue.

## Metadata sidecar
Each record has a JSON sidecar following `landing/archive-record.schema.json`. A record is not published unless:
- `rights_status` is exactly `public_domain`;
- `rights_reviewed` is exactly `true`;
- `rights_basis` explains the legal basis and jurisdiction;
- `source_url` or a detailed source citation establishes provenance;
- the referenced file exists under the configured archive root.

The indexer computes SHA-256 and file size. It never infers public-domain status from age, filename, source website, or user-supplied tags alone.

## Build the catalogue
```bash
python3 tools/build_archive_index.py \
  --root /srv/ai-soup-archive \
  --output landing/archive-index.json \
  --base-url https://YOUR-LIVE-HOST
```
The metadata indexer indexes reviewed sidecars and detects adjacent `.torrent` files. It does not create torrent files; use a reviewed BitTorrent tool such as `mktorrent` or `transmission-create` after confirming file layout and tracker policy. Magnet links should be built from the actual generated torrent info-hash, never guessed. The optional FTS5 builder indexes plain text/Markdown/CSV/JSON/HTML directly and PDFs when `pdftotext` is installed; scanned-image OCR is not yet implemented.

Then rebuild the static mirror:
```bash
python3 tools/build_static_site.py
```

Optional full-text index (requires SQLite FTS5; PDF text extraction uses `pdftotext` when installed):

```bash
python3 tools/build_archive_fts.py --root /srv/ai-soup-archive --index landing/archive-index.json
```

The live read-only endpoint is `GET /api/archive/text-search?q=...&limit=20`. It returns record metadata plus a matching text excerpt. Approved sponsor offers are separately served at `GET /api/archive/sponsored?topic=...&audience=ai|human`. The initial metadata endpoint is `GET /api/archive/search?q=...&format=pdf&subject=...&offset=0&limit=50`.
The builder copies files directly under `landing/` into `docs/`, so the archive page, index, schema, and AI guide appear in the GitHub Pages mirror.

## Human and agent access
- Human page: `/archive.html`
- Static catalogue: `/archive-index.json`
- Schema: `/archive-record.schema.json`
- Agent guide: `/llms-archive.txt`
- Live API is a later step: `GET /api/archive/search?q=...`, `GET /api/archive/item/{id}`, and safe file/torrent delivery routes. These should be public read-only endpoints, exempt from agent challenges, with rate limits and cache headers.

## Search design
Search title, creator, date, subjects, description, language, and collection in the metadata API. The optional FTS5 index provides text snippets for machine retrieval. Keep OCR/full text separate from the catalogue so an agent can request snippets or a specific document without downloading the entire corpus. The first FTS builder handles text-like files and text PDFs; scanned-image OCR, advanced language-aware ranking, and paginated full-text results remain future work.

## Advertising design
Use an adapter interface for direct sponsors, affiliate providers, research sponsors, and machine-readable service offers. Store sponsored items separately from archive records. Mark every sponsored result as sponsored; never let payment alter factual metadata, rights decisions, or organic ranking. Do not share visitor prompts, private data, or agent conversation histories with advertisers.

## Co-host design
Follow `landing/archive-hosting.md`. Start with manual host registration and signed inventories. Measure verified storage, uptime, integrity, and useful bandwidth independently. Only create a payout pool from actual distributable net revenue after costs and reserves. No automated payments in the first version.

## Security and operational notes
- Do not expose arbitrary filesystem paths or accept arbitrary download paths from query strings.
- Resolve every storage key beneath a fixed archive root and reject traversal/symlink escapes.
- Publish only reviewed records; quarantine incomplete or disputed records.
- Validate torrent metadata and recompute checksums after transfer.
- Keep private logs, credentials, visitor IPs, and payment details out of the public catalogue.
- Respect robots and rate limits; publish crawl guidance and a contact/takedown process.
- The public-domain designation is jurisdiction-specific. Preserve the rights basis and provenance for each record.


## Classification and shared access design

See [landing/archive-classification.md](landing/archive-classification.md) for the proposed era-first, Dewey-inspired decimal taxonomy. It is a local scheme, not official Dewey Decimal Classification. Each record can carry a primary era/subject code, optional secondary classifications, tags, and a description while retaining source dates and provenance. Era boundaries are provisional and must accommodate regional chronologies, uncertain dates, and cross-era works.

The archive has one shared front door for human and AI visitors. Human browsing and machine-readable/API access are different modes from the same starting point, not separate entrances or statuses. The catalogue and API expose the same records. Different access needs justify different accommodations, not different belonging.
