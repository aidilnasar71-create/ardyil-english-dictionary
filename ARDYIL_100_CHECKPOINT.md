# ARDYIL 100.0 — Development Checkpoint

Updated: 5 December 2026

## Baseline
- Main branch: ARDYIL 57.2.
- Target product: ARDYIL 100.0.
- Development branch: feature/ardyil-100-completion.
- Current PR: #34 — SQLite recovery mirror for student accounts.
- No release APK for ARDYIL 100.0 has been built or approved.

## Implemented in this branch
- scripts/apply-100-native-storage.py: patches the prepared Android HTML and native bridge to add an app-private SQLite snapshot.
- scripts/check-ardyil-100-storage.py: validates the storage contract and confirms the audio bridge remains present.
- Build workflow runs the storage patch and checker before Android compilation.
- Source/browser workflow prepares the same patched asset and runs the storage checker.
- Profile > Data & Backup displays the state of the native snapshot when running in the Android APK.
- Browser primary and backup stores retain priority; Android SQLite is used as fallback if both are unavailable.

## Current verification
- GitHub Actions build run #337 is in progress.
- GitHub Actions source/browser run for PR #34 is queued/running.
- Device migration and restore on Infinix Smart 8 / Android 13: not yet tested.
- Merge to main: not done.

## Next work, in order
1. Fix any source/browser or Android compile failures from PR #34.
2. Add executable tests for valid/invalid native snapshot recovery, mirroring, and localStorage failure cases.
3. Complete physical Android install/update testing without uninstalling the old app or clearing its data.
4. Only then design the next data layer change; do not make SQLite primary until migration/rollback is proven.
5. Continue the wider 100.0 workstreams in ARDYIL_100_ROADMAP.md.

## Non-negotiable safeguards
- Preserve accounts, hashes, XP, coins, lesson progress, and backup ownership rules.
- Preserve native Text-to-Speech, MediaRecorder, playback, file chooser, and RECORD_AUDIO permission.
- No MP4/M4V or video playback in the APK.
- No cloud sync or generative-AI claims without real implementation and privacy review.
