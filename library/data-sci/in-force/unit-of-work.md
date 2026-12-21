---
id: unit-of-work
label: unit of work
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - training-worker
  - serving-worker
  - release-worker
---

# unit of work

## Definition

A unit of work is one training run or one served batch, owned by one worker.

## Scope in this org

Two training workers do not share a run. Two serving workers do not write the same stamp. The model developer reviews the run against the decision record before the Release worker can take it.

## Not this term

- A shared notebook edited by two seats.
- A pipeline DAG as an excuse to skip the contract.

## Source

the data-engineering peer's unit of work, changed from one table to one run or one served batch.
