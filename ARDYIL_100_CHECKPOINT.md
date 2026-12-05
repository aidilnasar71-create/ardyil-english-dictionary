# ARDYIL 100.0 — Development Checkpoint

Updated: 5 December 2026

## Baseline and candidate
- Main branch remains ARDYIL 57.2.
- Target product: ARDYIL 100.0.
- Development branch: feature/ardyil-100-completion.
- Current PR: #34 — SQLite recovery mirror for student accounts.
- Integration candidate generated: ARDYIL 57.3, Android versionCode 5615.
- ARDYIL 100.0 is not yet a public release and has not been merged to main.

## Implemented
- scripts/apply-100-native-storage.py adds an app-private SQLite snapshot to the Android WebView bridge.
- scripts/check-ardyil-100-storage.py validates the storage contract, payload size bounds, and protected TTS/recording bridge.
- scripts/test-storage-foundation.js tests browser persistence, browser backup recovery, Android SQLite mirroring, native recovery, repair of browser stores, invalid snapshot rejection, and quota fallback.
- Existing localStorage account schema remains the compatibility and primary store.
- SQLite is a secondary private recovery snapshot; this is not a SQLite-first migration.
- Profile > Data & Backup displays native snapshot status when running in the Android APK.
- Android version increased to versionName 57.3 / versionCode 5615 so the candidate can update an installed 57.2 app without a downgrade/equal-version conflict.
- Application ID and signing certificate remain unchanged.

## CI evidence — candidate a8d5df73c78ed96e626a084a49e16a61c249519a
- Source/browser validation on push: PASS — run 47485042515.
- Source/browser validation on PR #34: PASS — run 47485046008.
- Android build/sign workflow: PASS — run 47485042498.
- Storage tests: PASS — browser primary/backup, native SQLite mirror, native restore, browser repair, invalid snapshot fail-closed behavior, and quota fallback.
- Browser interaction suite: PASS — 50 core lessons, CEFR, offline dictionary, quizzes, tutor, navigation, accessibility, and no JavaScript page errors.
- Android release APK build: PASS.
- Package metadata check: PASS — applicationId com.ardyil.ultimate, versionName 57.3, versionCode 5615.
- APK signature verification: PASS for v1, v2, and v3.
- Signing certificate SHA-256: b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64.
- Signed APK size: 2,266,447 bytes.
- Signed APK SHA-256: e58d1920734870545cbdbdb0ab1d344eef002bb8c1469db197b1edfac6d69999.
- GitHub Actions artifact: ARDYIL-57.3-Private-APK, artifact ID 15918006885.
- The packaged APK contains assets/index.html and assets/kamus.html, includes the SQLite recovery bridge, and contains no MP4/M4V assets.

## Remaining release gates
- [ ] Install 57.3 as an update over the installed 57.2 on Infinix Smart 8 / Android 13 without uninstalling or clearing app data.
- [ ] Confirm student login, profile, XP, coins, lesson completion, quiz history, and preferences remain intact.
- [ ] Confirm native SQLite recovery after intentionally making browser primary and backup unavailable in a controlled test account.
- [ ] Confirm native TTS, microphone permission, recording/playback, file export/import, notifications, and accessibility behavior on the target handset.
- [ ] Review and merge PR #34 only after the physical device update/recovery test.
- [ ] Do not promote this 57.3 integration candidate as ARDYIL 100.0 until the full roadmap gates are complete.

## Next step
Use the signed APK artifact in PR #34 to run a non-destructive update test on the target handset. Never uninstall ARDYIL or clear its data before the update test; doing so would invalidate the account-preservation check.
