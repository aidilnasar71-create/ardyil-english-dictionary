# ARDYIL 120.0 — Release Checkpoint

Updated: 7 December 2026 (Asia/Jakarta)

## Release identity
- Repository: `aidilnasar71-create/ardyil-english-dictionary`
- Branch: `feature/ardyil-120-0-foundation`
- Review: PR #37 remains draft; do not merge until release gates are accepted.
- Application ID: `com.ardyil.ultimate`
- Android version: `120.0` / versionCode `12001`
- minSdk: 23; targetSdk: 33.

## Learning feature scope now in source
### Original 120.0 Learning Studio
- Grammar Sprint: 24 offline multiple-choice questions at A1–B2, explanations, mixed/level-specific sessions.
- Sentence Builder: eight word-order exercises with Indonesian prompts and saved completion.
- Weekly Study Planner: Monday–Sunday planner with Vocabulary, Grammar, Speaking, and Reading tasks.

### Expanded 120.0 tools
- Grammar Clinic: 12 structured A1–B2 grammar lessons, bilingual examples with TTS, checkpoints, and saved completion.
- Vocabulary Master: 120 bilingual example word cards (30 per theme) across daily life, work/study, travel, and feelings; flashcards and spaced repetition with 1/3/7/14-day intervals.
- Listening Dictation: ten A1–B2 dictation tasks using the existing Android TTS bridge, typed transcription, exact-match feedback, and progress tracking.
- Reading Comprehension: four bilingual passages with read-aloud and passage retry with three comprehension questions each, feedback, and saved completion.
- Writing Studio: five guided prompts, live word counter, basic local writing checklist, model examples, and account-scoped drafts. This is not AI grammar grading.
- Speaking Practice Studio: ten guided A1–B2 speaking prompts with Android TTS, native microphone recording, playback of the latest recording, and account-scoped prompt completion. No automated accent score is claimed.

## Persistence and offline policy
- Expansion state is held within `state.ardyil120.expansion` under the current learner's state and uses the existing `save()` function.
- New features do not add a server dependency or require an account migration.
- Listening speech relies on the Android TTS engine and installed English voice data; offline operation depends on the device voice package.
- Existing audio/mic/file export bridge and previous ARDYIL features remain protected.

## Current engineering work
- New source injector: `scripts/apply-120-feature-expansion.py`.
- New static check: `scripts/check-120-feature-expansion.py`.
- Browser regression suite now exercises all five expanded tools and account-scoped persistence.
- Workflow injects and checks expansion before the browser interaction suite.
- Feature implementation commits: `affd60ef` (injector), `466f2837` (static checks), `b1296a03` (browser tests), `a3075f99` (workflow wiring).
- QA hardening commits: `f75b4df6097902a8dd806cbe1dc29d63f98ff0c9` (static check validates the actual 1/3/7/14-day interval logic) and `1e31aca1c172dc9d2f0b29907b46df53e4b8d1c0` (correct 120-card QA labels).
- Previous run #25 (`47716058683`) reached project preparation successfully but failed its static expansion check because it searched for a UI sentence instead of the actual interval implementation. The static check is corrected in the commits above.
- Latest workflow run #51: [47717943962](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47717943962). At checkpoint update, project preparation passed and the offline browser interaction suite was still running; no pass/fail conclusion is claimed.

## APK size remains unresolved
- The previous signed candidate is 2,274,639 bytes (about 2.27 MB); it did not meet the requested ~120 MB size.
- No dummy padding, duplicate assets, or random files will be added to inflate the package.
- Source preparation and feature tests should continue even while size target remains outstanding; the workflow warns on size mismatch so the QA/build steps can continue. Any artifact outside the 110–130 MiB window is not an accepted 120 MB release.
- A meaningful size increase requires reviewed and licensed offline content, such as substantial listening audio, speech resources, or illustrated graded-reader assets that genuinely improve the app. No filler files, dummy padding, or duplicated assets are permitted.

## Release gates
- [ ] Latest workflow passes expanded browser interactions and static checks, including vocabulary category normalization and native speaking recorder callbacks.
- [ ] Review exercise accuracy, scoring, navigation, and edge cases.
- [ ] Decide and implement a legitimate offline content strategy for the 120 MB target.
- [ ] Re-run APK compilation, package metadata, signing certificate, and Android 13 update-path checks after final feature changes.
- [ ] Install over the existing app on Infinix Smart 8 / Android 13 without uninstalling or clearing data.
- [ ] Verify learner login, profile, XP, coins, lesson completion, quiz history, achievements, preferences, and placement results.
- [ ] Test TTS, microphone, recording/playback, file chooser, notifications, accessibility, and offline learning on the physical phone.
- [ ] Get owner acceptance before merging PR #37.

