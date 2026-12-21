# Score a candidate

Use this when one candidate is scored, after [frame the decision](frame-decision.md) and [read the published product](read-product.md). The model developer owns the run. The evaluation worker computes the contracted metric on the contracted split.

- The split copies the frame. Time-ordered rows train on the past and score the future. The named id stays on one side. Exchangeable rows may be stratified on the target.
- A statistic learned from rows, including an impute, a scale, an encoding, or a target encoding, is learned on the training side of that split and then applied to the scored side.
- The run reports the decision metric and the named [baseline](../library/data-sci/in-force/baseline.md) on that split. More than one fold reports the mean and the spread.
- A probability comparison reports a proper score, and the [calibration](../library/data-sci/in-force/calibration.md) the contract requires.
- A lag, a rolling window, or a target shift uses the time split.
- The holdout is the promotion split. It is not a tuning fold.

The run keeps the task, the label, the split, and the metric. [Review a candidate](review-candidate.md) is the next skill after the run lands.
