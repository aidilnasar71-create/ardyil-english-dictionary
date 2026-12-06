#!/usr/bin/env python3
"""Promote a fully tested ARDYIL source tree to Android version 100.0."""
from pathlib import Path
import re
import sys

VERSION_NAME = "100.0"
VERSION_CODE = "10001"

def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: promote-100-release.py <android-project-dir> <packaged-index.html>")
    project = Path(sys.argv[1])
    html_path = Path(sys.argv[2])
    if not project.is_dir() or not html_path.is_file():
        raise SystemExit("Android project directory or packaged HTML is missing.")

    html = html_path.read_text(encoding="utf-8")
    old_label = "ULTIMATE ENGLISH ACADEMY · 57.2"
    if old_label not in html:
        raise SystemExit("Expected 57.2 visible label was not found; refusing an unverified version promotion.")
    html = html.replace(old_label, "ULTIMATE ENGLISH ACADEMY · 100.0")
    html = html.replace("ARDYIL OFFLINE EDITION · 57.2", "ARDYIL OFFLINE EDITION · 100.0")
    html_path.write_text(html, encoding="utf-8")

    gradle_files = list(project.rglob("*.gradle")) + list(project.rglob("*.gradle.kts")) + list(project.rglob("*.toml"))
    code_updates = 0
    name_updates = 0
    for path in gradle_files:
        try:
            original = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        updated, count = re.subn(r"(?m)(\bversionCode\s*(?:=\s*)?)\d+", rf"\g<1>{VERSION_CODE}", original)
        code_updates += count
        updated, count = re.subn(r"(?m)(\bversionName\s*(?:=\s*)?['\"])[^'\"]+(['\"])", rf"\g<1>{VERSION_NAME}\2", updated)
        name_updates += count
        if updated != original:
            path.write_text(updated, encoding="utf-8")

    if code_updates < 1 or name_updates < 1:
        raise SystemExit(f"Could not promote Android metadata safely (versionCode updates={code_updates}, versionName updates={name_updates}).")

    remaining = []
    for path in gradle_files:
        try:
            source = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if re.search(r"(?m)\bversionCode\s*=?\s*5614\b", source) or re.search(r"(?m)\bversionName\s*=?\s*['\"]57\.2['\"]", source):
            remaining.append(str(path))
    if remaining:
        raise SystemExit("Legacy 57.2 version metadata remains in: " + ", ".join(remaining))

    verify_html = html_path.read_text(encoding="utf-8")
    if "ULTIMATE ENGLISH ACADEMY · 100.0" not in verify_html:
        raise SystemExit("Visible application label did not update to 100.0.")
    print(f"ARDYIL Android identity promoted: versionName {VERSION_NAME}, versionCode {VERSION_CODE}.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
