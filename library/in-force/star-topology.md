---
id: star-topology
label: star topology
status: in-force
aliases:
  - two stars
retired_aliases: []
source_terms: []
distinguishes:
  - handoff-packet
  - provision-request
  - intake-coordinator
---

# star topology

## Definition

A star topology has one center that the other seats report to. Two organizations mean two stars.

## Scope in this org

The model Supervisor is the center of the model star. The administration supervisor is the center of the support star. Seats write the blackboard. They do not peer-message a change into the model registry or the artifact store. Speech between the stars is a handoff packet or a provision request between the two supervisors. The Intake Coordinator sits outside both stars and has no delivery tools.

## Not this term

- A seat-to-seat message that moves work across teams.
- A third star for algorithms, MLOps, or research.

## Source

the data-engineering peer's two-star rule, with the product star retargeted to the model team.
