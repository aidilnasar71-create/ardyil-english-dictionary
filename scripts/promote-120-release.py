#!/usr/bin/env python3
"""Promote the tested ARDYIL 100.0 candidate to package version 120.0."""
from pathlib import Path
import re
import sys

VERSION_NAME = "120.0"
VERSION_CODE = "12001"
OLD_LABEL = "ULTIMATE ENGLISH ACADEMY · 100.0"
NEW_LABEL = "ULTIMATE ENGLISH ACADEMY · 120.0"


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: promote-120-release.py <android-project-dir> <packaged-index.html>")
    project = Path(sys.argv[1])
    html_path = Path(sys.argv[2])
    if not project.is_dir() or not html_path.is_file():
        raise SystemExit("Android project directory or packaged HTML is missing.")

    html = html_path.read_text(encoding="utf-8")
    if html.count(OLD_LABEL) != 1:
        raise SystemExit("Expected exactly one verified 100.0 app label before promotion.")
    html = html.replace(OLD_LABEL, NEW_LABEL, 1)
    html = html.replace("ARDYIL OFFLINE EDITION · 100.0", "ARDYIL OFFLINE EDITION · 120.0")
    html_path.write_text(html, encoding="utf-8")

    gradle_files = list(project.rglob("*.gradle")) + list(project.rglob("*.gradle.kts")) + list(project.rglob("*.toml"))
    code_updates = 0
    name_updates = 0
    for path in gradle_files:
        try:
            original = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        updated, count = re.subn(r"(?m)(\bversionCode\s*(?:=\s*)?)10001\b", rf"\g<1>{VERSION_CODE}", original)
        code_updates += count
        updated, count = re.subn(r"(?m)(\bversionName\s*(?:=\s*)?['\"])100\.0(['\"])", rf"\g<1>{VERSION_NAME}\2", updated)
        name_updates += count
        if updated != original:
            path.write_text(updated, encoding="utf-8")

    if code_updates < 1 or name_updates < 1:
        raise SystemExit(
            "Could not safely promote package metadata "
            f"(versionCode updates={code_updates}, versionName updates={name_updates})."
        )

    remaining = []
    for path in gradle_files:
        try:
            source = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if re.search(r"(?m)\bversionCode\s*=?\s*10001\b", source) or re.search(r"(?m)\bversionName\s*=?\s*['\"]100\.0['\"]", source):
            remaining.append(str(path))
    if remaining:
        raise SystemExit("Old package metadata remains in: " + ", ".join(remaining))

    verify_html = html_path.read_text(encoding="utf-8")
    if verify_html.count(NEW_LABEL) != 1:
        raise SystemExit("Visible ARDYIL 120.0 identity did not validate.")
    print("ARDYIL Android identity promoted: versionName 120.0, versionCode 12001.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
