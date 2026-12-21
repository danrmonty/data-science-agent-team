---
id: release-path
label: release path
status: in-force
aliases:
  - shadow mode
  - canary
  - A/B test
retired_aliases:
  - gold promotion
source_terms:
  - A/B testing for models
  - Canary deployments
  - Shadow mode
distinguishes:
  - human-gate
  - model-registry
  - non-prod-authorization
---

# release path

## Definition

A release path is how traffic meets a model version. It is not the approval.

## Scope in this org

Shadow mode scores a candidate without affecting the consumer. A shadow of a candidate that consumers do not see may run under a non-prod authorization. A canary sends a limited share of live traffic. An A/B test compares versions on live traffic. Both require the model owner's promotion decision before any unapproved version affects a consumer. None of the three moves the production alias by itself. Do not call a promotion gold promotion.

## Not this term

- The evaluation contract.
- A notebook demo.

## Source

the data-science term list. Breck and others, “The ML Test Score,” describe canarying a model as a release test, not as a substitute for the decision to release.
