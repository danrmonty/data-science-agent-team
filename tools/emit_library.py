#!/usr/bin/env python3
"""Write the vocabulary library from this file and tools/curriculum.py.

Re-run from the repository root after a term or a scope change:

    python3 tools/emit_library.py
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from curriculum import CURRICULUM, REDIRECTS, SUPPORT  # noqa: E402


DS_SOURCE = (
    "Source: the data-science term list. This entry records the industry word. "
    "It grants no seat, gate, or write."
)
OC_SOURCE = (
    "Source: the on-call term list for model operations. This entry records the industry word. "
    "It grants no seat, gate, or write."
)


def parse_catalog(text: str) -> dict[str, list[tuple[str, str]]]:
    facet = None
    out: dict[str, list[tuple[str, str]]] = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if "||" not in line:
            facet = line
            out.setdefault(facet, [])
            continue
        if facet is None:
            raise SystemExit(f"term before facet: {line}")
        term, sentence = line.split("||", 1)
        out[facet].append((term.strip(), sentence.strip()))
    return out


def yaml_quote(value: str) -> str:
    if value == "" or re.search(r"[:#{}[\],&*!|>%@`'\"]", value) or value.lower() in {
        "true", "false", "null", "yes", "no",
    }:
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return value


def meta_block(meta: dict, keys: list[str]) -> str:
    lines = []
    for key in keys:
        value = meta[key]
        if isinstance(value, str):
            lines.append(f"{key}: {yaml_quote(value)}")
            continue
        if not value:
            lines.append(f"{key}: []")
            continue
        lines.append(f"{key}:")
        for item in value:
            lines.append(f"  - {yaml_quote(item)}")
    return "\n".join(lines)


def in_force(note: dict) -> str:
    nots = "\n".join(f"- {item}" for item in note["nots"])
    source = note["source"].removeprefix("Source: ")
    body = f"""---
{meta_block(note, ["id", "label", "status", "aliases", "retired_aliases", "source_terms", "distinguishes"])}
---

# {note["label"]}

## Definition

{note["definition"]}

## Scope in this org

{note["scope"]}

## Not this term

{nots}

## Source

