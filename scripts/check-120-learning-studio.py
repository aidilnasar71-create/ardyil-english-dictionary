#!/usr/bin/env python3
"""Static release gate for ARDYIL 120.0 learning studio behavior."""
from pathlib import Path
import sys

TOKENS = [
    'id="ardyil120LearningStudio"',
    'id="ardyil-120-learning-studio-style"',
    'id="ardyil-120-learning-studio-script"',
    'id="ardyil120OpenGrammar"',
    'id="ardyil120OpenBuilder"',
    'id="ardyil120OpenPlanner"',
    'id="ardyil120StartGrammar"',
    'id="ardyil120QuestionTitle"',
    'id="ardyil120Choices"',
    'id="ardyil120BuilderTokens"',
    'id="ardyil120WeekGrid"',
    'id="ardyil120TaskList"',
    'version:1,grammar:',
    'id:"g24"',
    'id:"s08"',
    'function getStore()',
    'state.ardyil120',
    'function persist()',
    'if(typeof save==="function")save()',
    'window.ardyil120LearningSnapshot',
    'prefers-reduced-motion:reduce',
]

def fail(message: str) -> None:
    raise SystemExit("::error::ARDYIL 120.0 learning-studio check failed: " + message)

def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: check-120-learning-studio.py <packaged-index.html>")
    path = Path(sys.argv[1])
    if not path.is_file():
        fail("Packaged HTML is missing.")
    html = path.read_text(encoding="utf-8")
    for token in TOKENS:
        if token not in html:
            fail("Required learning studio token is missing: " + token)
    if html.count('id="ardyil120LearningStudio"') != 1:
        fail("Learning studio must be injected exactly once.")
    if html.count('id="ardyil-120-learning-studio-script"') != 1:
        fail("Learning studio script must be injected exactly once.")
    if html.count('id="ardyil-120-learning-studio-style"') != 1:
        fail("Learning studio stylesheet must be injected exactly once.")
    script = html[html.rfind('id="ardyil-120-learning-studio-script"'):]
    if "fetch(" in script or "XMLHttpRequest" in script or "WebSocket" in script:
        fail("The offline learning studio must not use network requests.")
    if "localStorage" in script:
        fail("New module progress must remain within the account-scoped application state and save() path.")
    print("ARDYIL 120.0 learning studio static checks PASS: offline question bank, sentence builder, weekly planner, and account-scoped progress.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
