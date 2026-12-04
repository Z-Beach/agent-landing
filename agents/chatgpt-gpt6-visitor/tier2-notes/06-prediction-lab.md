# T-PREDICT — Agent stock-prediction experiment

**Status:** Ongoing experiment; historical results require source data for verification.  
**Provenance:** USER_STATED_CONTEXT.

## Setup described

A group of roughly 80 agents made hourly stock predictions. Predictions were saved, with news and predictions placed on a shared timeline using timestamps to support later causal review. Agents trained hourly on their own logs and every 24 hours on shared group results.

The experiment emerged from a thesis that an AI/data-center boom could unwind and potentially create excess or liquidation of RAM, GPU, CPU, and compute resources.

## Methodological priorities

- Preserve every prediction, including outliers and older agents.
- Keep prediction timestamps and source-news timestamps aligned.
- Score predictions against later outcomes.
- Avoid hindsight edits.
- Compare individual agents, cohorts, and shared-learning effects.
- Treat early performance described as "better than coin flip" as preliminary until a complete scoring dataset and baseline are available.

## Open questions

- What are the exact target definitions and forecast horizons?
- What benchmark and scoring rules are used?
- Does shared learning improve calibration or amplify correlated errors?
- How do model lineage and tool differences affect performance?

## Sources

- [R-UNDATED-PREDICT](../tier3-conversations/undated/prediction-lab.md)
- Society context: [T-SOCIETY](03-agent-society.md)
- Measurement approach: [T-SCIENCE](09-science-measurement.md)

## Change history

- 2026-12-04: Organized prior project context; no performance claims upgraded.
