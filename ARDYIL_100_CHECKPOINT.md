# ARDYIL 100.0 — Development Checkpoint

Updated: 5 December 2026

## Baseline and candidate
- Main branch remains the verified ARDYIL 57.2 baseline.
- Product target remains one coherent ARDYIL Ultimate English Academy 100.0 release.
- Development branch: `feature/ardyil-100-completion`.
- Current review: PR #34.
- Current integration candidate: ARDYIL 57.4 / Android versionCode 5616.
- 57.4 is an internal upgrade candidate, not a public 100.0 release.
- The 57.4 version code is above the previous 57.3 candidate (5615), enabling an in-place update test over an already-installed 57.3 build.

## Implemented in the current branch
- Existing WebView localStorage account store remains the compatibility and primary store.
- A private Android SQLite snapshot mirrors account data and serves as a last-resort local recovery source when both browser stores are unusable.
- Native SQLite snapshot payloads are size-bounded and structurally checked by the WebView account-store normalizer.
- Smart Mistake Review explains why a question is new, overdue, due today, or returned after an unsuccessful review; the dashboard describes the mastered count.
- Adaptive vocabulary review sorts due words chronologically, prioritizes the oldest overdue words, explains each word's review status, and shows the next scheduled word at session completion.
- Placement diagnostic expanded from 12 to 24 written questions, four in each A1, A2, B1, B2, C1, and C2 band.
- The old version-1 12-question placement result format is still accepted and recalculated when an existing student account is opened.
- Placement results are explicitly diagnostic and are not described as official CEFR certification.
- Regression scripts cover SQLite snapshots, Smart Mistake Review reasons, adaptive review scheduling, and placement version compatibility.

## Validation evidence
- The previous 57.3 candidate was built and signed successfully by GitHub Actions.
- For the current 57.4 candidate, new source-validation and Android build workflows were triggered after the version and curriculum changes.
- Do not describe the current 57.4 CI as passed until the latest runs complete.
- Browser interaction tests are simulation tests; they do not verify real Android storage, microphone hardware, notifications, or TTS engines.

## Remaining release gates
- [ ] Confirm the current 57.4 source/browser regression workflows pass.
- [ ] Confirm the current 57.4 Android release APK builds, signs, and verifies against the existing application ID and signing certificate.
- [ ] Install 57.4 as an in-place update over the installed 57.3 on Infinix Smart 8 / Android 13 without uninstalling or clearing app data.
- [ ] Verify the existing student's login, profile, XP, coins, lesson completion, quiz history, achievements, preferences, and placement result survive the update.
- [ ] Test SQLite recovery from a controlled test account after making both browser stores unusable.
- [ ] Test fresh install, interrupted writes, low storage, malformed snapshots, and export/import ownership checks on a physical Android device.
- [ ] Test native TTS, microphone permission, recording for at least three seconds, playback, stop behavior, file export/import, and notifications.
- [ ] Test offline academy, dictionary, lessons, quizzes, review, CEFR guides, and account access with network disabled.
- [ ] Complete editorial reviews of the 50 core lessons, CEFR content, and dictionary definitions/examples.
- [ ] Complete privacy, accessibility, and performance checks on the target handset.
- [ ] Merge the branch and approve ARDYIL 100.0 only after documented device acceptance.

## Data protection
Never uninstall ARDYIL or clear application data before the 57.4 update test. A fresh install would invalidate the account-preservation test. Keep the previous signed APK available as a rollback reference until the in-place update and account checks are complete.
