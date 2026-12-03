#!/usr/bin/env bash
set -euo pipefail

HTML="$1"
NATIVE="$2"
MANIFEST="$3"
PATCHER="${4:-scripts/patch-kamus-native.py}"
AUDIO_CHECK="${5:-scripts/check-audio-core.sh}"
VERSION_PREPARER="${6:-scripts/prepare-playstore-build.sh}"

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
[[ -s "$PATCHER" ]] || fail "Skrip patch kamus tidak ditemukan."
[[ -s "$AUDIO_CHECK" ]] || fail "Pemeriksaan audio core tidak ditemukan."
[[ -s "$VERSION_PREPARER" ]] || fail "Skrip persiapan versi Android tidak ditemukan."
require_text "$HTML" "const ACCOUNTS_BACKUP_KEY='ardyil_student_accounts_backup_v1'"
require_text "$HTML" "function normalizeAccountStore(value)"
require_text "$HTML" "function readStoredAccounts(key,isBackup)"
require_text "$HTML" "function loadAccountStore()"
require_text "$HTML" "schemaVersion:1"
require_text "$NATIVE" 'settings.setAllowUniversalAccessFromFileURLs(false);'
require_text "$NATIVE" 'protected void onPause()'
require_text "$NATIVE" 'protected void onResume()'
require_text "$HTML" 'id="registerExperience"'
require_text "$HTML" 'id="registerTargetLevel"'
require_text "$HTML" 'function speakTutorNarration(text,locale='
require_text "$HTML" 'data-intro-slide="5"'
require_text "$HTML" 'narrateTutorStage();'
require_text "$NATIVE" 'findPreferredLocalVoice'
require_text "$NATIVE" 'voice.isNetworkConnectionRequired()'
require_text "$NATIVE" 'voice.getQuality()'
require_text "$NATIVE" 'textToSpeech.playSilentUtterance('
require_text "$NATIVE" 'textToSpeech.setPitch(1.0f);'
require_text "$HTML" 'id="appSplash"'
require_text "$HTML" 'id="dashboardAnalytics"'
require_text "$HTML" 'id="page-dashboard"'
require_text "$VERSION_PREPARER" 'versionCode -> 5610'
require_text "$VERSION_PREPARER" 'versionName -> 56.8'
require_text "$VERSION_PREPARER" 'versionCode 5610, versionName 56.8.'
require_text "$HTML" 'id="page-game"'

require_text "$HTML" 'const wordQuestExtraLevelData ='
require_text "$HTML" 'id="profileFrameGrid"'
require_text "$HTML" 'function renderProfileFrames()'
require_text "$HTML" 'id="ardyilCalendarDate"'
require_text "$HTML" 'id="notificationPickSound"'
require_text "$HTML" 'id="page-novel"'
require_text "$HTML" 'id="page-cerita"'
require_text "$HTML" 'id="page-komik"'
require_text "$NATIVE" 'public void pickReminderSound()'
require_text "$NATIVE" 'public void addCalendarEvent(String title'
require_text "$HTML" 'function checkWordQuestAnswer()'
require_text "$HTML" 'function wordQuestSelectLetter(index)'
require_text "$HTML" 'id="wordQuestShuffle"'
require_text "$HTML" 'function bindWordQuestSwipe()'
require_text "$HTML" 'id="ardyil-56-8-world-quest-calendar-frames"'
require_text "$HTML" 'Word Quest 56.8 readability: keep game instructions legible across all eight premium themes.'
require_text "$HTML" 'body[data-ardyil-theme] #page-game .wordquest-world-map-heading small{font-size:12px;line-height:1.6;color:var(--ink)}'
require_text "$HTML" 'body[data-ardyil-theme] #page-game .wordquest-clue.active small{color:var(--ink)}'
require_text "$HTML" 'body[data-ardyil-theme] #page-game .wordquest-feedback{font-size:13px;line-height:1.7;color:var(--ink)!important}'
require_text "$HTML" 'body[data-ardyil-theme] #page-game .wordquest-actions button{font-size:13px;line-height:1.35;min-height:48px}'

require_text "$HTML" 'id="wordQuestLevelSelect"'
require_text "$HTML" 'body[data-ardyil-theme] .ardyil-book-modal .abook-page>p{color:var(--ink)!important;font-size:15px!important;line-height:1.82!important;font-weight:600}'
require_text "$HTML" 'body[data-ardyil-theme] .ardyil-book-modal .abook-callout *{color:var(--ink)!important}'
require_text "$HTML" 'body[data-ardyil-theme] .ardyil-book-modal .abook-page>p{color:var(--ink)!important;font-size:15px!important;line-height:1.82!important;font-weight:600}'

