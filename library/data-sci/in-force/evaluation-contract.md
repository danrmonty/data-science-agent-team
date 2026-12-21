---
id: evaluation-contract
label: evaluation contract
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Train / validation / test split
  - Holdout set
distinguishes:
  - calibration
  - fairness-check
  - human-gate
  - leakage
  - baseline
  - estimand
---

# evaluation contract

## Definition

The evaluation contract names how a candidate is judged before anyone treats it as the production model.

## Scope in this org

It names the task, the label, the split, the decision metric, the baseline, the threshold, the slices, and whether calibration is required. The split names the unit and the time order of the decision. A time order that trains on the future is leakage. The train, validation, and test split is this contract's split. The holdout is used for the promotion decision. Repeated tuning on the holdout fails review. The evaluation worker computes the contracted metric on the contracted split. A different metric that looks better is not a substitute. The model owner changes the contract. A change is a promise change. Leakage, the baseline, and the estimand have their own notes.

## Not this term

- A training loss chosen because it decreased.
- Accuracy used because it was easy to compute, when the contract names another metric.
- A higher score on a metric the decision does not use.

## Source

standard evaluation practice, bound here as a promise. The split and the holdout are the term-list bullets this note owns.
