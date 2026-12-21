---
id: calibration
label: calibration
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Calibration
distinguishes:
  - evaluation-contract
  - threshold tuning
---

# calibration

## Definition

Calibration means a predicted probability matches the observed frequency of the outcome.

## Scope in this org

The evaluation contract says whether calibration is required and on which slice. A reliability diagram that nobody adopted is not a requirement. A required calibration check that is missing fails closed. The evaluation steward does not loosen the rule to let a candidate pass.

## Not this term

- Threshold tuning, which moves a cutoff and does not by itself calibrate probabilities.
- A loss function.

## Source

the data-science term list. This note says when calibration is a gate.
