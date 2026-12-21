---
id: model-product
label: model product
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - model-registry
  - evaluation-contract
  - consumer-commitment
---

# model product

## Definition

A model product is one published task: a versioned model, its contracts, its card, and its allowed consumers.

## Scope in this org

An analysis, a decision experiment, a training-run log, a notebook, and a candidate that has not been promoted are not this product. The model team publishes a served model on a shared platform. The team does not rebuild the platform and does not build the data product it consumes. Shared storage and shared compute stay with the platform provider.

## Not this term

- A single metric in a dashboard.
- The model registry as a whole.

## Source

the data-engineering peer's data product, with the published object changed from a served number to a served model version.
