# ARDYIL 120.0 — Engineering Progress

Date: 7 December 2026  
Base: ARDYIL 100.0 candidate, branch feature/ardyil-100-0-foundation, commit a13bdc317e775edacb72b448b00a2e838c0f2ee9  
Working branch: feature/ardyil-120-0-foundation  
Android application ID: com.ardyil.ultimate  
Target package version: 120.0 / versionCode 12001

## Product objective

Continue ARDYIL without replacing the learning application with a demo, renaming the package, removing the protected native audio bridge, or resetting student accounts. Version 120.0 expands the offline learning experience on top of the existing 100.0 foundation.

## Implemented 120.0 features

### Learning Studio foundation
- Grammar Sprint: 24 authored multiple-choice questions across A1, A2, B1, and B2. Mixed sessions select 10 questions; level-specific sessions use the six available questions in that level. Each answer shows an explanation and progress is recorded.
- Sentence Builder: eight word-order exercises with Indonesian prompts, interactive word selection, answer checking, and completion tracking.
- Weekly Study Planner: seven-day view with Vocabulary, Grammar, Speaking, and Reading tasks. Completed tasks update daily and weekly progress.

### Expanded offline study tools
- Grammar Clinic: 12 structured A1–B2 lessons with bilingual examples, device TTS playback for examples, checkpoints, and saved topic completion.
- Vocabulary Master: 120 bilingual example words across daily life, work/study, travel, and feelings. Flashcards expose meaning/examples and maintain a spaced-repetition stage with 1-, 3-, 7-, and 14-day intervals, with an explicit due/known review queue.
- Listening Dictation: 10 A1–B2 sentences with normal and slow playback. Learners play device speech, type the sentence they heard, receive exact-match feedback, and save completed items. Speech availability depends on the device's installed English TTS voice.
- Reading Comprehension: four bilingual passages with read-aloud and a tested retry flow at A1–B2 with three comprehension questions per passage, per-answer explanations, and saved passage completion.
- Writing Studio: five guided writing prompts, live word count, basic local writing checklist, example responses, and account-scoped saved drafts. This is a checklist, not AI grammar grading.
- Speaking Practice Studio: 10 guided A1–B2 speaking prompts, native Android TTS for prompt playback, native microphone recording, latest-recording playback, and account-scoped prompt completion. The app retains only the most recent audio file and does not claim automatic pronunciation scoring.

### Persistence and offline operation
- New module state is stored under `state.ardyil120.expansion`, within the existing active learner state and existing `save()` persistence path.
- No new server, cloud sync, API key, or network dependency is introduced.
- Existing accounts and backup infrastructure remain the source of truth; no migration should reset learner data.

## Protected existing capabilities

The 120.0 build pipeline continues to package the existing ARDYIL source and native Android host. Existing offline dictionary, lessons, CEFR pathway, quiz, flashcards, learning campus, tutor offline, adaptive review, Smart Mistake Review, stories/comics, Word Quest, account storage, backup/restore, Text-to-Speech, microphone recording, and file export must remain intact.

The Android package identity and signing certificate must remain compatible with existing installations. Expected certificate SHA-256: b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64.

## Dictionary content quality correction

- ARDYIL 120.0 packages 5,299 bilingual dictionary entries across 52 categories, with A–Z coverage.
- The package target is set through `ARDYIL_DICTIONARY_TARGET=5299`. It retains base entries, reviewed extensions, inflections, word-family forms, and known variants.
- The 4,701 machine-composed adjective+noun filler entries from the earlier 10,000-item bank are excluded because combinations such as “basic person” were not idiomatic English/Indonesian translations.
- The separate 10,000-example Sentence Pattern Library is unchanged; it is not represented as 10,000 dictionary headwords.
- The visible dictionary entry/category badges are generated from the actual packaged dataset. CI validates count, bilingual fields, uniqueness, categories, A–Z coverage, and absence of the synthetic filler.
- This is a dictionary-quality correction, not removal of the Grammar Sprint, Learning Studio, or other 120.0 modules. Final browser QA for the 5,299-entry package is pending.

## Latest curated 120.0 build evidence — 7 December 2026

- Workflow run [47721984641](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47721984641) passed Android source preparation, the full offline browser interaction/theme regression suite, APK compilation, package/version metadata verification, APK signing, and signer certificate continuity verification.
- Signed artifact: `ARDYIL-120.0-Private-APK` (artifact ID `16018360700`).
- Signed APK size: 2,254,159 bytes (approximately 2.15 MiB), still far below the owner's 120 MB target.
- Signed APK SHA-256: `7858c988247b4596fbd6ad4a9b05630ddafa2fa06eaa3718a1009db2900a15d3`.
- The packaged dictionary was extracted again from the signed APK and passed the 5,299-entry / 52-category / A–Z / no-synthetic-composition quality validator.
- The same workflow's Android 13 in-place upgrade/first-draw smoke test (100.0 → 120.0) remains in progress. Do not call release fully accepted until it passes.
- Physical update and learner-data preservation on the user's Infinix Smart 8 / Android 13 are not yet performed in this chat.

## Automated validation

- Build pipeline injects both the Learning Studio and the expanded offline tools into the packaged HTML before browser tests.
- Browser tests cover each new module's key interaction and confirm account-scoped progress/draft persistence.
- Static checks confirm the feature panels, lesson/question content, persistence wiring, and native TTS integration exist.
- Build, signing, emulator update, and physical device testing remain separate gates. No device-level claim is made from browser tests.

## APK size requirement

The user's requested target is approximately 120 MB. The prior signed candidate was about 2.27 MB and did not satisfy that target. No dummy padding or duplicated files will be added. A meaningful size increase must come from substantial, reviewed offline content packs (for example licensed listening audio, speech assets, or illustrated graded readers), not arbitrary filler. Continue feature and regression QA while size work is investigated, but do not label an undersized candidate as the accepted 120 MB release.

## Remaining release gates

- [ ] Pass the expanded browser suite and all static checks on the latest source.
- [ ] Review all new exercise content, language accuracy, scoring, and edge cases.
- [ ] Add meaningful licensed offline content if required to meet the 120 MB package target.
- [ ] Re-run release compilation, package metadata checks, signature-match verification, and Android 13 update-path smoke test.
- [ ] Install 120.0 as an update over the existing app on Infinix Smart 8 / Android 13 without uninstalling or clearing app data.
- [ ] Verify login/profile, XP, coins, lesson completion, quiz history, achievements, preferences, and placement results remain intact.
- [ ] Test native TTS, microphone permission, recording/playback, file chooser, notifications, accessibility settings, and offline access on the physical phone.
- [ ] Obtain owner acceptance before merging PR #37.

## Data protection

Do not uninstall the installed ARDYIL app or clear app data before physical update testing. Keep the previous signed APK as rollback reference until update and learner-data checks are complete.
