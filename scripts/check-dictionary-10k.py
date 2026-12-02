#!/usr/bin/env python3
"""Validate the expanded, packaged offline ARDYIL dictionary."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

if len(sys.argv) != 2:
    raise SystemExit("Usage: check-dictionary-10k.py <kamus.html>")

source = Path(sys.argv[1]).read_text(encoding="utf-8")
match = re.search(
    r'<script\b[^>]*\bid=["\']dictionaryData["\'][^>]*>([\s\S]*?)</script\s*>',
    source,
    re.IGNORECASE,
)
if not match:
    raise SystemExit("ERROR: #dictionaryData JSON was not found in kamus.html.")
try:
    entries = json.loads(match.group(1))
except json.JSONDecodeError as exc:
    raise SystemExit(f"ERROR: dictionary JSON is invalid: {exc}")
if not isinstance(entries, list):
    raise SystemExit("ERROR: dictionary data must be a JSON array.")
if len(entries) != 10000:
    raise SystemExit(f"ERROR: expected 10,000 dictionary entries; found {len(entries):,}.")
keys = []
letters = set()
for index, item in enumerate(entries):
    if not isinstance(item, dict) or not str(item.get("en", "")).strip() or not str(item.get("id", "")).strip():
        raise SystemExit(f"ERROR: dictionary entry {index} is missing English or Indonesian text.")
    normalized = re.sub(r"[^a-z0-9]+", " ", str(item["en"]).casefold()).strip()
    if not normalized:
        raise SystemExit(f"ERROR: dictionary entry {index} has no searchable English key.")
    keys.append(normalized)
    letter = str(item.get("letter", "")).upper()
    if letter and letter[0] in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        letters.add(letter[0])
if len(set(keys)) != len(keys):
    raise SystemExit("ERROR: duplicate English entries remain in the 10K dictionary.")
missing = sorted(set("ABCDEFGHIJKLMNOPQRSTUVWXYZ") - letters)
if missing:
    raise SystemExit("ERROR: alphabetic dictionary coverage is incomplete: " + ", ".join(missing))
print("ARDYIL dictionary validation PASS: 10,000 unique searchable bilingual entries, A–Z coverage.")
