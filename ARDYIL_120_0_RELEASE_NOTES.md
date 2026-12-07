# ARDYIL 120.0 — Adaptive Learning Command Center

Date: 8 December 2026  
Base release: ARDYIL 57.2  
Version name: 120.0  
Android version code: 12000  
Application ID: `com.ardyil.ultimate`

## Product direction

Continue the existing offline-first ARDYIL Android app as a private APK for direct installation and testing. This release has not been published to Google Play and contains no Play Store deployment step.

## User-facing changes

- Added a Learning Control Center to Beranda with account-aware metrics for sequential lesson progress, total completed lessons, XP, level, review items due, and learning streak.
- The next study step uses the existing lesson mastery and latest-checkpoint recommendation logic. A weak recent checkpoint prioritizes review; otherwise the next unlocked lesson is highlighted.
- Added learning insight text based on existing local checkpoint history and category-level performance. This is an offline rules-based learning assistant, not a claim of a remote generative-AI tutor.
- Added quick actions to the journey map, adaptive review, dashboard analytics, Word Quest, and offline dictionary.
- Added quick theme shortcuts for Ivory, Midnight, and Amethyst using the existing account preference control.
- Refreshed the seven-destination quick navigation, active states, drawer surfaces, focus indicators, and responsive card layout.
- Respects existing reduced-motion, increased-contrast, and forced-colors preferences.

## Compatibility and protected systems

- Preserves application ID `com.ardyil.ultimate`.
- Android version is newer than 57.2: versionName 120.0 / versionCode 12000.
- Keeps the existing student account schema, password/recovery handling, XP, coins, lesson results, backup/restore, and local storage model unchanged.
- Keeps the native Android microphone recorder, recording playback, Text-to-Speech bridge, file export, sharing, and permissions intact.
- Keeps offline dictionary data and existing academy modules intact. No external API, remote AI dependency, or mandatory internet connection is introduced by the new control center.
- No APK size cap is enforced; build output reflects packaged content.

## Verification — passed

- Source and storage validation: successful, GitHub Actions run [47916439953](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47916439953).
- PR source validation: successful, run [47916453796](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47916453796).
- Release build, browser interaction tests, APK signing and signature verification: successful, run [47916439934](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47916439934).
- Browser test summary reported all scenarios passed and no page JavaScript errors. It covered account isolation, lesson and checkpoint flows, adaptive review, TTS/microphone bridge calls, dictionary, themes, navigation, comics, Word Quest, analytics, backup/restore, accessibility preferences, and responsive layouts.
- APK artifact: `ARDYIL-120.0-Private-APK`, artifact ID `16103341248`.
- APK size: 2,266,447 bytes (about 2.16 MiB).
- APK SHA-256: `b30190c3e7d6fc67a666669c6eadd5e4240f0e9ab5a4f7210e67b818eabb53b2`.
- Signature: one signer; certificate DN `CN=ARDYIL Release, OU=Android, O=ARDYIL, L=Bandung, ST=West Java, C=ID`; certificate SHA-256 `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`. This matches the 57.2 release certificate recorded in the preceding release workflow.

## Device verification still required

A successful CI build does not establish physical-device installation. Install as an update over the existing ARDYIL app on Infinix Smart 8 / Android 13 without uninstalling the previous version or clearing app data. Confirm account login, profile, XP, coins, lesson progress, offline dictionary, themes, audio/TTS, microphone recording permission, file picker, sharing, and app launch stability. Keep a safe backup first.

## Distribution

Private APK artifact only. No Google Play publishing, AAB submission, store listing, or public release is part of this update.
