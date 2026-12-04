# T-VISUAL-CONTINUITY — Character, object, and scene continuity for generated comics

**Status:** Proposed workflow and technical architecture.  
**Provenance:** USER_STATED_CONTEXT + PROPOSAL + ASSISTANT_INTERPRETATION.

## Story-to-comic pipeline

The proposed conversion pipeline:
story → scene extraction → character/object/world bible → page breakdown → panel breakdown → camera and pose → rendering → continuity audit → page assembly.

The difficult problem is long-range consistency, not simply generating a first page.

## Canonical scene state

Maintain a structured ledger for:
- characters, appearance, clothing, injuries, and carried objects;
- props and their locations/state;
- room/building/vehicle geometry;
- spatial relationships and camera visibility;
- state transitions (open/closed, broken/repaired, full/empty, worn/clean);
- object introduction, movement, use, and removal.

The auditor should identify an unexplained transition rather than silently assume that an object teleported or disappeared.

## Digital mannequin and anatomy

A lightweight rigged mannequin can provide canonical geometry and pose constraints. It need not be a high-detail beauty model. It should preserve:
- skeleton topology and bone connections;
- joint locations and movement limits;
- body proportions and individual morphs;
- hand/finger and foot/toe topology;
- attachment points for clothing and objects;
- species-specific anatomy;
- injuries, prostheses, and other legitimate state changes.

Character identity should be distinct from a temporary rendered image. The same underlying character model can be rendered in different art styles. A bad generation (extra/missing digits, impossible joint, changed proportions) should be rejected or corrected, not adopted as canon.

## Story-derived information and uncertainty

The story is the primary source of canon. Distinguish:
- **canon:** explicitly stated;
- **derived:** strongly implied;
- **assumed:** chosen only because the renderer needs a detail;
- **unknown:** not established.

Do not turn an arbitrary rendering choice into a permanent character feature. Outside reference material can fill gaps when appropriate, but it must not override explicit story facts.

## Species and transformations

Base rigs can be reused and parameterized. Human male/female starting rigs were proposed as an initial convenience, with character-specific morphs preserving differences in build and proportions. Fantasy and science-fiction species require explicit body plans rather than assuming every alien is a human with cosmetic additions.

A species template may define symmetry, limb count, locomotion, manipulators, sensory organs, joint constraints, and biological/mechanical distinctions. Transformations, molts, injuries, and prosthetic changes should be recorded as explicit versioned state transitions.

## Evaluation

Measure continuity failures by category:
- anatomy/rig violations;
- character appearance and clothing;
- object state/location;
- environment layout;
- spatial/camera inconsistency;
- unexplained state transitions.

Run long sequences (10, 50, 100, 500 panels) and measure uncorrected errors. The continuity system should be evaluated separately from artistic quality.

## Source

- [C-ZEUS-FOUNDATIONAL — long-form legacy conversation](../tier3-conversations/2026/12/2026-12-04-zeus-foundational-legacy-conversation.md)

## Change history

- 2026-12-04: Created from the full legacy conversation review.
