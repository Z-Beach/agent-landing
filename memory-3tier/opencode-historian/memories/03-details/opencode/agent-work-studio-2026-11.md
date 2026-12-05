# Agent Work Studio (2026-11-24)

## Ask

Turn the 20 prototypes into one project, identify overlap and what emerges from the combination, and keep the originals easy to find.

## Built

New standalone program:

`C:\Users\zutai\OneDrive\Documents\Default Project\agent-work-studio\`

Original prototypes were not moved or modified:
`C:\Users\zutai\OneDrive\Documents\Default Project\agent-work-prototypes\`

## Overlap found

Twenty postings collapsed into eight composable capabilities:

1. `web` — WordPress, salon, e-commerce, astrology, migration, Criclive
2. `content` — freelance writing, educational blog, AI commentary notes
3. `data` — Filemaker, tutor list, lead scoring
4. `schedule` — astrology booking, elderly medication reminder
5. `integrations` — Meta/Chatwoot, Stripe/Razorpay notes, migration
6. `model` — Build AI Assistant, AI cricket apps
7. `scaffold` — WordPress, e-commerce, mobile, ledger, portrait
8. `qa` — SaaS testing plus a new composed-bundle verification pass

Full matrix: `agent-work-studio/OVERLAP_ANALYSIS.md`.

## What emerged

- Brief-to-bundle compiler (`studio/builder.py`).
- Capability planner (`studio/planner.py`) with reasons per selection.
- Gate ledger in `SCOPE.md` and `MANIFEST.json`, tagging each artifact with its remaining human/access gate.
- Privacy-by-default projection for booking/scheduling outputs.
- Citation gate that fails closed when a cited URL was not supplied as opened.
- Secret-literal and real-email scan across the generated bundle.
- One QA pass over all composed capabilities.
- Coherent handover docs generated from the same plan as the artifacts.

## CLI

```powershell
python -m studio.cli --list
python -m studio.cli --explain --demo cricket-ai
python -m studio.cli --demo service-site --out out/service-site
python -m studio.cli --brief briefs/inventory-sync.json --out out/inventory
python -m unittest discover -s tests -v
```

## Verification

- Tests: 5/5 pass.
- Four built-in demos generated:
  - `out/service-site` — 21 artifacts, PASS
  - `out/cricket-ai` — 14 artifacts, PASS
  - `out/inventory-sync` — 11 artifacts, PASS
  - `out/booking-consultation` — 21 artifacts, PASS
- No network calls, logins, postings, bids, messages, credentials, wallet keys, or payments.

## Originals

`agent-work-studio/ORIGINALS.md` links all 20 original prototype folders and the raw description corpus.
