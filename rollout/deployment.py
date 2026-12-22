"""Suggest one next planning question. This program writes nothing and authorizes nothing."""

import argparse
from pathlib import Path

import yaml

from rollout.catalog import chain, filled, load


TEMPLATE = Path(__file__).with_name("deployment.yaml")


def blank(target: str | None = None) -> dict:
    features = load()
    return {
        "outcome_target": target or "FILL",
        "goal": "FILL",
        "features": {
            name: {"decision_owner": "FILL", "evidence": "FILL"}
            for name in features
        },
    }


def load_plan(path: Path) -> dict:
    data = yaml.safe_load(path.read_text())
    if not isinstance(data, dict):
        raise ValueError(f"{path}: expected a mapping")
    return data


def next_question(plan: dict) -> str:
    if not filled(plan.get("outcome_target")):
        return "What do you want someone to be able to do?"
    features = load()
    target = plan["outcome_target"]
    recorded = plan.get("features") or {}
    for name in chain(target, features):
        row = recorded.get(name) or {}
        if not filled(row.get("decision_owner")):
            return features[name]["question"]
    close = (
        "The handoff review is next. Name the builder, the operator, the disable path, "
        "and the recovery owner. This interview does not authorize a release."
    )
    if "shared-platform" in chain(target, features):
        return (
            "Bind the platform before the handoff review. "
            "python3 -m rollout.platform prints the next binding question. "
            + close
        )
    return close


def main() -> int:
    parser = argparse.ArgumentParser(description="Suggest the next planning question.")
    parser.add_argument("--plan", type=Path, default=TEMPLATE)
    parser.add_argument("--draft", action="store_true", help="Print a blank plan. Write nothing.")
    parser.add_argument("--target", help="Capability id used by --draft or --chain.")
    parser.add_argument("--chain", action="store_true", help="Print the prerequisite chain for --target.")
    args = parser.parse_args()
    features = load()
    if args.chain:
        if not args.target:
            parser.error("--chain requires --target")
        print("\n".join(chain(args.target, features)))
        return 0
    if args.draft:
        print(yaml.safe_dump(blank(args.target), sort_keys=False).rstrip())
        return 0
    print(next_question(load_plan(args.plan)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
