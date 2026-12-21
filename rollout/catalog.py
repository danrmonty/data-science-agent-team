"""Capability catalog. The YAML file is the only list of capabilities and prerequisites."""

from pathlib import Path

import yaml


CATALOG = Path(__file__).with_name("buildouts.yaml")
EMPTY = {"", "fill", "skip", "not sure", "pause", "none"}


def load():
    data = yaml.safe_load(CATALOG.read_text())
    features = data.get("features")
    if not isinstance(features, dict) or not features:
        raise ValueError("buildouts.yaml: expected a features mapping")
    for name, feature in features.items():
        if not isinstance(feature, dict):
            raise ValueError(f"{name}: expected a mapping")
        for key in ("revision", "outcome", "question", "trial", "requires"):
            if key not in feature:
                raise ValueError(f"{name}: missing {key}")
        if not isinstance(feature["requires"], list):
            raise ValueError(f"{name}: requires must be a list")
        for dep in feature["requires"]:
            if dep not in features:
                raise ValueError(f"{name}: unknown requirement {dep}")
    return features


def filled(value) -> bool:
    """A skipped or unknown answer is not evidence and does not complete a field."""
    if value is None:
        return False
    if isinstance(value, (list, dict)):
        return bool(value)
    return str(value).strip().lower() not in EMPTY


def chain(target: str, features: dict | None = None) -> list[str]:
    """Prerequisite order for one outcome. The target is last. Unrelated capabilities stay out."""
    features = load() if features is None else features
    if target not in features:
        raise ValueError(f"unknown capability: {target}")
    seen: list[str] = []

    def walk(name: str, stack: tuple[str, ...]) -> None:
        if name in stack:
            raise ValueError(f"cycle at {name}")
        if name in seen:
            return
        for dep in features[name]["requires"]:
            walk(dep, stack + (name,))
        seen.append(name)

    walk(target, ())
    return seen
