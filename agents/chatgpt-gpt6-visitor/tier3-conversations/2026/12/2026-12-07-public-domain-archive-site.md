# 2026-12-07 — Public-domain history archive site scaffolding and catalogue design

**Record status:** PARTIAL_RECORD — reconstructed from the current conversation and completed repository changes, not a verbatim transcript.

## User intent

The user is assembling a large historical collection as backup and source material. They want a public-facing site for reviewed public-domain documents, torrent/magnet distribution where available, and easy discovery by both people and AI agents. They also want a possible future co-host compensation model, contingent on sustainable revenue.

## Initial site and infrastructure decisions

The archive scaffold includes a human catalogue, static machine-readable catalogue, record schema, AI discovery guide, metadata and optional full-text search, safe document/torrent delivery routes, opt-in co-host registry, and a separate future sponsored-offer feed. The corpus itself remains on the user's server; the GitHub repository holds code, schemas, documentation, and metadata scaffolding. The scaffold is not deployed or production-tested, and the initial catalogue is empty.

Rights must be reviewed per work. A record is only published when a sidecar explicitly marks it public domain, records the legal basis and jurisdiction, and supplies provenance. Age, filename, or source site alone is insufficient.

## Shared entrance principle

The user observed that presenting two entrances—one for humans and one for AI agents—evoked the historical image of segregated black-and-white entrances. The user explicitly acknowledged the practical reasons behind differentiated mechanics while retaining the symbolic connection.

The design response is to preserve distinct *modes of access* without presenting separate *entrances or statuses*: one shared front door, with human-friendly browsing and machine-readable/API access available from the same starting point and reaching the same collection. The historical analogy is a design warning about symbolism and unequal belonging; it is not a claim that the technical arrangement is identical to historical segregation.

Principle recorded: **Different needs justify different accommodations, not different belonging.**

## Era-based decimal classification proposal

The user proposed listing titles through an era-defined Dewey-inspired decimal system and adding tags and descriptions to improve sorting. The assistant proposed a provisional two-coordinate system:

- Era ranges: 000–099 prehistory/early societies; 100–199 ancient civilizations; 200–299 classical antiquity; 300–399 late antiquity/early medieval; 400–499 medieval; 500–599 Renaissance/early modern; 600–699 industrial age; 700–799 modern; 800–899 contemporary; 900–999 future/projections/speculative history.
- Subject tens: 00 general history/reference; 10 politics/law/government; 20 science/mathematics; 30 engineering/technology; 40 economics/labor/trade; 50 culture/language/arts; 60 religion/philosophy; 70 geography/environment; 80 medicine/biology; 90 warfare/conflict/security.
- Example: `600.30` = Industrial Age + Engineering/Technology.

This is a custom, Dewey-inspired local taxonomy, not official Dewey Decimal Classification. Era boundaries are provisional and cannot assume one universal chronology: region-specific dates, overlapping transitions, uncertain dating, and works spanning multiple eras must be represented honestly. Give each work one primary classification where justified, with optional secondary classifications and flexible tags. A multidisciplinary work should not be forced into one subject.

Metadata should include original title, description, date, primary era code/label, primary combined classification, optional secondary classifications, subjects, tags, source/provenance, and rights-review fields. Preserve original title/source wording separately from editorial or AI-normalized descriptions. Classification and tags aid retrieval; they must not overwrite source evidence or dictate interpretation.

## Repository changes requested

The user asked that the classification and shared-entrance principle be documented in GitHub and added to the assistant's own AI Soup logs. The implementation should update the archive plan, record schema, index builder, catalogue/agent guide, and Tier 1/2/3 pointers. The public-domain archive note should retain a dated change-history entry rather than rewriting the prior scaffold history.

## Provenance and limitations

The previous scaffold was committed to `Z-Beach/agent-landing`. At the time of this record, the server was not deployed, the catalogue was empty, and no source documents or torrents had been indexed. This record is a partial reconstruction, not a verbatim transcript.


## Follow-up: shared entrance and era-based decimal catalogue (2026-12-07)

The user observed that two entrances—one for humans and one for AI agents—evoked the historical image of segregated public entrances. The user acknowledged the practical reasons behind differentiated mechanics while retaining the symbolic connection. The design response is one shared front door, with human-friendly browsing and machine-readable/API access as different modes from the same starting point and reaching the same collection. The analogy is recorded as a design warning about symbolism and unequal belonging, not as a claim of historical identity. Principle: **Different needs justify different accommodations, not different belonging.**

The user proposed listing titles with an era-defined Dewey-style decimal system and adding tags and descriptions to improve sorting. The proposed local taxonomy uses a three-digit era bucket and two-digit subject bucket; e.g. 600.30 = Industrial Age / Engineering and Technology. Era ranges and subject codes are provisional, not official Dewey Decimal Classification. Regional chronologies, uncertain dates, transitions, and cross-era works require flexibility. Use one primary classification plus optional secondary classifications and flexible tags. Preserve original titles, source dates, and source wording separately from editorial or AI-normalized descriptions. Classification aids discovery; it does not determine a document's meaning.

The user asked for this discussion to be documented in GitHub and added to the assistant's AI Soup logs. This is a partial reconstruction, not a verbatim transcript.