require_text "$HTML" 'id="comicGenreFilters"'
require_text "$HTML" 'id="comicEpisodeReader"'
require_text "$HTML" 'id="ardyilQuickAccess"'
require_text "$HTML" 'id="comicStorylineStrip"'
require_text "$HTML" 'id="comicCharacterRoster"'
require_text "$HTML" 'data-comic-speaking='
require_text "$HTML" 'id="motivation365Card"'
require_text "$HTML" 'const motivationQuotes=motivationSeeds.flatMap'
require_text "$HTML" 'if(motivationQuotes.length!==365)'
require_text "$HTML" 'function renderDailyMotivation()'
require_text "$HTML" 'function comicBuildEpisodeQuiz'
require_text "$HTML" 'function comicSubmitEpisodeQuiz'
require_text "$HTML" 'data-comic-audio='
require_text "$HTML" 'id="comicEpisodeQuiz"'
require_text "$HTML" 'id:"p72"'
require_text "$HTML" 'id="page-fitur"'
require_text "$HTML" 'function renderDashboardAnalytics()'
require_text "$HTML" 'function translatePatternEnding('
require_text "$HTML" 'function tutorReply(q)'
require_text "$HTML" 'function renderGuidedStep()'
require_text "$HTML" 'function openAdaptiveReview()'
require_text "$HTML" 'function openBranchDialog()'
require_text "$HTML" 'function openListeningLab()'
require_text "$HTML" 'function openWritingCoach()'
require_text "$HTML" 'function openAdaptiveSkillMap()'
require_text "$HTML" '<details class="drawer-group" open data-default-open="true">'
require_text "$HTML" 'id="drawerSearchInput"'
require_text "$HTML" 'function getProgressSnapshot()'
require_text "$HTML" 'id="homeCompletedMeta"'
require_text "$HTML" 'ULTIMATE ENGLISH ACADEMY'
require_text "$HTML" '.drawer-search:focus-within'
require_text "$HTML" 'outline:none!important'
require_text "$HTML" 'id="wordQuestActiveClue"'
require_text "$HTML" 'id="wordQuestWorldMap"'
require_text "$HTML" 'function renderWordQuestWorldMap()'
require_text "$HTML" 'wordQuestScrollTo('
require_text "$HTML" 'const comicSupportingCastBySeries={'
require_text "$HTML" 'const comicStoryProfiles={'
require_text "$HTML" 'id="wordQuestSelection"'
require_text "$HTML" 'id="wordQuestGuessProgress"'
require_text "$HTML" 'chip.dataset.removePosition=String(position)'
require_text "$HTML" 'function comicSceneSvg(series,panel,panelIndex,episodeIndex)'
require_text "$HTML" 'class="comic-scene-illustration"'
require_text "$HTML" 'function filterDrawerItems()'
require_text "$HTML" 'data-keywords="komik comic webtoon cerita story speaking pronunciation pelafalan audio"'
require_text "$HTML" 'function getHomeRecommendedLesson()'
require_text "$HTML" 'function wordQuestDailyChallenge()'
require_text "$HTML" 'function renderWordQuestDaily()'
require_text "$HTML" 'id="homePersonalFeed"'
require_text "$HTML" 'id="homeContinueLearning"'
require_text "$HTML" 'id="registerEnglishLevel"'
require_text "$HTML" 'id="registerFocusSkill"'
require_text "$HTML" 'id="registerLearningStyle"'
require_text "$HTML" 'id="registerDailyTime"'
require_text "$HTML" 'id="registerConfidence"'
require_text "$HTML" 'id="page-map"'
require_text "$HTML" 'function renderJourneyMap()'
require_text "$HTML" 'function startStudentGuide(index)'
require_text "$HTML" 'function prepareRegistrationWizard()'
require_text "$HTML" 'function playUiSound(kind)'
require_text "$HTML" 'id="splashNext"'
require_text "$HTML" "window.ArdyilNative.speak(phrase,locale,.97,1)"
require_text "$HTML" 'data-intro-interactive="true"'
require_text "$HTML" 'id="splashSentenceFeedback"'
require_text "$HTML" 'id="splashSentenceHint"'
require_text "$HTML" '.intro-word{animation:none!important;transition:none!important}'
require_text "$HTML" 'body.effects-off .intro-word{animation:none!important;transition:none!important}'
require_text "$HTML" "ardyil_cinematic_intro_seen_v3"
require_text "$HTML" 'id="splashReturning"'
require_text "$HTML" 'id="splashProgressBar"'
require_text "$HTML" 'window.__ARDYIL_DISABLE_INTRO_AUTOPLAY__'
require_text "$HTML" 'id="journeyWorlds"'
require_text "$HTML" 'data-journey-lesson'
require_text "$HTML" "function ensureGuidedLearningState()"
require_text "$HTML" "function startGuidedSession()"
require_text "$HTML" "function startGuidedSessionPrompt()"
require_text "$HTML" 'id="guidedSessionCard"'
require_text "$HTML" 'id="startGuidedSessionButton"'
require_text "$HTML" 'id="aiglsStartGuidedPractice"'
require_text "$HTML" 'id="aiglsQuestionNext"'
require_text "$HTML" "const ardyilBaseRecommendedLesson = getHomeRecommendedLesson;"
require_text "$HTML" "percent>=80"
require_text "$HTML" "function renderAiglsQuestion(question,index,total,mode,run,lesson)"
require_text "$HTML" "questionIndexes:[...run.questionIndexes]"
require_text "$HTML" "answered:run.answered,selectedAnswer:run.selectedAnswer"
require_text "$HTML" "gl.currentRun=null"
require_text "$HTML" "data-aigls-question"
require_text "$HTML" "function persistStage()"
require_text "$HTML" 'id="learningIntelligencePanel"'
require_text "$HTML" 'function getLearningIntelligenceSnapshot(recordsOverride)'
require_text "$HTML" 'function renderLearningIntelligence()'
require_text "$HTML" 'ARDYIL 56.8 · ADAPTIVE LEARNING INTELLIGENCE'
require_text "$HTML" 'ARDYIL 56.8 — COMPLETE MULTI-PAGE CURRICULUM'
require_text "$HTML" 'const ARDYIL_LESSON_DEEP = {'
require_text "$HTML" 'function ardyilCoreBookPages(lesson,guide)'
require_text "$HTML" 'function ardyilCefrPages(band,topic,deep)'
require_text "$HTML" 'function ardyilOpenBookReader(title,pages,onDone,onPage)'
require_text "$HTML" 'a1-vowels-consonants'
require_text "$HTML" 'a1-sentence-foundation'
require_text "$HTML" 'function ardyilCefrQuizQuestions(band,topic,deep)'
require_text "$HTML" 'a1-everyday-vocabulary'
require_text "$HTML" 'a1-basic-expressions'
require_text "$HTML" 'a1-articles-determiners'
require_text "$HTML" 'a1-wh-questions'
require_text "$HTML" 'const ardyilCefrSkillPaths = ['
require_text "$HTML" 'function openArdyilSkillPath(id)'
require_text "$HTML" 'function openArdyilSpecialty(id)'
require_text "$HTML" 'function ardyilCefrPages(band,topic,deep)'
require_text "$HTML" "window.ARDYIL_CURRICULUM_STATS={" 
require_text "$HTML" "cefrDeepTopicIds:Object.keys(ARDYIL_CEFR_DEEP)"
require_text "$HTML" "window.ARDYIL_CURRICULUM_VERSION='56.8'"
require_text "$HTML" 'id="splashWelcomeLine"'
require_text "$HTML" 'id="ardyilBackAction"'
require_text "$HTML" 'id="ardyilHomeAction"'
require_text "$HTML" 'Yakin keluar dari APK ARDYIL?'
require_text "$HTML" 'window.ardyilHandleSystemBack=handleBack'
require_text "$NATIVE" 'public void closeApp()'
require_text "$NATIVE" 'window.ardyilHandleSystemBack'
require_text "$HTML" "const lastPageKey='ardyil_last_page_51_9'"
require_text "$HTML" 'function persistLastPage(name)'
require_text "$HTML" 'function maybeRestoreLastPage()'
require_text "$HTML" 'window.ARDYIL_RESTORE_LAST_PAGE=maybeRestoreLastPage'
require_text "$HTML" "event.key==='Escape'"



