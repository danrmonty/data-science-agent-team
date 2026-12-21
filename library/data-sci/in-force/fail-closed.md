---
id: fail-closed
label: fail-closed
status: in-force
aliases:
  - fail closed
retired_aliases: []
source_terms: []
distinguishes:
  - serving-stamp
  - human-gate
  - prediction-quarantine
---

# fail-closed

## Definition

If a check is missing, ambiguous, or failed, the privileged action is withheld.

## Scope in this org

The privileged actions are: moving a model onto the production alias, serving a prediction while the serving record says current, granting endpoint or feature access, changing a promise, starting online learning that updates production weights, and fulfilling a ticket. A served model version stays the approved artifact, is marked stale or skewed, is withheld, or does not change. A prediction that uses an unapproved artifact while the alias says current is a break. A missing drift or skew check does not mean the model is healthy. Quarantine, a paused serving path, and a stamp that is not current are fail-closed acts. A quiet edit that makes a score look healthy is not.

## Not this term

- Fail-open serving when the check did not pass.
- Treating a missing monitor as a pass.

## Source

Saltzer and Schroeder, “The Protection of Information in Computer Systems” (1975), fail-safe defaults. The privileged actions are this organization's.
