# Read the published product

Use this after a published data product is named and before a model is designed. The Architect selects features from this read. The model developer does not design an estimator here.

The read changes no row. Record:

- the grain and the row count the product publishes
- column types
- missingness by column
- the target's distribution, including when the class the decision cares about is rare
- duplicate keys
- leakage candidates: the label, a field that exists only after the outcome, a time column that would let training see the future, and an id that would put the same entity on both sides of the split

A leakage candidate stays out of the feature list. When the decision cannot be answered without that column, stop and return to the owner.

No published product means stop. Name the data partner. The [leakage](../library/data-sci/in-force/leakage.md) note is the meaning of a candidate that later reaches a run.
