---
id: release-worker
label: release worker
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - human-gate
  - model-registry
  - tool-permissioning
---

# release worker

## Definition

The Release worker is the only worker that may move the production alias, and only after the owner approves promotion.

## Scope in this org

During a halt, this worker stops promotion. A schema or signature approval during a halt does not move the alias and does not send the version announcement. The worker does not send the version announcement and does not apply identity changes. The Platform Engineer supervises the worker. The worker does not decide the promotion.

## Not this term

- The evaluation steward.
- The ticket worker.

## Source

the data-engineering peer's release worker, with the production alias in place of gold promotion.
