---
id: artifact-store
label: artifact store
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - model-registry
  - evaluation-store
  - blackboard
---

# artifact store

## Definition

The artifact store holds bytes: datasets, feature snapshots, run logs, and weights.

## Scope in this org

It does not hold approvals, ticket status, or the production decision. A file that exists here is not promoted. Production and non-production do not share one writable store. Secret values are handles, not raw credentials in the binding record.

## Not this term

- The model registry's production alias.
- The evaluation store.

## Source

this specification. The store is the peer of the warehouse as a byte store, not as a medallion.
