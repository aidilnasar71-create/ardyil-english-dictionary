# ARDYIL 120.0 — Release Checkpoint

Updated: 7 December 2026 (Asia/Jakarta)

## Release identity
- Repository: `aidilnasar71-create/ardyil-english-dictionary`
- Development branch: `feature/ardyil-120-0-foundation`
- Review: PR #37 (draft; do not merge until remaining release gates are accepted)
- Android application ID: `com.ardyil.ultimate`
- Android versionName: `120.0`
- Android versionCode: `12001`
- minSdk: 23
- targetSdk: 33 (Android 13 compatibility)

## 120.0 learning features
- Grammar Sprint: 24 offline multiple-choice questions across A1, A2, B1, and B2, with answer feedback and explanations.
- Sentence Builder: eight offline word-order exercises.
- Weekly Study Planner: seven-day calendar and four daily routines.
- New progress is stored inside the active learner account state and uses the existing `save()` persistence path. No server or new network dependency is introduced.
- Grammar exercises are practice content, not CEFR certification or a full four-skill assessment.

## CI correction
The browser end-to-end suite previously ran before the 120.0 Learning Studio injection step. The test therefore searched for a component that had not yet been inserted into the packaged HTML. Workflow order was corrected so the pipeline now:
1. Promotes the app identity to 120.0.
2. Injects the 120.0 Learning Studio.
3. Runs release and static feature checks.
4. Runs the complete browser interaction suite.

Fix commit: `680c7a569ab39a31ae15622ca011349a8e9c0c54`.

## Verified build evidence
Workflow run: [47684833598](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47684833598) (run number 14).

- [x] Android project preparation passed.
- [x] 100.0 design regression passed.
- [x] 120.0 Learning Studio injected exactly once.
- [x] 120.0 release identity and static learning-studio checks passed.
- [x] Browser interaction suite passed, including Grammar Sprint, Sentence Builder, and Weekly Study Planner.
- [x] Android release APK compilation passed.
- [x] Package identity and version metadata verified: `com.ardyil.ultimate`, `120.0`, `12001`.
- [x] APK alignment and Android 13 target profile verified.
- [x] APK signing and certificate-match gate passed.
- [x] Signed artifact uploaded: `ARDYIL-120.0-Private-APK`, artifact ID `16002786022`.
- [x] Signed APK size: 2,274,639 bytes.
- [x] Signed APK SHA-256: `5d0772f6ea4346b46cab747f20949b58743ccbd37a4c5f1eedaa2c417ee5b870`.
- [x] Release signing certificate SHA-256 expected and accepted by the workflow: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`.

## Latest pipeline investigation — 7 December 2026

The original run #15 installed the 100.0 baseline and updated it to 120.0 successfully. Its diagnostic ActivityManager dump showed `com.ardyil.ultimate/.MainActivity` in RESUMED state with a live process record. That run did not prove the WebView had completed its first draw; its smoke-test command failed because the emulator action split a multi-line shell conditional into separate commands.

Additional CI corrections:
- Run #16 confirmed the existing signing certificate SHA-256, but its macOS signing job stopped at the Linux-only `stat -c%s` command. Size and checksum commands were made cross-platform.
- The sign job now uses the Intel macOS runner for Android emulator virtualization.
- The emulator smoke test now lives in `scripts/smoke-test-android-v120.sh`, called as one command. It checks the 100.0 → 120.0 in-place update, process presence, resumed MainActivity, and WebView first draw within 45 seconds, while retaining logcat, activity, package, process, UI-dump, and screenshot diagnostics.
- Latest workflow source commit: `a7aaf615daf434d3a0d6e6b0bafd80fdc8f14466`.
- Latest validation run: [47690055024](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47690055024), run #20. The build/browser validation is still in progress at this checkpoint; no final emulator pass is claimed.

## Remaining release gates
- [ ] Complete the Android 13 emulator in-place update test: install signed 100.0 baseline (versionCode 10001), update with signed 120.0 (versionCode 12001), then launch the app. The test was still running when this checkpoint was written; no pass is claimed here.
- [ ] Install 120.0 as an update over the existing ARDYIL app on Infinix Smart 8 / Android 13 without uninstalling or clearing app data.
- [ ] Confirm learner login, profile, XP, coins, lesson completion, quiz history, achievements, preferences, and placement results remain intact on the physical device.
- [ ] Test native TTS, microphone permission, recording/playback, file chooser, notification behavior, and OS accessibility settings on the physical device.
- [ ] Test offline academy, dictionary, lessons, quizzes, review, and account access with the network disabled.
- [ ] Complete content/editorial review and extended learning-quality review of the new question bank and planner.
- [ ] Obtain owner acceptance before merging PR #37.

## APK size target
The signed APK currently measures 2,274,639 bytes (about 2.27 MB). The earlier 120 MB target is not met. No dummy or padding files were added merely to inflate the APK; any meaningful size increase should come from reviewed offline learning content or optional media packs.

## Data protection
Do not uninstall the existing app or clear application data before the physical update test. Keep the prior signed APK as a rollback reference until the in-place update and learner-data checks are complete.
