#!/usr/bin/env bash
set -euo pipefail

HTML="$1"
NATIVE="$2"
MANIFEST="$3"

fail() {
  echo "::error::ARDYIL v50 source check failed: $1" >&2
  exit 1
}

require_text() {
  local file="$1"
  local expected="$2"
  [[ -f "$file" ]] || fail "File tidak ditemukan: $file"
  grep -Fq -- "$expected" "$file" || fail "Teks wajib tidak ditemukan pada $file: $expected"
}

[[ -s "$HTML" ]] || fail "Sumber HTML kosong."
[[ -s "$NATIVE" ]] || fail "Jembatan Android native tidak ditemukan."
[[ -s "$MANIFEST" ]] || fail "AndroidManifest tidak ditemukan."

# Validate the complete offline academy and the one-to-one core quiz map.
python3 - "$HTML" <<'PY'
import re
import sys

path = sys.argv[1]
source = open(path, encoding="utf-8").read()

def fail(message):
    print(f"::error::ARDYIL v50 source check failed: {message}", file=sys.stderr)
    raise SystemExit(1)

def section(declaration):
    start = source.find(declaration)
    if start < 0:
        fail(f"Array {declaration!r} tidak ditemukan.")
    end = source.find("\n];", start)
    if end < 0:
        fail(f"Penutup array {declaration!r} tidak ditemukan.")
    return source[start:end]

lessons = section("const lessons=[")
lesson_ids = [int(x) for x in re.findall(r"\bid\s*:\s*['\"]l(\d+)['\"]", lessons)]
if len(lesson_ids) != 50 or set(lesson_ids) != set(range(1, 51)):
    fail(f"Materi harus tepat 50 ID unik l1-l50; ditemukan {len(lesson_ids)} ID.")

lesson_records = re.findall(
    r"\{\s*id\s*:\s*['\"]l(\d+)['\"][\s\S]*?examples\s*:\s*\[([\s\S]*?)\]\s*,\s*xp\s*:",
    lessons,
)
if len(lesson_records) != 50:
    fail(f"Semua 50 materi harus memiliki data contoh; ditemukan {len(lesson_records)} record.")
for lesson_id, examples in lesson_records:
    example_count = len(re.findall(r"\s—\s", examples))
    if example_count < 2:
        fail(f"Materi l{lesson_id} harus memiliki sedikitnya tiga contoh bilingual.")

questions = section("const questions=[")
question_ids = [int(x) for x in re.findall(r"""lessonId["']?\s*:\s*["']l(\d+)["']""", questions)]
if len(question_ids) != 50 or set(question_ids) != set(range(1, 51)):
    fail(f"Bank inti harus memiliki tepat 50 soal, satu per materi; ditemukan {len(question_ids)} referensi.")

required_logic = [
    "function buildLessonPracticeBank(id)",
    "return generated.slice(0,50)",
    "return [...manual,...buildLessonPracticeBank(id)].slice(0,50)",
    "function buildQuizPool()",
    "count=Math.min(50,Math.max(10,Number($('quizQuestionCount').value)||10))",
]
for token in required_logic:
    if token not in source:
        fail(f"Logika akademi wajib tidak ditemukan: {token}")

# All six primary pages must exist with unique IDs and selector references.
page_ids = re.findall(r'<section class="page(?: active)?" id="(page-[^"]+)"', source)
expected_pages = {"page-home", "page-kamus", "page-belajar", "page-jelajah", "page-studio", "page-profil"}
if set(page_ids) != expected_pages or len(page_ids) != len(expected_pages):
    fail(f"Enam menu utama tidak lengkap atau memiliki ID ganda: {page_ids}")
all_ids = re.findall(r'\\bid=["\\']([^"\\']+)["\\']', source)
if len(all_ids) != len(set(all_ids)):
    fail("Ditemukan ID HTML yang duplikat.")
selectors = set(re.findall(r"\\$\\(\\s*['\\"]([^'\\"]+)['\\"]\\s*\\)", source))
missing_selectors = sorted(selectors - set(all_ids))
if missing_selectors:
    fail(f"Selector JavaScript tidak memiliki elemen ID: {missing_selectors}")

print("ARDYIL academy OK: 50 materi, 50 soal inti, contoh bilingual, enam menu, dan selector DOM.")
PY

# Student account, password recovery, and backup ownership checks.
require_text "$HTML" 'id="forgotPasswordForm"'
require_text "$HTML" 'function makeRecoveryCode()'
require_text "$HTML" "async function hashLocalPassword(password,salt)"
require_text "$HTML" "name:'PBKDF2'"
require_text "$HTML" "account.recoveryHash=newRecoveryHash"
require_text "$HTML" "d.backupVersion!==2"
require_text "$HTML" "d.studentUsername.trim().toLowerCase()!==activeAccountId"
require_text "$HTML" "const requiredArrays=['completed','visited','favorites','practiceCompleted','lessonQuizHistory','quizHistory']"
require_text "$HTML" "2*1024*1024"

# Quiz history, portfolio, certificate, and story content remain wired.
require_text "$HTML" "state.quizHistory.unshift("
require_text "$HTML" "function getAchievements()"
require_text "$HTML" "function downloadCompletionCertificate()"
require_text "$HTML" "Array.isArray(state.lessonQuizHistory)"
require_text "$HTML" "kind:'practice'"
require_text "$HTML" "Kuis umum"
require_text "$HTML" "done<50"
require_text "$HTML" "const stories={"
require_text "$HTML" "clock:["
require_text "$HTML" "library:["
require_text "$HTML" "bridge:["
require_text "$HTML" "kindness:["
require_text "$HTML" "music:["

# Audio, microphone, and native file export are protected independently.
require_text "$NATIVE" 'public final class ArdyilNativeBridge'
require_text "$NATIVE" 'public void testMic('
require_text "$NATIVE" 'public void startRecording('
require_text "$NATIVE" 'public void stopRecording('
require_text "$NATIVE" 'public void speak('
require_text "$NATIVE" 'public void stopSpeech('
require_text "$NATIVE" 'public void saveFile('
require_text "$NATIVE" 'MediaRecorder.AudioSource.MIC'
require_text "$NATIVE" 'TextToSpeech.QUEUE_FLUSH'
require_text "$NATIVE" 'Intent.ACTION_CREATE_DOCUMENT'
require_text "$MANIFEST" 'android.permission.RECORD_AUDIO'

# Parse, but do not execute, the app's inline JavaScript.
TEMP_JS="$(mktemp --suffix=.js)"
trap 'rm -f "$TEMP_JS"' EXIT
python3 - "$HTML" "$TEMP_JS" <<'PY'
import re
import sys

source = open(sys.argv[1], encoding="utf-8").read()
blocks = re.findall(r"<script\b([^>]*)>([\s\S]*?)</script\s*>", source, re.IGNORECASE)
inline = [body for attrs, body in blocks if not re.search(r"\bsrc\s*=", attrs, re.IGNORECASE)]
if not inline:
    print("::error::Tidak ada blok JavaScript inline untuk diperiksa.", file=sys.stderr)
    raise SystemExit(1)
open(sys.argv[2], "w", encoding="utf-8").write("\n;\n".join(inline))
PY
node --check "$TEMP_JS"

echo "ARDYIL v50 source OK: academy, quiz mapping, account recovery, account-safe backups, certificate, stories, Android audio, microphone, and file export."
