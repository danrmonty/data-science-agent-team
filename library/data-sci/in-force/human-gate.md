---
id: human-gate
label: human gate
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - promise
  - release-worker
  - model-owner
---

# human gate

## Definition

A human gate is a decision the model owner keeps. An agent may prepare it. An agent may not take it.

## Scope in this org

The owner keeps every promise change, promotion onto the production alias, a wider consumer commitment, a retrain or prediction backfill into a published surface, acceptance of a known training-serving skew, and any turn-on of online learning. A non-prod authorization does not satisfy a human gate. A skipped interview answer does not. A passing offline score does not, until the owner promotes.

## Not this term

- The Reliability Engineer's halt, which stops promotion and does not replace the owner.
- T2 closing a ticket.

## Source

the data-engineering peer's human-gate rule. The gated acts are model promotion and model promises.
