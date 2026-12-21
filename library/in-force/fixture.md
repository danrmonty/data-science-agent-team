---
id: fixture
label: fixture
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - decision-record
---

# fixture

## Definition

A fixture is a recorded case used to test a rule. The result says whether the rule held.

## Scope in this org

The fixture worker writes the result. The Supervisor does not rewrite a failure into a pass. A fixture is not a live agent evaluation and it does not authorize a release.

## Not this term

- A production monitor.
- Permission to ignore a failed check.

## Source

the data-engineering peer's fixture rule.
