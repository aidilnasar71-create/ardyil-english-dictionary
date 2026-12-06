# ARDYIL 120.0 — Engineering Progress

Date: 7 December 2026  
Base: ARDYIL 100.0 candidate, branch feature/ardyil-100-0-foundation, commit a13bdc317e775edacb72b448b00a2e838c0f2ee9  
Working branch: feature/ardyil-120-0-foundation  
Android application ID: com.ardyil.ultimate  
Target package version: 120.0 / versionCode 12001

## Product objective

Continue ARDYIL without replacing the learning application with a demo, renaming the package, removing the protected native audio bridge, or resetting student accounts. The 120.0 slice adds usable offline study tools on top of the existing 100.0 foundation.

## Implemented 120.0 features

- **Grammar Sprint:** 24 authored multiple-choice questions across A1, A2, B1, and B2. A mixed session selects 10 questions; a level-specific session uses the six questions available in that level. Each answer shows a direct explanation and progress is recorded.
- **Sentence Builder:** eight word-order exercises with Indonesian prompts, interactive word selection, answer checking, and completion tracking.
- **Weekly Study Planner:** seven-day view with Vocabulary Review, Grammar Practice, Speaking Practice, and Reading Time tasks. Completed tasks update daily and weekly progress.
- **Premium presentation:** responsive cards and controls reuse the existing ARDYIL 100.0 theme tokens and reduced-motion preference.
- **Account-scoped data:** new progress is stored under state.ardyil120 and written through the existing save() path. The app's existing account persistence and backup schema remain the source of truth. No new server, cloud sync, API key, or network dependency is introduced.

## Protected existing capabilities

The 120.0 build pipeline continues to package the existing ARDYIL source and native Android host. Existing offline dictionary, lessons, CEFR pathway, quiz, flashcards, learning campus, tutor offline, adaptive review, Smart Mistake Review, stories/comics, Word Quest, account storage, backup/restore, Text-to-Speech, microphone recording, and file export must remain intact.

The Android package identity and signing certificate must remain compatible with existing installations. The expected certificate SHA-256 is b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64.

## Build and release gates

The 120.0 Actions workflow runs source preparation, the existing 100.0 browser/UI regression suite, version promotion, 120.0 static and browser tests, Android release compilation, APK package metadata checks, APK signing verification, and an Android 13 emulator update-path check.

Do not call 120.0 released until the latest workflow passes and the signed APK artifact is inspected. The physical Infinix Smart 8 acceptance checklist remains a separate user-device test; CI emulator success does not prove a physical handset test.

## APK size policy

The requested 120 MB target is not a reason to add filler, duplicated assets, or unused media. Preserve lightweight offline operation and add real content only when it improves learning. Large optional audio/story/comic packs should be handled as intentional downloads with clear storage controls rather than bundled solely to increase APK size. Record the actual APK size and checksum from the successful artifact.

## Release decision

Current status: implementation and CI pipeline are committed to the 120.0 branch; build/test result must be read from the newest matching Actions run before release. Do not merge this branch into the 100.0 base or main until automated validation passes and the device checklist is reviewed.
