---
id: leakage
label: leakage
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Data leakage (target, temporal, entity)"
distinguishes:
  - evaluation-contract
  - baseline
  - training-serving-contract
---

# leakage

## Definition

Leakage is information in the inputs that the decision will not have when the score is used.

## Scope in this org

Target leakage includes the label and any field that exists only after the outcome. Temporal leakage includes a random split of a time-ordered decision, and a feature computed with later rows. Entity leakage includes the same person, account, or other entity on both sides of the split when the decision is about a new entity. A candidate or a claim with any of these is a rejection. It does not go to the Release worker. The owner may change the task. The owner may not accept the leak and still promote. This is not training-serving skew. The owner can accept skew. The owner cannot accept leakage.

## Not this term

- A feature that is known at decision time.
- Training-serving skew.

## Source

Kaufman, Rosset, Perlich, and Stitelman, “Leakage in Data Mining” (ACM TKDD 2012). This note makes target, temporal, and entity leakage a rejection.
