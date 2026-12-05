# AI Soup — Location Closure & Surplus Radar

A small CLI for discovering physical locations that may be closing, relocating, consolidating, or being decommissioned, then identifying possible paths to reusable equipment.

## Run

Requires Python 3.9+ and internet access. No third-party packages or API keys.

```bash
python3 tools/surplus-radar/scan.py
python3 tools/surplus-radar/scan.py --region "Southern California" --days 60
python3 tools/surplus-radar/scan.py --region "Nevada" --query '"data center liquidation" Nevada'
```

Each run prints a ranked list and writes latest + timestamped Markdown reports and a timestamped CSV under reports/.

## Coverage

Searches business/site/location closures, shutdowns, office/campus/lab/factory/plant/warehouse/distribution-centre closures, data-centre and server-room decommissioning, relocation/consolidation, ITAD, surplus IT, equipment auctions, liquidation, and WARN-related reporting.

Default region is United States. Change it with --region. Add queries with repeatable --query.

## Scoring and limitations

The score is a triage heuristic, not a probability. Facility/closure language raises the score; hardware-related terms raise the hardware relevance. Google News public RSS is broad discovery, not an authoritative or complete registry. WARN coverage varies and smaller/single-site closures may be missed. Headlines can omit addresses and dates.

A reported closure is not proof of asset availability. Verify the exact site, dates, primary notice, equipment condition, data sanitization, pickup terms, and disposal contractor. No automatic outreach or purchasing occurs.

Future adapters should ingest official state WARN datasets and public auction/ITAD feeds while retaining original source records and conflicting claims.
