"""Point at the first capability in a chain that has no evidence id. Writes nothing."""

import argparse
from pathlib import Path

import yaml

from rollout.catalog import chain, filled, load


WORKSHEET = Path(__file__).with_name("infrastructure.yaml")


def first_gap(worksheet: dict, target: str | None = None) -> str:
    features = load()
    chosen = target or worksheet.get("target")
    if not filled(chosen):
        raise ValueError("name a target capability")
    rows = worksheet.get("features") or {}
    for name in chain(chosen, features):
        row = rows.get(name) or {}
        if not filled(row.get("evidence")):
            return name
    return ""


def main() -> int:
    parser = argparse.ArgumentParser(description="Name the first infrastructure gap in a chain.")
    parser.add_argument("--worksheet", type=Path, default=WORKSHEET)
    parser.add_argument("--target")
    args = parser.parse_args()
    data = yaml.safe_load(args.worksheet.read_text())
    gap = first_gap(data, args.target)
    if gap:
        feature = load()[gap]
        print(f"{gap}: {feature['question']}")
        print("Evidence is missing. A skipped answer does not fill this gap.")
        return 0
    print("No gap in the selected chain. Evidence ids are not a release approval.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
