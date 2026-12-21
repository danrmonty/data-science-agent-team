---
id: prediction-quarantine
label: prediction quarantine
status: in-force
aliases:
  - Candidate hold / prediction quarantine
  - quarantine
retired_aliases: []
source_terms: []
distinguishes:
  - remediation-worker
  - fail-closed
  - model-monitoring
---

# prediction quarantine

## Definition

Prediction quarantine holds a candidate or a batch of predictions so nobody treats them as current.

## Scope in this org

The drift worker or the evaluation worker can place the hold when a contracted check fails. The Reliability Engineer decides disposition. Support may cite the reason. Support may not release the hold and may not delete the batch to make the stamp look current. A candidate hold is not a rejection and not a promotion.

## Not this term

- Deleting the batch.
- Retraining inside the ticket.

## Source

the data-engineering peer's quarantine, applied to candidates and prediction batches rather than to warehouse rows.
