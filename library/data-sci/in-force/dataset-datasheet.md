---
id: dataset-datasheet
label: datasheet
status: in-force
aliases:
  - dataset datasheet
retired_aliases: []
source_terms:
  - Datasheets for datasets
distinguishes:
  - model-card
  - evaluation-contract
---

# datasheet

## Definition

A datasheet documents a dataset: why it exists, what it contains, how it was collected, and how it should be used.

## Scope in this org

A served model consumes a datasheet that already exists for a published data product. The contract reviewer checks that the recommended use matches the decision. This team does not collect the data, write the grain, build the pipeline, or bless the table. No published data product means stop. That request goes to the data partner. The datasheet does not approve the model. A mismatch between the datasheet's recommended use and the consumer commitment is a promise change, not a quiet exception.

## Not this term

- A model card.
- A feature list with no collection context.

## Source

Gebru and others, “Datasheets for Datasets” (2018), https://arxiv.org/abs/1803.09010. A datasheet documents motivation, composition, collection, and recommended uses.
