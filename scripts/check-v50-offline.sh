#!/usr/bin/env bash
set -euo pipefail
ROOT="$1"
HTML="$ROOT/ardyil50-offline.html"
[[ -s "$HTML" ]] || { echo "ARDYIL v50 source is missing." >&2; exit 1; }
python3 - "$HTML" <<'PY'
from pathlib import Path
import re, sys, subprocess, tempfile
source = Path(sys.argv[1]).read_text(encoding="utf-8")

def section(start, end):
    if start not in source or end not in source:
        raise SystemExit(f"Missing source section: {start}")
    return source.split(start, 1)[1].split(end, 1)[0]

lessons = section("const lessons=[", "let lessonFilter")
words = section("const words=[", "let flashIndex")
questions = section("const questions=[", "let quizSet")

lesson_count = len(re.findall(r'\{\s*["\']?id["\']?\s*:\s*["\']l\d+["\']', lessons))
word_count = len(re.findall(r'\[\s*["\'][^"\']+["\']\s*,\s*["\']', words))
question_count = len(re.findall(r'\{\s*["\']?q["\']?\s*:', questions))

assert lesson_count == 50, f"Expected 50 lessons, found {lesson_count}"
assert word_count == 50, f"Expected 50 vocabulary cards, found {word_count}"
assert question_count == 50, f"Expected 50 quiz questions, found {question_count}"

for marker in ['id="quizLength"', "quizSet.length-1", 'id="startRecord"', 'id="stopRecord"', 'id="recordPlayer"', "window.ArdyilNative.speak("]:
    assert marker in source, f"Missing feature marker: {marker}"
assert "done/50*100" in source and "50 pelajaran bertahap" in source

scripts = [x for x in re.findall(r'<script\b[^>]*>([\s\S]*?)</script\s*>', source, re.I) if x.strip()]
assert scripts, "No inline JavaScript application block"
with tempfile.TemporaryDirectory() as directory:
    for i, script in enumerate(scripts):
        path = Path(directory) / f"ardyil-{i}.js"
        path.write_text(script, encoding="utf-8")
        subprocess.run(["node", "--check", str(path)], check=True)

# Student backup isolation and validation guard.
for marker in [
    "function sanitizeBackupState(raw)",
    "function sanitizeBackupProfile(raw)",
    "backupVersion:2",
    "backupUsername&&backupUsername!==activeAccountId",
    "Progres dan profil saat ini akan diganti",
    "Cadangan ini milik akun"
]:
    assert marker in source, f"Missing student backup safety marker: {marker}"

print(f"ARDYIL v50 checks passed: {lesson_count} lessons, {word_count} vocabulary cards, {question_count} quiz questions, and {len(scripts)} script block(s).")
PY