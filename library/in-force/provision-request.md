---
id: provision-request
label: provision request
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - handoff-packet
  - fulfillment
  - human-gate
---

# provision request

## Definition

A provision request asks for one apply that a recorded decision already allows.

## Scope in this org

The model Supervisor writes it. It asks for one identity apply or one empty workspace. When that apply finishes an open ticket, the request names the ticket id. It does not ask for a promotion, a threshold change, a retrain, a registry alias move, or a quota raise. Accept the packet is not the apply. The ticket worker applies under the fulfillment rule.

## Not this term

- A handoff packet, which asks for a decision.
- A promotion onto the production alias.

## Source

the data-engineering peer's provision request, limited here to identity and an empty workspace.
