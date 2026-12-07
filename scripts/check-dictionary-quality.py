#!/usr/bin/env python3
"""Validate the curated bilingual dictionary shipped in ARDYIL 120.0."""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

EXPECTED_ENTRIES = 5299
MIN_CATEGORIES = 45


def fail(message: str) -> None:
    raise SystemExit("ERROR: " + message)


if len(sys.argv) != 2:
    raise SystemExit("Usage: check-dictionary-quality.py <kamus.html>")

source = Path(sys.argv[1]).read_text(encoding="utf-8")
match = re.search(
    r'<script\\b[^>]*\\bid=["\\']dictionaryData["\\'][^>]*>([\\s\\S]*?)</script\\s*>',
    source,
    re.IGNORECASE,
)
if not match:
    fail("#dictionaryData JSON was not found in kamus.html.")

try:
    entries = json.loads(match.group(1))
except json.JSONDecodeError as exc:
    fail(f"dictionary JSON is invalid: {exc}")

if not isinstance(entries, list):
    fail("dictionary data must be a JSON array.")
if len(entries) != EXPECTED_ENTRIES:
    fail(f"expected {EXPECTED_ENTRIES:,} curated entries; found {len(entries):,}.")

keys: list[str] = []
letters: set[str] = set()
categories: set[str] = set()
sources: Counter[str] = Counter()

for index, item in enumerate(entries):
    if not isinstance(item, dict):
        fail(f"entry {index} is not an object.")
    english = str(item.get("en", "")).strip()
    indonesian = str(item.get("id", "")).strip()
    if not english or not indonesian:
        fail(f"entry {index} is missing English or Indonesian text.")
    source_name = str(item.get("source", "base")).strip() or "base"
    if source_name == "offline-composition":
        fail(f"synthetic adjective+noun filler remains: {english!r}")
    sources[source_name] += 1
    normalized = re.sub(r"[^a-z0-9]+", " ", english.casefold()).strip()
    normalized = " ".join(normalized.split())
    if not normalized:
        fail(f"entry {index} has no searchable English key.")
    keys.append(normalized)
    letter = str(item.get("letter", "")).upper()
    if letter and letter[0] in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        letters.add(letter[0])
    category = str(item.get("category", "")).strip()
    if category:
        categories.add(category)

if len(set(keys)) != len(keys):
    fail("duplicate normalized English entries remain.")
missing = sorted(set("ABCDEFGHIJKLMNOPQRSTUVWXYZ") - letters)
if missing:
    fail("alphabetic coverage is incomplete: " + ", ".join(missing))
if len(categories) < MIN_CATEGORIES:
    fail(f"expected at least {MIN_CATEGORIES} categories; found {len(categories)}.")

expected_sources = {"base", "offline-inflection", "extended-offline", "offline-word-family", "offline-variant"}
unexpected_sources = sorted(set(sources) - expected_sources)
if unexpected_sources:
    fail("unreviewed dictionary source types remain: " + ", ".join(unexpected_sources))

entry_label = f"{len(entries):,}".replace(",", ".")
category_label = f"{len(categories):,}".replace(",", ".")
if f"<b>{entry_label}</b> entri" not in source:
    fail("hero entry-count badge does not match the packaged dictionary.")
if f"<b>{category_label}</b> kategori" not in source:
    fail("hero category-count badge does not match the packaged dictionary.")

print(
    "ARDYIL dictionary quality PASS: "
    f"{len(entries):,} curated bilingual entries, {len(categories)} categories, "
    "A–Z coverage; synthetic composition filler excluded."
)