{source}
"""
    return body


def slug(term: str) -> str:
    text = term.lower().replace("’", "").replace("'", "")
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text[:72].strip("-")


def note(
    note_id: str,
    folder: str,
    label: str,
    definition: str,
    scope: str,
    nots: list[str],
    source: str,
    aliases: list[str] | None = None,
    source_terms: list[str] | None = None,
    distinguishes: list[str] | None = None,
    retired: list[str] | None = None,
) -> dict:
    return {
        "id": note_id,
        "folder": folder,
        "label": label,
        "status": "in-force",
        "aliases": aliases or [],
        "retired_aliases": retired or [],
        "source_terms": source_terms or [],
        "distinguishes": distinguishes or [],
        "definition": definition,
        "scope": scope,
        "nots": nots,
        "source": source,
    }


def seat(note_id: str, label: str, holds: str, refuses: str) -> dict:
    return note(
        note_id,
        "library/data-sci/in-force",
        label,
        f"The {label} is one of the five standing seats on the model team.",
        f"The {label} holds {holds} The {label} does not hold {refuses} "
        "A standing sixth seat is not allowed. Administration seats are not in this span. "
        "The seat is a duty. It is not evidence that a person or a tool can perform it.",
        [
            "A tool name does not create this seat.",
            "A recognized algorithm name does not create this seat.",
        ],
        "Source: section 13 of docs/FIRST-PRINCIPLES.md. The five-seat split is the peer of the data-engineering product star, retargeted to model work.",
        distinguishes=["standing-seat", "model-owner"],
    )


NOTES = [
    note(
        "blackboard",
        "library/in-force",
        "blackboard",
        "A blackboard is the shared record of decisions, status, and evidence. Seats write it and later seats read it.",
        "This store holds decision records, contract approvals, lineage pointers, promotion policy, incident memory, and fixture results. "
        "It does not hold evaluation definitions. Those live in the evaluation store. It does not hold datasets or weights. Those live in the artifact store. "
        "A blackboard record is not a model promotion and not a weight write. "
        "Do not call any one of these stores the single source of truth. Name the store.",
        ["The evaluation store.", "The artifact store.", "A model-registry alias, which is only a pointer."],
        "Source: the data-engineering peer's blackboard, kept as the decision record and pointed at the evaluation store and the artifact store.",
        retired=["single source of truth"],
        distinguishes=["evaluation-store", "artifact-store", "model-registry"],
    ),
    note(
        "star-topology",
        "library/in-force",
        "star topology",
        "A star topology has one center that the other seats report to. Two organizations mean two stars.",
        "The model Supervisor is the center of the model star. The administration supervisor is the center of the support star. "
        "Seats write the blackboard. They do not peer-message a change into the model registry or the artifact store. "
        "Speech between the stars is a handoff packet or a provision request between the two supervisors. "
        "The Intake Coordinator sits outside both stars and has no delivery tools.",
        ["A seat-to-seat message that moves work across teams.", "A third star for algorithms, MLOps, or research."],
        "Source: the data-engineering peer's two-star rule, with the product star retargeted to the model team.",
        aliases=["two stars"],
        distinguishes=["handoff-packet", "provision-request", "intake-coordinator"],
    ),
    note(
        "handoff-packet",
        "library/in-force",
        "handoff packet",
        "A handoff packet moves one classified ticket from administration to the model Supervisor. It asks for one decision. It grants nothing.",
        "The administration supervisor writes the packet. T1 does not. Workers do not. "
        "The packet names the ticket id, one class, the asker, the runbook ids tried, the record ids read, the check that failed, and the one decision requested. "
        "An incident attachment may omit record ids when the only check is that serving is halted. Any other class with an empty record-id list is returned once, then refused. "
        "The class is one of: prediction defect, feature-contract change, evaluation meaning, drift or skew, training or serving job, consumer commitment, cost quota, incident attachment. "
        "Accept the packet routes that class. It does not close the support ticket, except an incident attachment that already closed at T1. "
        "Return the packet once names one missing field. The next failure is refuse the packet. A refused packet is not sent again under a new name. "
        "Tier 3 on the support list is this packet. It is not a standing seat. The model Supervisor does not reply to the asker.",
        ["A shift handoff.", "A send-back, a rejection, or a non-prod authorization.", "Permission to call an endpoint."],
        "Source: the data-engineering peer's handoff packet. The class list is the model-team seam.",
        aliases=["accept the packet", "return the packet once", "refuse the packet", "Tier 3 (T3 / engineering / expert)"],
        distinguishes=["shift-handoff", "provision-request", "send-back"],
    ),
    note(
        "provision-request",
        "library/in-force",
        "provision request",
        "A provision request asks for one apply that a recorded decision already allows.",
        "The model Supervisor writes it. It asks for one identity apply or one empty workspace. When that apply finishes an open ticket, the request names the ticket id. "
        "It does not ask for a promotion, a threshold change, a retrain, a registry alias move, or a quota raise. "
        "Accept the packet is not the apply. The ticket worker applies under the fulfillment rule.",
        ["A handoff packet, which asks for a decision.", "A promotion onto the production alias."],
        "Source: the data-engineering peer's provision request, limited here to identity and an empty workspace.",
        distinguishes=["handoff-packet", "fulfillment", "human-gate"],
    ),
    note(
        "fulfillment",
        "library/in-force",
        "fulfillment",
        "Fulfillment is the recorded apply of one permitted runbook step, plus the record of that apply.",
        "Only the ticket worker applies, and only during the published runbook step. The worker has no model-write tools. "
        "The administration supervisor records the fulfillment. The record names the runbook id, the target id, and the time. A fulfillment without a runbook id is not recorded. "
        "The seat that approves a grant is not the seat that applies it. Two ticket workers never receive the same target. The owning tier voids that apply.",
        ["Accept the packet.", "A model promotion.", "A runbook proposal."],
        "Source: the data-engineering peer's fulfillment rule. The apply target here is endpoint or feature-set membership, or an empty workspace.",
        distinguishes=["runbook", "provision-request", "human-gate"],
    ),
    note(
        "intake-coordinator",
        "library/in-force",
        "Intake Coordinator",
        "The Intake Coordinator drafts plans and briefs for one outcome. It sits outside both delivery teams.",
        "One Coordinator owns continuity for each outcome and resumes from the latest plan. "
        "It cannot approve a change, grant access, promote a model, command an incident, answer a support ticket, or carry an instruction from one team to the other. "
        "It has no access to the blackboard, the artifact store, the ticket queue, or production tools. "
        "A brief proposes scope. It does not authorize work. A skipped interview answer is not evidence.",
        ["The model Supervisor.", "The administration supervisor.", "A license to start an agent package."],
        "Source: the data-engineering peer's Intake Coordinator, unchanged in duty and retargeted only in the examples it may name.",
        distinguishes=["star-topology", "human-gate"],
    ),
    note(
        "decision-record",
        "library/in-force",
        "decision record",
        "A decision record is the blackboard entry for one disposition: authorization, send-back, rejection, hold, or dissent.",
        "The model Supervisor writes it. The record is not an artifact write and not a registry update. "
        "A non-prod authorization, a send-back, a unit repair, and a rejection each have their own rules. This note only says where the disposition is stored.",
        ["The evaluation contract.", "The production alias."],
        "Source: the data-engineering peer's decision record, stored on this blackboard.",
        distinguishes=["blackboard", "non-prod-authorization", "send-back", "rejection"],
    ),
    note(
        "fixture",
        "library/in-force",
        "fixture",
        "A fixture is a recorded case used to test a rule. The result says whether the rule held.",
        "The fixture worker writes the result. The Supervisor does not rewrite a failure into a pass. "
        "A fixture is not a live agent evaluation and it does not authorize a release.",
        ["A production monitor.", "Permission to ignore a failed check."],
        "Source: the data-engineering peer's fixture rule.",
        distinguishes=["decision-record"],
    ),
    note(
        "fail-closed",
        "library/data-sci/in-force",
        "fail-closed",
        "If a check is missing, ambiguous, or failed, the privileged action is withheld.",
        "The privileged actions are: moving a model onto the production alias, serving a prediction while the serving record says current, granting endpoint or feature access, changing a promise, starting online learning that updates production weights, and fulfilling a ticket. "
        "A served model version stays the approved artifact, is marked stale or skewed, is withheld, or does not change. "
        "A prediction that uses an unapproved artifact while the alias says current is a break. A missing drift or skew check does not mean the model is healthy. "
        "Quarantine, a paused serving path, and a stamp that is not current are fail-closed acts. A quiet edit that makes a score look healthy is not.",
        ["Fail-open serving when the check did not pass.", "Treating a missing monitor as a pass."],
        "Source: Saltzer and Schroeder, “The Protection of Information in Computer Systems” (1975), fail-safe defaults. The privileged actions are this organization's.",
        aliases=["fail closed"],
        distinguishes=["serving-stamp", "human-gate", "prediction-quarantine"],
    ),
    note(
        "promise",
        "library/data-sci/in-force",
        "promise",
        "A promise is a commitment the model owner holds and only that owner changes.",
        "A promise is one of: the task and label definition, the evaluation contract, the training-serving contract, a consumer commitment, immutability of a served model version, or permission for online learning to change production weights. "
        "Changing the estimand changes the task. Changing the decision metric or the baseline changes the evaluation contract. Both are promise changes. "
        "A recommendation is not a promise. A coverage sheet is not a promise. A non-prod authorization does not change a promise. "
        "The Supervisor may authorize non-production work only while every current promise still stands.",
        ["A support metric.", "An algorithm's name.", "A registry alias by itself."],
        "Source: the data-engineering peer's promise rule. The contents of a promise are the model owner's, not a grain or a served number.",
        distinguishes=["promise-change", "human-gate", "evaluation-contract", "consumer-commitment"],
    ),
    note(
        "promise-change",
        "library/data-sci/in-force",
        "promise change",
        "A promise change is any edit to a promise. It goes to the model owner as one packet.",
        "A condition, a monitor note, or a non-prod authorization cannot change a promise. "
        "Two contradictory conditions are a promise change. The owner decides. Agents do not.",
        ["Threshold tuning on an already approved score cutoff.", "A shadow run that consumers do not see."],
        "Source: the data-engineering peer's promise-change rule, applied to model promises.",
        distinguishes=["promise", "human-gate", "non-prod-authorization"],
    ),
    note(
        "human-gate",
        "library/data-sci/in-force",
        "human gate",
        "A human gate is a decision the model owner keeps. An agent may prepare it. An agent may not take it.",
        "The owner keeps every promise change, promotion onto the production alias, a wider consumer commitment, a retrain or prediction backfill into a published surface, acceptance of a known training-serving skew, and any turn-on of online learning. "
        "A non-prod authorization does not satisfy a human gate. A skipped interview answer does not. A passing offline score does not, until the owner promotes.",
        ["The Reliability Engineer's halt, which stops promotion and does not replace the owner.", "T2 closing a ticket."],
        "Source: the data-engineering peer's human-gate rule. The gated acts are model promotion and model promises.",
        distinguishes=["promise", "release-worker", "model-owner"],
    ),
    note(
        "model-owner",
        "library/data-sci/in-force",
        "model owner",
        "The model owner is the human who holds trust for one model product.",
        "The owner holds the task and label, including the estimand, the evaluation contract, the training-serving contract, consumer commitments, service objectives, immutability of a served version, and every human gate. "
        "The owner does not fulfill tickets, apply identity, or command an incident. "
        "The owner has one agent report, the Supervisor. If one person is later to hold both the model-owner role and the administration-owner role, change this note first.",
        ["The administration owner.", "The Intake Coordinator.", "Whoever last trained a notebook."],
        "Source: the data-engineering peer's data product owner, retargeted. The retired label is data product owner.",
        aliases=["trust owner"],
        retired=["data product owner"],
        distinguishes=["human-gate", "promise", "administration-decision"],
    ),
    note(
        "model-product",
        "library/data-sci/in-force",
        "model product",
        "A model product is one published task: a versioned model, its contracts, its card, and its allowed consumers.",
        "An analysis, a decision experiment, a training-run log, a notebook, and a candidate that has not been promoted are not this product. "
        "The model team publishes a served model on a shared platform. The team does not rebuild the platform and does not build the data product it consumes. "
        "Shared storage and shared compute stay with the platform provider.",
        ["A single metric in a dashboard.", "The model registry as a whole."],
        "Source: the data-engineering peer's data product, with the published object changed from a served number to a served model version.",
        distinguishes=["model-registry", "evaluation-contract", "consumer-commitment"],
    ),
    note(
        "evaluation-store",
        "library/data-sci/in-force",
        "evaluation store",
        "The evaluation store holds governed definitions: the task, the metric, the threshold, the slices, and model-card text.",
        "It does not hold weights, datasets, or ticket status. A logged training metric is not a definition in this store unless the evaluation contract says so. "
        "The evaluation steward writes the definition the owner has approved. Other seats read it. "
        "Do not call this store the metric store.",
        ["The artifact store.", "The blackboard.", "A leaderboard that anyone can edit."],
        "Source: the data-engineering peer's metric store, narrowed to evaluation definitions and model-card text.",
        retired=["metric store"],
        distinguishes=["artifact-store", "blackboard", "evaluation-contract"],
    ),
    note(
        "artifact-store",
        "library/data-sci/in-force",
        "artifact store",
        "The artifact store holds bytes: datasets, feature snapshots, run logs, and weights.",
        "It does not hold approvals, ticket status, or the production decision. A file that exists here is not promoted. "
        "Production and non-production do not share one writable store. Secret values are handles, not raw credentials in the binding record.",
        ["The model registry's production alias.", "The evaluation store."],
        "Source: this specification. The store is the peer of the warehouse as a byte store, not as a medallion.",
        distinguishes=["model-registry", "evaluation-store", "blackboard"],
    ),
    note(
        "evaluation-contract",
        "library/data-sci/in-force",
        "evaluation contract",
        "The evaluation contract names how a candidate is judged before anyone treats it as the production model.",
        "It names the task, the label, the split, the decision metric, the baseline, the threshold, the slices, and whether calibration is required. "
        "The split names the unit and the time order of the decision. A time order that trains on the future is leakage. The train, validation, and test split is this contract's split. The holdout is used for the promotion decision. Repeated tuning on the holdout fails review. "
        "The evaluation worker computes the contracted metric on the contracted split. A different metric that looks better is not a substitute. "
        "The model owner changes the contract. A change is a promise change. Leakage, the baseline, and the estimand have their own notes.",
        ["A training loss chosen because it decreased.", "Accuracy used because it was easy to compute, when the contract names another metric.", "A higher score on a metric the decision does not use."],
        "Source: standard evaluation practice, bound here as a promise. The split and the holdout are the term-list bullets this note owns.",
        source_terms=["Train / validation / test split", "Holdout set"],
        distinguishes=["calibration", "fairness-check", "human-gate", "leakage", "baseline", "estimand"],
    ),
    note(
        "estimand",
        "library/data-sci/in-force",
        "estimand",
        "An estimand is the quantity a decision needs, named before any fit.",
        "It is the outcome being predicted, or the effect of an intervention compared with a named alternative. "
        "Causal inference means the estimand is that effect, not only an association. A treatment effect is the comparison. A model of the outcome is not the effect. "
        "Offering that model as the effect is a promise change, and the model is not eligible for promotion. "
        "The Architect names the estimand, the decision, the comparison, and the output kind: analysis, decision experiment, or served model. The model owner changes the estimand. "
        "An analysis and a decision experiment do not move the production alias.",
        ["A training-run log. That log is experiment tracking.", "The effect you hope for, written after a score looks good.", "A feature list."],
        "Source: the data-science term list. This note gives causal inference and treatment effects a duty. The estimand is fixed before the fit.",
        source_terms=["Causal inference", "Treatment effects"],
        distinguishes=["decision-experiment", "evaluation-contract", "baseline"],
    ),
    note(
        "leakage",
        "library/data-sci/in-force",
        "leakage",
        "Leakage is information in the inputs that the decision will not have when the score is used.",
        "Target leakage includes the label and any field that exists only after the outcome. "
        "Temporal leakage includes a random split of a time-ordered decision, and a feature computed with later rows. "
        "Entity leakage includes the same person, account, or other entity on both sides of the split when the decision is about a new entity. "
        "A candidate or a claim with any of these is a rejection. It does not go to the Release worker. "
        "The owner may change the task. The owner may not accept the leak and still promote. "
        "This is not training-serving skew. The owner can accept skew. The owner cannot accept leakage.",
        ["A feature that is known at decision time.", "Training-serving skew."],
        "Source: Kaufman, Rosset, Perlich, and Stitelman, “Leakage in Data Mining” (ACM TKDD 2012). This note makes target, temporal, and entity leakage a rejection.",
        source_terms=["Data leakage (target, temporal, entity)"],
        distinguishes=["evaluation-contract", "baseline", "training-serving-contract"],
    ),
    note(
        "baseline",
        "library/data-sci/in-force",
        "baseline",
        "A baseline is the method the decision uses now, scored with the same decision metric, split, and slices as the candidate.",
        "The evaluation contract names it. A contract with no baseline is a promise change. "
        "A run that does not report the named baseline is a send-back, and the next miss is a rejection. "
        "A run that does not beat the baseline on the decision metric is a rejection. A sibling run that beats it stays eligible. "
        "When the reason to ship is the difference from the baseline, the run states an interval or another uncertainty for that difference. A bare point difference is a send-back, and the next miss is a rejection.",
        ["The training loss.", "A score on a different split.", "A model that is not the current method, unless the contract names it."],
        "Source: this specification. The decision metric and the current method are part of the evaluation promise.",
        source_terms=["Baseline"],
        distinguishes=["evaluation-contract", "leakage", "decision-experiment"],
    ),
    note(
        "decision-experiment",
        "library/data-sci/in-force",
        "decision experiment",
        "A decision experiment is a comparison whose metric and stopping rule are fixed before the result is known.",
        "Power of a test is the probability the comparison would detect the effect the decision cares about. Name that power, or an equivalent sample size, before the result. "
        "A result whose metric or stopping rule was not fixed beforehand, or that was stopped because it looked good, is a rejection. "
        "Multiple metrics or multiple looks that were not in the pre-set rule do not become the result by picking the smallest p-value. "
        "The readout does not move the production alias and is not a release path. "
        "An A/B test of model versions that a consumer can see remains a release path. It still needs this rule, candidate review, and the owner's promotion. "
        "Experiment tracking is the log of training runs. It is not this comparison.",
        ["Experiment tracking.", "Statistical significance used in place of the effect and its uncertainty.", "A canary that has not named its metric and stopping rule."],
        "Source: the data-science term list. This note gives power a duty. A product experiment is not the release path's model A/B test.",
        aliases=["experiment readout"],
        source_terms=["Power of a test"],
        distinguishes=["experiment-tracking", "release-path", "estimand"],
    ),
    note(
        "calibration",
        "library/data-sci/in-force",
        "calibration",
        "Calibration means a predicted probability matches the observed frequency of the outcome.",
        "The evaluation contract says whether calibration is required and on which slice. "
        "A reliability diagram that nobody adopted is not a requirement. A required calibration check that is missing fails closed. "
        "The evaluation steward does not loosen the rule to let a candidate pass.",
        ["Threshold tuning, which moves a cutoff and does not by itself calibrate probabilities.", "A loss function."],
        "Source: the data-science term list. This note says when calibration is a gate.",
        source_terms=["Calibration"],
        distinguishes=["evaluation-contract", "threshold tuning"],
    ),
    note(
        "training-serving-contract",
        "library/data-sci/in-force",
        "training-serving contract",
        "The training-serving contract names the features a model sees and the code that computes them, for both training and serving.",
        "Feature store, in this organization, means this contract can be computed the same way at training time and at serving time. It does not mean a purchased product is installed. "
        "Training-serving skew is a failed check against this contract: the same example does not yield the same feature values, or the training score and the serving score disagree. "
        "A signature or feature-contract change that consumers will see is a promise change. The support phrase for that request is an alias of this note and a handoff, not a second contract. "
        "The Architect proposes which published features a served model uses. The model owner approves a consumer-visible change. The contract reviewer does not apply it. "
        "The features come from a published data product. The contract does not create that product, a pipeline, or a blessed table.",
        ["Two independent code paths that happen to share a name.", "Imputing a missing serving feature so the score still returns."],
        "Source: Google, Rules of Machine Learning, Rule 29 and Rule 32, which say to log serving features and to reuse training and serving code. Breck and others, “The ML Test Score,” test that training and serving are not skewed.",
        aliases=["Feature-contract or signature change request", "feature contract"],
        source_terms=["Feature store", "Training-serving skew"],
        distinguishes=["model-monitoring", "promise-change"],
    ),
    note(
        "model-registry",
        "library/data-sci/in-force",
        "model registry",
        "The model registry is the index of model versions and aliases. The production alias is a pointer.",
        "The alias moves only after a promotion decision on the blackboard. The registry row is not that decision and it is not the weights. "
        "The Release worker moves the alias after approval, and stops moving it during a halt. The evaluation steward sends the version announcement after the move. The Release worker does not send it. "
        "A version that is only logged in experiment tracking is not registered as production.",
        ["Experiment tracking.", "The artifact store.", "A notebook path."],
        "Source: the data-science term list. This note separates the index from the promotion decision.",
        source_terms=["Model registry"],
        distinguishes=["experiment-tracking", "release-worker", "human-gate"],
    ),
    note(
        "experiment-tracking",
        "library/data-sci/in-force",
        "experiment tracking",
        "Experiment tracking is the log of runs: parameters, code revision, inputs, and the metrics those runs computed.",
        "A logged metric is not the contracted score unless the evaluation worker computed it under the evaluation contract. "
        "The log does not promote a model and does not change a threshold. "
        "The platform holds the tracker. The model developer writes runs through the training worker.",
        ["The model registry.", "The evaluation store."],
        "Source: the data-science term list. This note says the log is not a decision.",
        source_terms=["Experiment tracking"],
        distinguishes=["model-registry", "evaluation-store", "training-worker"],
    ),
    note(
        "model-card",
        "library/data-sci/in-force",
        "model card",
        "A model card is the short report that travels with a model version and says what the model is for and how it was evaluated.",
        "A version on the production alias has a card. The card names intended use, out-of-scope use, the evaluation data, the contracted metrics, and any slice the consumer commitment promised. "
        "The evaluation steward publishes the card after promotion. The card does not replace the evaluation contract and it does not grant consumers. "
        "A missing card for a promoted version fails review.",
        ["A datasheet, which describes a dataset.", "Marketing copy.", "Permission to use the model outside the stated use."],
        "Source: Mitchell and others, “Model Cards for Model Reporting” (FAT* 2019), https://arxiv.org/abs/1810.03993. The card complements a datasheet and reports evaluation, intended use, and group slices.",
        source_terms=["Model cards"],
        distinguishes=["dataset-datasheet", "evaluation-contract", "consumer-commitment"],
    ),
    note(
        "dataset-datasheet",
        "library/data-sci/in-force",
        "datasheet",
        "A datasheet documents a dataset: why it exists, what it contains, how it was collected, and how it should be used.",
        "A served model consumes a datasheet that already exists for a published data product. The contract reviewer checks that the recommended use matches the decision. "
        "This team does not collect the data, write the grain, build the pipeline, or bless the table. No published data product means stop. That request goes to the data partner. "
        "The datasheet does not approve the model. A mismatch between the datasheet's recommended use and the consumer commitment is a promise change, not a quiet exception.",
        ["A model card.", "A feature list with no collection context."],
        "Source: Gebru and others, “Datasheets for Datasets” (2018), https://arxiv.org/abs/1803.09010. A datasheet documents motivation, composition, collection, and recommended uses.",
        aliases=["dataset datasheet"],
        source_terms=["Datasheets for datasets"],
        distinguishes=["model-card", "evaluation-contract"],
    ),
    note(
        "model-monitoring",
        "library/data-sci/in-force",
        "model monitoring",
        "Model monitoring watches a published model for data drift, concept drift, and training-serving skew.",
        "Data drift is a change in the inputs. Concept drift is a change in the relationship between inputs and the label. Skew is a training-serving contract failure. "
        "The drift worker raises the check. A missing monitor does not mean healthy. The Reliability Engineer decides disposition and commands an incident. "
        "Support may cite a drift breach. Support does not retune a threshold, clear the monitor, or declare the model healthy. "
        "The owner changes a threshold or the label definition. That change is a promise change.",
        ["A training loss curve.", "Alert noise with no contracted check."],
        "Source: the data-science term list, plus Breck and others, “The ML Test Score,” which requires monitoring of inputs, training, and serving, including training-serving skew.",
        aliases=["Drift breach"],
        source_terms=["Model monitoring", "Data drift", "Concept drift"],
        distinguishes=["training-serving-contract", "service-level", "prediction-quarantine"],
    ),
    note(
        "serving-stamp",
        "library/data-sci/in-force",
        "serving stamp",
        "A serving stamp says whether predictions from a surface may be treated as current.",
        "The stamp is current, stale, halted, or withheld. A missing stamp is not current. "
        "The serving worker writes it. Support may cite it and may not write it. "
        "A batch surface that is healthy stays current when only the real-time surface is late. "
        "Do not call this stamp a freshness stamp.",
        ["The production alias.", "A monitor dashboard with no writer."],
        "Source: the data-engineering peer's freshness stamp, retargeted to prediction serving. The retired label is freshness stamp.",
        aliases=["stamp"],
        retired=["freshness stamp"],
        distinguishes=["serving-worker", "fail-closed", "batch-inference"],
    ),
    note(
        "batch-inference",
        "library/data-sci/in-force",
        "batch inference",
        "Batch inference scores a set of examples from an already promoted model version.",
        "It is the default serving path. It writes predictions and the serving stamp. It does not write weights and it does not move the production alias. "
        "The examples must satisfy the training-serving contract. A batch that fails the contract is quarantined or withheld.",
        ["A training job.", "Real-time inference, which is a separate path."],
        "Source: the data-science term list. This note makes batch the default serving path.",
        source_terms=["Batch inference"],
        distinguishes=["realtime-inference", "training-worker", "serving-worker"],
    ),
    note(
        "realtime-inference",
        "library/data-sci/in-force",
        "real-time inference",
        "Real-time inference scores one request as it arrives, from an already promoted model version.",
        "It is not the default. Commission it only after a measured deadline shows that batch inference cannot meet that deadline. "
        "It uses the same production alias and the same training-serving contract as batch. It does not promote and it does not update weights. "
        "A lag on this path does not halt a healthy batch surface.",
        ["Online learning.", "A canary."],
        "Source: the data-science term list. The latency test is this organization's gate, in the same spirit as the peer's rule that streaming waits on a measured deadline.",
        aliases=["online inference"],
        source_terms=["Real-time inference"],
        distinguishes=["batch-inference", "online-learning", "release-path"],
    ),
    note(
        "online-learning",
        "library/data-sci/in-force",
        "online learning",
        "Online learning updates model weights from new examples while the model is being served.",
        "It is off unless the model owner has recorded that promise. A training job, a fine-tune, and a retrain are not online learning. "
        "Turning it on is a human gate. The default rollout chain does not include it. "
        "While it is off, production weights change only when the Release worker moves the alias to a new approved version.",
        ["Fine-tuning a candidate offline.", "A serving refresh of an already promoted version."],
        "Source: the data-science term list. This note keeps weight updates that consumers can see behind the model owner.",
        source_terms=["Online learning"],
        distinguishes=["training-worker", "release-worker", "human-gate"],
    ),
    note(
        "release-path",
        "library/data-sci/in-force",
        "release path",
        "A release path is how traffic meets a model version. It is not the approval.",
        "Shadow mode scores a candidate without affecting the consumer. A shadow of a candidate that consumers do not see may run under a non-prod authorization. "
        "A canary sends a limited share of live traffic. An A/B test compares versions on live traffic. Both require the model owner's promotion decision before any unapproved version affects a consumer. "
        "None of the three moves the production alias by itself. Do not call a promotion gold promotion.",
        ["The evaluation contract.", "A notebook demo."],
        "Source: the data-science term list. Breck and others, “The ML Test Score,” describe canarying a model as a release test, not as a substitute for the decision to release.",
        aliases=["shadow mode", "canary", "A/B test"],
        retired=["gold promotion"],
        source_terms=["A/B testing for models", "Canary deployments", "Shadow mode"],
        distinguishes=["human-gate", "model-registry", "non-prod-authorization"],
    ),
    note(
        "fairness-check",
        "library/data-sci/in-force",
        "fairness check",
        "A fairness check measures a promised comparison across groups. It does not declare the decision fair.",
        "Algorithmic bias, here, means a systematic error or a measured gap, not a suspicion without a slice. "
        "When a consumer commitment says a protected comparison applies, the evaluation contract names the metric and the slice. Demographic parity, equalized odds, and equal opportunity are different metrics. The contract picks one. It does not pass because another one would have passed. "
        "A missing promised slice fails closed. A mitigation technique is not a substitute for the check. The owner changes the promised comparison.",
        ["Disparate impact as a general word with no slice.", "A bias-mitigation library called during training with no contracted metric."],
        "Source: Hardt, Price, and Srebro, “Equality of Opportunity in Supervised Learning” (NeurIPS 2016), https://arxiv.org/abs/1610.02413. That paper defines demographic parity, equalized odds, and equal opportunity as different criteria.",
        source_terms=[
            "Algorithmic bias",
            "Fairness metrics (demographic parity, equalized odds, equal opportunity)",
        ],
        distinguishes=["evaluation-contract", "consumer-commitment"],
    ),
    note(
        "consumer-commitment",
        "library/data-sci/in-force",
        "consumer commitment",
        "A consumer commitment names who may call a model, which decision the score may support, and which slices were promised.",
        "The model owner records it. A wider caller set or a wider decision is a human gate. Accepting a handoff packet does not grant it. "
        "After the owner records the commitment, a provision request may ask for the identity apply and must name the open ticket id. "
        "The evaluation steward's version announcement tells declared consumers about a promotion. Support does not send that announcement.",
        ["An endpoint access request that already matches the commitment. That request stays on the support runbook.", "A status page."],
        "Source: the data-engineering peer's consumer commitment, retargeted from readers of a table to callers of a model.",
        aliases=["Consumer notification"],
        distinguishes=["provision-request", "fairness-check", "model-card"],
    ),
    note(
        "tool-permissioning",
        "library/data-sci/in-force",
        "tool permissioning",
        "Tool permissioning gives each worker only the tools its task needs. The seat that approves an action is not the seat that applies it.",
        "The prediction plane is read-only, with a cost limit and a row limit set in the environment record. "
        "Only the Release worker holds the production promotion tool, and only after promotion is approved. During a halt that worker stops promotion. "
        "Only the ticket worker applies an identity change, and only during the published runbook step. "
        "Credential scope for other workers stays unnamed until security decides it. Do not invent that scope. A binding record that names a raw secret fails validation.",
        ["A shared admin key on the evaluation steward.", "A prompt that grants a tool."],
        "Source: the data-engineering peer's least-privilege rule, with the promotion tool in place of the warehouse promotion tool.",
        distinguishes=["release-worker", "fulfillment", "prediction-plane"],
    ),
    note(
        "incident-commander",
        "library/data-sci/in-force",
        "incident commander",
        "The incident commander is the one seat that directs work during a declared model incident.",
        "The Reliability Engineer holds this seat. Workers take incident orders from that seat. The Supervisor's broadcast is status, not a second command. "
        "The halt order goes to the Release worker, which stops promotion. The serving worker stamps the affected surface halted or stale. "
        "Support attaches the ticket and answers the asker. Support does not take command, grant around a halt, or spend the error budget. "
        "A support severity rank does not order the halt.",
        ["The administration supervisor.", "The on-call rotation as a commander.", "A chat bridge."],
        "Source: the on-call term list names the role. This note assigns it to the Reliability Engineer, as the data-engineering peer assigns incident command.",
        aliases=["Incident commander"],
        distinguishes=["reliability-engineer", "support-tier", "service-level"],
    ),
    note(
        "service-level",
        "library/data-sci/in-force",
        "service level",
        "A service level is a measured indicator and a target the model owner sets on it.",
        "An SLI is the measurement. An SLO is the target. The error budget is the allowed miss against that target. "
        "A model SLO in this organization is availability, latency, drift, or calibration, and only when the owner sets it. Numbers live in the environment record, not in this note. "
        "The Reliability Engineer orders a halt when the budget policy says so. Support does not spend, widen, or restate the budget. "
        "The queue's acknowledgment target is not an SLO. The bare word SLA is retired. Write service level or consumer commitment, and pick the one that matches the act.",
        ["The acknowledgment target.", "A toil cap.", "A training loss."],
        "Source: the data-engineering peer's service-level note, with model measurements in place of freshness, volume, and completeness.",
        aliases=[
            "SLO / SLI",
            "Error budget",
            "Model SLO (availability, latency, drift, calibration)",
            "SLO",
            "SLI",
        ],
        retired=["SLA"],
        distinguishes=["acknowledgment-target", "model-monitoring", "human-gate"],
    ),
    note(
        "prediction-quarantine",
        "library/data-sci/in-force",
        "prediction quarantine",
        "Prediction quarantine holds a candidate or a batch of predictions so nobody treats them as current.",
        "The drift worker or the evaluation worker can place the hold when a contracted check fails. The Reliability Engineer decides disposition. "
        "Support may cite the reason. Support may not release the hold and may not delete the batch to make the stamp look current. "
        "A candidate hold is not a rejection and not a promotion.",
        ["Deleting the batch.", "Retraining inside the ticket."],
        "Source: the data-engineering peer's quarantine, applied to candidates and prediction batches rather than to warehouse rows.",
        aliases=["Candidate hold / prediction quarantine", "quarantine"],
        distinguishes=["remediation-worker", "fail-closed", "model-monitoring"],
    ),
    note(
        "remediation-worker",
        "library/data-sci/in-force",
        "remediation worker",
        "The remediation worker runs a published playbook. The playbook isolates or rolls back. It does not decide.",
        "Playbook steps may pause serving, move the alias back to the last approved version when the playbook allows that version, or quarantine a prediction batch. "
        "Auto-remediation is one of those steps with its checks already passed. It is not a new authority. "
        "A prediction backfill, and a retrain or prediction-backfill request, are proposals. A backfill into a published surface waits on the model owner. Support does not run it. "
        "The worker does not impute a passing score and does not change the evaluation contract.",
        ["A runbook, which is the support procedure.", "Online learning."],
        "Source: the data-engineering peer's remediation worker. Rollback of the model, rather than replay of a table, is the playbook's published-surface act.",
        aliases=[
            "Playbook",
            "Auto-remediation",
            "Prediction backfill",
            "Retrain or prediction-backfill request",
        ],
        distinguishes=["runbook", "human-gate", "prediction-quarantine"],
    ),
    note(
        "lineage",
        "library/data-sci/in-force",
        "lineage",
        "Lineage records which inputs and which code produced a run or a served batch.",
        "The training worker writes the run record when the run lands: dataset id, datasheet id, feature-contract id, code revision, and evaluation-contract id. "
        "The Reliability Engineer reads it and does not write it. Support cites it for downstream decision impact and does not repair it. "
        "A served batch with no lineage record fails review.",
        ["A verbal account of which notebook was used.", "Permission to backfill."],
        "Source: the data-engineering peer's lineage rule, with training inputs in place of table inputs.",
        aliases=["Downstream decision impact / training lineage"],
        distinguishes=["training-worker", "reliability-engineer"],
    ),
    note(
        "non-prod-authorization",
        "library/data-sci/in-force",
        "non-prod authorization",
        "A non-prod authorization lets the team build or score where no consumer can see the result, and only while every promise still stands.",
        "The Supervisor records it. It does not promote, does not widen a consumer commitment, and does not satisfy a human gate. "
        "A shadow that cannot affect consumers may run under this authorization. Live traffic may not. "
        "A playback break does not receive this authorization.",
        ["Promotion onto the production alias.", "A skipped interview answer."],
        "Source: the data-engineering peer's non-prod authorization.",
        distinguishes=["human-gate", "release-path", "decision-record"],
    ),
    note(
        "send-back",
        "library/data-sci/in-force",
        "send-back",
        "A send-back returns one proposal once, for one repairable gap. It authorizes nothing.",
        "The next failure of that same kind is a rejection. A missing record at timeout is a send-back. "
        "A promise change is not a send-back. It goes to the owner.",
        ["Refuse the packet.", "A rejection."],
        "Source: the data-engineering peer's send-back rule.",
        distinguishes=["rejection", "promise-change", "handoff-packet"],
    ),
    note(
        "rejection",
        "library/data-sci/in-force",
        "rejection",
        "A rejection discards a proposal. It authorizes nothing new.",
        "The Supervisor records it. The next attempt needs a new revision, not a renamed copy of the same proposal. "
        "A rejected candidate is not quarantined by this act and is not served.",
        ["Prediction quarantine.", "Refuse the packet, which ends one support packet."],
        "Source: the data-engineering peer's rejection rule.",
        distinguishes=["send-back", "prediction-quarantine"],
    ),
    note(
        "unit-of-work",
        "library/data-sci/in-force",
        "unit of work",
        "A unit of work is one training run or one served batch, owned by one worker.",
        "Two training workers do not share a run. Two serving workers do not write the same stamp. "
        "The model developer reviews the run against the decision record before the Release worker can take it.",
        ["A shared notebook edited by two seats.", "A pipeline DAG as an excuse to skip the contract."],
        "Source: the data-engineering peer's unit of work, changed from one table to one run or one served batch.",
        distinguishes=["training-worker", "serving-worker", "release-worker"],
    ),
    note(
        "prediction-plane",
        "library/data-sci/in-force",
        "prediction plane",
        "The prediction plane states a score from a promoted version and the evaluation contract. It does not decide.",
        "It is read-only. It sees the production alias, the card, and the released contract. It does not open a ticket, write a handoff packet, or move the alias. "
        "A dispute about a score is a new support ticket. The plane does not argue the ticket. "
        "If more than one contracted target fits, it withholds the score and says so.",
        ["The training worker.", "An explainer that invents a number the plane did not return."],
        "Source: the data-engineering peer's query plane, retargeted from a governed number to a governed score.",
        aliases=["scoring plane"],
        distinguishes=["answer-shape", "tool-permissioning", "serving-stamp"],
    ),
    note(
        "answer-shape",
        "library/data-sci/in-force",
        "answer shape",
        "An answer shape is the required form of a score reply.",
        "A reply names the model version, the evaluation-contract id, and the time of the score. It includes the line “Scored as of” that time. "
        "When the serving stamp is not current, the reply withholds the score. It does not substitute an older score without saying the stamp is not current, and it does not invent a value. "
        "Support states no score. Support cites the record.",
        ["A prose explanation that replaces the score.", "A metric guessed from the glossary."],
        "Source: the data-engineering peer's answer shape, with a model version in place of a metric value.",
        distinguishes=["prediction-plane", "serving-stamp"],
    ),
    note(
        "standing-seat",
        "library/data-sci/in-force",
        "standing seat",
        "A standing seat is a durable role on the model team. A worker is spawned for a task and then released.",
        "The Supervisor's span is five standing seats: Architect, model developer, Platform Engineer, evaluation steward, and Reliability Engineer. "
        "During a design debate, one model critic is the only temporary report added to that span. A standing sixth seat is not allowed. "
        "Administration seats are not in this span. The on-call rotation does not add a seat.",
        ["A research seat created because a term list named an algorithm.", "Tier 3 as a standing seat."],
        "Source: the data-engineering peer's five-seat span. The seats are retargeted in the architect, model-developer, platform-engineer, evaluation-steward, and reliability-engineer notes.",
        distinguishes=["model-critic", "support-tier"],
    ),
    seat(
        "architect",
        "architect",
        "the estimand, the decision, the baseline, and the output kind (analysis, decision experiment, or served model), plus which published features a served model uses and the proposed serving contract. ",
        "promotion, registry apply, incident command, a dataset build, a feature pipeline, or a blessed table. ",
    ),
    seat(
        "model-developer",
        "model developer",
        "training runs, the evaluation implementation, and first-pass review of a candidate, including leakage, the baseline, and the decision metric. ",
        "changes to the evaluation contract, the promotion tool, or incident command. ",
    ),
    seat(
        "platform-engineer",
        "platform engineer",
        "job placement on the existing platform, the supplier name in the environment record, registry mechanics, cost limits, and the training and serving runtimes. A supplier name is not evidence. ",
        "incident command, the promotion decision, identity apply, a data pipeline, or a blessed dataset. Shared storage and shared compute stay with the platform provider. ",
    ),
    seat(
        "evaluation-steward",
        "evaluation steward",
        "the evaluation store, the model card, and the spawn of the prediction plane and the serving worker. The steward sends the version announcement after promotion. ",
        "the promotion tool, a halt of promotion, or a threshold change the owner has not made. ",
    ),
    seat(
        "reliability-engineer",
        "reliability engineer",
        "monitors, drift disposition, the error-budget halt, and incident command. ",
        "lineage writes, the promotion tool, or the evaluation contract. ",
    ),
    note(
        "model-critic",
        "library/data-sci/in-force",
        "model critic",
        "The model critic offers one alternative design during a debate and then leaves.",
        "The alternative differs in the objective, the split, or the serving mode. The critic has no write tools and does not see production credentials. "
        "The Supervisor spawns one critic. A second critic is not spawned. The critic is not a standing seat.",
        ["A second model trained in production.", "A voter on the promotion decision."],
        "Source: the data-engineering peer's model critic. Here the alternative is an objective, a split, or a serving mode, not a second warehouse grain.",
        distinguishes=["standing-seat", "send-back"],
    ),
    note(
        "training-worker",
        "library/data-sci/in-force",
        "training worker",
        "The training worker executes one run and writes that run's lineage when the run lands.",
        "The model developer spawns it. It does not change the task, the label, the split, or the threshold. "
        "It does not move the production alias. Two training workers do not share a run.",
        ["The Release worker.", "Online learning."],
        "Source: this specification. The worker is the peer of the transform worker, with a run in place of a table.",
        distinguishes=["unit-of-work", "lineage", "release-worker"],
    ),
    note(
        "release-worker",
        "library/data-sci/in-force",
        "release worker",
        "The Release worker is the only worker that may move the production alias, and only after the owner approves promotion.",
        "During a halt, this worker stops promotion. A schema or signature approval during a halt does not move the alias and does not send the version announcement. "
        "The worker does not send the version announcement and does not apply identity changes. "
        "The Platform Engineer supervises the worker. The worker does not decide the promotion.",
        ["The evaluation steward.", "The ticket worker."],
        "Source: the data-engineering peer's release worker, with the production alias in place of gold promotion.",
        distinguishes=["human-gate", "model-registry", "tool-permissioning"],
    ),
    note(
        "serving-worker",
        "library/data-sci/in-force",
        "serving worker",
        "The serving worker refreshes predictions for one already promoted version and writes the serving stamp.",
        "The evaluation steward spawns it. It does not promote, does not edit weights, and does not halt promotion. "
        "It does not stamp a healthy batch surface as stale only because the real-time surface is late.",
        ["The training worker.", "The Release worker."],
        "Source: the data-engineering peer's serving worker, with a serving stamp in place of a freshness stamp.",
        distinguishes=["serving-stamp", "batch-inference", "realtime-inference"],
    ),
    note(
        "on-call-rotation",
        "library/support/in-force",
        "on-call rotation",
        "The on-call rotation names who answers during a shift.",
        "The administration owner sets the rotation. Primary on-call is that shift's T1. Secondary on-call is that shift's T2. "
        "The rotation does not add a seat, does not grant a tool, and does not take incident command. "
        "A scheduling product does not own the rotation.",
        ["Incident command.", "A standing third support seat."],
        "Source: Beyer, Jones, Petoff, and Murphy, Site Reliability Engineering, “Being On-Call” (2016), https://sre.google/sre-book/being-on-call/. That chapter treats on-call as a staffed duty with a rotation, a page, and an acknowledgement, not as a second command structure.",
        aliases=["Primary on-call", "Secondary on-call"],
        source_terms=["On-call rotation", "Primary on-call", "Secondary on-call"],
        distinguishes=["support-tier", "incident-commander"],
    ),
    note(
        "acknowledgment-target",
        "library/support/in-force",
        "acknowledgment target",
        "The acknowledgment target is the queue clock for the first response.",
        "It is not a model SLO and it is not a consumer commitment. Do not write it as an SLA. "
        "The administration owner changes it. That change is an administration decision. "
        "Do not loosen the target to improve a support metric.",
        ["An error budget.", "A model latency target."],
        "Source: the data-engineering peer's acknowledgment target. The source-list wording is Acknowledgment SLA. Lookup of that wording opens this note.",
        aliases=["queue clock"],
        source_terms=["Acknowledgment SLA"],
        distinguishes=["service-level", "administration-decision"],
    ),
    note(
        "escalation-path",
        "library/support/in-force",
        "escalation path",
        "The escalation path is how a ticket moves when the current tier cannot close it.",
        "Severity levels order this queue. SEV1 is the highest rank. The rank does not order a halt, does not spend an error budget, and does not skip a runbook. "
        "An escalation policy is this path. It does not create Tier 3 as a seat. The step past T2 is a handoff packet.",
        ["Incident command.", "A promise change."],
        "Source: the on-call term list. This note is the only definition of the queue rank.",
        aliases=["Severity levels (SEV1, SEV2, SEV3, SEV4)", "Escalation policy"],
        source_terms=["Escalation path", "Escalation policy"],
        distinguishes=["handoff-packet", "incident-commander"],
    ),
    note(
        "support-tier",
        "library/support/in-force",
        "support tier",
        "A support tier is T1 or T2. There is no standing third tier.",
        "T1 executes a published runbook when every check passes, splits a mixed ticket, and replies to the asker. A failed check goes to T2 once. T1 does not write a handoff packet. "
        "T2 cites a record id for every claim, runs a published runbook whose checks pass, or prepares facts for a handoff packet. T2 does not state a model score and does not approve a new runbook during the ticket. "
        "The administration supervisor assigns the tier. The supervisor is not a third tier.",
        ["Tier 3 as a seat. Tier 3 is a handoff packet.", "The Reliability Engineer."],
        "Source: the data-engineering peer's two-tier support span.",
        aliases=["T1", "T2"],
        source_terms=[
            "Tier 1 (T1 / frontline / help desk / service desk)",
            "Tier 2 (T2 / technical support)",
        ],
        distinguishes=["handoff-packet", "runbook", "on-call-rotation"],
    ),
    note(
        "runbook",
        "library/support/in-force",
        "runbook",
        "A runbook is a versioned procedure for a known request or a known question. It has inputs, checks, and a closed list of steps.",
        "The required runbooks are endpoint membership, empty workspace, leaver, mover, group hygiene, incident attachment, and research reply. "
        "The administration owner owns the set. A review that adds a step, an apply, or a readable source is an administration decision. T1 and T2 do not add a step during a ticket. "
        "A failed check stops that runbook. The research reply for a score dispute cites the evaluation record and states no score. "
        "A runbook does not promote a model, change a threshold, drain quarantine, or retrain.",
        ["A playbook, which is the remediation worker's procedure.", "An unbuilt proposal."],
        "Source: the data-engineering peer's runbook, with endpoint membership in place of warehouse membership.",
        source_terms=["Runbook", "Runbook ownership and review"],
        distinguishes=["remediation-worker", "unbuilt-runbook", "fulfillment"],
    ),
    note(
        "queue-class",
        "library/support/in-force",
        "queue class",
        "A queue class says what kind of ask a ticket is before anyone fulfills it.",
        "A service request asks for something the runbooks already allow. An incident is an unplanned interruption or loss of quality a consumer can feel. A model incident is that interruption for a published model or its predictions. "
        "The class picks the path. It does not start incident command by itself and it does not grant access. "
        "T1 splits a mixed ticket into one record per ask before any fulfillment.",
        ["A handoff class, which is chosen when the ticket leaves this queue.", "A severity rank."],
        "Source: the on-call term list. Model incident replaces the peer's data incident.",
        aliases=["service request", "incident"],
        source_terms=["Service request vs incident", "Incident", "Model incident"],
        distinguishes=["handoff-packet", "incident-commander", "escalation-path"],
    ),
    note(
        "shift-handoff",
        "library/support/in-force",
        "shift handoff",
        "A shift handoff records queue status for the next T1.",
        "It does not escalate, does not grant, and does not move work to the model team. "
        "The bare word handoff, on the support list, is this record. A handoff packet is a different label.",
        ["A handoff packet.", "Incident command."],
        "Source: the data-engineering peer's shift handoff.",
        aliases=["Handoff"],
        distinguishes=["handoff-packet"],
    ),
    note(
        "administration-decision",
        "library/support/in-force",
        "administration decision",
        "An administration decision is one decision the administration owner makes. Agents do not take it.",
        "The list is: a break-glass extension past the written time box, a workspace-only mismatch, a new runbook or a change that adds a step, an apply, or a readable source, a change to the acknowledgment target, and a ticket both supervisors have refused. "
        "A break-glass grant inside its written time box is a fulfillment, not this decision. "
        "The owner does not take evaluation meaning, promotion, training-serving changes, model SLOs, or incident command.",
        ["A model promise.", "A promotion."],
        "Source: the data-engineering peer's administration-decision list, with workspace in place of a data-space exception.",
        distinguishes=["human-gate", "runbook", "model-owner"],
    ),
    note(
        "unbuilt-runbook",
        "library/support/in-force",
        "unbuilt runbook",
        "An unbuilt runbook is a proposal for a situation no published runbook covers.",
        "T2 may draft it. The draft does not fulfill the ticket and does not add a step. "
        "The administration owner decides. Until that decision, the administration supervisor writes a handoff packet if the ask is a product class, or tells the asker no published path exists.",
        ["An invented step on the current ticket.", "A playbook."],
        "Source: the data-engineering peer's rule that an uncovered ticket does not invent a step.",
        distinguishes=["runbook", "administration-decision", "propose-runbook"],
    ),
]


DS_FACETS = {
    "foundations": "Mathematics an agent may need to read. These entries grant no duty.",
    "supervised": "Supervised-learning names. These entries grant no duty.",
    "unsupervised": "Unsupervised-learning names. These entries grant no duty.",
    "evaluation": "Evaluation names that are not the evaluation contract. The contract note wins where it speaks.",
    "features": "Feature-construction names. The training-serving contract wins where it speaks.",
    "ensembles": "Ensemble names. These entries grant no duty.",
    "deep-learning": "Network names. Variational autoencoders, GANs, and diffusion models are owned here, including the second listing under generative models.",
    "nlp": "Language names. These entries grant no duty.",
    "vision": "Vision names. These entries grant no duty.",
    "reinforcement": "Reinforcement-learning names. These entries do not create an agent seat.",
    "generative": "Generative names that are not already owned under deep learning.",
    "interpretability": "Explanation methods. An explanation does not replace a contracted score.",
    "fairness": "Fairness words that are not the fairness check. The fairness-check note wins where it speaks.",
    "advanced": "Specialized methods. These entries grant no duty.",
}

OC_FACETS = {
    "on-call": "Paging and load. The on-call rotation note wins for the rotation itself.",
    "tiers": "Tier words that are not T1 or T2.",
    "incident": "Incident words. Command stays with the incident commander.",
    "reliability": "Reliability words that do not define the SLO, the playbook, or quarantine.",
    "model-ops": "Model tickets. They do not retune a model.",
    "practice": "Practice words. They do not add a step to a runbook.",
    "tools": "Product names. A product name does not select a vendor and does not create a seat.",
}


def bullets(name: str) -> list[str]:
    text = (ROOT / "terms" / f"term-list-{name}.md").read_text()
    return [item.strip() for item in re.findall(r"^- (.+)$", text, re.M)]


def recognized_file(intro: str, entries: list[tuple[str, str, str | None]], source: str, ids: set[str]) -> str:
    parts = [intro, ""]
    for term, sentence, redirect in entries:
        base = slug(term)
        entry_id = base
        prefix = "oc" if source == OC_SOURCE else "ds"
        if entry_id in ids:
            entry_id = f"{prefix}-{base}"
        n = 2
        while entry_id in ids:
            entry_id = f"{prefix}-{base}-{n}"
            n += 1
        ids.add(entry_id)
        lines = [f"## {term}", "", f"id: {entry_id}", "status: recognized"]
        if redirect:
            lines.append(f"redirect: {redirect}")
        lines.append("source_terms:")
        lines.append(f"  - {yaml_quote(term)}")
        lines.append("")
        if redirect:
            lines.append(
                f"This bullet keeps the term list covered. It does not define the term. The only definition is `{redirect}`."
            )
        else:
            lines.append(sentence)
        lines.append("")
        lines.append(source)
        lines.append("")
        parts.append("\n".join(lines))
    return "\n".join(parts).rstrip() + "\n"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def emit_notes(notes: list[dict]) -> dict[str, str]:
    ids = {}
    files = {}
    for item in notes:
        if item["id"] in ids:
            raise SystemExit(f"duplicate id {item['id']}")
        ids[item["id"]] = item
        path = f"{item['folder']}/{item['id']}.md"
        files[path] = in_force(item)
    return files


def coverage_guard(notes: list[dict], curriculum: dict, support: dict) -> None:
    ds = set(bullets("data-science"))
    oc = set(bullets("on-call-support"))
    owned = {term for item in notes for term in item["source_terms"]}
    taught = {term for pairs in curriculum.values() for term, _ in pairs}
    supported = {term for pairs in support.values() for term, _ in pairs}
    redirected = set(REDIRECTS)
    missing_ds = sorted(ds - owned - taught)
    extra_ds = sorted(taught - ds)
    overlap = sorted(owned & taught)
    missing_oc = sorted(oc - owned - supported - redirected)
    extra_oc = sorted((supported | redirected) - oc)
    problems = []
    if missing_ds:
        problems.append("DS missing: " + "; ".join(missing_ds))
    if extra_ds:
        problems.append("DS extra: " + "; ".join(extra_ds))
    if overlap:
        problems.append("DS overlap: " + "; ".join(overlap))
    if missing_oc:
        problems.append("OC missing: " + "; ".join(missing_oc))
    if extra_oc:
        problems.append("OC extra: " + "; ".join(extra_oc))
    if problems:
        raise SystemExit("\n".join(problems))


def emit_recognized(notes: list[dict]) -> dict[str, str]:
    ids = {item["id"] for item in notes}
    files = {}
    curriculum = parse_catalog(CURRICULUM)
    support = parse_catalog(SUPPORT)
    coverage_guard(notes, curriculum, support)
    for facet, intro in DS_FACETS.items():
        entries = [(term, sentence, None) for term, sentence in curriculum[facet]]
        path = f"library/data-sci/recognized/{facet}.md"
        files[path] = recognized_file(
            f"# {facet}\n\nRecognized terms. {intro}",
            entries,
            DS_SOURCE,
            ids,
        )
    for facet, intro in OC_FACETS.items():
        entries = [(term, sentence, None) for term, sentence in support[facet]]
        path = f"library/support/recognized/{facet}.md"
        files[path] = recognized_file(
            f"# {facet}\n\nRecognized support terms. {intro}",
            entries,
            OC_SOURCE,
            ids,
        )
    by_dest: dict[str, list[str]] = {}
    for term, dest in REDIRECTS.items():
        by_dest.setdefault(dest, []).append(term)
    # Redirects live with the support recognized file of the nearest topic.
    redirect_home = {
        "shift-handoff": "on-call",
        "remediation-worker": "reliability",
        "handoff-packet": "tiers",
        "escalation-path": "incident",
        "incident-commander": "incident",
        "service-level": "reliability",
        "prediction-quarantine": "reliability",
        "lineage": "model-ops",
        "model-monitoring": "model-ops",
        "training-serving-contract": "model-ops",
        "consumer-commitment": "model-ops",
    }
    grouped: dict[str, list[tuple[str, str, str]]] = {facet: [] for facet in OC_FACETS}
    for term, dest in REDIRECTS.items():
        if dest not in ids:
            raise SystemExit(f"redirect target missing: {dest}")
        grouped[redirect_home[dest]].append((term, "", dest))
    for facet, entries in grouped.items():
        if not entries:
            continue
        path = f"library/support/recognized/{facet}.md"
        extra = recognized_file("", entries, OC_SOURCE, ids)
        files[path] = files[path].rstrip() + "\n\n" + extra
    return files


PROSE = {
    "library/README.md": """# Vocabulary library