# Validate the complete offline academy and the one-to-one core quiz map.
python3 - "$HTML" <<'PY'
import ast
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
lesson_ids = [int(x) for x in re.findall(r"""["']?id["']?\s*:\s*["']l(\d+)["']""", lessons)]
if len(lesson_ids) != 50 or len(set(lesson_ids)) != 50 or set(lesson_ids) != set(range(1, 51)):
    fail(f"Materi harus tepat 50 ID unik l1-l50; ditemukan {len(lesson_ids)} ID.")

lesson_records = re.findall(
    r"""\{\s*["']?id["']?\s*:\s*["']l(\d+)["'][\s\S]*?["']?examples["']?\s*:\s*\[([\s\S]*?)\]\s*,\s*["']?xp["']?\s*:""",
    lessons,
)
if len(lesson_records) != 50 or {int(record[0]) for record in lesson_records} != set(range(1, 51)):
    fail(f"Semua 50 materi harus memiliki data contoh; ditemukan {len(lesson_records)} record.")
for lesson_id, examples in lesson_records:
    example_count = len(re.findall(r"\s—\s", examples))
    if example_count < 3:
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


# Ten app pages include a standalone dashboard, feature center and Word Quest.
page_ids = re.findall(r'<section class="page(?: active)?" id="(page-[^"]+)"', source)
expected_pages = {"page-home", "page-dashboard", "page-fitur", "page-map", "page-kamus", "page-belajar", "page-jelajah", "page-studio", "page-novel", "page-cerita", "page-komik", "page-game", "page-profil"}
if set(page_ids) != expected_pages or len(page_ids) != len(expected_pages):
    fail(f"Sepuluh halaman aplikasi tidak lengkap atau memiliki ID ganda: {page_ids}")

home_start = source.find('<section class="page active" id="page-home">')
home_end = source.find('<section class="page" id="page-dashboard">', home_start)
home_source = source[home_start:home_end]
home_actions = re.findall(r'<button class="home-action ', home_source)
if len(home_actions) != 0:
    fail(f"Beranda tidak boleh memiliki tombol navigasi kategori; ditemukan {len(home_actions)}.")

wordquest_start = source.find("const wordQuestLevels=[")
wordquest_end = source.find("let wordQuestActiveLevel=", wordquest_start)
if wordquest_start < 0 or wordquest_end < 0:
    fail("Data Word Quest tidak ditemukan.")
wordquest_source = source[wordquest_start:wordquest_end]
wordquest_ids = re.findall(r"id:'(wq-0[1-5])'", wordquest_source)
if len(wordquest_ids) != 5 or len(set(wordquest_ids)) != 5:
    fail(f"Word Quest harus mempertahankan lima level fondasi unik; ditemukan {wordquest_ids}.")
extra_match = re.search(r"const wordQuestExtraLevelData = (\\[.*?\\]);\\s*const wordQuestCrosswordBank", wordquest_source, re.S)
if not extra_match:
    fail("Bank ekspansi Word Quest 56.8 tidak ditemukan.")
try:
    extra_levels = json.loads(extra_match.group(1))
except Exception as exc:
    fail(f"Bank ekspansi Word Quest bukan JSON valid: {exc}")
if len(extra_levels) != 196 or len(wordquest_ids) + len(extra_levels) != 201:
    fail(f"Word Quest harus memuat 201 level offline; ditemukan {len(wordquest_ids) + len(extra_levels)}.")
for feature in ['id="comicGenreFilters"', 'id="comicSearch"', 'id="comicSpotlight"', 'comic-vertical-panel', 'id="comicPrevEpisode"', 'id="comicNextEpisode"']:
    if feature not in source:
        fail(f"Fitur Comic Universe tidak ditemukan: {feature}")

# All ten pages and five learning tools are reachable through the six-group three-dot drawer.
groups = re.findall(r'<details class="drawer-group"(?: open)? data-default-open="(?:true|false)">', source)
if len(groups) != 6 or source.count('class="drawer-chevron"') != 6:
    fail(f"Drawer harus memiliki enam grup accordion yang lengkap; ditemukan {len(groups)} grup.")
if source.count('<details class="drawer-group" open data-default-open="true">') != 2:
    fail("Grup Mulai & Belajar serta Dashboard & Profil harus terbuka secara default.")
for token in ['id="drawerJourneyCard"', 'id="drawerContinueLearning"', "function renderDrawerJourney()", "guidedTourVersion=3", 'id="effectsVolumeSetting"', 'id="effectsVolumeValue"', 'id="soundTestButton"', 'function runDrawerAction(action)', 'function openLearningHistorySummary()']:
    if token not in source:
        fail(f"Alur menu dan panduan 56.8 tidak ditemukan: {token}")
if 'homeProgressMeta' not in source or 'homeCompletedMeta' not in source or 'JALUR BERURUTAN' not in source:
    fail("Ringkasan progres harus membedakan jalur berurutan dan jumlah materi selesai total.")
