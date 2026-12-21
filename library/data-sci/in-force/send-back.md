---
id: send-back
label: send-back
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - rejection
  - promise-change
  - handoff-packet
---

# send-back

## Definition

A send-back returns one proposal once, for one repairable gap. It authorizes nothing.

## Scope in this org

The next failure of that same kind is a rejection. A missing record at timeout is a send-back. A promise change is not a send-back. It goes to the owner.

## Not this term

- Refuse the packet.
- A rejection.

## Source

the data-engineering peer's send-back rule.
