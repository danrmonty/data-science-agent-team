---
id: realtime-inference
label: real-time inference
status: in-force
aliases:
  - online inference
retired_aliases: []
source_terms:
  - Real-time inference
distinguishes:
  - batch-inference
  - online-learning
  - release-path
---

# real-time inference

## Definition

Real-time inference scores one request as it arrives, from an already promoted model version.

## Scope in this org

It is not the default. Commission it only after a measured deadline shows that batch inference cannot meet that deadline. It uses the same production alias and the same training-serving contract as batch. It does not promote and it does not update weights. A lag on this path does not halt a healthy batch surface.

## Not this term

- Online learning.
- A canary.

## Source

the data-science term list. The latency test is this organization's gate, in the same spirit as the peer's rule that streaming waits on a measured deadline.
