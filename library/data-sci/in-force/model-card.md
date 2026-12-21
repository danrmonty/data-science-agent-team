---
id: model-card
label: model card
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Model cards
distinguishes:
  - dataset-datasheet
  - evaluation-contract
  - consumer-commitment
---

# model card

## Definition

A model card is the short report that travels with a model version and says what the model is for and how it was evaluated.

## Scope in this org

A version on the production alias has a card. The card names intended use, out-of-scope use, the evaluation data, the contracted metrics, and any slice the consumer commitment promised. The evaluation steward publishes the card after promotion. The card does not replace the evaluation contract and it does not grant consumers. A missing card for a promoted version fails review.

## Not this term

- A datasheet, which describes a dataset.
- Marketing copy.
- Permission to use the model outside the stated use.

## Source

Mitchell and others, “Model Cards for Model Reporting” (FAT* 2019), https://arxiv.org/abs/1810.03993. The card complements a datasheet and reports evaluation, intended use, and group slices.
