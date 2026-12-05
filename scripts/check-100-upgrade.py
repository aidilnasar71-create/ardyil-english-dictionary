#!/usr/bin/env python3
"""Static regression gate for the ARDYIL 100.0 packaged WebView assets."""
from pathlib import Path
import re
import sys

REQUIRED = [
    'ULTIMATE ENGLISH ACADEMY · 100.0',
    'id="ardyil-100-design-system"',
    'id="ardyil100DeviceCenter"',
    'id="ardyil-100-device-check"',
    'id="ardyil100RunHealthCheck"',
    'id="ardyil100HealthReport"',
    'data-health-card="shell"',
    'data-health-card="storage"',
    'data-health-card="speech"',
    'data-health-card="microphone"',
    'data-health-card="export"',
    'window.ArdyilNative',
    'nativeBridge.speak',
    'nativeBridge.testMic',
    'nativeBridge.startRecording',
    'nativeBridge.stopRecording',
    'nativeBridge.saveFile',
    'window.localStorage.setItem',
    '@media(prefers-reduced-motion:reduce)',
    '@media(prefers-contrast:more)',
    '/* ARDYIL 100.0 — visible home and navigation redesign */',
    '#ardyilQuickAccess [data-go="map"]',
    '#ardyilQuickAccess [data-go="game"]',
    '#ardyilQuickAccess [data-go="dashboard"]',
    '#page-home #home-quick-launch',
    '#page-home #home-quick-launch button[data-ardyil-launch="dashboard"]',
    '#page-home .home-v2',
    '#page-home .guided-session-card',
    '@media(forced-colors:active)',
]


def fail(message: str) -> None:
    raise SystemExit(f"::error::ARDYIL 100.0 packaged asset check failed: {message}")


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: check-100-upgrade.py <packaged-index.html>")
    path = Path(sys.argv[1])
    if not path.is_file():
        fail(f"Packaged HTML not found: {path}")
    html = path.read_text(encoding="utf-8")

    for token in REQUIRED:
        if token not in html:
            fail(f"Required 100.0 asset token is missing: {token}")

    for element_id in (
        "ardyil-100-design-system",
        "ardyil100DeviceCenter",
        "ardyil-100-device-check",
        "ardyil100RunHealthCheck",
        "ardyil100HealthReport",
    ):
        count = html.count('id="' + element_id + '"')
        if count != 1:
            fail(f"Expected one instance of {element_id}, found {count}")

    if re.search(r"<script[^>]+src=['\"]https?://", html, flags=re.I):
        fail("A remote JavaScript dependency was introduced into the offline-first app.")
    device_script = html[html.rfind('id="ardyil-100-device-check"'):]
    if "fetch(" in device_script:
        fail("The device health check must not make network requests.")

    print(
        "ARDYIL 100.0 static asset check passed: version label, adaptive design, "
        "local diagnostics, offline-safe behavior, and protected native bridges."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
