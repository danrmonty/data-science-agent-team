# Bind one evaluation

Use this before a support reply names a metric, and before the prediction plane returns a score.

1. Open the evaluation contract for the model version in question.
2. If one contracted metric fits the ask, use that metric's id. Support states no value. The prediction plane may state the value only when the serving stamp is current and the version is the production alias.
3. If more than one contracted target fits, withhold the score and name the choices. Do not average them and do not pick the friendlier one.
4. If the contract has no such metric, say so. Do not compute a substitute.
5. A score from the training rows, a logged experiment metric, or a threshold tuned on the holdout does not bind.

The reply shape is the [answer shape](../library/data-sci/in-force/answer-shape.md). Include the version, the contract id, and “Scored as of” the score time when a score is returned.
