#!/usr/bin/env python3
"""Validate one environment binding. A passing example is not production configuration."""

from __future__ import annotations

import copy
import re
import sys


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
    print(f"binding example passed; {len(mutants())} mutants rejected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
