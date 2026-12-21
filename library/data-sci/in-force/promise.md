---
id: promise
label: promise
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - promise-change
  - human-gate
  - evaluation-contract
  - consumer-commitment
---

# promise

## Definition

A promise is a commitment the model owner holds and only that owner changes.

## Scope in this org

A promise is one of: the task and label definition, the evaluation contract, the training-serving contract, a consumer commitment, immutability of a served model version, or permission for online learning to change production weights. Changing the estimand changes the task. Changing the decision metric or the baseline changes the evaluation contract. Both are promise changes. A recommendation is not a promise. A coverage sheet is not a promise. A non-prod authorization does not change a promise. The Supervisor may authorize non-production work only while every current promise still stands.

## Not this term

- A support metric.
- An algorithm's name.
- A registry alias by itself.

## Source

the data-engineering peer's promise rule. The contents of a promise are the model owner's, not a grain or a served number.
