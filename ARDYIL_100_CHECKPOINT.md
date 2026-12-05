# ARDYIL 100.0 — Development Checkpoint

Updated: 5 December 2026

## Baseline and candidate
- Main branch remains the verified ARDYIL 57.2 baseline.
- Product target remains one coherent ARDYIL Ultimate English Academy 100.0 release.
- Development branch: `feature/ardyil-100-completion`.
- Current review: PR #34.
- Current internal integration candidate: ARDYIL 57.4 / Android versionCode 5616.
- 57.4 is not the public ARDYIL 100.0 release.
- The version code is greater than the previous 57.3 candidate, so it is intended for an in-place update over an installed 57.3 build.

## Implemented in the current branch
- Existing WebView localStorage account store remains the compatibility and primary store.
- A private Android SQLite snapshot mirrors valid student account data and serves as a last-resort local recovery source when both browser stores are unusable.
- Native SQLite snapshot payloads are size-bounded and validated; there is no destructive migration, new permission, password format change, or cloud sync.
- Smart Mistake Review explains new, due-today, overdue, failed-review, and mastered states.
- Adaptive vocabulary review explains card review status, orders due cards chronologically, prioritizes oldest overdue cards, and shows the next scheduled item after a session. The current bank is a small curated set, not yet the full dictionary.
- Placement diagnostic contains 24 written questions across A1, A2, B1, B2, C1, and C2, with four questions per band.
- Existing version-1 12-question placement results remain readable; new attempts use version 2.
- Placement results are explicitly diagnostic, not official CEFR certification and not a complete four-skill language test.
- A safe Android 13 device acceptance checklist is available in `ARDYIL_100_DEVICE_ACCEPTANCE.md`.

## Verified automation — ARDYIL 57.4 candidate
- Source validation on push: PASS — workflow run 47506217510.
- Source validation on PR #34: PASS — workflow run 47506221456.
- Android release build: PASS — workflow run 47506217527.
- Android APK signing and verification: PASS — v1, v2, and v3 signature schemes.
- Package metadata: PASS — `com.ardyil.ultimate`, versionName `57.4`, versionCode `5616`.
- Signing certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64` (same release certificate used by the prior candidate).
- Signed APK size: 2,266,447 bytes.
- Signed APK SHA-256: `59e7cbf1a5046fa66f9ceda5a6da574f970761d1c4901665b64a6c9dd621f137`.
- Signed GitHub Actions artifact: `ARDYIL-57.4-Private-APK`, artifact ID `15927032152`.
- Storage regression simulation: PASS — browser primary/backup, native SQLite mirror, fallback recovery, browser repair, malformed snapshot rejection, and quota handling.
- Structural checks: PASS — 10,000 unique bilingual dictionary keys with A–Z coverage, 50 core lessons and question checks, 34/34 CEFR deep topics, 20 comic story profiles, and native audio bridge protection.
- Browser interaction suite: PASS — includes the 24-question A1–C2 diagnostic, legacy result compatibility, account/progress persistence simulations, review features, five-world/50-node map, offline interactions, themes/accessibility behavior, and no page JavaScript exceptions.

**Limits of CI evidence:** browser and storage-bridge tests are automated simulations. They do not prove that Android's real private SQLite file, microphone, speech engine, file picker, notification scheduler, or account upgrade behaves correctly on a physical handset.

## Remaining release gates
- [ ] Install 57.4 as an update over the current ARDYIL installation on Infinix Smart 8 / Android 13 without uninstalling or clearing app data.
- [ ] Verify login, profile, XP, coins, lesson completion, quiz history, achievements, preferences, and placement results survive the update.
- [ ] Test SQLite recovery from a controlled test account after making both browser stores unavailable.
- [ ] Test fresh install, interrupted writes, low storage, malformed snapshots, and export/import ownership checks on a physical Android device.
- [ ] Test native TTS, microphone permission, recording for at least three seconds, playback, stop behavior, file export/import, and notifications.
- [ ] Test offline academy, dictionary, lessons, quizzes, review, CEFR guides, and local account access with network disabled.
- [ ] Audit the adaptive scheduler against real study sessions and review interval quality; extend beyond the small curated vocabulary card bank.
- [ ] Add mastery evidence per skill and audit the quiz banks for objective alignment and ambiguous distractors.
- [ ] Complete editorial reviews of the 50 core lessons, CEFR content, and dictionary definitions/examples; structural uniqueness alone is not a content-quality certificate.
- [ ] Complete privacy, accessibility, and performance checks on the target handset.
- [ ] Obtain owner acceptance and merge only after all release gates are documented.

## Data protection
Never uninstall ARDYIL or clear application data before the 57.4 update test. A fresh install would invalidate the account-preservation check. Keep the previous signed APK available as a rollback reference until the in-place update and account checks are complete.
