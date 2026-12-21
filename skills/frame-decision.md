# Frame the decision

Use this before a design post and before any fit or claim. The Architect writes the record. The model owner changes it. A change after it is in the [evaluation contract](../library/data-sci/in-force/evaluation-contract.md) is a promise change.

Confirm the [estimand](../library/data-sci/in-force/estimand.md) and the output kind. Then record:

1. The comparison: a probability, a point label, an interval, or a point prediction. When none of those fit, write `uncovered` and stop.
2. One decision metric. A metric the sponsor already imposed is that metric. Otherwise a probability uses a proper score, an ordering with no threshold uses a ranking metric, a point label uses a thresholded metric at the decision's cost, and a point prediction uses a point-error metric. When the class the decision cares about is rare, the metric scores that class.
3. The [baseline](../library/data-sci/in-force/baseline.md) in words: the method the decision uses now. When the decision has no current method, name a seasonal naive for a time forecast, a mean of a column known at prediction time, or a global mean or majority class. The later run scores that method on the same metric and split.
4. How a new row arrives: exchangeable with the rows already seen, later in time, or from an id that was not in the fit.
5. The split that copies that arrival. Exchangeable rows use the decision's unit. A later row is scored only from earlier rows, and the record names the horizon and the gap in one unit. A gap of zero is allowed. A new id stays entirely out of the fit that is scored, and the record names that id.
6. The columns known on a new row. A group-mean baseline uses one of those columns.

Leave an unanswered field unknown. An effect-of-an-intervention estimand stays that effect.

The record names no estimator and no splitter class.
