---
id: online-learning
label: online learning
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Online learning
distinguishes:
  - training-worker
  - release-worker
  - human-gate
---

# online learning

## Definition

Online learning updates model weights from new examples while the model is being served.

## Scope in this org

It is off unless the model owner has recorded that promise. A training job, a fine-tune, and a retrain are not online learning. Turning it on is a human gate. The default rollout chain does not include it. While it is off, production weights change only when the Release worker moves the alias to a new approved version.

## Not this term

- Fine-tuning a candidate offline.
- A serving refresh of an already promoted version.

## Source

the data-science term list. This note keeps weight updates that consumers can see behind the model owner.
