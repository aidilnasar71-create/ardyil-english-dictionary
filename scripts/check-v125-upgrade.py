#!/usr/bin/env python3
"""Static release gate for the ARDYIL 125.0 offline dashboard upgrade."""
from pathlib import Path
import sys

REQUIRED = [
    'id="page-dashboard"',
    'id="ardyil125-learning-cockpit-style"',
    'id="ardyil125-learning-cockpit-script"',
    'panel.id = "ardyil125LearningCockpit"',
    'id="v125Focus"',
    'id="v125Goal"',
    'id="v125RecordSession"',
    'id="v125WeekDays"',
    'data-v125-route="map"',
    'data-v125-route="belajar"',
    'data-v125-route="kamus"',
    'data-v125-route="profil"',
    'ardyil_v125_study_plan_v1',
    'schemaVersion: 1',
    'prefers-reduced-motion:reduce',
    'var(--paper',
    'var(--ink',
]

def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: check-v125-upgrade.py <packaged-index.html>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    source = path.read_text(encoding="utf-8")
    missing = [token for token in REQUIRED if token not in source]
    if missing:
        raise SystemExit("ARDYIL 125.0 validation failed; missing: " + ", ".join(missing))
    if source.count('id="ardyil125-learning-cockpit-script"') != 1:
        raise SystemExit("ARDYIL 125.0 script must be injected exactly once.")
    if source.count('id="ardyil125-learning-cockpit-style"') != 1:
        raise SystemExit("ARDYIL 125.0 stylesheet must be injected exactly once.")
    start = source.find('id="ardyil125-learning-cockpit-script"')
    end = source.find("</script>", start)
    if "fetch(" in source[start:end]:
        raise SystemExit("The 125.0 offline planner must not make network requests.")
    print("ARDYIL 125.0 offline planner, local persistence, theme tokens and quick navigation: PASS.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
