# reliability

Recognized support terms. Reliability words that do not define the SLO, the playbook, or quarantine.

## Toil

id: toil
status: recognized
source_terms:
  - Toil

Toil is operational work that is manual, repetitive, and automatable, and that does not improve the system when it is done by hand.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Toil budget / 50% cap

id: toil-budget-50-cap
status: recognized
source_terms:
  - "Toil budget / 50% cap"

A toil budget caps how much of a period may be spent on toil. A common engineering target is about half. This organization does not treat that number as a model SLO.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Burn-rate alerting

id: burn-rate-alerting
status: recognized
source_terms:
  - Burn-rate alerting

Burn-rate alerting pages when an error budget is being consumed too quickly. The page does not change the budget.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Training and serving failure modes

id: training-and-serving-failure-modes
status: recognized
source_terms:
  - Training and serving failure modes

A training failure stops or corrupts a run. A serving failure stops or corrupts predictions. Naming the mode does not authorize a retrain or a promotion.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Feature schema drift

id: feature-schema-drift
status: recognized
source_terms:
  - Feature schema drift

Feature schema drift is an unplanned change in feature fields or types between what training used and what serving sends. On this queue it is a handoff, not a quiet cast.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Game day / incident simulation

id: game-day-incident-simulation
status: recognized
source_terms:
  - Game day / incident simulation

A game day practices an incident on a safe target. It is not a production promotion and it grants no access.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.



## Auto-remediation

id: auto-remediation
status: recognized
redirect: remediation-worker
source_terms:
  - Auto-remediation

This bullet keeps the term list covered. It does not define the term. The only definition is `remediation-worker`.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Error budget

id: error-budget
status: recognized
redirect: service-level
source_terms:
  - Error budget

This bullet keeps the term list covered. It does not define the term. The only definition is `service-level`.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## SLO / SLI

id: slo-sli
status: recognized
redirect: service-level
source_terms:
  - SLO / SLI

This bullet keeps the term list covered. It does not define the term. The only definition is `service-level`.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Model SLO (availability, latency, drift, calibration)

id: model-slo-availability-latency-drift-calibration
status: recognized
redirect: service-level
source_terms:
  - "Model SLO (availability, latency, drift, calibration)"

This bullet keeps the term list covered. It does not define the term. The only definition is `service-level`.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Candidate hold / prediction quarantine

id: candidate-hold-prediction-quarantine
status: recognized
redirect: prediction-quarantine
source_terms:
  - Candidate hold / prediction quarantine

This bullet keeps the term list covered. It does not define the term. The only definition is `prediction-quarantine`.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Playbook

id: playbook
status: recognized
redirect: remediation-worker
source_terms:
  - Playbook

This bullet keeps the term list covered. It does not define the term. The only definition is `remediation-worker`.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Prediction backfill

id: prediction-backfill
status: recognized
redirect: remediation-worker
source_terms:
  - Prediction backfill

This bullet keeps the term list covered. It does not define the term. The only definition is `remediation-worker`.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Retrain or prediction-backfill request

id: retrain-or-prediction-backfill-request
status: recognized
redirect: remediation-worker
source_terms:
  - Retrain or prediction-backfill request

This bullet keeps the term list covered. It does not define the term. The only definition is `remediation-worker`.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.
