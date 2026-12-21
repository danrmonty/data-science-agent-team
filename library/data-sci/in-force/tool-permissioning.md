---
id: tool-permissioning
label: tool permissioning
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - release-worker
  - fulfillment
  - prediction-plane
---

# tool permissioning

## Definition

Tool permissioning gives each worker only the tools its task needs. The seat that approves an action is not the seat that applies it.

## Scope in this org

The prediction plane is read-only, with a cost limit and a row limit set in the environment record. Only the Release worker holds the production promotion tool, and only after promotion is approved. During a halt that worker stops promotion. Only the ticket worker applies an identity change, and only during the published runbook step. Credential scope for other workers stays unnamed until security decides it. Do not invent that scope. A binding record that names a raw secret fails validation.

## Not this term

- A shared admin key on the evaluation steward.
- A prompt that grants a tool.

## Source

the data-engineering peer's least-privilege rule, with the promotion tool in place of the warehouse promotion tool.
