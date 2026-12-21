---
id: service-level
label: service level
status: in-force
aliases:
  - SLO / SLI
  - Error budget
  - "Model SLO (availability, latency, drift, calibration)"
  - SLO
  - SLI
retired_aliases:
  - SLA
source_terms: []
distinguishes:
  - acknowledgment-target
  - model-monitoring
  - human-gate
---

# service level

## Definition

A service level is a measured indicator and a target the model owner sets on it.

## Scope in this org

An SLI is the measurement. An SLO is the target. The error budget is the allowed miss against that target. A model SLO in this organization is availability, latency, drift, or calibration, and only when the owner sets it. Numbers live in the environment record, not in this note. The Reliability Engineer orders a halt when the budget policy says so. Support does not spend, widen, or restate the budget. The queue's acknowledgment target is not an SLO. The bare word SLA is retired. Write service level or consumer commitment, and pick the one that matches the act.

## Not this term

- The acknowledgment target.
- A toil cap.
- A training loss.

## Source

the data-engineering peer's service-level note, with model measurements in place of freshness, volume, and completeness.
