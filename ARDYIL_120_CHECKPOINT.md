# ARDYIL 120.0 — Release Checkpoint

Updated: 7 December 2026 (Asia/Jakarta)

## Release identity
- Repository: `aidilnasar71-create/ardyil-english-dictionary`
- Development branch: `feature/ardyil-120-0-foundation`
- Review: PR #37 (draft; do not merge until release gates pass)
- Android application ID: `com.ardyil.ultimate`
- Android versionName: `120.0`
- Android versionCode: `12001`
- minSdk: 23
- targetSdk: 33

## Implemented 120.0 learning modules
- Grammar Sprint: 24 offline multiple-choice questions across A1, A2, B1, and B2, with answer feedback and explanations.
- Sentence Builder: eight offline word-order exercises.
- Weekly Study Planner: seven-day calendar and four daily routines.
- New progress uses the existing account-scoped `save()` persistence path. No new server dependency.
- These are practice modules, not CEFR certification or a complete four-skill assessment.

## Build and emulator evidence
Latest verified workflow run: [47690055024](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47690055024), run #20.
- [x] Web interaction/theme checks passed.
- [x] Android APK build passed.
- [x] Package/version identity passed: `com.ardyil.ultimate`, `120.0`, `12001`.
- [x] Signing passed and matched the existing ARDYIL certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`.
- [x] Signed 100.0 baseline installed, then 120.0 update installed in Android 13 emulator.
- [x] MainActivity resumed and ActivityManager reported `reportedDrawn=true`.
- [!] Emulator screenshot showed a system-level “System UI isn't responding” dialog. Logcat included ANRs for `com.android.phone` and `com.google.android.gms.persistent`; no ARDYIL FATAL EXCEPTION was found. Treat this as an emulator warning, not a clean UI acceptance.
- [ ] Physical update on Infinix Smart 8 / Android 13 is not tested.
- [ ] User data preservation and native feature tests on the physical phone are not tested.

## APK size: release blocker
- The last signed APK measured 2,274,639 bytes (about 2.27 MB). **It does not meet the user's 120 MB target and must not be presented as the finished 120.0 deliverable.**
- APK inspection found the packaged learning content is essentially the main HTML app (`assets/index.html`, 1,112,105 bytes), dictionary page (`assets/kamus.html`, 1,602,054 bytes), and a small SVG logo. No meaningful offline audio/video lesson library is packaged.
- Repository source files likewise contain no substantial lesson-media library. This is why repeated builds remain around 2 MB: the build is packaging a small web app and a native shell, not the requested rich offline content bundle.
- No dummy padding or random assets are allowed.
- Workflow commit `ecc5a8311866e59cd0e5729d76b8fc1492c21d1f` now enforces a 110–130 MiB APK acceptance window before package upload/signing. A small APK must fail the release build instead of appearing as a release candidate.
- The next implementation work is to add reviewed, genuinely useful offline learning media/content (especially listening and pronunciation lessons), wire it into the app UI, verify licenses and runtime/memory behavior on the target class of phone, and only then build again.

## Remaining release gates
- [ ] Add and integrate the offline learning-content/media pack so the signed APK is in the 110–130 MiB target window for the requested ~120 MB size.
- [ ] Re-run browser interaction, package/version, signing, and Android 13 update smoke tests after content integration.
- [ ] Install 120.0 as an update over the existing app on Infinix Smart 8 / Android 13 without uninstalling or clearing app data.
- [ ] Verify login/profile, XP, coins, lesson completion, quiz history, achievements, preferences, and placement results remain intact.
- [ ] Test native TTS, microphone permission, recording/playback, file chooser, notifications, accessibility settings, and offline access on the physical phone.
- [ ] Complete editorial/learning-quality review and obtain owner acceptance before merging PR #37.

## Data protection
Do not uninstall the installed ARDYIL app or clear app data before physical update testing. Keep the previous signed APK as rollback reference until update and learner-data checks are complete.
