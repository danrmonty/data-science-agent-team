---
id: escalation-path
label: escalation path
status: in-force
aliases:
  - "Severity levels (SEV1, SEV2, SEV3, SEV4)"
  - Escalation policy
retired_aliases: []
source_terms:
  - Escalation path
  - Escalation policy
distinguishes:
  - handoff-packet
  - incident-commander
---

# escalation path

## Definition

The escalation path is how a ticket moves when the current tier cannot close it.

## Scope in this org

Severity levels order this queue. SEV1 is the highest rank. The rank does not order a halt, does not spend an error budget, and does not skip a runbook. An escalation policy is this path. It does not create Tier 3 as a seat. The step past T2 is a handoff packet.

## Not this term

- Incident command.
- A promise change.

## Source

the on-call term list. This note is the only definition of the queue rank.
