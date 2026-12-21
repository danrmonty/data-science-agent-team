---
id: serving-worker
label: serving worker
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - serving-stamp
  - batch-inference
  - realtime-inference
---

# serving worker

## Definition

The serving worker refreshes predictions for one already promoted version and writes the serving stamp.

## Scope in this org

The evaluation steward spawns it. It does not promote, does not edit weights, and does not halt promotion. It does not stamp a healthy batch surface as stale only because the real-time surface is late.

## Not this term

- The training worker.
- The Release worker.

## Source

the data-engineering peer's serving worker, with a serving stamp in place of a freshness stamp.
