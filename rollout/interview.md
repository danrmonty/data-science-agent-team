# Planning interview

This interview plans a deployment. It grants no access, no approval, and no release. A live incident or a routine ticket uses the administration path at once.

The rules and the five-line status are in [FIRST-PRINCIPLES.md section 9](../docs/FIRST-PRINCIPLES.md#9-planning-interview). The capability layers are in [section 4](../docs/FIRST-PRINCIPLES.md#4-capability-layers).

Ask one question at a time. The first question is: What do you want someone to be able to do?

The requester may answer, or say Not sure, Skip, Recommend, Pause, or Resume. A skip leaves the fact unknown. It is not evidence. Hold only the work that needs that fact.

Map the answer to the smallest chain:

| They need | Chain |
| --- | --- |
| A queue and published procedures, no model | `support-runbooks` |
| An analysis or a decision experiment, no served model | `decision-analysis` |
| A dataset, a pipeline, or a blessed table | No chain. Name the data partner and stop |
| Scores on a set, once a model is allowed | `batch-inference` |
| A score on arrival, after batch missed a measured deadline | `realtime-inference` |
| An explanation that cites a real score | `governed-explanations` |
| Live weight updates | `online-learning`, and only with the owner's promise |
| A comparison that consumers will see | `shadow-or-canary` only after `promotion-control` |

Recommend no model when a checklist, a report, or the data-engineering peer's published number would answer the decision. When the work is an analysis or a decision experiment, use `decision-analysis`. Do not start `batch-inference` for that work. Say that the recommendation is not a commitment.

When the chain includes `shared-platform`, bind that platform before the handoff review. The procedure is [platform binding](platform-binding.md). The helper is `python3 -m rollout.platform`. It writes nothing. A supplier name is not evidence. `support-runbooks` and `decision-analysis` do not take this step.

On pause, return the five-line status. The helper that prints the next question is `python3 -m rollout.deployment`. It writes nothing.
