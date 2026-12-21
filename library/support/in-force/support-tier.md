---
id: support-tier
label: support tier
status: in-force
aliases:
  - T1
  - T2
retired_aliases: []
source_terms:
  - Tier 1 (T1 / frontline / help desk / service desk)
  - Tier 2 (T2 / technical support)
distinguishes:
  - handoff-packet
  - runbook
  - on-call-rotation
---

# support tier

## Definition

A support tier is T1 or T2. There is no standing third tier.

## Scope in this org

T1 executes a published runbook when every check passes, splits a mixed ticket, and replies to the asker. A failed check goes to T2 once. T1 does not write a handoff packet. T2 cites a record id for every claim, runs a published runbook whose checks pass, or prepares facts for a handoff packet. T2 does not state a model score and does not approve a new runbook during the ticket. The administration supervisor assigns the tier. The supervisor is not a third tier.

## Not this term

- Tier 3 as a seat. Tier 3 is a handoff packet.
- The Reliability Engineer.

## Source

the data-engineering peer's two-tier support span.
