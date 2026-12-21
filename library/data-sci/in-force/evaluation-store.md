---
id: evaluation-store
label: evaluation store
status: in-force
aliases: []
retired_aliases:
  - metric store
source_terms: []
distinguishes:
  - artifact-store
  - blackboard
  - evaluation-contract
---

# evaluation store

## Definition

The evaluation store holds governed definitions: the task, the metric, the threshold, the slices, and model-card text.

## Scope in this org

It does not hold weights, datasets, or ticket status. A logged training metric is not a definition in this store unless the evaluation contract says so. The evaluation steward writes the definition the owner has approved. Other seats read it. Do not call this store the metric store.

## Not this term

- The artifact store.
- The blackboard.
- A leaderboard that anyone can edit.

## Source

the data-engineering peer's metric store, narrowed to evaluation definitions and model-card text.
