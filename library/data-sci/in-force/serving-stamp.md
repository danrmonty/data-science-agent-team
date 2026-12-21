---
id: serving-stamp
label: serving stamp
status: in-force
aliases:
  - stamp
retired_aliases:
  - freshness stamp
source_terms: []
distinguishes:
  - serving-worker
  - fail-closed
  - batch-inference
---

# serving stamp

## Definition

A serving stamp says whether predictions from a surface may be treated as current.

## Scope in this org

The stamp is current, stale, halted, or withheld. A missing stamp is not current. The serving worker writes it. Support may cite it and may not write it. A batch surface that is healthy stays current when only the real-time surface is late. Do not call this stamp a freshness stamp.

## Not this term

- The production alias.
- A monitor dashboard with no writer.

## Source

the data-engineering peer's freshness stamp, retargeted to prediction serving. The retired label is freshness stamp.