if '<nav class="bottomnav"' in source or re.search(r'<button class="navbtn', source):
    fail("Bottom navigation must be removed; use the three-dot drawer.")
drawer_ids = re.findall(r'<button class="drawer-link"[^>]*data-page="([^"]+)"', source)
expected_drawer = {"home", "dashboard", "map", "belajar", "kamus", "profil", "jelajah", "studio", "game", "fitur"}
if set(drawer_ids) != expected_drawer or len(drawer_ids) != 10:
    fail(f"Drawer harus memiliki sepuluh halaman unik: {drawer_ids}")
drawer_actions = re.findall(r'<button class="drawer-link"[^>]*data-drawer-action="([^"]+)"', source)
expected_drawer_actions = {"daily", "achievements", "history", "guide", "sound", "accessibility", "curriculum", "comic", "analytics-export", "focus"}
if set(drawer_actions) != expected_drawer_actions or len(drawer_actions) != 10:
    fail(f"Drawer harus memiliki sepuluh akses cepat personal: {drawer_actions}")
if "effectsVolume:80" not in source or "guidedTourVersion=3" not in source:
    fail("Preferensi volume atau panduan navigasi versi 56.8 tidak ditemukan.")
tool_ids = re.findall(r'<button class="drawer-link"[^>]*data-tool="([^"]+)"', source)
expected_tools = {"review", "dialog", "listening", "writing", "skill"}
if set(tool_ids) != expected_tools or len(tool_ids) != 5:
    fail(f"Drawer harus memiliki lima alat belajar: {tool_ids}")
tool_cards = re.findall(r'data-tool-card="([^"]+)"', source)
if set(tool_cards) != expected_tools or len(tool_cards) != 5:
    fail(f"Halaman fitur harus memuat lima alat aktif: {tool_cards}")
feature_section = source[source.find('<section class="page" id="page-fitur">'):source.find('<section class="page" id="page-map">')]
if "BELUM AKTIF" in feature_section:
    fail("Halaman Fitur Belajar masih menampilkan rekomendasi yang belum diterapkan.")
for token in ['id="menuToggle"', 'id="navDrawerBackdrop"', 'id="navDrawer"', 'function openNavDrawer()', "function closeNavDrawer()"]:
    if token not in source:
        fail(f"Navigasi drawer tidak lengkap: {token}")
if "function go(page,mode)" not in source or "b.dataset.page===page" not in source:
    fail("Handler navigasi go(page,mode) tidak ditemukan atau tidak mengaktifkan menu yang dipilih.")

# Video files and players are intentionally excluded from the app.
for forbidden in (r"<video\b", r"\.mp4\b", r"data-film=", r"offlineVideo", r"offlineFilmGrid", r"media/"):
    if re.search(forbidden, source, re.IGNORECASE):
        fail(f"Referensi video yang dilarang masih ada: {forbidden}")

# Stage 4 learning campus and comic starter library.
campus_start = source.find("const campusTracks=[")
campus_end = source.find("const comicSeries=[", campus_start)
if campus_start < 0 or campus_end < 0:
    fail("Data Learning Campus atau Comic Universe tidak ditemukan.")
campus_source = source[campus_start:campus_end]
track_ids = re.findall(r"id:'(sd|smp|sma|university|professional)',title:", campus_source)
if len(track_ids) != 5 or set(track_ids) != {"sd", "smp", "sma", "university", "professional"}:
    fail(f"Learning Campus harus memiliki lima jalur unik: {track_ids}")
unit_ids = re.findall(r"id:'((?:sd|smp|sma|university|professional)-\d{2})'", campus_source)
if len(unit_ids) != 40 or len(set(unit_ids)) != 40:
    fail(f"Learning Campus harus memiliki 40 unit unik; ditemukan {len(unit_ids)}.")
for token in ['id="study-campus"', 'id="campusUnitGrid"', 'id="campusQuizChoices"', "function renderCampus()", "function openCampusUnit("]:
    if token not in source:
        fail(f"Komponen Learning Campus tidak ditemukan: {token}")

comic_start = source.find("const comicSeries=[")
comic_end = source.find("function applyExperiencePreferences()", comic_start)
if comic_start < 0 or comic_end < 0:
    fail("Data Comic Universe tidak ditemukan.")
comic_source = source[comic_start:comic_end]
series_ids = re.findall(r"id:'([a-z][a-z0-9_-]*)',title:", comic_source)
if len(series_ids) != 20 or len(set(series_ids)) != 20:
    fail(f"Comic Universe harus memiliki tepat 20 seri unik: {series_ids}")
episode_groups = re.findall(r"episodes:\[([\s\S]*?)\],words:", comic_source)
if len(episode_groups) != 20:
    fail(f"Comic Universe harus memiliki 20 paket data seri; ditemukan {len(episode_groups)}.")
base_episode_counts = [len(re.findall(r"'[^']+'", group)) for group in episode_groups]
episode_additions = re.search(r"const comicEpisodeAdditions=\{([\s\S]*?)\};", comic_source)
if not episode_additions:
    fail("Penambahan episode pada delapan seri awal tidak ditemukan.")
added_episode_groups = re.findall(r"([a-z]+):\[([^\]]+)\]", episode_additions.group(1))
if len(added_episode_groups) != 8 or any(len(re.findall(r"'[^']+'", group)) != 2 for _, group in added_episode_groups):
    fail("Delapan seri awal harus masing-masing mendapat dua episode tambahan.")
if base_episode_counts[:8] != [8] * 8 or base_episode_counts[8:] != [10] * 12:
    fail(f"Setiap seri harus menghasilkan 10 episode setelah penambahan; data dasar: {base_episode_counts}.")
word_groups = re.findall(r"words:\[([\s\S]*?)\]\}", comic_source)
if len(word_groups) != 20 or [len(re.findall(r"\['[^']+'", group)) for group in word_groups[8:]] != [10] * 12:
    fail("Dua belas seri tambahan harus memiliki sepuluh kosakata bilingual.")
