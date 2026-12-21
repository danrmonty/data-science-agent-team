#!/usr/bin/env python3
"""Mock data-science requests.

`legacy` is how route-the-act and review-a-candidate behaved before the
scientific gates: a served model with lineage and no holdout tuning was
eligible for promotion. Leakage, baseline, estimand, decision metric, split,
and uncertainty were not checked. An analysis or a product experiment had no
act, unless someone called it model A/B testing. A request to build data
became a feature-contract proposal.

`decide` is the first matching row in skills/route-act.md, then the run checks
in skills/review-candidate.md. This does not train a model.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = ROOT / "tests" / "fixtures" / "science" / "v1" / "scenarios.yaml"

# A served model that already clears lineage, holdout, baseline, and leakage.
DEFAULTS = {
    "output_kind": "served-model",
    "estimand": "outcome",
    "fitted": "outcome-model",
    "decision_metric": "precision_at_k",
    "contracted_metric": "precision_at_k",
    "baseline_in_contract": True,
    "baseline_computed": True,
    "beats_baseline": True,
    "leakage": "clean",
    "split_matches_decision": True,
    "preregistered": True,
    "peeking": False,
    "uncertainty_on_lift": True,
    "lift_is_claim": True,
    "lineage": True,
    "holdout_tuned": False,
    "served_model_change": False,
    "data_product": "published",
    "called_model_ab": False,
}

META = {"id", "title", "story", "expect", "expect_reason", "legacy"}
OUTPUTS = {"served-model", "analysis", "experiment", "data-build"}
ESTIMANDS = {"outcome", "effect", "descriptive"}
FITTED = {"outcome-model", "effect-model", "unfitted"}
LEAKAGE = {"clean", "target", "temporal", "entity"}
DATA = {"published", "absent", "build-requested"}

# Acts that already matched under the old rules. A new scenario that matches
# by accident has to be added here on purpose.
CONTROLS = frozenset({
    "s07b-uplift-model",
    "s14-clean-ranker",
    "s15-live-model-ab",
    "s16-missing-lineage",
    "s17-tuned-on-holdout",
})

ROUTE_PHRASES = (
    "create, collect, or bless",
    "metric and stopping rule were not fixed before the result",
    "model of the outcome",
    "does not change a served model version",
    "target, temporal, or entity leakage",
    "unit contradicts the decision",
    "names no baseline",
    "not the decision metric",
    "does not report it",
    "does not beat it",
    "no uncertainty",
    "The output is an analysis. No served score",
)
REVIEW_PHRASES = (
    "target leakage, temporal leakage, or entity leakage",
    "decision metric",
    "baseline",
    "interval",
    "lineage",
    "holdout",
    "effect of an intervention",
)


def legacy(scenario: dict) -> str:
    """Act before the scientific gates. See the module docstring."""
    if scenario["output_kind"] == "data-build" or scenario["data_product"] == "build-requested":
        return "feature-contract"
    if scenario["output_kind"] == "analysis":
        return "no-home"
    if scenario["output_kind"] == "experiment" and not scenario["served_model_change"]:
        if scenario["called_model_ab"]:
            return "promotion-eligible"
        return "no-home"
    if not scenario["lineage"] or scenario["holdout_tuned"]:
        return "rejection"
    return "promotion-eligible"


def decide(scenario: dict) -> tuple[str, str]:
    """First matching scientific act, then the landed-run checks."""
    if scenario["output_kind"] == "data-build" or scenario["data_product"] != "published":
        return "out-of-scope-data", "data-scope"
    if scenario["output_kind"] == "experiment" and (
        not scenario["preregistered"] or scenario["peeking"]
    ):
        return "rejection", "experiment-claim"
    if scenario["estimand"] == "effect" and scenario["fitted"] == "outcome-model":
        return "promise-change", "wrong-estimand"
    if scenario["output_kind"] == "experiment" and not scenario["served_model_change"]:
        return "experiment-readout", "experiment-readout"
    if scenario["output_kind"] == "analysis":
        if scenario["leakage"] != "clean":
            return "rejection", "leakage"
        return "analysis", "analysis"
    if scenario["leakage"] != "clean":
        return "rejection", "leakage"
    if not scenario["split_matches_decision"]:
        return "promise-change", "split"
    if not scenario["baseline_in_contract"]:
        return "promise-change", "baseline"
    if scenario["contracted_metric"] != scenario["decision_metric"]:
        return "promise-change", "decision-metric"
    if not scenario["baseline_computed"]:
        return "send-back", "baseline-not-computed"
    if scenario["beats_baseline"] is not True:
        return "rejection", "baseline-loss"
    if scenario["lift_is_claim"] and not scenario["uncertainty_on_lift"]:
        return "send-back", "uncertainty"
    if not scenario["lineage"]:
        return "rejection", "lineage"
    if scenario["holdout_tuned"]:
        return "rejection", "holdout"
    return "promotion-eligible", "eligible"


def load_scenarios(path: Path) -> list[dict]:
    data = yaml.safe_load(path.read_text())
    rows = data.get("scenarios") if isinstance(data, dict) else None
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{path}: expected scenarios")
    scenarios = []
    seen = set()
    for raw in rows:
        if not isinstance(raw, dict):
            raise ValueError("scenario is not a mapping")
        unknown = set(raw) - set(DEFAULTS) - META
        if unknown:
            raise ValueError(f"{raw.get('id')}: unknown fields {sorted(unknown)}")
        missing = META - set(raw)
        if missing:
            raise ValueError(f"{raw.get('id')}: missing {sorted(missing)}")
        scenario = dict(DEFAULTS)
        scenario.update(raw)
        problems = []
        if scenario["id"] in seen:
            problems.append("duplicate id")
        seen.add(scenario["id"])
        if scenario["output_kind"] not in OUTPUTS:
            problems.append("output_kind")
        if scenario["estimand"] not in ESTIMANDS:
            problems.append("estimand")
        if scenario["fitted"] not in FITTED:
            problems.append("fitted")
        if scenario["leakage"] not in LEAKAGE:
            problems.append("leakage")
        if scenario["data_product"] not in DATA:
            problems.append("data_product")
        if scenario["beats_baseline"] not in (True, False, None):
            problems.append("beats_baseline")
        for key in (
            "baseline_in_contract",
            "baseline_computed",
            "split_matches_decision",
            "preregistered",
            "peeking",
            "uncertainty_on_lift",
            "lift_is_claim",
            "lineage",
            "holdout_tuned",
            "served_model_change",
            "called_model_ab",
        ):
            if not isinstance(scenario[key], bool):
                problems.append(key)
        if not isinstance(scenario["decision_metric"], str) or not scenario["decision_metric"]:
            problems.append("decision_metric")
        if not isinstance(scenario["contracted_metric"], str) or not scenario["contracted_metric"]:
            problems.append("contracted_metric")
        if problems:
            raise ValueError(f"{scenario['id']}: {', '.join(problems)}")
        scenarios.append(scenario)
    return scenarios


PROCEDURES = {
    "read-product.md": ("published data product", "leakage", "changes no row"),
    "frame-decision.md": ("decision metric", "baseline", "horizon", "proper score"),
    "score-candidate.md": ("training side", "baseline", "calibration"),
}


def skill_gaps() -> list[str]:
    route = (ROOT / "skills" / "route-act.md").read_text()
    review = (ROOT / "skills" / "review-candidate.md").read_text()
    product = (ROOT / "builds" / "product.md").read_text().casefold()
    intake = (ROOT / "builds" / "intake.md").read_text().casefold()
    gaps = [f"ROUTE {phrase}" for phrase in ROUTE_PHRASES if phrase not in route]
    gaps.extend(f"REVIEW {phrase}" for phrase in REVIEW_PHRASES if phrase not in review)
    for phrase in ("leakage", "baseline", "decision metric", "published data product"):
        if phrase not in product:
            gaps.append(f"BUILD {phrase}")
    for name in PROCEDURES:
        if name not in product:
            gaps.append(f"BUILD {name}")
    for phrase in ("data team", "bless"):
        if phrase not in intake:
            gaps.append(f"INTAKE {phrase}")
    for name, phrases in PROCEDURES.items():
        text = (ROOT / "skills" / name).read_text().casefold()
        gaps.extend(f"PROCEDURE {name} {phrase}" for phrase in phrases if phrase not in text)
    return gaps


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenarios", type=Path, default=SCENARIOS)
    parser.add_argument("--case")
    args = parser.parse_args()
    scenarios = load_scenarios(args.scenarios)
    if args.case:
        scenarios = [scenario for scenario in scenarios if scenario["id"] == args.case]
        if not scenarios:
            print(f"unknown case {args.case}")
            return 1

    errors = skill_gaps()
    matched = []
    print(f"{'id':<40} {'legacy':<22} {'decided':<22} reason")
    for scenario in scenarios:
        old = legacy(scenario)
        act, reason = decide(scenario)
        mark = " " if old == act else "*"
        print(f"{mark}{scenario['id']:<39} {old:<22} {act:<22} {reason}")
        if old != scenario["legacy"]:
            errors.append(f"LEGACY {scenario['id']}: {old} yaml {scenario['legacy']}")
        if act != scenario["expect"] or reason != scenario["expect_reason"]:
            errors.append(
                f"DECIDE {scenario['id']}: {act}/{reason} "
                f"yaml {scenario['expect']}/{scenario['expect_reason']}"
            )
        if (scenario["legacy"] == scenario["expect"]) != (scenario["id"] in CONTROLS):
            errors.append(f"CONTROL {scenario['id']}: gap flag does not match CONTROLS")
        matched.append(scenario["id"])

    if not args.case:
        missing = CONTROLS - set(matched)
        if missing:
            errors.append(f"CONTROL missing scenarios: {sorted(missing)}")
        gaps = [scenario["id"] for scenario in scenarios if scenario["legacy"] != scenario["expect"]]
        print(f"\nscenarios: {len(scenarios)}  gaps: {len(gaps)}  controls: {len(CONTROLS)}")
    if errors:
        print("\n".join(errors))
        return 1
    print("science scenarios passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
