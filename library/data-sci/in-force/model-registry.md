---
id: model-registry
label: model registry
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Model registry
distinguishes:
  - experiment-tracking
  - release-worker
  - human-gate
---

# model registry

## Definition

The model registry is the index of model versions and aliases. The production alias is a pointer.

## Scope in this org

The alias moves only after a promotion decision on the blackboard. The registry row is not that decision and it is not the weights. The Release worker moves the alias after approval, and stops moving it during a halt. The evaluation steward sends the version announcement after the move. The Release worker does not send it. A version that is only logged in experiment tracking is not registered as production.

## Not this term

- Experiment tracking.
- The artifact store.
- A notebook path.

## Source

the data-science term list. This note separates the index from the promotion decision.
