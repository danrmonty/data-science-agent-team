---
id: non-prod-authorization
label: non-prod authorization
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - human-gate
  - release-path
  - decision-record
---

# non-prod authorization

## Definition

A non-prod authorization lets the team build or score where no consumer can see the result, and only while every promise still stands.

## Scope in this org

The Supervisor records it. It does not promote, does not widen a consumer commitment, and does not satisfy a human gate. A shadow that cannot affect consumers may run under this authorization. Live traffic may not. A playback break does not receive this authorization.

## Not this term

- Promotion onto the production alias.
- A skipped interview answer.

## Source

the data-engineering peer's non-prod authorization.
