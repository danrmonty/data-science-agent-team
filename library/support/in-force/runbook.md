---
id: runbook
label: runbook
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Runbook
  - Runbook ownership and review
distinguishes:
  - remediation-worker
  - unbuilt-runbook
  - fulfillment
---

# runbook

## Definition

A runbook is a versioned procedure for a known request or a known question. It has inputs, checks, and a closed list of steps.

## Scope in this org

The required runbooks are endpoint membership, empty workspace, leaver, mover, group hygiene, incident attachment, and research reply. The administration owner owns the set. A review that adds a step, an apply, or a readable source is an administration decision. T1 and T2 do not add a step during a ticket. A failed check stops that runbook. The research reply for a score dispute cites the evaluation record and states no score. A runbook does not promote a model, change a threshold, drain quarantine, or retrain.

## Not this term

- A playbook, which is the remediation worker's procedure.
- An unbuilt proposal.

## Source

the data-engineering peer's runbook, with endpoint membership in place of warehouse membership.
