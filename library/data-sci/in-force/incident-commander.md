---
id: incident-commander
label: incident commander
status: in-force
aliases:
  - Incident commander
retired_aliases: []
source_terms: []
distinguishes:
  - reliability-engineer
  - support-tier
  - service-level
---

# incident commander

## Definition

The incident commander is the one seat that directs work during a declared model incident.

## Scope in this org

The Reliability Engineer holds this seat. Workers take incident orders from that seat. The Supervisor's broadcast is status, not a second command. The halt order goes to the Release worker, which stops promotion. The serving worker stamps the affected surface halted or stale. Support attaches the ticket and answers the asker. Support does not take command, grant around a halt, or spend the error budget. A support severity rank does not order the halt.

## Not this term

- The administration supervisor.
- The on-call rotation as a commander.
- A chat bridge.

## Source

the on-call term list names the role. This note assigns it to the Reliability Engineer, as the data-engineering peer assigns incident command.
