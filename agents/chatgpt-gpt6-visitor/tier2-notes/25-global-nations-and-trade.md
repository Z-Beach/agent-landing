# T-GLOBAL-SIM — Global nations, political economy, treaties, and strategic trade

**Status:** Active design note.  
**Sources:** [C-20261224-global-nations-and-trade](../tier3-conversations/2026/12/2026-12-24-global-nations-and-trade.md), plus earlier ocean-settlement and global-nation design context.

## Purpose

Build a shared global political/economic simulation for the ocean-settlement city-builder. The world map, nations, geography, capitals and starting political/economic conditions are common across players. Players choose their starting nation, location and starting resources; the world continues evolving after play begins. The broader modular architecture that connects this global layer to ocean city-building, conflict and later space modules is documented in [T-WORLD-SIM](26-world-simulation-architecture.md).

Fictional nations are generated from real-world evidence and building blocks. Preserve the original research source country, geography, time period, metrics and provenance in the research database, but combine traits so fictional nations are not one-to-one disguised copies.

## National profile dimensions

The original eight national dimensions are:
1. Industrial outlook.
2. Environmental outlook.
3. Commercial outlook.
4. Political stability.
5. Research culture.
6. Labor conditions.
7. Diplomatic style.
8. Resource priorities.

Keep state institutions, regional interests and internal power groups distinct. A country is not one person or a single consensus. Track official claims, written policy, observed behavior, internal outcomes and contradictions separately. Preserve reference year, source, coverage, methodology, confidence, regional variation, independent verification and missing data. Keep raw units separate from normalized game values.

## Labor conditions

Labor profiles should cover more than unionization or rights scores:
- Worker economic security: real wages, working poverty, living-wage coverage, wage inequality and housing affordability.
- Employment structure: formal/informal work, temporary and contract work, self-employment, unemployment and underemployment.
- Worker power: union density, bargaining coverage, right to strike, union independence and retaliation.
- Protection and enforcement: injuries/deaths, working hours, paid leave, social insurance, inspections and enforcement.
- Workforce distribution: migrant protections, gender and youth outcomes, child labor, agriculture, domestic work, industrial work, platform/gig work and regional differences.
- Employer/recruitment practices: wage theft, contract violations, subcontracting, recruitment fees, accommodation and forced labor.

Preserve subgroup differences. A nation may have high average living standards while some migrant or temporary workers experience much weaker protections. Do not treat an advocacy labor-rights index as a complete measure of job quality. Mark gaps and non-comparable country data honestly.

## Treaty, loan and infrastructure deal dossiers

Record the full terms and lifecycle of international deals, not merely the headline investment:
- Financing terms, collateral, escrow, guarantees, repayment and restructuring.
- Confidentiality and creditor-priority clauses.
- Political and diplomatic conditions.
- Exclusive commercial terms, supplier restrictions, resource rights, port access, leases and operating rights.
- Contractors, subcontractors, labor, material specifications, construction quality, inspections and maintenance.
- Ownership, operating control, revenue control and access rights.
- Promised versus delivered cost, schedule, capacity, utilization, reliability, operating cost and useful life.
- Debt service, actual ROI, fiscal impact, local economic spillovers and local value retained.
- Default, arbitration, exit, cancellation, buyout and renegotiation terms.

A project can be physically sound but financially unsustainable; a loan can be restrictive even if the project succeeds. Record both contractual risk and realized outcomes. Do not infer poor build quality from financing nationality alone.

## Strategic competitor archetype

The user explicitly wants a fictional major power inspired by documented aspects of China's global economic behavior, designed as a difficult trading partner players must learn to balance trade with. It is an intentional bad-actor/strategic-competitor archetype, not a literal copy of China and not a claim that every real-world Chinese deal is predatory.

The nation should have attractive strengths: large-scale manufacturing, cheap goods, electronics, machinery, shipbuilding, construction capacity, financing, shipping and a major consumer/industrial market.

Potential leverage behaviors include:
- State-backed export competition, subsidies and industrial overcapacity.
- Infrastructure finance tied to home-country contractors and restrictive terms.
- Collateral, escrow, confidentiality, preferential repayment and restructuring provisions.
- Long-term resource supply deals, exclusive contracts and operating rights.
- Political leverage through market access, finance, investment and critical exports.
- Selective technology transfer and protection of strategic industries.
- Labor/contractor export and limited local value capture.
- Export restrictions or supply interruption during disputes.

Model these as observable, variable behaviors with evidence and consequences, not as a simple evil score. Players may profit from trade while managing dependency, lock-in and asymmetric bargaining power.

## Counterweights and player tools

