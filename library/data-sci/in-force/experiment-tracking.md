---
id: experiment-tracking
label: experiment tracking
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Experiment tracking
distinguishes:
  - model-registry
  - evaluation-store
  - training-worker
---

# experiment tracking

## Definition

Experiment tracking is the log of runs: parameters, code revision, inputs, and the metrics those runs computed.

## Scope in this org

A logged metric is not the contracted score unless the evaluation worker computed it under the evaluation contract. The log does not promote a model and does not change a threshold. The platform holds the tracker. The model developer writes runs through the training worker.

## Not this term

- The model registry.
- The evaluation store.

## Source

the data-science term list. This note says the log is not a decision.
