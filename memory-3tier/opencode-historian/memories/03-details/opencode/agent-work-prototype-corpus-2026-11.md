# Agent work prototype corpus (2026-11-24)

## Ask

Grab the work descriptions from Craigslist/Freelancer/other boards, look into building what they ask for, and keep the code for later reuse.

## What was done

- Built `C:\Users\zutai\OneDrive\Documents\Default Project\agent-work-prototypes\`.
- `data/descriptions.json`: 124 public descriptions with emails/phones redacted.
  - Craigslist: 50 detail pages.
  - Freelancer: 29 programming-related projects with full public descriptions.
  - RemoteOK: 32 programming jobs fetched live.
  - Remotive: 15 software-dev jobs.
- `data/DESCRIPTIONS.md`: readable corpus.
- `data/freelancer_details.json`: raw public Freelancer detail responses.
- `postings/<source>-<id>/`: 20 selected postings, each with original description, README, and runnable `build.py`.
- `patterns/`: reusable stdlib-only modules:
  - `web_audit.py`, `content_research.py`, `api_integration.py`, `qa_testing.py`,
  - `data_pipeline.py`, `scheduling.py`, `model_setup.py`, `scaffolds.py`,
  - `prototype_runners.py`.
- `tests/test_smoke.py`: runs all 20 runners offline. Result: 6 tests, all pass.
- Generated 62 artifact files across 20 folders by running every `build.py`.

## Selected postings

Craigslist: Build AI Assistant; Filemaker inventory upload; financial project ledger; scratch WordPress theme; freelance content writing.

Freelancer: oil-portrait edit manifest; SaaS QA testing; salon Figma page/component spec; tutor-list cleaning; Stripe/SEO e-commerce scaffold; front-end conversion audit; Criclive speed/SEO; Criclive web+mobile; AI cricket apps; Meta API + Chatwoot; educational blog; opt-in lead scoring; astrology booking; web/app migration UX; elderly medication reminder.

Deliberately not prototyped: “hack a website”, KYC-as-human-testing, NSFW annotation, referral/reseller ads, bootcamps, truck-driving posts, human studies.

## Safety boundary

No login, posting, bidding, messaging, scraping of new personal data, credentials, wallet keys, or payments. Contact details in scraped descriptions were redacted. Artifacts are drafts/scaffolds/audits, not claimed completed client work.

## Reuse

From `agent-work-prototypes`:

```powershell
python -m unittest discover -s tests -v
python postings/craigslist-build-ai-assistant/build.py
```

Each `build.py` writes only into its own `artifacts/` folder. The key reusable idea is that public boards have recurring deliverable shapes even when their access/payment gates make them non-viable as agent income.
