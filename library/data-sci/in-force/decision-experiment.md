---
id: decision-experiment
label: decision experiment
status: in-force
aliases:
  - experiment readout
retired_aliases: []
source_terms:
  - Power of a test
distinguishes:
  - experiment-tracking
  - release-path
  - estimand
---

# decision experiment

## Definition

A decision experiment is a comparison whose metric and stopping rule are fixed before the result is known.

## Scope in this org

Power of a test is the probability the comparison would detect the effect the decision cares about. Name that power, or an equivalent sample size, before the result. A result whose metric or stopping rule was not fixed beforehand, or that was stopped because it looked good, is a rejection. Multiple metrics or multiple looks that were not in the pre-set rule do not become the result by picking the smallest p-value. The readout does not move the production alias and is not a release path. An A/B test of model versions that a consumer can see remains a release path. It still needs this rule, candidate review, and the owner's promotion. Experiment tracking is the log of training runs. It is not this comparison.

## Not this term

- Experiment tracking.
- Statistical significance used in place of the effect and its uncertainty.
- A canary that has not named its metric and stopping rule.

## Source

the data-science term list. This note gives power a duty. A product experiment is not the release path's model A/B test.
