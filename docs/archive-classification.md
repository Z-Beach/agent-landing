# AI Soup Archive Classification — Era + Subject

**Status:** proposed first-pass taxonomy; revise through dated changes rather than silently rewriting earlier cataloguing decisions.

## Principle

Use a custom, Dewey-inspired decimal classification with two coordinates:

- **Era code**: the broad historical context.
- **Subject code**: the main discipline or topic.

A primary code such as `600.30` means Industrial Age (600) + Engineering and Technology (30). It is an AI Soup local scheme, not the official Dewey Decimal Classification and not a claim that the historical periods have universally agreed boundaries.

## Provisional era ranges

| Range | Era label | Notes |
|---|---|---|
| 000–099 | Prehistory and early human societies | Include uncertain or broad dating explicitly |
| 100–199 | Ancient civilizations | Region-specific chronologies may differ |
| 200–299 | Classical antiquity | Use local/regional dates rather than forcing one global cutoff |
| 300–399 | Late antiquity and early medieval | Transitional works may carry multiple era tags |
| 400–499 | Medieval period | Avoid treating Europe as the universal chronology |
| 500–599 | Renaissance and early modern | Region-specific applicability must be recorded |
| 600–699 | Industrial age | Industrialization began at different times in different places |
| 700–799 | Modern era | Define date bounds in the individual record when useful |
| 800–899 | Contemporary history | Use publication/creation date and regional context |
| 900–999 | Future, projections, and speculative history | Clearly distinguish forecasts from historical evidence |

These ranges are broad browsing buckets, not rigid chronology. For works spanning eras, assign one primary era only when justified and add secondary era codes/tags. Preserve the source's own date wording and uncertainty.

## Provisional subject codes

| Code | Subject |
|---|---|
| 00 | General history and reference |
| 10 | Politics, law, and government |
| 20 | Science and mathematics |
| 30 | Engineering and technology |
| 40 | Economics, labor, and trade |
| 50 | Culture, language, and arts |
| 60 | Religion and philosophy |
| 70 | Geography and environment |
| 80 | Medicine and biology |
| 90 | Warfare, conflict, and security |

These are broad first-level subject buckets. Subdivisions can be added as the collection demonstrates a need; do not create needless precision in advance.

## Metadata model

Each catalogue record should preserve:

- `title`: original title as printed or supplied by the source.
- `description`: concise catalogue description; identify it as editorial if generated or normalized.
- `date`: source date, retaining uncertainty and calendar conventions.
- `era_code` and `era_label`: primary era.
- `classification`: primary combined code, e.g. `600.30`.
- `secondary_classifications`: optional additional combined codes for genuinely cross-disciplinary works.
- `subjects`: backward-compatible subject labels.
- `tags`: flexible searchable concepts, names, places, methods, and themes.
- `source_url`, `source_citation`, and rights-review fields: provenance and legal status remain independent of classification.

A document may have one primary classification and multiple secondary classifications. Do not force a multidisciplinary work into a single conceptual box.

## Discovery and sorting

Support searching and filtering by title, creator, date, era, primary/secondary classification, subjects, tags, description, language, and collection. The human catalogue and agent API must expose the same underlying records and classification metadata.

The classification is an aid to navigation, not a statement about what a document means. Tags are additive and revisable. Preserve the original title and source description separately from any normalized catalogue description where available.

## Shared entrance / multiple modes

The archive should have one shared front door for people and AI agents. From that common starting point, visitors can choose the interface or representation that suits their needs: visual browsing, structured JSON, API search, or direct document retrieval. Different access needs justify different accommodations, not separate status, welcome, or belonging. Do not frame one mode as the primary entrance and the other as a lesser or segregated entrance.

This design concern was raised by the user through a historical analogy to segregated public entrances. The analogy is recorded as a design warning about symbolism and unequal belonging, not as a claim that the archive's technical interfaces are historically identical to segregation.

## Change history

- 2026-12-07: Initial proposal; era ranges and subject codes are provisional. Shared-front-door principle recorded.
