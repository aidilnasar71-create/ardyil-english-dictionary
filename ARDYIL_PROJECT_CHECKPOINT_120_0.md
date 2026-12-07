# ARDYIL Project Checkpoint — Version 120.0

Date: 8 December 2026  
Repository: `aidilnasar71-create/ardyil-english-dictionary`  
Branch: `feature/ardyil-120-0-premium-control-center`  
Draft PR: [#38 — ARDYIL 120.0 Adaptive Learning Control Center](https://github.com/aidilnasar71-create/ardyil-english-dictionary/pull/38)  
Base branch: `main` (not merged)  
Base release: ARDYIL 57.2  
Application ID: `com.ardyil.ultimate`  
Version name: `120.0`  
Android version code: `12000`

## Implemented

1. Added `scripts/apply-120-upgrade.py` to inject the responsive Learning Control Center into the packaged WebView page, refresh quick navigation styling, and expose fast theme selection.
2. Added account-aware local metrics for sequential lesson progress, completed lessons, XP, level, review count, streak, and learning insights. Recommendations reuse existing unlocked-lesson and checkpoint records.
3. Added action buttons that route into existing lesson, adaptive review, journey map, analytics, Word Quest, and dictionary features.
4. Added three theme shortcuts tied to the existing `ardyilThemeSetting` preference. No new account state schema is introduced.
5. Updated the Android version preparer and source guard to require versionName 120.0 / versionCode 12000.
6. Updated the private APK workflow to use 120.0 artifact names, trigger on this feature branch, and run the new upgrade script before browser checks and release compilation.
7. Updated the source-only validation workflow to prepare and inspect the same packaged 120.0 interface.
8. Added UI regression assertions for the Control Center, metrics, theme switching, and journey navigation.

## Preserved

- Student account separation and the current local account storage schema.
- Saved student profiles, password and recovery safeguards, lesson completion, XP, coins, and backups.
- Native Android MediaRecorder, microphone permission, audio playback, Text-to-Speech, and speech callbacks.
- Android Storage Access Framework export and native Share chooser.
- Offline dictionary and existing lesson, campus, story/comic, map, game, and analytics modules.
- Existing application ID and private release-signing keystore.

## CI verification — complete

- Source validation run: [47916439953](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47916439953) — success.
- Pull request source validation: [47916453796](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47916453796) — success.
- Private release build/sign run: [47916439934](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47916439934) — success.
- Browser UI checks passed with no JavaScript page errors, including the new 120.0 Control Center, three persisted theme shortcuts, route navigation, responsive phone/landscape layouts, accessibility preferences, account separation, lessons, checkpoint history, adaptive review, TTS, native microphone bridge, dictionary, comics, Word Quest, analytics and backup/restore.
- Android release compile succeeded.
- The private APK signing verification succeeded for JAR/v1, APK v2 and APK v3 signatures. Number of signers: one.
- Artifact: `ARDYIL-120.0-Private-APK`, GitHub Actions artifact ID `16103341248`.
- APK file size: 2,266,447 bytes.
- APK SHA-256: `b30190c3e7d6fc67a666669c6eadd5e4240f0e9ab5a4f7210e67b818eabb53b2`.
- Signing certificate DN: `CN=ARDYIL Release, OU=Android, O=ARDYIL, L=Bandung, ST=West Java, C=ID`.
- Signing certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`, matching the prior 57.2 release certificate.

## Pending physical-device checks

CI cannot verify installation or hardware behavior on the actual handset. On Infinix Smart 8 / Android 13, install 120.0 as an update over the existing application. Do not uninstall the earlier app or clear app data. Before testing, export a backup. Verify login, profile, XP, coins, lesson progress, offline dictionary, all three themes, native TTS, microphone/recorder, file chooser, sharing and stability.

## Distribution policy

Private signed APK only. No Google Play publication or public release. The draft PR remains unmerged; `main` remains unchanged.
