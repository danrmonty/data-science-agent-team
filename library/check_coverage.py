#!/usr/bin/env python3
"""Check source ownership and both registries against the vocabulary, not each other."""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import NamedTuple

import yaml


ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / "library"
RETIRED = "library/retired-labels.md"
REQUIRED_SECTIONS = ("Definition", "Scope in this org", "Not this term", "Source")


class Target(NamedTuple):
    status: str
    ref: str


@dataclass
class Entry:
    id: str
    target: Target
    names: list[str]
    source_terms: list[str]
    retired_aliases: list[str]
    redirect: str | None


def parse_entry(raw: str, target: Target, errors: list[str]) -> Entry | None:
    try:
        data = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        errors.append(f"METADATA {target.ref}: {exc}")
        return None
    if not isinstance(data, dict):
        errors.append(f"METADATA {target.ref}: expected a mapping")
        return None

    strings = ["id", "status"]
    lists = ["source_terms"]
    if target.status == "in-force":
        strings.append("label")
        lists.extend(["aliases", "retired_aliases", "distinguishes"])
    elif "redirect" in data:
        strings.append("redirect")
    for key in strings:
        if not isinstance(data.get(key), str) or not data[key].strip():
            errors.append(f"METADATA {target.ref}: missing or invalid {key}")
            return None
    for key in lists:
        values = data.get(key)
        if not isinstance(values, list) or not all(isinstance(v, str) and v.strip() for v in values):
            errors.append(f"METADATA {target.ref}: missing or invalid {key}")
            return None

    if data["status"] != target.status:
        errors.append(f"STATUS {target.ref}: {data['status']} expected {target.status}")
    if target.status == "in-force":
        if data["id"] != Path(target.ref).stem:
            errors.append(f"ID_NE_STEM {target.ref} id={data['id']}")
        names = [data["label"], *data["aliases"]]
        return Entry(data["id"], target, names, data["source_terms"], data["retired_aliases"], None)
    heading = target.ref.split("#", 1)[1]
    return Entry(data["id"], target, [heading], data["source_terms"], [], data.get("redirect"))


def vocabulary(folders: list[Path], errors: list[str]) -> list[Entry]:
    entries = []
    for folder in folders:
        for path in sorted((folder / "in-force").glob("*.md")):
            ref = str(path.relative_to(ROOT))
            parts = re.split(r"^---$", path.read_text(), maxsplit=2, flags=re.M)
            if len(parts) != 3 or parts[0]:
                errors.append(f"NO_FRONTMATTER {ref}")
                continue
            _, raw, body = parts
            headings = re.findall(r"^## (.+)$", body, re.M)
            for section in REQUIRED_SECTIONS:
                if section not in headings:
                    errors.append(f"MISSING_SECTION {ref} {section}")
            entry = parse_entry(raw, Target("in-force", ref), errors)
            if entry:
                entries.append(entry)

        for path in sorted((folder / "recognized").glob("*.md")):
            blocks = re.split(r"^## ", path.read_text(), flags=re.M)[1:]
            seen = set()
            for block in blocks:
                heading, _, body = block.partition("\n")
                ref = f"{path.relative_to(ROOT)}#{heading.strip()}"
                if ref in seen:
                    errors.append(f"DUP_HEADING {ref}")
                seen.add(ref)
                raw = body.strip().partition("\n\n")[0]
                entry = parse_entry(raw, Target("recognized", ref), errors)
                if entry:
                    entries.append(entry)
    return entries


