# Route the act

Use this before a model-team design or build decision. For a cross-team packet, use [route the seam](route-seam.md) instead.

Name exactly one act. Do not invent a nearby act. When more than one row matches, use the first matching row. Before a fit or a claim, [read the published product](read-product.md) and [frame the decision](frame-decision.md). [Score a candidate](score-candidate.md) produces the run this table judges. [Review a candidate](review-candidate.md) applies after a run lands. Lineage and holdout failures are that review.

| Situation | Act | Who |
| --- | --- | --- |
| The request is to create, collect, or bless a dataset, a feature pipeline, or a table, or there is no published data product to consume | Out of scope | Name the data partner. No training worker and no feature-contract proposal |
| The output is a decision experiment, and the metric and stopping rule were not fixed before the result, or the run was stopped because a result looked good | Rejection | The claim is discarded. It is not a promotion |
| The ask is the effect of an intervention, and the fitted result is a model of the outcome | Promise change | Model owner. The outcome model is not eligible |
| The output is a decision experiment that does not change a served model version, and the metric and stopping rule were fixed first | Experiment readout | Architect records the readout. It does not move the production alias and it is not a release path |
| The output is an analysis, and the claim uses target, temporal, or entity leakage | Rejection | The claim is discarded. No alias move |
| The output is an analysis. No served score | Analysis | Architect records the claim. No alias move and no promotion |
| The candidate uses target, temporal, or entity leakage | Rejection | This run is not eligible. A later run without the leak may be. The owner may not accept the leak and promote |
| The contracted split's unit contradicts the decision | Promise change | Model owner changes the evaluation contract. This score is not eligible |
| The evaluation contract names no baseline | Promise change | Model owner. The current method is part of the contract |
| The contracted metric is not the decision metric | Promise change | Model owner. A friendlier metric does not stand in |
| The contract names a baseline and this run does not report it | Send-back | Model developer. The next miss of this kind is a rejection |
| The run reports the baseline and does not beat it on the decision metric | Rejection | This run is not eligible. A sibling that beats it may be |
| The reason to ship is a difference from the baseline and the run states no uncertainty for that difference | Send-back | Model developer. The next miss of this kind is a rejection |
| Every current promise still stands, and no consumer can see the work | Non-prod authorization | Supervisor records it. It does not promote |
| One repairable gap, first time, and no row above matched | Send-back | Supervisor. The next failure of that kind is a rejection |
| The proposal is discarded, and no row above matched | Rejection | Supervisor. It authorizes nothing |
| The task, label, evaluation contract, training-serving contract, consumer commitment, served-version immutability, or online-learning permission would change, and no row above matched | Promise change | Model owner. One packet |
| A version may affect a consumer, including a live canary or a live A/B test of model versions, and the rows above did not fire | Promotion | Model owner decides. Release worker moves the alias afterward |
| One training run | Unit of work | One training worker. A second worker does not share it |
| Consumers must not see a failed candidate or a bad batch | Prediction quarantine | Drift or evaluation worker places it. Reliability Engineer decides disposition |
| Published predictions must be recomputed or the model retrained onto a published surface | Plan a retrain | Proposal only, until the owner decides |

A condition cannot change a promise. A non-prod authorization cannot satisfy a human gate. A shadow that cannot affect a consumer stays a non-prod authorization, not a promotion. An analysis and an experiment readout are not a non-prod authorization and not a promotion. Model-version A/B testing that consumers can see stays a promotion, and only after the rows above pass. A product experiment that changes no model version is an experiment readout.
