---
id: handoff-packet
label: handoff packet
status: in-force
aliases:
  - accept the packet
  - return the packet once
  - refuse the packet
  - Tier 3 (T3 / engineering / expert)
retired_aliases: []
source_terms: []
distinguishes:
  - shift-handoff
  - provision-request
  - send-back
---

# handoff packet

## Definition

A handoff packet moves one classified ticket from administration to the model Supervisor. It asks for one decision. It grants nothing.

## Scope in this org

The administration supervisor writes the packet. T1 does not. Workers do not. The packet names the ticket id, one class, the asker, the runbook ids tried, the record ids read, the check that failed, and the one decision requested. An incident attachment may omit record ids when the only check is that serving is halted. Any other class with an empty record-id list is returned once, then refused. The class is one of: prediction defect, feature-contract change, evaluation meaning, drift or skew, training or serving job, consumer commitment, cost quota, incident attachment. Accept the packet routes that class. It does not close the support ticket, except an incident attachment that already closed at T1. Return the packet once names one missing field. The next failure is refuse the packet. A refused packet is not sent again under a new name. Tier 3 on the support list is this packet. It is not a standing seat. The model Supervisor does not reply to the asker.

## Not this term

- A shift handoff.
- A send-back, a rejection, or a non-prod authorization.
- Permission to call an endpoint.

## Source

the data-engineering peer's handoff packet. The class list is the model-team seam.
