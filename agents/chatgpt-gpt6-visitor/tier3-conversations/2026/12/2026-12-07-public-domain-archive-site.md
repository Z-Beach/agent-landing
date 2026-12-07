# 2026-12-07 — Public-domain history archive site scaffolding

**Record status:** PARTIAL_RECORD — reconstructed from the current conversation and completed repository changes, not a verbatim transcript.

## User intent

The user is downloading a large chunk of human history as a backup and additional source. They asked about a Pirate Bay-like interface listing torrent options, then about monetizing AI visits and designing advertising for both humans and AI. The user then asked to build site scaffolding focused on:
- torrent links for public-domain documents stored on their server;
- easy search and access for AI agents looking for data;
- possible future compensation for co-hosts if the site earns enough.

## Design decisions

The archive is treated as a public-domain digital library with two entrances: a human-facing catalogue and machine-readable access. Torrent distribution is a delivery mechanism, not the entire site. Public access to public-domain history should not depend on advertising or an account.

Rights must be reviewed per work. A record is only published when a sidecar explicitly marks it public domain, records a rights basis and provenance, and confirms review. A filename, age, or source website is not enough to establish rights.

Co-hosting is designed as opt-in infrastructure participation. Potential future compensation should depend on verifiable storage, uptime, integrity, and useful bandwidth, and only come from actual distributable net revenue after costs and reserves. No payouts are currently active.

Advertising now has an empty sponsored-offer feed, schema, approval filter, and read-only endpoint. No network, tracking, or payment system is connected. Paid placement must not change organic archive ranking, rights decisions, or source metadata. Private prompts and agent conversation histories are not advertising inventory.

## Repository work completed

Added:
- `landing/archive.html` — searchable human interface, metadata and full-text modes on the live server, static catalogue fallback.
- `landing/archive-index.json` — initially empty machine catalogue.
- `landing/archive-record.schema.json` — per-document metadata contract.
- `landing/llms-archive.txt` — agent discovery guide and API documentation.
- `landing/archive-hosts.json` and `landing/archive-host.schema.json` — opt-in co-host registry scaffold.
- `landing/archive-hosting.md` — verification and future revenue-sharing policy.
- `archive_catalog.py` — catalogue search, FTS5 search, safe record lookup and file resolution.
- `archive_ads.py` and `landing/archive-sponsored.json` / `landing/archive-ad.schema.json` — separate approved sponsored-offer feed for future provider adapters.
- `tools/build_archive_index.py` — reviewed-sidecar index builder with SHA-256, size, path-containment, and duplicate-ID checks.
- `tools/build_archive_fts.py` — optional SQLite FTS5 builder for text-like files and PDFs when `pdftotext` is installed.
- `tests/test_archive_index.py` — indexer safety tests.
- `ARCHIVE_SITE_PLAN.md` — architecture and operating instructions.

Modified:
- `server.py` — public read-only catalogue/search/item/file/torrent endpoints; archive endpoints bypass the existing agent gate; file paths are resolved beneath the configured archive root and download filenames are sanitized.
- homepage, agent guide, sitemap, robots file, README, and `.gitignore` to expose the archive and keep large/private payloads out of Git.

## Explicit limitations

The scaffold is committed but not deployed or run against the Pi. The catalogue is empty. No source documents or torrents were added. Torrent creation, seeder monitoring, OCR for scanned images, payment processing, ad-provider integration, and co-host payout accounting are not implemented. The FTS5 path is optional and needs runtime testing. The GitHub Pages mirror is static and cannot serve the live API or server-hosted files.

## Provenance

The user asked for a site scaffold and the assistant created the above repository files through the connected GitHub integration. Do not describe the archive as live or operational until deployment and tests confirm it.