def check_sources(entries: list[Entry], lists: list[str], errors: list[str],
                  product_terms: set[str] | None = None) -> set[str]:
    support = product_terms is not None
    prefix = "SUPPORT_" if support else ""
    bullets = []
    for name in lists:
        text = (ROOT / "terms" / f"term-list-{name}.md").read_text()
        bullets.extend(term.strip() for term in re.findall(r"^- (.+)$", text, re.M))
    sources = set(bullets)
    owners = defaultdict(list)
    for entry in entries:
        for term in entry.source_terms:
            owners[term].append(entry.target.ref)
    missing = sources - owners.keys()
    dupes = {term for term, refs in owners.items() if len(refs) > 1}
    unknown = owners.keys() - sources
    cross = sources & (product_terms or set())
    print(f"{'support' if support else 'source'} bullets: {len(bullets)} unique: {len(sources)}")
    print(f"{'support ' if support else ''}claimed: {len(owners)} missing: {len(missing)} "
          f"dupes: {len(dupes)} unknown: {len(unknown)}" + (f" cross: {len(cross)}" if support else ""))
    for reason, terms in (("MISSING", missing), ("DUPES", dupes), ("UNKNOWN", unknown), ("CROSS", cross)):
        for term in sorted(terms):
            errors.append(f"{prefix}{reason} {term}: {owners.get(term, [])}")
    return set(owners)


def retired_labels(by_id: dict[str, Entry], errors: list[str]) -> set[str]:
    """The first item is the lookup key. Commas can introduce variants or conditions."""
    aliases = {alias for entry in by_id.values() for alias in entry.retired_aliases}
    labels = set()
    table = ROOT / RETIRED
    if not table.is_file():
        return aliases  # The registry check reports the missing file for each label.
    for cell, refs in re.findall(r"^\| ([^|]+) \| [^|]+ \| (`[^|]+`) \|", table.read_text(), re.M):
        label, *qualifiers = cell.split(", ")
        if label != "condition":  # An in-force label with a conditional rewrite.
            labels.add(label)
            labels.update(aliases.intersection(qualifiers))
        for entry_id in re.findall(r"`([^`]+)`", refs):
            if entry_id not in by_id:
                errors.append(f"REWRITE_ID {label}: {RETIRED} unknown id {entry_id}")
    # The longer alias on question-set selects one branch of the unqualified rule.
    if "the five" in labels and "the five questions" in aliases:
        labels.add("the five questions")
    for alias in sorted(aliases - labels):
        errors.append(f"MISSING_REWRITE {alias}: {RETIRED}")
    return labels | aliases


def expected_rows(entries: list[Entry], by_id: dict[str, Entry], errors: list[str],
                  retired: set[str]) -> dict[str, Target]:
    expected = {label: Target("retired", RETIRED) for label in retired}
    for entry in entries:
        definition = entry
        if entry.redirect:
            # A redirect is explicit, one hop, and backed by a name on the definition.
            dest = by_id.get(entry.redirect)
            if (not dest or dest.redirect or
                    entry.names[0].casefold() not in {name.casefold() for name in dest.names}):
                errors.append(f"INVALID_REDIRECT {entry.target.ref} -> {entry.redirect}")
                continue
            definition = dest
        # An inventory spelling may also be a retired alias on its own entry.
        retired_keys = {alias.casefold() for alias in entry.retired_aliases}
        for label in entry.names + entry.source_terms:
            target = definition.target
            if label not in entry.names and label.casefold() in retired_keys:
                target = Target("retired", RETIRED)
            previous = expected.setdefault(label, target)
            if previous != target:
                errors.append(f"CONFLICTING_DEFINITIONS {label}: {previous} and {target}")
    return expected


