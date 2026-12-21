# Review a candidate

Use this after a training run lands and before the Release worker takes the unit. The run was scored with [score a candidate](score-candidate.md) on the frame from [frame the decision](frame-decision.md). If [route the act](route-act.md) already named an act other than a non-prod authorization, do not offer the run to the Release worker.

The model developer checks the run against the decision record. The first failure is the act.

- The features contain no target leakage, temporal leakage, or entity leakage. Any one of them is a rejection. The owner may change the task. The owner may not accept the leak and still promote. A later run that removes the leak is a new unit of work.
- The contracted split's unit matches the decision. If it does not, the act is a promise change. A time order that trains on the future is leakage, above.
- The evaluation contract names the decision metric and a baseline. If either is missing, the act is a promise change.
- The contracted metric is the decision metric. A different metric is a promise change, even when the number is higher.
- The run reports the named baseline on that decision metric and split. A missing report is a send-back the first time, and a rejection the next time.
- The run beats the baseline on the decision metric. A loss is a rejection. A sibling run that beats the baseline stays eligible.
- When the reason to ship is the difference from the baseline, the run states an interval or another uncertainty for that difference. A bare point is a send-back the first time, and a rejection the next time.
- The lineage record names the published data product, the datasheet, the feature contract, the code revision, and the evaluation contract. A missing lineage record is a rejection.
- The holdout was not used for tuning. Tuning on the holdout is a rejection.
- The evaluation worker's metrics are the contracted metrics on the contracted split.
- The run does not change the task, the label, the split, or the threshold.
- A datasheet for the consumed product and, for a promotion packet, a model card are present.
- Training and serving feature values match on the logged serving sample, or the skew is sent to the owner rather than accepted.

An outcome model offered as the effect of an intervention is a promise change. It is not reviewed as a passing candidate.

A first mismatch that does not change a promise is one send-back. The next mismatch of that kind is a rejection. A mismatch that changes a promise goes to the owner. A sibling run that matches is not pulled back.

A weaker metric, a training-row score, a leaked score, a loss to the baseline, or a missing lineage record does not go to the Release worker.