word_additions = re.search(r"const comicWordAdditions=\{([\s\S]*?)\};", comic_source)
if not word_additions or len(re.findall(r"\b[a-z]+:\[", word_additions.group(1))) != 8:
    fail("Kosakata tambahan untuk delapan seri awal tidak lengkap.")
if "comicSeries.push(...comicAdditionalSeries)" not in comic_source:
    fail("Dua belas seri tambahan tidak disambungkan ke katalog.")
if "comicNarrativeBeats=[" not in comic_source or len(re.findall(r"\{title:'", comic_source[comic_source.find("const comicNarrativeBeats=["):])) < 10:
    fail("Sepuluh bab narasi bilingual belum tersedia.")
for token in ["function comicBuildEpisodePanels(", "function comicUpdateReadingProgress(", "function normalizeComicReadingProgress(", 'id="comicReadProgressFill"', 'data-comic-page="']:
    if token not in source:
        fail(f"Pembaca Webtoon 30 halaman tidak lengkap: {token}")
if "function openComicEpisode(" not in source or "function renderComicSeries()" not in source:
    fail("Pembaca komik bilingual belum terhubung.")

# Stage 5 reading and practice modules must be real, populated offline data.
required_playground = [
    'id="study-playground"', 'id="dailyQuestCard"', 'id="playNovel"',
    'id="playPuzzle"', 'id="playMath"', 'id="playPhrases"',
    "function renderDailyQuest()", "function recordDailyWordReview(",
    "function startWordPuzzle()", "function startMathChallenge()",
    "function renderPhrases()", "function applyDictionaryTheme()",
]
for token in required_playground:
    if token not in source:
        fail(f"Modul Stage 5 tidak ditemukan atau belum tersambung: {token}")

def js_array_segment(declaration, next_declaration):
    start = source.find(declaration)
    end = source.find(next_declaration, start + len(declaration))
    if start < 0 or end < 0:
        fail(f"Data array tidak ditemukan: {declaration}")
    return source[start:end]

novel_source = js_array_segment("const novelChapters=[", "let novelIndex=")
novel_chapters = re.findall(r"\{title:'[^']+'", novel_source)
if len(novel_chapters) != 5:
    fail(f"Novel Reader harus memiliki lima bab; ditemukan {len(novel_chapters)}.")
puzzle_source = js_array_segment("const puzzleQuestions=[", "let puzzleIndex=")
if len(re.findall(r"\{q:'", puzzle_source)) != 5:
    fail("Word Puzzle harus memiliki lima soal offline.")
math_source = js_array_segment("const mathQuestions=[", "let mathIndex=")
if len(re.findall(r"\{q:'", math_source)) != 5:
    fail("Math in English harus memiliki lima soal offline.")
phrase_source = js_array_segment("const phraseItems=[", "let activePhraseCategory=")
phrase_ids = re.findall(r"id:'(p\d+)'", phrase_source)
if len(phrase_ids) != 24 or len(set(phrase_ids)) != 24:
    fail(f"Phrase Library harus memiliki 24 ID ungkapan unik; ditemukan {len(phrase_ids)}.")
if "state.dailyQuest={date:now,quickQuizDone:false,reviewedWords:[],storyDone:false,rewarded:false}" not in source:
    fail("Misi harian tidak direset saat pergantian hari.")
if "function completeDailyQuestIfReady()" not in source or "award(25,10)" not in source:
    fail("Hadiah misi harian belum terhubung.")
if "restored.novelCompleted" not in source or "restored.phraseFavorites" not in source or "restored.dailyQuest=" not in source:
    fail("Backup belum menyimpan dan memvalidasi progres modul Stage 5.")
if "document.body.classList.toggle('darkmode',!!state.dark)" not in source or "applyDictionaryTheme()" not in source:
    fail("Tema global utama dan kamus belum disinkronkan.")

story_buttons = re.findall(r'data-story-open="([^"]+)"', source)
expected_stories = {"clock", "library", "bridge", "kindness", "music"}
if set(story_buttons) != expected_stories or len(story_buttons) != len(expected_stories):
    fail(f"Lima tombol cerita harus terhubung ke lima cerita: {story_buttons}")
# IDs repeated inside dynamic modal/page templates are safe because only one
# template is mounted at a time. Enforce uniqueness on the literal document markup.
static_html = source.split("<script", 1)[0]
static_ids = re.findall(r"""\bid=["']([^"']+)["']""", static_html)
if len(static_ids) != len(set(static_ids)):
    fail("Ditemukan ID HTML statis yang duplikat.")
# Keep every literal/dynamic ID available to the selector cross-check.
all_ids = set(re.findall(r"""\bid=["']([^"']+)["']""", source))
selectors = set(re.findall(r"""\$\(\s*['"]([^'"]+)['"]\s*\)""", source))
missing_selectors = sorted(selectors - all_ids)
if missing_selectors:
    fail(f"Selector JavaScript tidak memiliki elemen ID: {missing_selectors}")


# The 50 authored questions must map one-to-one to the right lesson and valid options.
question_source = section("const questions=[")
question_blocks = re.findall(r"\{[^{}]*\}", question_source)
core_questions = {}
for block in question_blocks:
    lesson_match = re.search(r"""["']?lessonId["']?\s*:\s*["']l(\d+)["']""", block)
    if not lesson_match:
        continue
    lesson_id = int(lesson_match.group(1))
    q_match = re.search(r"""["']?q["']?\s*:\s*(['"])([\s\S]*?)\1""", block)
    options_match = re.search(r"""["']?a["']?\s*:\s*(\[[\s\S]*?\])""", block)
    correct_match = re.search(r"""["']?c["']?\s*:\s*(\d+)""", block)
    why_match = re.search(r"""["']?why["']?\s*:\s*(['"])([\s\S]*?)\1""", block)
    if not q_match or not options_match or not correct_match or not why_match:
        fail(f"Soal inti l{lesson_id} memiliki kolom yang tidak lengkap.")
    try:
        options = ast.literal_eval(options_match.group(1))
    except (ValueError, SyntaxError):
        fail(f"Opsi soal inti l{lesson_id} tidak dapat dibaca.")
    correct = int(correct_match.group(1))
    if len(options) != 4 or len(set(options)) != 4 or correct < 0 or correct >= 4:
        fail(f"Soal inti l{lesson_id} harus memiliki empat opsi unik dan indeks jawaban valid.")
    core_questions[lesson_id] = {
        "q": q_match.group(2),
        "options": options,
        "correct": correct,
        "why": why_match.group(2),
    }
