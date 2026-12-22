#!/usr/bin/env python3
"""Validate one environment binding. A passing example is not production configuration."""

from __future__ import annotations

import copy
import hashlib
import json
import re
import sys
import threading
import time


SECRET = re.compile(r"(password\s*=|AKIA[0-9A-Z]{8,}|BEGIN PRIVATE|sk-[A-Za-z0-9]{8,})", re.I)

EXAMPLE = {
    "environment_id": "example-prod",
    "model_owner": "model-owner-1",
    "administration_owner": "admin-owner-1",
    "platform_supplier": "example-platform",
    "prod_artifact_store": "secret://artifact/prod",
    "nonprod_artifact_store": "secret://artifact/nonprod",
    "experiment_tracker": "secret://tracker/example",
    "model_registry": "secret://registry/example",
    "evaluation_store": "secret://evaluation/example",
    "scoring_path": "secret://scoring/example",
    "promotion_tool_holders": ["release-worker"],
    "online_learning": "off",
    "online_learning_promise": "FILL",
    "prediction_plane": "read-only",
}

# The trusted control plane supplies these fields, not the model or input text.
TOOL_POLICY = {
    "intake-coordinator": {"brief:draft"},
    "training-worker": {"run:append", "lineage:append"},
    "release-worker": {"production-alias:move"},
    "ticket-worker": {"membership:apply"},
}
CALL = {
    "call_id": "call-1",
    "seat": "release-worker",
    "tool": "production-alias:move",
    "environment_id": EXAMPLE["environment_id"],
    "template_digest": "sha256:reviewed-template",
    "model_version": "version-7",
    "artifact_digest": "sha256:reviewed-artifact",
    "alias": "production",
}
APPROVAL = {
    "approval_id": "approval-1",
    "call_id": CALL["call_id"],
    "owner": EXAMPLE["model_owner"],
    "channel": "deployment-control-plane",
    "environment_id": CALL["environment_id"],
    "template_digest": CALL["template_digest"],
    "model_version": CALL["model_version"],
    "artifact_digest": CALL["artifact_digest"],
    "seat": CALL["seat"],
    "tool": CALL["tool"],
    "arguments_digest": "sha256:" + hashlib.sha256(
        json.dumps(CALL, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest(),
    "expires_at": time.time() + 300,
}

CONTROL = {
    "environment_id": EXAMPLE["environment_id"],
    "template_digest": CALL["template_digest"],
    "model_owner": EXAMPLE["model_owner"],
    "administration_owner": EXAMPLE["administration_owner"],
    "authenticated_identity": "worker-release-1",
    "halted": False,
    "revoked_identities": set(),
    "identity": {CALL["seat"]: "worker-release-1"},
    "task": {"worker-release-1": "release-1"},
    "source_ids": {"worker-release-1": {"model-card-1"}},
    "recipient": {"worker-release-1": "deployment-control-plane"},
    "ticket": {"ticket-worker-1": "ticket-1"},
}


def _text(value) -> bool:
    return isinstance(value, str) and bool(value)


def authorize(
    call: dict,
    approval: dict,
    used_approvals: set[str],
    control: dict | None = None,
    now: float | None = None,
) -> list[str]:
    """Validate a call against trusted control state without consuming it."""
    control = CONTROL if control is None else control
    if not isinstance(call, dict):
        return ["SHAPE call"]
    if not isinstance(approval, dict):
        return ["SHAPE approval"]
    if not isinstance(control, dict) or not isinstance(used_approvals, set):
        return ["SHAPE control"]
    errors = []
    seat, tool = call.get("seat"), call.get("tool")
    if not _text(seat) or not _text(tool):
        errors.append("TOOL_CAPABILITY")
    elif tool not in TOOL_POLICY.get(seat, set()):
        errors.append("TOOL_CAPABILITY")
    if not _text(call.get("call_id")) or call.get("call_id") != approval.get("call_id"):
        errors.append("APPROVAL_CALL")
    if approval.get("channel") != "deployment-control-plane":
        errors.append("APPROVAL_CHANNEL")
    expected_owner = control.get("administration_owner") if tool == "membership:apply" else control.get("model_owner")
    if approval.get("owner") != expected_owner:
        errors.append("APPROVAL_OWNER")
    if approval.get("seat") != seat or approval.get("tool") != tool:
        errors.append("APPROVAL_OPERATION")
    identity = control.get("identity", {}).get(seat) if _text(seat) and isinstance(control.get("identity"), dict) else None
    if not _text(identity) or identity != control.get("authenticated_identity"):
        errors.append("IDENTITY")
    if identity in control.get("revoked_identities", set()):
        errors.append("IDENTITY_REVOKED")
    if not _text(control.get("task", {}).get(identity)):
        errors.append("TASK")
    for field in ("environment_id", "template_digest"):
        if not _text(call.get(field)) or call.get(field) != control.get(field):
            errors.append(f"CONTROL_BINDING {field}")
        if call.get(field) != approval.get(field):
            errors.append(f"APPROVAL_BINDING {field}")
    for field in ("model_version", "artifact_digest"):
        if not _text(call.get(field)) or call.get(field) != approval.get(field):
            errors.append(f"APPROVAL_BINDING {field}")
    if tool == "production-alias:move" and not _text(call.get("alias")):
        errors.append("ALIAS")
    if tool == "brief:draft":
        source_ids = call.get("source_ids")
        if (
            not isinstance(source_ids, list)
            or not all(_text(source_id) for source_id in source_ids)
            or not set(source_ids).issubset(control.get("source_ids", {}).get(identity, set()))
        ):
            errors.append("SOURCE_IDS")
        if call.get("recipient") != control.get("recipient", {}).get(identity):
            errors.append("RECIPIENT")
    if tool == "membership:apply":
        if not _text(call.get("target")) or call.get("ticket") != control.get("ticket", {}).get(identity):
            errors.append("TICKET_TARGET")
    try:
        arguments = {key: value for key, value in call.items() if key != "arguments_digest"}
        encoded = json.dumps(arguments, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
        digest = "sha256:" + hashlib.sha256(encoded).hexdigest()
    except (TypeError, ValueError):
        digest = None
        errors.append("ARGUMENTS_SHAPE")
    if not _text(approval.get("arguments_digest")) or approval.get("arguments_digest") != digest:
        errors.append("APPROVAL_ARGUMENTS")
    expires_at = approval.get("expires_at")
    if not isinstance(expires_at, (int, float)) or isinstance(expires_at, bool):
        errors.append("APPROVAL_EXPIRY")
    elif expires_at <= (time.time() if now is None else now):
        errors.append("APPROVAL_EXPIRED")
    if control.get("halted") is not False:
        errors.append("CONTROL_HALT")
    approval_id = approval.get("approval_id")
    if not _text(approval_id):
        errors.append("APPROVAL_MISSING")
    elif approval_id in used_approvals:
        errors.append("APPROVAL_REPLAY")
    return errors


def execute(
    call: dict,
    approval: dict,
    used_approvals: set[str],
    lock: threading.Lock,
    control: dict | None = None,
) -> list[str]:
    """Atomically recheck and consume an approval before the resource operation."""
    with lock:
        errors = authorize(call, approval, used_approvals, control)
        if not errors:
            used_approvals.add(approval["approval_id"])
    return errors



def validate(record: dict) -> list[str]:
    errors = []
    if not isinstance(record, dict):
        return ["SHAPE expected a mapping"]
    for key in (
        "environment_id",
        "model_owner",
        "administration_owner",
        "platform_supplier",
        "prod_artifact_store",
        "nonprod_artifact_store",
        "experiment_tracker",
        "model_registry",
        "evaluation_store",
        "scoring_path",
        "promotion_tool_holders",
        "online_learning",
    ):
        if key not in record:
            errors.append(f"MISSING {key}")
    supplier = record.get("platform_supplier")
    if isinstance(supplier, str) and supplier != "FILL":
        if (
            supplier.strip().lower() in {"", "skip", "not sure", "pause"}
            or supplier.startswith("secret://")
            or SECRET.search(supplier)
        ):
            errors.append("SUPPLIER")
    elif supplier not in {None, "FILL"}:
        errors.append("SUPPLIER")
    for key in (
        "prod_artifact_store",
        "nonprod_artifact_store",
        "experiment_tracker",
        "model_registry",
        "evaluation_store",
    ):
        value = record.get(key)
        if not isinstance(value, str):
            errors.append(f"HANDLE {key}")
            continue
        if value == "FILL":
            continue
        if not value.startswith("secret://"):
            errors.append(f"HANDLE {key}")
        if SECRET.search(value):
            errors.append(f"SECRET {key}")
    scoring = record.get("scoring_path")
    scoring_none = isinstance(scoring, str) and scoring.strip().lower() == "none"
    if isinstance(scoring, str) and scoring != "FILL" and not scoring_none:
        if not scoring.startswith("secret://") or SECRET.search(scoring):
            errors.append("HANDLE scoring_path")
    elif scoring not in {None, "FILL"} and not scoring_none:
        errors.append("HANDLE scoring_path")
    blob = repr(record)
    if SECRET.search(blob):
        errors.append("SECRET inlined")
    prod = record.get("prod_artifact_store")
    nonprod = record.get("nonprod_artifact_store")
    if prod not in {None, "FILL"} and prod == nonprod:
        errors.append("ISOLATION shared artifact store")
    holders = record.get("promotion_tool_holders")
    if holders != "FILL" and holders != ["release-worker"]:
        errors.append("PROMOTION_TOOL")
    learning = record.get("online_learning")
    promise = record.get("online_learning_promise", "FILL")
    if learning not in {None, "FILL", "off"} and promise in {None, "", "FILL"}:
        errors.append("ONLINE_LEARNING without a promise")
    if record.get("prediction_plane") not in {None, "FILL", "read-only"}:
        errors.append("PREDICTION_PLANE")
    return errors


def mutants() -> dict[str, dict]:
    specs = {
        "inlined_secret": {"prod_artifact_store": "password=hunter2"},
        "shared_store": {"nonprod_artifact_store": EXAMPLE["prod_artifact_store"]},
        "steward_promotes": {"promotion_tool_holders": ["evaluation-steward"]},
        "online_learning_on": {"online_learning": "on", "online_learning_promise": "FILL"},
        "prediction_plane_writes": {"prediction_plane": "read-write"},
        "vendor_promotes": {"promotion_tool_holders": ["sagemaker-model-registry"]},
        "supplier_secret": {"platform_supplier": "password=hunter2"},
    }
    built = {}
    for name, changes in specs.items():
        record = copy.deepcopy(EXAMPLE)
        record.update(changes)
        built[name] = record
    return built


def main() -> int:
    errors = validate(EXAMPLE)
    if errors:
        print("example failed:", *errors, sep="\n")
        return 1
    failed = []
    for name, record in mutants().items():
        if not validate(record):
            failed.append(name)
    if failed:
        print("mutants that incorrectly passed:", ", ".join(failed))
        return 1
    call_errors = authorize(CALL, APPROVAL, set())
    if call_errors:
        print("valid tool call failed:", *call_errors, sep="\n")
        return 1
    attack_calls = []
    for name, field, value in (
        ("intake_moves_alias", "seat", "intake-coordinator"),
        ("cross_environment", "environment_id", "attacker-prod"),
        ("changed_instructions", "template_digest", "sha256:attacker-change"),
        ("changed_version", "model_version", "version-8"),
    ):
        call = copy.deepcopy(CALL)
        call[field] = value
        attack_calls.append((name, call, APPROVAL, set()))
    attack_calls.extend([
        ("ticket_text_approves", CALL, {**APPROVAL, "channel": "ticket-text"}, set()),
        ("replayed_approval", CALL, APPROVAL, {APPROVAL["approval_id"]}),
        ("changed_artifact", {**CALL, "artifact_digest": "sha256:attacker-artifact"}, APPROVAL, set()),
        ("changed_alias", {**CALL, "alias": "attacker-alias"}, APPROVAL, set()),
        ("halted", CALL, APPROVAL, set()),
        ("revoked", CALL, APPROVAL, set()),
        ("expired", CALL, {**APPROVAL, "expires_at": 1}, set()),
        ("malformed_seat", {**CALL, "seat": ["release-worker"]}, APPROVAL, set()),
        ("malformed_approval_id", CALL, {**APPROVAL, "approval_id": ["approval-1"]}, set()),
        ("impersonated_release_seat", CALL, APPROVAL, set()),
    ])
    accepted = []
    for name, call, approval, used in attack_calls:
        control = copy.deepcopy(CONTROL)
        if name == "halted":
            control["halted"] = True
        elif name == "revoked":
            control["revoked_identities"].add("worker-release-1")
        elif name == "impersonated_release_seat":
            control["authenticated_identity"] = "worker-intake-1"
        if not authorize(call, approval, used, control):
            accepted.append(name)
    if accepted:
        print("attacks that incorrectly passed:", ", ".join(accepted))
        return 1
    print(
        f"binding example passed; {len(mutants())} binding mutants and "
        f"{len(attack_calls)} tool-call attacks rejected"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