The [model registry index](registry.md) lists [model](data-sci/) terms and [shared](in-force/) terms. The [support registry](support/registry.md) lists [support](support/) terms. Resolve a label before a plan, a record, a prompt, or a tool call.

## Two statuses

**In force.** A term a build uses as a duty, a gate, a write, or a banned synonym. Model files are `library/data-sci/in-force/<id>.md`. Support files are `library/support/in-force/<id>.md`. Shared notes use `library/in-force/<id>.md`. The scope note is the local meaning.

**Recognized.** A term from a term list that an agent may need to read. A recognized term does not create a seat, a gate, or a write. Model entries live in `library/data-sci/recognized/`. Support entries live in `library/support/recognized/`.

## Precedence

1. The in-force scope note is the local meaning. The industry sentence applies only where that note is silent.
2. The [intake build](../builds/intake.md), [model build](../builds/product.md), and [administration build](../builds/administration.md) assign duties. A recognized term does not assign a seat. A skill does not assign a seat.
3. If a build or a skill conflicts with a scope note, stop the affected action. Delivery teams record the conflict on the blackboard. Intake flags it for the responsible owner.
4. Retired labels are in [retired-labels.md](retired-labels.md). Resolved support names are in [support/conflicts.md](support/conflicts.md).

## What this library does not do