if len(question_blocks) != 50 or set(core_questions) != set(range(1, 51)):
    fail(f"Bank soal inti harus memetakan tepat satu soal ke l1-l50; ditemukan {len(core_questions)} pemetaan.")
if core_questions[1]["options"][core_questions[1]["correct"]] != "I learn English.":
    fail("Soal materi 1 tidak menguji pola Subject + Verb + Object.")
if "very" not in core_questions[8]["q"].lower() or core_questions[8]["options"][core_questions[8]["correct"]] != "She is very helpful.":
    fail("Soal materi 8 tidak menguji penggunaan very dengan adjective.")
if "what do you mean" not in core_questions[9]["q"].lower():
    fail("Soal materi 9 harus menguji ungkapan speaking harian, bukan materi had better.")
if "had better" not in core_questions[5]["q"].lower() and "had better" not in core_questions[5]["options"][core_questions[5]["correct"]].lower():
    fail("Soal materi 5 tidak menguji should/had better.")

print("ARDYIL academy OK: 50 materi, 50 soal inti, dashboard terpisah, peta, Word Quest, komik, enam tab utama, dan selector DOM.")
PY

# Stage 1 premium UI system: verify the visual foundation covers main and dictionary screens.
require_text "$HTML" 'ARDYIL GLOBAL DESIGN SYSTEM — STAGE 1'
require_text "$HTML" '.btn.primary{background:linear-gradient'
require_text "$HTML" '.bottomnav{left:50%'
require_text "$HTML" '.navbtn.active .nicon{background:linear-gradient'
require_text "$HTML" '@media(prefers-reduced-motion:reduce)'
require_text "$PATCHER" 'ARDYIL WORD STUDIO — MATCHING GLOBAL DESIGN SYSTEM'
require_text "$PATCHER" '.tabs{gap:7px;'
require_text "$PATCHER" '.tab.active{background:linear-gradient'

require_text "$HTML" 'id="dashProfessionalAnalytics"'
require_text "$HTML" 'id="home-quick-launch"'
require_text "$HTML" 'class="comic-webtoon-bubble"'
require_text "$HTML" 'class="comic-webtoon-translation"'
require_text "$HTML" 'const ARDYIL_PATTERN_LIBRARY_LIMIT=10000'
require_text "$HTML" 'function tutorExtendedLocalAnswer(query,tokens)'
require_text "$HTML" 'data-drawer-action="analytics-export"'
require_text "$PATCHER" 'dictionary_target = int(os.environ.get("ARDYIL_DICTIONARY_TARGET", "10000"))'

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
require_text "$HTML" 'src="kamus.html"'
require_text "$HTML" "const campusTracks=["
require_text "$HTML" "const comicSeries=["
require_text "$HTML" "function shareArdyilText(title,text)"
require_text "$HTML" 'id="study-playground"'
require_text "$HTML" 'id="dailyQuestCard"'
require_text "$HTML" "const novelChapters=["
require_text "$HTML" "const puzzleQuestions=["
require_text "$HTML" "const mathQuestions=["
require_text "$HTML" "const phraseItems=["
require_text "$HTML" "function ensureDailyQuest()"
require_text "$HTML" "function completeDailyQuestIfReady()"
require_text "$HTML" "function recordDailyWordReview("
require_text "$HTML" "function applyDictionaryTheme()"
require_text "$PATCHER" ".darkmode{--ink:#f3effb"
require_text "$HTML" 'id="reducedMotionToggle"'
require_text "$HTML" 'id="effectsToggle"'
require_text "$HTML" 'id="fontScaleSetting"'
require_text "$HTML" 'id="ardyilThemeSetting"'
require_text "$HTML" 'body[data-ardyil-theme] #menuToggle{width:44px;min-width:44px;height:44px;min-height:44px;flex:0 0 44px;display:grid;place-items:center;padding:0}'
require_text "$HTML" 'data-ardyil-theme="ivory"'
require_text "$HTML" "designTheme:'ivory'"
require_text "$HTML" 'ardyil52-signature-styles'
require_text "$HTML" 'ARDYIL SIGNATURE DESIGN SYSTEM 56.8'
require_text "$HTML" 'font-family:var(--ardyil-display)'
require_text "$HTML" 'id="learnerTrackPref"'
require_text "$PATCHER" "window.ArdyilNative.speak"
require_text "$PATCHER" "window.ArdyilNative.startRecording"
require_text "$PATCHER" "window.ArdyilNative.stopRecording"
require_text "$PATCHER" "window.ardyilNativeRecordComplete=function"