def check_registry(path: Path, expected: dict[str, Target], headings: set[str],
                   errors: list[str], mirrors: dict[str, Target] | None = None) -> dict[str, Target]:
    registry = path.relative_to(ROOT)
    rows = {}
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line.startswith("|") or line in {"| Label | Status | File |", "| --- | --- | --- |"}:
            continue
        match = re.fullmatch(r"\| ([^|]+) \| ([^|]+) \| `([^`]+)` \|", line)
        if not match:
            errors.append(f"REGISTRY_ROW {registry}: {line}")
            continue
        label, status, ref = match.groups()
        label = label.strip()
        if label in rows:
            errors.append(f"REGISTRY_DUP {registry} {label}: {rows[label]} and {ref}")
        rows[label] = Target(status, ref)
        wanted = expected.get(label)
        if not wanted and mirrors:
            wanted = mirrors.get(label)
        context = f"{registry} {label}: {status} {ref}"
        if not wanted:
            errors.append(f"REGISTRY_UNKNOWN {context}")
        elif status != wanted.status:
            errors.append(f"REGISTRY_STATUS {context}; expected {wanted.status} {wanted.ref}")
        if wanted and ref != wanted.ref:
            errors.append(f"REGISTRY_DESTINATION {context}; expected {wanted.ref}")
        file, sep, _ = ref.partition("#")
        if not (ROOT / file).is_file():
            errors.append(f"REGISTRY_MISSING_FILE {context}")
        elif (sep or (wanted and wanted.status == "recognized")) and ref not in headings:
            errors.append(f"REGISTRY_MISSING_HEADING {context}")
    for label in sorted(expected.keys() - rows.keys()):
        errors.append(f"REGISTRY_MISSING {registry} {label}: expected {expected[label]}")
    print(f"{'support ' if path.parent.name == 'support' else ''}registry rows: {len(rows)}")
    return rows


def check_collisions(product: dict[str, Target], support: dict[str, Target], errors: list[str]) -> None:
    folded = {}
    for rows in (product, support):
        for label, target in rows.items():
            key = label.casefold()
            previous = folded.setdefault(key, target)
            if target != previous:
                errors.append(f"REGISTRY_AMBIGUOUS {key}: {previous} and {target}")

    # An unresolved cross-team collision must also have an accurate conflict record.
    text = (LIB / "support" / "conflicts.md").read_text()
    table = text.partition("## Label collisions")[2].partition("\n## ")[0]
    recorded = {}
    for label, first, second in re.findall(r"^\| ([^|]+) \| `([^`]+)` \| `([^`]+)` \|", table, re.M):
        recorded[label.casefold()] = (first, second)
    product_refs = {label.casefold(): target.ref for label, target in product.items()}
    support_refs = {label.casefold(): target.ref for label, target in support.items()}
    for key in product_refs.keys() & support_refs.keys():
        pair = product_refs[key], support_refs[key]
        if pair[0] != pair[1]:
            if key not in recorded:
                errors.append(f"CONFLICT_UNLISTED {key}: {pair}")
            elif recorded.pop(key) != pair:
                errors.append(f"CONFLICT_PATH {key}: expected {pair}")
    for key in recorded:
        errors.append(f"CONFLICT_STALE {key}: {recorded[key]}")


def main() -> int:
    errors = []
    product = vocabulary([LIB, LIB / "data-sci"], errors)
    support = vocabulary([LIB / "support"], errors)
    by_id = {}
    headings = set()
    for entry in product + support:
        if entry.id in by_id:
            errors.append(f"DUP_ID {entry.id}: {by_id[entry.id].target.ref} and {entry.target.ref}")
        by_id[entry.id] = entry
        if entry.target.status == "recognized":
            headings.add(entry.target.ref)

    claims = check_sources(product, ["data-science"], errors)
    check_sources(support, ["on-call-support"], errors, claims)
    product_expected = expected_rows(product, by_id, errors, retired_labels(by_id, errors))
    support_expected = expected_rows(support, by_id, errors, set())

    # The product index also publishes selected names from support scope notes.
    mirrors = {name: entry.target for entry in support if entry.target.status == "in-force"
               for name in entry.names}
    product_rows = check_registry(LIB / "registry.md", product_expected, headings, errors, mirrors)
    support_rows = check_registry(LIB / "support" / "registry.md", support_expected, headings, errors)
    check_collisions(product_rows, support_rows, errors)
    if errors:
        print("\nERRORS")
        print(*errors, sep="\n")
        return 1
    print("shape, ids, and registry lookup: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
