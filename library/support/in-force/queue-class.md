---
id: queue-class
label: queue class
status: in-force
aliases:
  - service request
  - incident
retired_aliases: []
source_terms:
  - Service request vs incident
  - Incident
  - Model incident
distinguishes:
  - handoff-packet
  - incident-commander
  - escalation-path
---

# queue class

## Definition

A queue class says what kind of ask a ticket is before anyone fulfills it.

## Scope in this org

A service request asks for something the runbooks already allow. An incident is an unplanned interruption or loss of quality a consumer can feel. A model incident is that interruption for a published model or its predictions. The class picks the path. It does not start incident command by itself and it does not grant access. T1 splits a mixed ticket into one record per ask before any fulfillment.

## Not this term

- A handoff class, which is chosen when the ticket leaves this queue.
- A severity rank.

## Source

the on-call term list. Model incident replaces the peer's data incident.
