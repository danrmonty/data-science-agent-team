"""Suggest the next platform-binding question. This program writes nothing and authorizes nothing."""

import argparse
import re
from pathlib import Path

import yaml

from rollout.catalog import filled


WORKSHEET = Path(__file__).with_name("platform.yaml")
SECRET = re.compile(r"(password\s*=|AKIA[0-9A-Z]{8,}|BEGIN PRIVATE|sk-[A-Za-z0-9]{8,})", re.I)
YES = {"yes", "y", "true"}
NO = {"no", "n", "false"}
HANDLES = (
    "prod_artifact_store",
    "nonprod_artifact_store",
    "experiment_tracker",
    "model_registry",
    "evaluation_store",
    "scoring_path",
)
HANDLE_QUESTIONS = {
    "prod_artifact_store": "What is the production artifact-store handle?",
    "nonprod_artifact_store": "What is the non-production artifact-store handle?",
    "experiment_tracker": "What is the experiment-tracking handle?",
    "model_registry": "What is the model-registry handle?",
    "evaluation_store": "What is the evaluation-store handle?",
    "scoring_path": "What handle names the scoring path?",
}


def _text(value) -> str:
    return value.strip().lower() if isinstance(value, str) else ""


def _handle_note(value) -> str | None:
    """None means the handle is acceptable. A string is the correction."""
    if isinstance(value, str) and value.startswith("secret://") and not SECRET.search(value):
        return None
    if isinstance(value, str) and SECRET.search(value):
        return "A raw secret is not a handle."
    if filled(value):
        return "Use a secret:// handle."
    return ""


def next_question(sheet: dict) -> str:
    needed = _text(sheet.get("needed"))
    if needed not in YES | NO:
        return "Does the selected chain include shared-platform? Answer yes or no."
    if needed in NO:
        return (
            "This chain does not include shared-platform. "
            "Write platform_supplier: none and scoring_path: none on the environment record. "
            "Do not bind a training platform, a registry, or a serving path."
        )
    supplier = sheet.get("platform_supplier")
    supplier_text = _text(supplier)
    if (
        not isinstance(supplier, str)
        or not filled(supplier)
        or supplier_text == "none"
        or supplier_text.startswith("secret://")
        or (isinstance(supplier, str) and SECRET.search(supplier))
    ):
        note = ""
        if filled(supplier) and (supplier_text == "none" or supplier_text.startswith("secret://")):
            note = " Name the platform. A handle is not the supplier."
        elif isinstance(supplier, str) and SECRET.search(supplier):
            note = " The supplier is a name, not a credential."
        return (
            "Which platform supplies shared storage and shared compute for this environment?"
            + note
        )
    for key in HANDLES:
        note = _handle_note(sheet.get(key))
        if note is not None:
            extra = f" {note}" if note else ""
            return HANDLE_QUESTIONS[key] + extra
        if key == "nonprod_artifact_store" and sheet.get("prod_artifact_store") == sheet.get(key):
            return "Production and non-production artifact stores use different handles."
    if sheet.get("prediction_plane") != "read-only":
        return "The prediction plane stays read-only. Record read-only."
    if sheet.get("promotion_tool_holders") != ["release-worker"]:
        return "The Release worker is the only promotion-tool holder. Record [release-worker]."
    return (
        "The handles are recorded. A supplier name is not evidence and this binding is not a release. "
        "shared-platform still needs an evidence id for isolation, a cost limit, and restoration."
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Suggest the next platform-binding question.")
    parser.add_argument("--worksheet", type=Path, default=WORKSHEET)
    args = parser.parse_args()
    data = yaml.safe_load(args.worksheet.read_text())
    if not isinstance(data, dict):
        raise ValueError(f"{args.worksheet}: expected a mapping")
    print(next_question(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
