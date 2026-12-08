# ARDYIL 125.0 — Offline Learning Cockpit

Date: 8 December 2026  
Base checkpoint: ARDYIL 57.2  
Branch: `feature/ardyil-125-0-upgrade`  
Android application ID: `com.ardyil.ultimate`  
Android versionName: `125.0`  
Android versionCode: `5615`  
Distribution: private APK only; no Play Store publication

## Added in 125.0

1. **Personal Learning Cockpit** on the dashboard, with a compact premium layout that follows existing theme color tokens.
2. **Weekly study target** with selectable goals of 3, 5, 7, 10, or 14 sessions.
3. **Learning focus selector** for vocabulary, grammar, listening, speaking, writing, and reading.
4. **Seven-day activity view** and weekly progress meter.
5. **Manual session log** stored locally using a versioned localStorage key. It is separate from lesson completion, XP, and coins; it does not fabricate learning progress.
6. **Dashboard quick routes** to existing Learning Map, practice, dictionary, and profile destinations.
7. Responsive layout, keyboard focus indicators, and reduced-motion support.

## Preserved compatibility

- Existing application ID and private signing workflow are retained for in-place update eligibility.
- Existing account data, lessons, dictionary, themes, XP, coins, and progress structures are not migrated or reset by the planner.
- Native Android Text-to-Speech, microphone recording, and Storage Access Framework export bridge remain untouched.
- Existing offline-first design and 10,000-entry dictionary checks remain part of the release workflow.

## Verification status

- Source-level static gate: pending GitHub Actions run.
- Browser interaction tests for planner, persistence, and quick route: pending GitHub Actions run.
- Android release APK build and signature verification: pending GitHub Actions run.
- Installation and existing-data preservation on Infinix Smart 8 / Android 13: requires physical-device verification.

A successful CI run and APK signature check do not replace physical installation and update-data testing.
