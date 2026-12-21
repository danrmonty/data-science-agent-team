# Plan a retrain

Use this before a retrain, a weight change, or a prediction backfill that would touch a published surface.

The proposal names:

- the production alias and version now served
- the runs or batches to recompute
- the evaluation contract that will judge the result
- whether any consumer will see a new score before the owner decides

The remediation worker may pause serving or roll the alias back to the last approved version when the published playbook says so. That rollback is not a retrain.

The proposal is not the retrain. The model owner decides. The new run is scored with [score a candidate](score-candidate.md) on the current frame, then goes through [review a candidate](review-candidate.md). A retrain does not waive leakage, the baseline, or the decision metric. Support does not load this skill and does not run the job. Online learning is not a substitute: it stays off unless its own promise already exists.
