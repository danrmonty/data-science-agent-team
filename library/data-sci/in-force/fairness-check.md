---
id: fairness-check
label: fairness check
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Algorithmic bias
  - "Fairness metrics (demographic parity, equalized odds, equal opportunity)"
distinguishes:
  - evaluation-contract
  - consumer-commitment
---

# fairness check

## Definition

A fairness check measures a promised comparison across groups. It does not declare the decision fair.

## Scope in this org

Algorithmic bias, here, means a systematic error or a measured gap, not a suspicion without a slice. When a consumer commitment says a protected comparison applies, the evaluation contract names the metric and the slice. Demographic parity, equalized odds, and equal opportunity are different metrics. The contract picks one. It does not pass because another one would have passed. A missing promised slice fails closed. A mitigation technique is not a substitute for the check. The owner changes the promised comparison.

## Not this term

- Disparate impact as a general word with no slice.
- A bias-mitigation library called during training with no contracted metric.

## Source

Hardt, Price, and Srebro, “Equality of Opportunity in Supervised Learning” (NeurIPS 2016), https://arxiv.org/abs/1610.02413. That paper defines demographic parity, equalized odds, and equal opportunity as different criteria.