# Audio, microphone, and native file export are protected independently.
require_text "$NATIVE" 'public final class ArdyilNativeBridge'
require_text "$NATIVE" 'public void testMic('
require_text "$NATIVE" 'public void startRecording('
require_text "$NATIVE" 'public void stopRecording('
require_text "$NATIVE" 'public void speak('
require_text "$NATIVE" 'public void stopSpeech('
require_text "$NATIVE" 'public void saveFile('
require_text "$NATIVE" 'public void shareText('
require_text "$NATIVE" 'MediaRecorder.AudioSource.MIC'
require_text "$NATIVE" 'TextToSpeech.QUEUE_FLUSH'
require_text "$NATIVE" 'Intent.ACTION_CREATE_DOCUMENT'
require_text "$MANIFEST" 'android.permission.RECORD_AUDIO'
require_text "$MANIFEST" 'android.permission.CAMERA'
require_text "$MANIFEST" 'android.permission.ACCESS_COARSE_LOCATION'
require_text "$NATIVE" 'public void openProfileGallery('
require_text "$NATIVE" 'public void takeProfilePhoto('
require_text "$NATIVE" 'public void getProfileLocation('
require_text "$NATIVE" 'public void getDevicePermissionStatus('
require_text "$NATIVE" 'public void openAppPermissionSettings('
require_text "$HTML" 'function ardyilTutorBuildReply('
require_text "$HTML" 'id="ardyilExplainToggle"'
require_text "$HTML" 'id="ardyilTutorForm"'
require_text "$HTML" 'id="profileAvatarImage"'
require_text "$HTML" 'id="profilePhotoChooseGallery"'
require_text "$HTML" 'id="profilePhotoTakeCamera"'
require_text "$HTML" 'id="profileDeviceAccess"'
require_text "$HTML" 'window.ardyilProfilePhotoResult=applyArdyilProfilePhoto'
require_text "$HTML" 'window.ardyilProfileLocationResult=function(region)'
require_text "$NATIVE" 'manager.requestSingleUpdate(LocationManager.NETWORK_PROVIDER'
require_text "$HTML" 'id="autoDetectStudentRegion"'

# Every CEFR syllabus topic must have a topic-specific deep guide.
python3 - "$HTML" <<'PY'
import re
import sys

source = open(sys.argv[1], encoding="utf-8").read()
band_start = source.find("const ardyilCefrBands =")
band_end = source.find("const ardyilCefrSkills", band_start)
deep_start = source.find("const ARDYIL_CEFR_DEEP = {")
deep_end = source.find("\n};\n\nfunction ardyilCurriculumEsc", deep_start)
if min(band_start, band_end, deep_start, deep_end) < 0:
    raise SystemExit("::error::Data CEFR atau peta panduan mendalam tidak ditemukan.")
band_source = source[band_start:band_end]
deep_source = source[deep_start:deep_end]
topic_ids = set(re.findall(r"""["']id["']\s*:\s*["']((?:a1|b1|c1)-[^"']+)["']""", band_source))
topic_ids.update({"a1-vowels-consonants", "a1-sentence-foundation"})
deep_ids = set(re.findall(r"""^\s*["']((?:a1|b1|c1)-[^"']+)["']\s*:""", deep_source, re.M))
if len(topic_ids) != 34:
    raise SystemExit(f"::error::Peta CEFR harus memiliki 34 topik unik A1-C2; ditemukan {len(topic_ids)}.")
missing = sorted(topic_ids - deep_ids)
if missing:
    raise SystemExit("::error::Panduan CEFR khusus belum tersedia: " + ", ".join(missing))
if len(deep_ids) != 34:
    raise SystemExit(f"::error::Panduan mendalam CEFR harus tepat 34 topik; ditemukan {len(deep_ids)}.")
for token in ["const ardyilCefrSkillPaths = [", "function openArdyilSkillPath(id)", "function openArdyilSpecialty(id)"]:
    if token not in source:
        raise SystemExit("::error::Jalur keterampilan atau spesialis belum lengkap: " + token)
skill_data = source[source.find("const ardyilCefrSkillPaths = "):source.find("const ardyilCefrSpecialties = ")]
for skill in ["listening", "speaking", "reading", "writing"]:
    if skill_data.count('id:"' + skill + '"') != 1:
        raise SystemExit("::error::Jalur CEFR keterampilan tidak lengkap: " + skill)
for level in ["A1", "A2", "B1", "B2", "C1", "C2"]:
    if skill_data.count('level:"' + level + '"') != 4:
        raise SystemExit("::error::Setiap keterampilan harus memiliki enam level CEFR: " + level)
specialties_start = source.find("const ardyilCefrSpecialties = ")
specialties_end = source.find("const ardyilCefrStrategies", specialties_start)
specialty_data = source[specialties_start:specialties_end]
for specialty in ["business", "toefl", "ielts", "toeic"]:
    if specialty_data.count('id:"' + specialty + '"') != 1:
        raise SystemExit("::error::Program spesialis belum lengkap: " + specialty)
print("CEFR curriculum OK: 34/34 deep topics, 4 skill paths x 6 levels, and 4 specialist programs.")
PY

# Stage 56.8: ensure every comic universe has its own bilingual story and supporting cast.
python3 - "$HTML" <<'PY'
import re
import sys

source = open(sys.argv[1], encoding="utf-8").read()

def object_block(name, next_marker):
    start = source.find(name)
    end = source.find(next_marker, start)
    if start < 0 or end < 0:
        raise SystemExit("::error::Data cerita/karakter komik tidak ditemukan: " + name)
    return source[start:end]

story = object_block("const comicStoryProfiles={", "\n};\nfunction comicBuildEpisodePanels")
cast = object_block("const comicSupportingCastBySeries={", "\n};\nfunction makeComicStoryProfile")
story_ids = [line.strip().split(":", 1)[0] for line in story.splitlines() if ":makeComicStoryProfile(" in line]
cast_ids = [part.split(":", 1)[0].strip() for part in cast.split("{", 1)[1].split("],") if ":" in part]
if len(story_ids) != 20 or len(set(story_ids)) != 20:
    raise SystemExit(f"::error::Comic Universe harus punya 20 alur cerita terpisah; ditemukan {len(story_ids)}.")
if len(cast_ids) != 20 or len(set(cast_ids)) != 20:
    raise SystemExit(f"::error::Comic Universe harus punya 20 daftar karakter pendukung; ditemukan {len(cast_ids)}.")
if set(story_ids) != set(cast_ids):
    raise SystemExit("::error::ID alur cerita dan karakter pendukung tidak cocok.")
