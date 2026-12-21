---
id: lineage
label: lineage
status: in-force
aliases:
  - Downstream decision impact / training lineage
retired_aliases: []
source_terms: []
distinguishes:
  - training-worker
  - reliability-engineer
---

# lineage

## Definition

Lineage records which inputs and which code produced a run or a served batch.

## Scope in this org

The training worker writes the run record when the run lands: dataset id, datasheet id, feature-contract id, code revision, and evaluation-contract id. The Reliability Engineer reads it and does not write it. Support cites it for downstream decision impact and does not repair it. A served batch with no lineage record fails review.

## Not this term

- A verbal account of which notebook was used.
- Permission to backfill.

## Source

the data-engineering peer's lineage rule, with training inputs in place of table inputs.
