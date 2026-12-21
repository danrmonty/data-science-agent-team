---
id: batch-inference
label: batch inference
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Batch inference
distinguishes:
  - realtime-inference
  - training-worker
  - serving-worker
---

# batch inference

## Definition

Batch inference scores a set of examples from an already promoted model version.

## Scope in this org

It is the default serving path. It writes predictions and the serving stamp. It does not write weights and it does not move the production alias. The examples must satisfy the training-serving contract. A batch that fails the contract is quarantined or withheld.

## Not this term

- A training job.
- Real-time inference, which is a separate path.

## Source

the data-science term list. This note makes batch the default serving path.
