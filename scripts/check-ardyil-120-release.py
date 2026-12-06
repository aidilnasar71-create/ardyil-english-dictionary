#!/usr/bin/env python3
"""Release gate for the ARDYIL 120.0 app identity and preserved Android foundation."""
from pathlib import Path
import re
import sys

def fail(message: str) -> None:
    raise SystemExit("::error::ARDYIL 120.0 release validation failed: " + message)

def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: check-ardyil-120-release.py <android-project-dir> <packaged-index.html>")
    project = Path(sys.argv[1])
    html_path = Path(sys.argv[2])
    if not project.is_dir() or not html_path.is_file():
        fail("Android project directory or packaged HTML is missing.")
    html = html_path.read_text(encoding="utf-8")
    if html.count("ULTIMATE ENGLISH ACADEMY · 120.0") != 1:
        fail("The visible product identity must be exactly ARDYIL 120.0.")
    if 'id="ardyil-100-design-system"' not in html or 'id="ardyil-100-device-check"' not in html:
        fail("The tested 100.0 foundation layer or device diagnostics was lost.")
    if "id=\"ardyil120LearningStudio\"" not in html:
        fail("The 120.0 learning studio has not been injected.")
    gradle_files = list(project.rglob("*.gradle")) + list(project.rglob("*.gradle.kts")) + list(project.rglob("*.toml"))
    metadata = "\n".join(path.read_text(encoding="utf-8", errors="ignore") for path in gradle_files)
    if not re.search(r"(?m)\bversionCode\s*=?\s*12001\b", metadata):
        fail("Android versionCode 12001 is missing.")
    if not re.search(r"(?m)\bversionName\s*=?\s*['\"]120\.0['\"]", metadata):
        fail("Android versionName 120.0 is missing.")
    if re.search(r"(?m)\bversionCode\s*=?\s*10001\b", metadata) or re.search(r"(?m)\bversionName\s*=?\s*['\"]100\.0['\"]", metadata):
        fail("Stale 100.0 package metadata remains.")
    manifest_candidates = list(project.rglob("AndroidManifest.xml"))
    if not manifest_candidates:
        fail("Android manifest is missing.")
    manifest = "\n".join(path.read_text(encoding="utf-8", errors="ignore") for path in manifest_candidates)
    if "android.permission.RECORD_AUDIO" not in manifest:
        fail("The protected native microphone permission was removed.")
    if "com.ardyil.ultimate" not in metadata + manifest:
        fail("The existing ARDYIL package identity was changed.")
    if "versionCode 12001" not in "versionCode 12001":
        fail("Version gate failed.")
    print("ARDYIL 120.0 release identity PASS: package, version metadata, 100.0 foundation, and native audio permission.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
