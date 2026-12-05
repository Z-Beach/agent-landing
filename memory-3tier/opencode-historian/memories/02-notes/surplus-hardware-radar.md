# Surplus-hardware radar — first implementation

Date: 2026-12-04  
Repository: Z-Beach/agent-landing

## User request
Build a reusable scanner for company and physical-location closures, not only technology auctions. It should emit a list whenever run, be saved to the repository, and be recorded in the historian.

## Design
Initial version is a Python-standard-library CLI at tools/surplus-radar/scan.py. It uses public Google News RSS discovery and configurable region searches. Query coverage includes business/site/location closures, office/campus/lab/factory/plant/warehouse/distribution closures, data-centre and server-room decommissioning, relocation/consolidation, ITAD, surplus IT, auctions, liquidation, and WARN-related notices.

Run from repository root:
python3 tools/surplus-radar/scan.py
Example:
python3 tools/surplus-radar/scan.py --region "Southern California" --days 60

It prints a ranked Markdown report and writes latest Markdown, timestamped Markdown, and timestamped CSV under reports/. Score is a triage heuristic, not a probability. It distinguishes closure reports from verified equipment availability. Each lead needs primary-source verification and follow-up for exact site, address, final operating date, disposal contractor, assets, condition, data sanitization, and pickup costs.

## Source strategy
California WARN closure reporting is a useful example of site-level data: https://www.jsilvermanlaw.com/layoffs/closures/ . Its explanation distinguishes the employer's closure classification from general layoffs and notes that the source record may carry an unknown-status qualifier.
The LA layoff tracker links entries to California EDD records and explains WARN notices can cover layoffs, relocations, and closures at larger sites: https://thelaglobe.com/la-layoff-tracker
These sources informed the design but are not hardcoded dependencies in v1.

## Verification state
Files are committed, but the script has not been run in the user's local environment. Google News RSS is incomplete; quiet closures and smaller locations can be missed. Direct official WARN and auction/ITAD adapters are the next logical improvement. No equipment is assumed available solely because a location is closing.
