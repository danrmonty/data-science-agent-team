---
id: model-monitoring
label: model monitoring
status: in-force
aliases:
  - Drift breach
retired_aliases: []
source_terms:
  - Model monitoring
  - Data drift
  - Concept drift
distinguishes:
  - training-serving-contract
  - service-level
  - prediction-quarantine
---

# model monitoring

## Definition

Model monitoring watches a published model for data drift, concept drift, and training-serving skew.

## Scope in this org

Data drift is a change in the inputs. Concept drift is a change in the relationship between inputs and the label. Skew is a training-serving contract failure. The drift worker raises the check. A missing monitor does not mean healthy. The Reliability Engineer decides disposition and commands an incident. Support may cite a drift breach. Support does not retune a threshold, clear the monitor, or declare the model healthy. The owner changes a threshold or the label definition. That change is a promise change.

## Not this term

- A training loss curve.
- Alert noise with no contracted check.

## Source

the data-science term list, plus Breck and others, “The ML Test Score,” which requires monitoring of inputs, training, and serving, including training-serving skew.