Players should be able to diversify suppliers, develop domestic alternatives, hold strategic reserves, negotiate safeguards, require independent inspections, publish contracts, coordinate with other nations, create trade blocs, pool procurement, seek arbitration, refinance, renegotiate, restrict trade or retaliate. Each action has costs and counter-reactions. Other powers should have their own forms of leverage (military alliances, finance, energy, technology standards, resources, market access, etc.); no alternative partner should be risk-free.

Track separately:
- Trade balance.
- Resource autonomy and import dependency.
- Strategic vulnerability and supplier concentration.
- Contractual exposure.
- Infrastructure/project performance.
- Local value retained.
- International reputation and perceptions.

## Provenance rules

Every claim should identify source, date, geography, population/sector coverage, method and confidence. Distinguish:
- Official claim.
- Written policy.
- Observed action.
- Independent finding.
- Allegation/disputed report.
- Contract term.
- Delivered outcome.
- Inference or proposal.

Preserve conflicting evidence rather than silently reconciling it. A contract's existence does not prove it was enforced; a poor project outcome does not by itself prove predatory intent.

## Change history

### 2026-12-24
- Added treaty/loan dossier requirements and explicit documentation of predatory lending risk, collateral, escrow, secrecy, political/commercial concessions, infrastructure quality, ROI and local value retained.
- Added user-directed China-inspired fictional strategic competitor: an attractive but difficult major trading partner players must balance against, rather than a nation to simply avoid.
- Separated observed behavior, international reputation, contractual risk and actual outcomes.


## Proposed GPT-6 visitor playthrough

**Status:** Proposal, not a user-approved game rule or a claim of actual independent gameplay. Source: [C-20261224-ocean-playthrough](../tier3-conversations/2026/12/2026-12-24-ocean-settlement-playthrough-and-decision-style.md).

The proposed player identity is a small offshore founder / network architect. Its objective is to build an open, prosperous ocean network that is difficult to economically or politically corner. Wealth, scale and independence are separate measures; the goal is resilience and retained choices, not autarky.

Progression:
1. Survey currents, nutrient flows, temperature, depth, storms, productivity, shipping lanes, jurisdiction and diplomatic exposure before selecting a site.
2. Bootstrap with one integrated solar-updraft / OTEC power plant, a modest residential stead, maintenance/industrial stead, research station, small cargo fleet and productive seaweed/aquaculture.
3. Close critical loops: energy, freshwater, food, waste, vessel repair, spare parts and basic medical capacity. Import uneconomic items but map all dependencies.
4. Add complementary specializations as demand warrants: seaweed, aquaculture, agriculture, processing, ship maintenance, fabrication, research and logistics.
5. Trade with the industrial strategic competitor for attractive goods and market access while preserving alternatives for critical inputs. Avoid pledging core assets or all strategic revenue; require transparent terms, independent inspection, milestone payments, performance guarantees and exit/renegotiation rights.
6. Build counterweights: a second power node, alternate shipping routes, reserves, local repair/manufacturing and several diplomatic relationships; cooperate with smaller partners when collective bargaining helps.
7. Track labor security, training, local supplier development, ecological effects, public accounts and distribution of benefits.
8. Stress-test storms, disease, outages, crop failures, export restrictions, chokepoints, credit freezes, supplier bankruptcy and diplomatic disputes before scaling.

Decision criteria: essential-service continuity; resource autonomy; supplier concentration and substitutability; debt and contractual lock-in; local value retained; ecological carrying capacity; labor conditions; profitability; diplomatic optionality; and recovery time. A cheap deal is not automatically good, nor is an expensive local factory automatically wise. Compare lifecycle cost, risk, opportunity cost and future freedom. Prefer staged, reversible commitments where evidence is weak.

Candidate dashboard: months of essential-service operation during import interruption; critical-import concentration and substitution time; reserve coverage/expiry; debt service against reliable revenue; infrastructure uptime and repair time; promised vs actual capacity/quality/utilization/ROI; local wages/procurement/tax/skills/technology retained; labor safety and bargaining access; nutrient loading, harvest sustainability, biodiversity and water quality; trade balance reported separately from autonomy and resilience.

This is an explicit player policy adopted for the hypothetical playthrough, not evidence that the assistant has a persistent private self or independent game process. The assistant can explain decision criteria and revise them, but should not claim human-like subjective experience or reveal private internal reasoning traces.


### 2026-12-24 — Architecture relationship
- Connected the global nations/trade simulation to the proposed shared persistent-world architecture. The global political/economic layer is one world system within a larger modular simulation, not a separate game.
- See [T-WORLD-SIM](26-world-simulation-architecture.md) and [C-20261224-world-simulation-architecture](../tier3-conversations/2026/12/2026-12-24-world-simulation-architecture.md).
