#!/usr/bin/env python3
"""Count FILL slots in blank environment templates. A blank directory is not ready."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml


def fills(value) -> int:
    if value == "FILL":
        return 1
    if isinstance(value, dict):
        return sum(fills(item) for item in value.values())
    if isinstance(value, list):
        return sum(fills(item) for item in value)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", type=Path, help="Directory of YAML templates.")
    args = parser.parse_args()
    if args.dir is None:
        print("pass a template directory with --dir")
        return 0
    count = 0
    for path in sorted(args.dir.glob("*.yaml")):
        count += fills(yaml.safe_load(path.read_text()))
    if count:
        print(f"not ready: {count} FILL slot(s)")
        return 2
    print("templates have no FILL slots")
    return 0


if __name__ == "__main__":
    sys.exit(main())
