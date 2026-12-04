#!/usr/bin/env bash
set -euo pipefail
HTML="$1"
[[ -s "$HTML" ]] || { echo "::error::ARDYIL 57.0 HTML asset is missing." >&2; exit 1; }
require_text() {
  grep -Fq -- "$2" "$1" || { echo "::error::ARDYIL 57.0 requirement missing: $2" >&2; exit 1; }
}
require_text "$HTML" 'id="ardyil-57-0-design-system"'
require_text "$HTML" '--ardyil-action-bg'
require_text "$HTML" 'body[data-ardyil-theme] .btn{'
require_text "$HTML" 'min-height:46px!important'
require_text "$HTML" 'id="fontScaleSetting"'
require_text "$HTML" 'id="effectsVolumeSetting"'
require_text "$HTML" 'class="ardyil-sound-preview"'
require_text "$HTML" 'data-sfx="correct"'
require_text "$HTML" 'data-sfx="wrong"'
require_text "$HTML" 'data-sfx="mission"'
require_text "$HTML" 'data-sfx="achievement"'
require_text "$HTML" 'data-sfx="unlock"'
require_text "$HTML" 'function playUiSound(kind)'
require_text "$HTML" 'achievement:{notes:'
require_text "$HTML" 'notification:{notes:'
require_text "$HTML" 'unlock:{notes:'
python3 - "$HTML" <<'PY'
import re, sys
source = open(sys.argv[1], encoding="utf-8").read()
start = source.find('class="ardyil-sound-preview"')
end = source.find('</div>', start)
preview = source[start:end]
buttons = set(re.findall(r'<button\b[^>]*data-sfx="([^"]+)"', preview))
expected = {"tap", "correct", "wrong", "mission", "achievement", "unlock"}
if not expected.issubset(buttons):
    raise SystemExit("::error::Sound preview controls are incomplete: " + ", ".join(sorted(buttons)))
if source.count('id="ardyil-57-0-design-system"') != 1:
    raise SystemExit("::error::Design system stylesheet must be included exactly once.")
print("ARDYIL 57.0 static design/audio checks passed.")
PY
