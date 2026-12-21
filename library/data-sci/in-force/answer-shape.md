---
id: answer-shape
label: answer shape
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - prediction-plane
  - serving-stamp
---

# answer shape

## Definition

An answer shape is the required form of a score reply.

## Scope in this org

A reply names the model version, the evaluation-contract id, and the time of the score. It includes the line “Scored as of” that time. When the serving stamp is not current, the reply withholds the score. It does not substitute an older score without saying the stamp is not current, and it does not invent a value. Support states no score. Support cites the record.

## Not this term

- A prose explanation that replaces the score.
- A metric guessed from the glossary.

## Source

the data-engineering peer's answer shape, with a model version in place of a metric value.
