---
id: baseline
label: baseline
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Baseline
distinguishes:
  - evaluation-contract
  - leakage
  - decision-experiment
---

# baseline

## Definition

A baseline is the method the decision uses now, scored with the same decision metric, split, and slices as the candidate.

## Scope in this org

The evaluation contract names it. A contract with no baseline is a promise change. A run that does not report the named baseline is a send-back, and the next miss is a rejection. A run that does not beat the baseline on the decision metric is a rejection. A sibling run that beats it stays eligible. When the reason to ship is the difference from the baseline, the run states an interval or another uncertainty for that difference. A bare point difference is a send-back, and the next miss is a rejection.

## Not this term

- The training loss.
- A score on a different split.
- A model that is not the current method, unless the contract names it.

## Source

this specification. The decision metric and the current method are part of the evaluation promise.
