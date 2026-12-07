# ARDYIL 120.0 — Adaptive Learning Command Center

Date: 8 December 2026  
Base release: ARDYIL 57.2  
Version name: 120.0  
Android version code: 12000  
Application ID: `com.ardyil.ultimate`

## Product direction

Continue the existing offline-first ARDYIL Android app as a private APK for direct installation and testing. This change does not publish to Google Play and contains no Play Store deployment step.

## New user-facing changes

- Add a Learning Control Center to Beranda with account-aware metrics for sequential lesson progress, total completed lessons, XP, level, review items due, and learning streak.
- Present the next study step using the existing lesson mastery and latest-checkpoint recommendation logic. A weak recent checkpoint prioritizes review; otherwise the next unlocked lesson is highlighted.
- Add learning-insight text based on existing local checkpoint history and category-level performance. The interface does not claim to be a remote generative-AI tutor.
- Add quick actions to the journey map, adaptive review, dashboard analytics, Word Quest, and offline dictionary.
- Add quick theme shortcuts for Ivory, Midnight, and Amethyst that use the existing account preference control.
- Refresh the seven-destination quick navigation, active states, drawer surfaces, focus indicators, and responsive card layout.
- Respect existing reduced-motion, increased-contrast, and forced-colors preferences.

## Compatibility and protected systems

- Keep the existing application ID and private release-signing configuration.
- Keep the existing student account schema, password/recovery handling, XP, coins, lesson results, backup/restore, and local storage model unchanged.
- Keep the native Android microphone recorder, recording playback, Text-to-Speech bridge, file export, sharing, and permissions intact.
- Keep offline dictionary data and existing academy modules intact. No external API, remote AI dependency, or mandatory internet connection is introduced by the new control center.
- Set the Android version to 120.0 / versionCode 12000 so it is numerically newer than 57.2 / 5614.
- No APK size cap is enforced; build output should reflect actual packaged content.

## Verification status

- Source implementation and GitHub Actions validation/build are in progress on branch `feature/ardyil-120-0-premium-control-center`.
- The initial runs exposed an HTML insertion-point issue and an existing intro/TTS browser assertion failure. The stylesheet insertion was corrected to target the document's first `</head>`, and the current revision has a dedicated browser regression for the new control center.
- Do not call the APK ready until the latest source validation, Android compilation, APK signing, signature verification, and artifact checksum all pass.
- Physical update installation, data preservation, microphone, TTS, file picker, and performance on Infinix Smart 8 / Android 13 still require on-device verification.

## Distribution

Private APK artifact only. No Google Play publishing, AAB submission, store listing, or public release is part of this update.
