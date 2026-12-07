#!/usr/bin/env python3
"""Static and JavaScript-syntax regression checks for the ARDYIL 120.0 program."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

STYLE_ID = 'ardyil-120-learning-program-style'
SCRIPT_ID = 'ardyil-120-learning-program-script'

def fail(message: str) -> None:
    raise SystemExit(f"::error::ARDYIL 120.0 feature check failed: {message}")

def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: check-ardyil-120-features.py <packaged-index.html>")
    path = Path(sys.argv[1])
    if not path.is_file() or path.stat().st_size == 0:
        fail(f"Packaged HTML is missing or empty: {path}")
    html = path.read_text(encoding="utf-8")

    for element_id in (STYLE_ID, SCRIPT_ID):
        count = html.count('id="' + element_id + '"')
        if count != 1:
            fail(f"Expected exactly one {element_id}, found {count}")

    match = re.search(
        r'<script\b[^>]*\bid=["\']' + re.escape(SCRIPT_ID) +
        r'["\'][^>]*>([\s\S]*?)</script\s*>',
        html,
        re.IGNORECASE,
    )
    if not match:
        fail("The 120.0 learning-program script could not be extracted.")
    script = match.group(1)

    day_matches = re.findall(r'\{day:(\d+),week:(\d+),title:', script)
    day_ids = [int(day) for day, _ in day_matches]
    weeks = {int(week) for _, week in day_matches}
    if len(day_ids) != 30 or sorted(day_ids) != list(range(1, 31)):
        fail(f"Expected 30 unique day entries (1–30); found {len(day_ids)}.")
    if weeks != {1, 2, 3, 4, 5}:
        fail(f"Expected five learning weeks; found {sorted(weeks)}.")

    for token in (
        "state.ardyil120Program",
        "db.completedDays",
        "db.checklist",
        "db.completedLog",
        "function savePlan()",
        "state.xp",
        "state.coins",
        "function openProgram",
        "window.openArdyil120Program",
        "id=\"mistakeReviewDashboardCard\"",
        "function launchTool(tool)",
        "openAdaptiveReview",
        "openMistakeReview",
    ):
        if token not in script and token not in html:
            fail(f"Required program integration is missing: {token}")

    for token in (
        "day:1", "day:30", "focus:'Speaking'", "focus:'Vocabulary'",
        "focus:'Grammar'", "focus:'Listening'", "focus:'Reading'",
        "focus:'Writing'", "tool:'practice'", "tool:'dialog'",
        "tool:'listening'", "tool:'writing'", "tool:'mistakes'",
    ):
        if token not in script:
            fail(f"Required learning path coverage is missing: {token}")

    if re.search(r'https?://|fetch\s*\(|XMLHttpRequest|WebSocket|sendBeacon', script, re.I):
        fail("The offline learning program must not make network requests.")

    if "db.checklist[key].length!==3" not in script or "db.completedDays.push(dayNumber)" not in script:
        fail("Three-step completion and sequential progress controls are incomplete.")
    if "db.completedDays.includes(dayNumber)" not in script or "state.xp=Math.max" not in script:
        fail("Completion must be idempotent and award XP only once.")
    if "ARDYIL MOMENTUM · 30 HARI" not in script or "Program Momentum 30 Hari" not in script:
        fail("The user-facing Momentum program labels are missing.")

    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as temp:
        temp.write(script)
        js_path = temp.name
    try:
        result = subprocess.run(
            ["node", "--check", js_path],
            capture_output=True,
            text=True,
            check=False,
        )
    finally:
        Path(js_path).unlink(missing_ok=True)
    if result.returncode != 0:
        fail("JavaScript syntax validation failed:\n" + (result.stderr or result.stdout))

    # Parse every executable inline JavaScript block in the exact packaged WebView HTML.
    inline_scripts = re.findall(
        r'<script\b([^>]*)>([\s\S]*?)</script\s*>',
        html,
        flags=re.IGNORECASE,
    )
    executable_scripts = [
        (index, body)
        for index, (attributes, body) in enumerate(inline_scripts, start=1)
        if body.strip()
        and not re.search(
            r'\btype\s*=\s*["\'](?:application/json|application/ld\+json|text/template)["\']',
            attributes,
            re.IGNORECASE,
        )
    ]
    for index, body in executable_scripts:
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as temp:
            temp.write(body)
            inline_path = temp.name
        try:
            syntax = subprocess.run(
                ["node", "--check", inline_path],
                capture_output=True,
                text=True,
                check=False,
            )
        finally:
            Path(inline_path).unlink(missing_ok=True)
        if syntax.returncode != 0:
            diagnostic = syntax.stderr or syntax.stdout
            match = re.search(r'\.js:(\d+)', diagnostic)
            if match:
                line_number = int(match.group(1))
                source_lines = body.splitlines()
                source_line = source_lines[line_number - 1] if 0 < line_number <= len(source_lines) else ""
                diagnostic_lines = diagnostic.splitlines()
                caret_line = next((line for line in diagnostic_lines if "^" in line), "")
                column = caret_line.find("^") if caret_line else -1
                start = max(0, column - 70) if column >= 0 else 0
                end = min(len(source_line), column + 70) if column >= 0 else min(140, len(source_line))
                excerpt = repr(source_line[start:end])
                fail(
                    f"Packaged inline JavaScript block #{index}, line {line_number}, "
                    f"column {column} has a syntax error near {excerpt}:\n{diagnostic}"
                )
            fail(f"Packaged inline JavaScript block #{index} has a syntax error:\n{diagnostic}")

    print(
        "ARDYIL 120.0 feature check passed: 30 unique daily sessions, "
        "five weeks, offline-only execution, account-persisted checklist, "
        "sequential completion, XP/coin rewards, and JavaScript syntax."
    )
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
