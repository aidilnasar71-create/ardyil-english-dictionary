#!/usr/bin/env python3
"""Release gate for the ARDYIL 100.0 visual layer and Android version identity."""
from pathlib import Path
import re
import sys

REQUIRED = [
    'id="ardyil-100-design-system"',
    '--ardyil100-radius-card: 22px',
    '--ardyil100-body-size: 15px',
    'body[data-ardyil-theme="ivory"]',
    'body[data-ardyil-theme="midnight"]',
    'body[data-ardyil-theme="amethyst"]',
    '--ardyil100-text:',
    '--ardyil100-muted:',
    'min-height: 44px',
    'outline: 3px solid var(--ardyil100-focus)',
    '@media (prefers-contrast: more)',
    '@media (prefers-reduced-motion: reduce)',
    '@media (forced-colors: active)',
    'env(safe-area-inset-left)',
    'env(safe-area-inset-right)',
]

def fail(message: str) -> None:
    raise SystemExit(f"::error::ARDYIL 100.0 validation failed: {message}")

def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: check-ardyil-100-design.py <android-project-dir> <packaged-index.html>")
    project = Path(sys.argv[1])
    html_path = Path(sys.argv[2])
    if not project.is_dir() or not html_path.is_file():
        fail("Android project directory or packaged HTML is missing.")
    html = html_path.read_text(encoding="utf-8")
    for token in REQUIRED:
        if token not in html:
            fail("Required 100.0 design token is missing: " + token)
    if html.count('id="ardyil-100-design-system"') != 1:
        fail("Expected exactly one 100.0 design system stylesheet.")
    if "ULTIMATE ENGLISH ACADEMY · 100.0" not in html:
        fail("Visible application version label is not 100.0.")

    gradle_files = list(project.rglob("*.gradle")) + list(project.rglob("*.gradle.kts")) + list(project.rglob("*.toml"))
    metadata = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in gradle_files)
    if not re.search(r"(?m)\bversionCode\s*=?\s*10001\b", metadata):
        fail("Android versionCode 10001 was not found.")
    if not re.search(r"(?m)\bversionName\s*=?\s*['\"]100\.0['\"]", metadata):
        fail("Android versionName 100.0 was not found.")
    print("ARDYIL 100.0 validation PASS: unified theme tokens, typography, touch targets, responsive safe areas, accessibility states, and Android package metadata.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
