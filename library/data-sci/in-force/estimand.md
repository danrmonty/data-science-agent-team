---
id: estimand
label: estimand
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Causal inference
  - Treatment effects
distinguishes:
  - decision-experiment
  - evaluation-contract
  - baseline
---

# estimand

## Definition

An estimand is the quantity a decision needs, named before any fit.

## Scope in this org

It is the outcome being predicted, or the effect of an intervention compared with a named alternative. Causal inference means the estimand is that effect, not only an association. A treatment effect is the comparison. A model of the outcome is not the effect. Offering that model as the effect is a promise change, and the model is not eligible for promotion. The Architect names the estimand, the decision, the comparison, and the output kind: analysis, decision experiment, or served model. The model owner changes the estimand. An analysis and a decision experiment do not move the production alias.

## Not this term

- A training-run log. That log is experiment tracking.
- The effect you hope for, written after a score looks good.
- A feature list.

## Source

the data-science term list. This note gives causal inference and treatment effects a duty. The estimand is fixed before the fit.
