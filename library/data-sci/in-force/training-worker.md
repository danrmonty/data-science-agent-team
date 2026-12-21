---
id: training-worker
label: training worker
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - unit-of-work
  - lineage
  - release-worker
---

# training worker

## Definition

The training worker executes one run and writes that run's lineage when the run lands.

## Scope in this org

The model developer spawns it. It does not change the task, the label, the split, or the threshold. It does not move the production alias. Two training workers do not share a run.

## Not this term

- The Release worker.
- Online learning.

## Source

this specification. The worker is the peer of the transform worker, with a run in place of a table.
