# ARDYIL Project Checkpoint — Version 120.0

Date: 8 December 2026  
Repository: `aidilnasar71-create/ardyil-english-dictionary`  
Branch: `feature/ardyil-120-0-premium-control-center`  
Base branch: `main`  
Base release: ARDYIL 57.2  
Application ID: `com.ardyil.ultimate`  
Target version name: `120.0`  
Target Android version code: `12000`

## Implemented on this branch

1. Added `scripts/apply-120-upgrade.py` to inject the new responsive Learning Control Center into the packaged WebView page, refresh quick navigation styling, and expose fast theme selection.
2. Added account-aware local metrics for lesson progress, XP, level, review count, streak, and skill insights. Recommendations reuse existing unlocked-lesson and checkpoint records.
3. Added action buttons that route into existing lesson, adaptive review, journey map, analytics, Word Quest, and dictionary features.
4. Added three theme shortcuts tied to the existing `ardyilThemeSetting` preference. No new account state schema is introduced.
5. Updated the Android version preparer and source guard to require versionName 120.0 / versionCode 12000.
6. Updated the private APK workflow to use the 120.0 artifact names, trigger on this feature branch, and run the new upgrade script before browser checks and release compilation.
7. Updated the source-only validation workflow to prepare and inspect the same packaged 120.0 interface.
8. Added UI regression assertions for the Control Center, its four progress metrics, theme switching, and journey navigation.

## Preserved systems

- Student account separation and the current local account storage schema.
- Saved student profiles, password and recovery safeguards, lesson completion, XP, coins, and backups.
- Native Android MediaRecorder, microphone permission, audio playback, Text-to-Speech, and speech callbacks.
- Android Storage Access Framework export and native Share chooser.
- Offline dictionary and existing lesson, campus, story/comic, map, game, and analytics modules.
- Existing app package identity and private signing keystore configuration.

## Current validation status

- GitHub Actions runs were initiated for source validation and private APK build.
- Earlier runs failed before final verification: an insertion-point bug placed CSS after the last embedded certificate template's `</head>`; this has been corrected to use the first document `</head>`. An earlier browser run also showed the pre-existing intro/TTS assertion returning no narration; a new run is active after the insertion fix and UI regression update.
- The newest source validation and build results must be checked before declaring the APK successful.
- No signed 120.0 artifact, checksum, or package metadata is recorded as verified in this checkpoint yet.
- Physical installation/update verification on Infinix Smart 8 / Android 13 remains pending.

## Release policy

Build a privately signed APK only. Do not publish to Google Play. Do not uninstall the previous app or clear app data as part of update testing. A successful CI build does not establish that an installed copy can update safely; verify the signature match and test on the target device first.
