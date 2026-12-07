#!/usr/bin/env python3
"""Static regression gate for the ARDYIL 57.0 packaged WebView interface."""
from pathlib import Path
import re
import sys

REQUIRED = [
    'id="ardyil-57-design-system"',
    'id="ardyil-57-sound-engine"',
    'id="ardyil-57-1-quiz-contrast"',
    'id="ardyil-57-2-accessibility"',
    'id="ardyil-120-command-center"',
    'id="ardyil120CommandCenter"',
    'id="ardyil-120-command-center-script"',
    'Learning Control Center',
    'data-ardyil-120-theme',
    'data-ardyil-120-action',
    '.ardyil120-metrics',
    '@media (prefers-reduced-motion: reduce)',
    '@media (prefers-contrast: more)',
    '@media (forced-colors: active)',
    'outline:3px solid Highlight!important',
    'transition-duration:0s!important',
    'id="ardyilSoundStyleSetting"',
    'id="ardyilSoundStyle"',
    'id="effectsToggle"',
    'id="effectsVolumeSetting"',
    'id="fontScaleSetting"',
    'body[data-ardyil-theme="ivory"]',
    'body[data-ardyil-theme="midnight"]',
    'body[data-ardyil-theme="amethyst"]',
    'body.darkmode',
    'body[data-ardyil-theme="ivory"] #study-quiz .surface',
    'body[data-ardyil-theme="midnight"] #study-quiz .surface',
    'body[data-ardyil-theme="amethyst"] #study-quiz .surface',
    'body[data-ardyil-theme="ivory"] #study-quiz #quizArea h3',
    '<button class="btn soft" id="quizNext" disabled>',
    'body[data-ardyil-theme="ivory"] #study-quiz #quizArea #quizNext.btn.soft:disabled',
    'body[data-ardyil-theme="midnight"] #study-quiz #quizArea #quizNext.btn.soft:disabled',
    'body[data-ardyil-theme="amethyst"] #study-quiz #quizArea #quizNext.btn.soft:disabled',
    'html body[data-ardyil-theme="ivory"] #study-quiz #quizArea button#quizNext.btn.soft:disabled',
    'html body[data-ardyil-theme="midnight"] #study-quiz #quizArea button#quizNext.btn.soft:disabled',
    'html body[data-ardyil-theme="amethyst"] #study-quiz #quizArea button#quizNext.btn.soft:disabled',
    'body[data-ardyil-theme="midnight"] #study-quiz #quizArea h3',
    'body[data-ardyil-theme="amethyst"] #study-quiz #quizArea h3',
    '.btn.primary',
    '.btn.soft',
    '.btn.ghost',
    '.quiz-choice',
    '.lesson-card',
    '.navbtn',
    'window.playUiSound=play',
    'ardyil57_sound_profile_v1',
    'effectsEnabled===false',
]
SOUND_KINDS = [
    "tap", "nav", "map", "open", "lesson", "panel", "bookmark", "coin",
    "xp", "success", "error", "intro", "complete", "correct", "wrong",
    "reveal", "chat", "step", "quizpass", "level", "celebrate", "streak",
]

def fail(message: str) -> None:
    raise SystemExit(f"::error::ARDYIL 120.0 UI check failed: {message}")

def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: check-ardyil-57-design.py <packaged-index.html>")
    path = Path(sys.argv[1])
    if not path.is_file():
        fail(f"Packaged HTML not found: {path}")
    html = path.read_text(encoding="utf-8")

    for token in REQUIRED:
        if token not in html:
            fail(f"Required design-system or sound token is missing: {token}")

    for kind in SOUND_KINDS:
        if not re.search(r"\b" + re.escape(kind) + r"\s*:", html):
            fail(f"Sound effect variation is missing: {kind}")

    for element_id in (
        "ardyil-57-design-system",
        "ardyil-57-sound-engine",
        "ardyil-57-1-quiz-contrast",
        "ardyil-57-2-accessibility",
        "ardyil-120-command-center",
        "ardyil120CommandCenter",
        "ardyil-120-command-center-script",
        "ardyilSoundStyleSetting",
        "ardyilSoundStyle",
    ):
        count = html.count('id="' + element_id + '"')
        if count != 1:
            fail(f"Expected one instance of {element_id}, found {count}")

    if "Karakter efek suara" not in html or "Lembut" not in html or "Klasik" not in html or "Ceria" not in html:
        fail("The offline sound-profile selector is incomplete.")
    if "ULTIMATE ENGLISH ACADEMY · 120.0" not in html:
        fail("The visible application version label was not updated to 120.0.")

    print("ARDYIL 120.0 static UI check passed: shared control tokens, three themes, text hierarchy, font-size setting, and 22 offline sound cues.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