## Data protection
Never uninstall the installed app or clear application data during update testing. Keep the previous signed APK as rollback reference until in-place update and data preservation have passed.


## Release evidence update — 7 December 2026
- The current foundation candidate was built by workflow run [47717943962](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47717943962) from commit `1e31aca1c172dc9d2f0b29907b46df53e4b8d1c0`.
- Android project preparation, static checks, offline browser interaction/theme checks, APK compilation, package metadata checks, signing, and certificate SHA-256 comparison completed successfully.
- Signed artifact: `ARDYIL-120.0-Private-APK`; signed APK size: 2,295,119 bytes; SHA-256: `a00ff5524fa0dd4844bc48970eab08e56055cc4da2807a5ace0dc787651ac086`.
- Signing certificate matched the existing ARDYIL release certificate: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`.
- The Android 13 emulator update-path step (install 100.0, update in place to 120.0, confirm first draw) was still in progress at the time of this update. Do not mark this gate passed until its workflow result is completed successfully.
- The signed candidate remains approximately 2.3 MB and is **not** accepted as meeting the requested 120 MB package-size target. No padding, duplicate assets, or unlicensed media may be added to force the number.
- Physical installation/update and learner-data preservation on the user's Infinix Smart 8 / Android 13 remain unverified. Keep PR #37 draft and do not merge.


## Independent APK content QA — 7 December 2026
- Extracted the exact signed APK artifact and checked the packaged `assets/index.html` and `assets/kamus.html`.
- Node.js syntax validation passed for all 9 inline JavaScript blocks (8 academy blocks and 1 dictionary block); no parse failures were found.
- No external `src=` or `href=` URLs were found in either packaged HTML file. The only non-SVG URL in the academy source is the Android app-assets recording playback URI.
- Packaged application assets are approximately 2.79 MB uncompressed: academy HTML 1,187,009 bytes; dictionary HTML 1,602,054 bytes; logo and media manifest approximately 2.5 KB.
- These checks confirm a compact offline-oriented candidate, **not** the requested approximately 120 MB APK size. The target cannot be reached responsibly by adding arbitrary or duplicated files; a reviewed and licensed offline audio/reader/media library is still required.
- A 20-minute timeout was added to the Android 13 emulator update step in `.github/workflows/build-v120.yml` so a hung emulator cannot leave the release workflow indefinitely pending. The new workflow run is tracked separately.


## Dictionary quality correction — 7 December 2026
- Code review of the previously packaged 10,000-item dictionary found 4,701 entries created by mechanically combining modifiers with nouns. Examples included non-idiomatic combinations such as `basic person` → `dasar orang`; uniqueness alone did not make these useful learner translations.
- ARDYIL 120.0 now sets `ARDYIL_DICTIONARY_TARGET=5299`, retaining 5,299 bilingual entries made from the base dictionary, curated extensions, word inflections, word-family forms, and listed variants. The separate 10,000-example Sentence Pattern Library is not changed.
- Added `scripts/check-dictionary-quality.py` to verify the exact entry count, bilingual fields, normalized uniqueness, at least 45 categories, A–Z coverage, allowed source types, and matching visible counts. The native dictionary patch now updates the entry/category badges dynamically.
- A local content simulation passed with 5,299 entries, 52 categories, no normalized duplicates, complete A–Z coverage, and no `offline-composition` entries. This is not a substitute for the CI/browser check.
- Build workflow now packages the curated 5,299-entry dictionary. Run [47721852229](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47721852229) passed the dictionary-quality validator but exposed a mismatch in the old patcher test fixture (it had no hero badges). The patcher was adjusted to validate badges only for full kamus pages. Rerun [47721984641](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47721984641) passes source preparation, the full offline browser interaction/theme test suite, Android APK compilation, package metadata verification, APK signing, and signer-certificate SHA-256 continuity verification. Signed artifact `ARDYIL-120.0-Private-APK` (artifact ID `16018360700`) was uploaded. Curated signed APK: 2,254,159 bytes; SHA-256 `7858c988247b4596fbd6ad4a9b05630ddafa2fa06eaa3718a1009db2900a15d3`. The Android 13 in-place update/first-draw emulator smoke test is still in progress; user-device acceptance and the requested 120 MB size target remain open.