for token in ["characters:sceneCast('NARRATOR')", "characters:sceneCast(talk[0])", "characters:sceneCast(talk[3])", "Array.isArray(panel.characters)", "data-comic-character="]:
    if token not in source:
        raise SystemExit("::error::Pemetaan pembicara ke ilustrasi komik tidak lengkap: " + token)
print("Comic Universe 56.8 OK: 20 alur unik, 20 roster pendukung, and character-to-dialogue mapping.")
PY

# Parse, but do not execute, the app's inline JavaScript.
TEMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TEMP_DIR"' EXIT
TEMP_JS="$TEMP_DIR/ardyil-app.js"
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

# Compile Python utilities without building the Android app.
python3 -m py_compile "$PATCHER"
python3 -m py_compile scripts/check-dictionary-10k.py
bash -n "$AUDIO_CHECK"

# Parse the Android manifest and verify its microphone permission.
python3 - "$MANIFEST" <<'PY'
import sys
import xml.etree.ElementTree as ET

root = ET.parse(sys.argv[1]).getroot()
android = "{http://schemas.android.com/apk/res/android}"
permissions = {node.attrib.get(android + "name") for node in root.findall("uses-permission")}
if "android.permission.RECORD_AUDIO" not in permissions:
    raise SystemExit("::error::Izin RECORD_AUDIO tidak ada di manifest.")
print("Android manifest OK: izin mikrofon tersedia.")
PY

# Test the dictionary patcher on a disposable fixture with its required anchors.
PATCH_FIXTURE="$TEMP_DIR/kamus-fixture.html"
cat > "$PATCH_FIXTURE" <<'HTML'
<!doctype html>
<html><head><title>ARDYIL English Dictionary 2.0 — Offline</title><style></style></head>
<body><div class="brandmark">A</div>ARDYIL ENGLISH DICTIONARY
<script type="application/json" id="dictionaryData">[{"en":"existing","id":"sudah ada","category":"Nouns","letter":"E","variants":[],"page":1}]</script>
<div id="resultCount"></div><script>
function speak(text,multiplier=1,repeats=1){return;}
function updateRate(){return;}
function updateMicCapability(){return;}
function pickRandom(arr){return arr[0];}
count.textContent='4.000 entri tersimpan';
</script></body></html>
HTML
ARDYIL_DICTIONARY_TARGET=50 python3 "$PATCHER" "$PATCH_FIXTURE"
grep -Fq "window.ArdyilNative.speak" "$PATCH_FIXTURE" || fail "Patcher kamus tidak memasang Text-to-Speech native."
grep -Fq "window.ArdyilNative.startRecording" "$PATCH_FIXTURE" || fail "Patcher kamus tidak memasang perekam native."
grep -Fq "premium-brandmark" "$PATCH_FIXTURE" || fail "Patcher kamus tidak memasang logo premium."
grep -Fq "miss someone" "$PATCH_FIXTURE" || fail "Patcher kamus tidak menambahkan frasa kangen/rindu."
grep -Fq "it seems" "$PATCH_FIXTURE" || fail "Patcher kamus tidak menambahkan padanan sepertinya."
grep -Fq "DICTIONARY.length.toLocaleString('id-ID')" "$PATCH_FIXTURE" || fail "Penghitung kamus masih statis."
python3 - "$PATCH_FIXTURE" <<'PY'
import json, re, sys
html=open(sys.argv[1],encoding="utf-8").read()
match=re.search(r"""<script\b[^>]*\bid=["']dictionaryData["'][^>]*>([\s\S]*?)</script\s*>""",html,re.I)
if not match: raise SystemExit("Dictionary fixture JSON missing.")
entries=json.loads(match.group(1))
keys=[re.sub(r"[^a-z0-9]+"," ",str(x.get("en","")).casefold()).strip() for x in entries]
if len(entries)!=50 or len(set(keys))!=50: raise SystemExit(f"Dictionary patch fixture expected 50 unique entries; found {len(entries)}.")
PY

# Re-run the protected audio checks against the standalone offline app shell.
mkdir -p "$TEMP_DIR/audio"
cp "$HTML" "$TEMP_DIR/audio/index.html"
bash "$AUDIO_CHECK" "$TEMP_DIR/audio" "$NATIVE" "$MANIFEST"

# Smart Mistake Review stores wrong answers per student and schedules corrective practice.
require_text "$HTML" 'function initArdyilSmartMistakeReview()'
require_text "$HTML" 'function recordArdyilMistake('
require_text "$HTML" 'function openMistakeReview()'
require_text "$HTML" 'id="mistakeReviewDashboardCard"'
require_text "$HTML" 'data-mistake-choice='
require_text "$HTML" 'window.ardyilMistakeReviewSnapshot=mistakeReviewSnapshot'
require_text "$HTML" 'window.renderArdyilMistakeReviewDashboard=renderMistakeReviewDashboard'
require_text "$HTML" "if(typeof window.renderArdyilMistakeReviewDashboard==='function')window.renderArdyilMistakeReviewDashboard();"
# Placement results are recalculated from the saved answer IDs before display or restore.
# Account-scoped placement assessment and adaptive learning recommendations.
require_text "$HTML" 'id="homeLearningPathCard"'
require_text "$HTML" 'id="placementAssessmentCard"'
require_text "$HTML" 'const placementQuestions=['
require_text "$HTML" 'function normalizePlacementAssessment(raw)'
require_text "$HTML" 'function startPlacementTest()'
require_text "$HTML" 'function renderLearningPathCard()'
require_text "$HTML" 'id="savePlacementResult"'
require_text "$HTML" "restored.placementAssessment=d.state.placementAssessment"
require_text "$HTML" "profile.goal||'pengembangan bahasa Inggris'"

echo "ARDYIL v50 source OK: academy, campus, comics, stories, daily quests, novel, puzzles, math, phrase library, premium theme, preferences, sharing, recovery, backup, dictionary, and native audio. Video assets excluded. No APK was built."

node scripts/test-storage-foundation.js "$HTML"
