# Cover a use case

Use this to judge maturity of one outcome. It does not authorize a release, a grant, or a live tool.

A station is mature when it names an owner and cites evidence. Until then the work can still proceed. It is not yet mature. Human gates stay in force during the review.

| Station | Mature when |
| --- | --- |
| 1. Customer | The sponsor has named the decision and the person who relies on it |
| 2. Owners | The model owner and the administration owner are named, or the outcome needs only one of them and says so |
| 3. Records | A second person can open the latest plan without the original conversation |
| 4. Dataset | A published data product is named, and its existing datasheet matches the decision. A read of that product records types, missingness, the target distribution, duplicate keys, and leakage candidates. Building the dataset is not this station |
| 5. Features | The training-serving contract names published features and the shared code. A new pipeline is not this station |
| 6. Evaluation | For a served model, the contract names the comparison, the decision metric, the baseline, how a new row arrives, the split's unit and time, the threshold, and any promised slice. A later row names the horizon and the gap. A new entity names the id kept out of the fit. For an analysis or a decision experiment, the recorded claim names the metric, the baseline, and the rule fixed before the result |
| 7. Run | One training run has lineage |
| 8. Offline score | The contracted metric was computed on the contracted split |
| 9. Card | The model card states intended use and out-of-scope use |
| 10. Promotion | The owner decided. The Release worker did not decide |
| 11. Serving | A stamp and the drift, skew, and data monitors exist. A missing monitor is not healthy |
| 12. Support | The queue can answer, refuse, or hand off without stating a score |

Stations 7 through 12 apply to a served model. An analysis or a decision experiment can be mature at station 6 without them. Do not open those stations in order to answer a question that does not ship a model.

Handoffs name the sending team, the receiving team, the record, and the decision that follows. Copy this list once per outcome. Do not add a station in order to skip a gate.
