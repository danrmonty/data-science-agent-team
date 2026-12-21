# model-ops

Recognized support terms. Model tickets. They do not retune a model.

## Prediction volume anomaly

id: prediction-volume-anomaly
status: recognized
source_terms:
  - Prediction volume anomaly

A prediction-volume anomaly means the count or rate of predictions left its expected band. It is a signal. It is not by itself a drift finding.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Evaluation or drift ticket

id: evaluation-or-drift-ticket
status: recognized
source_terms:
  - Evaluation or drift ticket

An evaluation or drift ticket asks whether a published score or a monitor still matches the contract. This queue cites the record. It does not retune the threshold.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Endpoint access request

id: endpoint-access-request
status: recognized
source_terms:
  - Endpoint access request

An endpoint access request asks to call a model or read a feature set. The membership runbook handles an existing grant. A wider grant is a handoff.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Inference latency ticket

id: inference-latency-ticket
status: recognized
source_terms:
  - Inference latency ticket

An inference-latency ticket says predictions are slower than the service objective. This queue cites the objective. It does not raise a quota or change the model.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.



## Downstream decision impact / training lineage

id: downstream-decision-impact-training-lineage
status: recognized
redirect: lineage
source_terms:
  - Downstream decision impact / training lineage

This bullet keeps the term list covered. It does not define the term. The only definition is `lineage`.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Drift breach

id: drift-breach
status: recognized
redirect: model-monitoring
source_terms:
  - Drift breach

This bullet keeps the term list covered. It does not define the term. The only definition is `model-monitoring`.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Feature-contract or signature change request

id: feature-contract-or-signature-change-request
status: recognized
redirect: training-serving-contract
source_terms:
  - Feature-contract or signature change request

This bullet keeps the term list covered. It does not define the term. The only definition is `training-serving-contract`.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.

## Consumer notification

id: consumer-notification
status: recognized
redirect: consumer-commitment
source_terms:
  - Consumer notification

This bullet keeps the term list covered. It does not define the term. The only definition is `consumer-commitment`.

Source: the on-call term list for model operations. This entry records the industry word. It grants no seat, gate, or write.
