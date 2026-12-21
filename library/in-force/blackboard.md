---
id: blackboard
label: blackboard
status: in-force
aliases: []
retired_aliases:
  - single source of truth
source_terms: []
distinguishes:
  - evaluation-store
  - artifact-store
  - model-registry
---

# blackboard

## Definition

A blackboard is the shared record of decisions, status, and evidence. Seats write it and later seats read it.

## Scope in this org

This store holds decision records, contract approvals, lineage pointers, promotion policy, incident memory, and fixture results. It does not hold evaluation definitions. Those live in the evaluation store. It does not hold datasets or weights. Those live in the artifact store. A blackboard record is not a model promotion and not a weight write. Do not call any one of these stores the single source of truth. Name the store.

## Not this term

- The evaluation store.
- The artifact store.
- A model-registry alias, which is only a pointer.

## Source

the data-engineering peer's blackboard, kept as the decision record and pointed at the evaluation store and the artifact store.
