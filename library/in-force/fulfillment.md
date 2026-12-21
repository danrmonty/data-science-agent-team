---
id: fulfillment
label: fulfillment
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - runbook
  - provision-request
  - human-gate
---

# fulfillment

## Definition

Fulfillment is the recorded apply of one permitted runbook step, plus the record of that apply.

## Scope in this org

Only the ticket worker applies, and only during the published runbook step. The worker has no model-write tools. The administration supervisor records the fulfillment. The record names the runbook id, the target id, and the time. A fulfillment without a runbook id is not recorded. The seat that approves a grant is not the seat that applies it. Two ticket workers never receive the same target. The owning tier voids that apply.

## Not this term

- Accept the packet.
- A model promotion.
- A runbook proposal.

## Source

the data-engineering peer's fulfillment rule. The apply target here is endpoint or feature-set membership, or an empty workspace.
