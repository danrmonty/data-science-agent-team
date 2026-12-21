---
id: remediation-worker
label: remediation worker
status: in-force
aliases:
  - Playbook
  - Auto-remediation
  - Prediction backfill
  - Retrain or prediction-backfill request
retired_aliases: []
source_terms: []
distinguishes:
  - runbook
  - human-gate
  - prediction-quarantine
---

# remediation worker

## Definition

The remediation worker runs a published playbook. The playbook isolates or rolls back. It does not decide.

## Scope in this org

Playbook steps may pause serving, move the alias back to the last approved version when the playbook allows that version, or quarantine a prediction batch. Auto-remediation is one of those steps with its checks already passed. It is not a new authority. A prediction backfill, and a retrain or prediction-backfill request, are proposals. A backfill into a published surface waits on the model owner. Support does not run it. The worker does not impute a passing score and does not change the evaluation contract.

## Not this term

- A runbook, which is the support procedure.
- Online learning.

## Source

the data-engineering peer's remediation worker. Rollback of the model, rather than replay of a table, is the playbook's published-surface act.