The library does not install a feature store, a registry product, or a serving stack. It does not add a seat because a word appears on a source list.

## Validate

From the repository root, after [setup](../README.md#run-the-checks):

```bash
python3 library/check_coverage.py
```

Exit 0 means every source bullet has one owner, every id is unique, and every registry row opens the right file.
""",
    "library/data-sci/README.md": """# Model vocabulary

In-force notes in this folder are duties, gates, and writes for the model team. Recognized notes are the rest of the data-science term list. A recognized note grants no seat.

Shared notes that both teams use live in [../in-force/](../in-force/).
""",
    "library/support/README.md": """# Support vocabulary

In-force notes in this folder are the on-call and ticket duties. Recognized notes are the rest of the on-call term list.

The administration owner corrects this folder. The model owner does not.
""",
    "library/retired-labels.md": """# Retired labels

Do not write these labels in a prompt, a blackboard record, a contract, or a tool argument. Use the preferred label.

| Retired label | Preferred label | Id |
| --- | --- | --- |
| single source of truth | blackboard | `blackboard` |
| data product owner | model owner | `model-owner` |
| metric store | evaluation store | `evaluation-store` |
| freshness stamp | serving stamp | `serving-stamp` |
| gold promotion | release path | `release-path` |
| SLA | service level | `service-level` |
""",
    "library/support/conflicts.md": """# Name collisions

Each name below has one definition. Lookup opens that file. The other file may keep a term-list bullet and does not define the term.

## Resolved

**Handoff.** One definition, in `library/support/in-force/shift-handoff.md`. A handoff packet is a different label, in `library/in-force/handoff-packet.md`.

**Incident commander.** One definition, in `library/data-sci/in-force/incident-commander.md`. The Reliability Engineer holds it. The support bullet does not create a second commander.

**Playbook.** One definition, in `library/data-sci/in-force/remediation-worker.md`. A runbook is the support procedure. A playbook does not fulfill a ticket.

**Runbook.** One definition, in `library/support/in-force/runbook.md`.

**SLO / SLI, error budget, and model SLO.** One definition, in `library/data-sci/in-force/service-level.md`. Support does not spend the budget. The queue clock is the acknowledgment target.

**Acknowledgment SLA.** One definition, in `library/support/in-force/acknowledgment-target.md`. The bare word SLA is retired.

**Tier 3.** One definition, as the handoff packet in `library/in-force/handoff-packet.md`. It is not a standing seat.

**Drift breach.** One definition, in `library/data-sci/in-force/model-monitoring.md`. Support cites it and does not clear it.

**Candidate hold / prediction quarantine.** One definition, in `library/data-sci/in-force/prediction-quarantine.md`. Support cites the reason and does not release the hold.

## Label collisions

| Label | First file | Second file |
| --- | --- | --- |
""",
}


def write_registries() -> None:
    spec = importlib.util.spec_from_file_location("cov", ROOT / "library" / "check_coverage.py")
    cov = importlib.util.module_from_spec(spec)
    sys.modules["cov"] = cov
    spec.loader.exec_module(cov)
    errors: list[str] = []
    product = cov.vocabulary([cov.LIB, cov.LIB / "data-sci"], errors)
    support = cov.vocabulary([cov.LIB / "support"], errors)
    by_id = {}
    for entry in product + support:
        if entry.id in by_id:
            errors.append(f"DUP_ID {entry.id}")
        by_id[entry.id] = entry
    retired = cov.retired_labels(by_id, errors)
    product_expected = cov.expected_rows(product, by_id, errors, retired)
    support_expected = cov.expected_rows(support, by_id, errors, set())
    if errors:
        raise SystemExit("registry inputs invalid:\n" + "\n".join(errors))

    def table(title: str, rows: dict) -> str:
        lines = [f"# {title}", "", "| Label | Status | File |", "| --- | --- | --- |"]
        for label in sorted(rows, key=str.casefold):
            target = rows[label]
            lines.append(f"| {label} | {target.status} | `{target.ref}` |")
        return "\n".join(lines) + "\n"

    write(ROOT / "library" / "registry.md", table("Model and shared vocabulary", product_expected))
    write(ROOT / "library" / "support" / "registry.md", table("Support vocabulary", support_expected))


def main() -> int:
    files = emit_notes(NOTES)
    files.update(emit_recognized(NOTES))
    files.update(PROSE)
    for rel, text in files.items():
        write(ROOT / rel, text)
    write_registries()
    print(f"wrote {len(files)} files plus two registries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
