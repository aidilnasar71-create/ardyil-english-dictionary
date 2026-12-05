#!/usr/bin/env python3
"""Set Android package metadata for the ARDYIL 100.0 release candidate."""
from pathlib import Path
import re
import sys

VERSION_NAME = "100.0"
VERSION_CODE = "100000"


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: prepare-ardyil-100-build.py <extracted-android-project-dir>")
    root = Path(sys.argv[1]).resolve()
    if not root.is_dir():
        raise SystemExit(f"Android project directory not found: {root}")

    files = list(root.rglob("*.gradle")) + list(root.rglob("*.gradle.kts"))
    if not files:
        raise SystemExit("No Gradle build files found.")

    name_hits = 0
    code_hits = 0
    for path in files:
        try:
            source = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        updated, code_n = re.subn(
            r"(?m)(\bversionCode\s*(?:=\s*)?)\d+",
            lambda match: match.group(1) + VERSION_CODE,
            source,
        )
        updated, name_n = re.subn(
            r"(?m)(\bversionName\s*(?:=\s*)?['\"])[^'\"]+(['\"])",
            lambda match: match.group(1) + VERSION_NAME + match.group(2),
            updated,
        )
        code_hits += code_n
        name_hits += name_n
        if updated != source:
            path.write_text(updated, encoding="utf-8")

    if code_hits < 1 or name_hits < 1:
        raise SystemExit(
            "Could not find both Android versionCode and versionName declarations "
            f"(versionCode matches={code_hits}, versionName matches={name_hits})."
        )

    merged = "\n".join(
        path.read_text(encoding="utf-8", errors="ignore") for path in files
    )
    if not re.search(r"\bversionCode\s*(?:=\s*)?100000\b", merged):
        raise SystemExit("Android versionCode 100000 was not applied.")
    if not re.search(r"\bversionName\s*(?:=\s*)?['\"]100\.0['\"]", merged):
        raise SystemExit("Android versionName 100.0 was not applied.")

    print(
        "ARDYIL Android release metadata configured: "
        "versionName 100.0, versionCode 100000. "
        "Application ID and signing configuration are preserved."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
