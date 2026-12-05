# ARDYIL 100.0 — Release Candidate Checkpoint

Updated: 5 December 2026

## Release identity
- Target release: **ARDYIL Ultimate English Academy 100.0**.
- Development branch: `feature/ardyil-100-completion`.
- Review: PR #34.
- Android application ID: `com.ardyil.ultimate` (preserved).
- Android versionName: `100.0`.
- Android versionCode: `10000` (greater than the previously built 57.4 candidate, code 5616).
- The app's visible academy label and Android build workflow are now configured for 100.0.
- This is a direct 100.0 release candidate build. It is not a claim that every product workstream or physical-device acceptance test is complete.

## Existing implementation in this candidate
- Existing WebView localStorage account store remains the compatibility and primary store.
- A private Android SQLite snapshot mirrors valid student account data and serves as a last-resort local recovery source when both browser stores are unusable.
- Native SQLite snapshot payloads are size-bounded and validated; there is no destructive migration, new permission, password-format change, or cloud sync.
- Smart Mistake Review explains new, due-today, overdue, failed-review, and mastered states.
- Adaptive vocabulary review explains card review status, orders due cards chronologically, prioritizes oldest overdue cards, and shows the next scheduled item after a session. The current bank is a small curated set, not the full dictionary.
- Placement diagnostic contains 24 written questions across A1, A2, B1, B2, C1, and C2, with four questions per band.
- Existing version-1 12-question placement results remain readable; new attempts use version 2.
- Placement results are diagnostic, not official CEFR certification and not a complete four-skill language test.

## Previous verified CI evidence — 57.4 source candidate
- Android build and signing run: [47506217527](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47506217527).
- Package: `com.ardyil.ultimate`; versionName `57.4`; versionCode `5616`.
- APK signing verification passed with v1, v2, and v3 schemes.
- Signing certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`.
- Signed APK SHA-256: `59e7cbf1a5046fa66f9ceda5a6da574f970761d1c4901665b64a6c9dd621f137`.
- Storage regression simulation and browser interaction suite passed on the prior candidate.
- Latest source validation before changing the version identity passed in run [47506424459](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47506424459).

## 100.0 build verification
- [x] Build script now sets Android versionName to `100.0` and versionCode to `10000`.
- [x] Main academy header now displays `ULTIMATE ENGLISH ACADEMY · 100.0`.
- [x] APK workflow now checks package `com.ardyil.ultimate`, versionName `100.0`, and versionCode `10000`, then produces the `ARDYIL-100.0-Private-APK` artifact.

- Package metadata verified by the build workflow: `com.ardyil.ultimate`, versionName `100.0`, versionCode `10000`.
- APK v1, v2, and v3 signature verification: PASS.
- Signing certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64` (same release identity as the prior candidate).
- Signed APK size: `2,266,447` bytes.
- Signed APK SHA-256: `88eec1d9739961f6f94dfb206272fe6945c97cf3fd1dff3a1e40df5116373861`.
- Signed artifact: `ARDYIL-100.0-Private-APK`, artifact ID `15927321914`.
- Source/browser run: https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47507090054
- Build/sign run: https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47507090140
- [x] Source validation and browser interaction suite: PASS — workflow run 47507090054.
- [x] Android release build and APK signing: PASS — workflow run 47507090140.

## Remaining release gates
- [ ] Install 100.0 as an update over the current ARDYIL installation on Infinix Smart 8 / Android 13 without uninstalling or clearing app data.
- [ ] Verify login, profile, XP, coins, lesson completion, quiz history, achievements, preferences, and placement results survive the update.
- [ ] Test SQLite recovery from a controlled test account after making both browser stores unavailable.
- [ ] Test fresh install, interrupted writes, low storage, malformed snapshots, and export/import ownership checks on a physical Android device.
- [ ] Test native TTS, microphone permission, recording for at least three seconds, playback, stop behavior, file export/import, and notifications.
- [ ] Test offline academy, dictionary, lessons, quizzes, review, CEFR guides, and local account access with network disabled.
- [ ] Audit the adaptive scheduler against real study sessions and extend beyond the small curated vocabulary card bank.
- [ ] Add mastery evidence per skill and audit quiz banks for objective alignment and ambiguous distractors.
- [ ] Complete editorial reviews of core lessons, CEFR content, and dictionary definitions/examples; structural uniqueness alone is not a content-quality certificate.
- [ ] Complete privacy, accessibility, and performance checks on the target handset.
- [ ] Obtain owner acceptance and merge only after all release gates are documented.

## Data protection
Never uninstall ARDYIL or clear application data before the 100.0 update test. Keep the previous signed APK available as a rollback reference until the in-place update and account checks are complete. A fresh install would invalidate the account-preservation check.
