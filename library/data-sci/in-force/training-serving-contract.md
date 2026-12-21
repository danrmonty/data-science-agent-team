---
id: training-serving-contract
label: training-serving contract
status: in-force
aliases:
  - Feature-contract or signature change request
  - feature contract
retired_aliases: []
source_terms:
  - Feature store
  - Training-serving skew
distinguishes:
  - model-monitoring
  - promise-change
---

# training-serving contract

## Definition

The training-serving contract names the features a model sees and the code that computes them, for both training and serving.

## Scope in this org

Feature store, in this organization, means this contract can be computed the same way at training time and at serving time. It does not mean a purchased product is installed. Training-serving skew is a failed check against this contract: the same example does not yield the same feature values, or the training score and the serving score disagree. A signature or feature-contract change that consumers will see is a promise change. The support phrase for that request is an alias of this note and a handoff, not a second contract. The Architect proposes which published features a served model uses. The model owner approves a consumer-visible change. The contract reviewer does not apply it. The features come from a published data product. The contract does not create that product, a pipeline, or a blessed table.

## Not this term

- Two independent code paths that happen to share a name.
- Imputing a missing serving feature so the score still returns.

## Source

Google, Rules of Machine Learning, Rule 29 and Rule 32, which say to log serving features and to reuse training and serving code. Breck and others, “The ML Test Score,” test that training and serving are not skewed.
