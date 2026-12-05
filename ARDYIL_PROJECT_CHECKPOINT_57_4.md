# ARDYIL Project Checkpoint — Version 57.4 Integration Candidate

Date: 5 December 2026  
Repository: aidilnasar71-create/ardyil-english-dictionary  
Branch: feature/ardyil-100-completion  
Pull request: #34  
Target product: ARDYIL Ultimate English Academy 100.0

## Android package
- Application ID: com.ardyil.ultimate
- Version name: 57.4
- Version code: 5616
- Minimum supported Android SDK: 23
- Compile SDK / Target SDK: 36 / 36
- Signed APK size: 2,266,447 bytes
- Signed APK SHA-256: `59e7cbf1a5046fa66f9ceda5a6da574f970761d1c4901665b64a6c9dd621f137`
- GitHub Actions signed artifact: `ARDYIL-57.4-Private-APK`, ID `15927032152`

## Verified CI
- Source validation on push: PASS — run 47506217510.
- Source validation on PR #34: PASS — run 47506221456.
- Android release build: PASS — run 47506217527.
- APK signature verification: PASS — v1, v2, and v3.
- Package metadata check: PASS — application ID, version name, and version code verified from compiled APK.
- Signing certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`.
- Browser interaction suite: PASS — full run, including 24-question A1–C2 diagnostic, old-result compatibility, map/checkpoint behavior, offline review, account persistence simulations, themes/accessibility, and zero page JavaScript exceptions.
- Storage regression tests: PASS — browser stores, native SQLite mirror/recovery simulation, malformed snapshot rejection, and quota fallback.
- Dictionary structural validation: PASS — 10,000 unique bilingual keys with A–Z coverage.
- CEFR structural validation: PASS — 34/34 deep topic guides, four skill paths across six levels, and four specialist programs.
- No MP4/M4V assets are included in the packaged APK workflow.

## Changes after the 57.3 candidate
- 24-question written placement diagnostic covers A1 through C2, with four items per band.
- Existing version-1 12-question placement results remain readable; new attempts use assessment version 2.
- Adaptive vocabulary review prioritizes overdue cards and explains next review timing; current card bank is still a small curated set.
- Smart Mistake Review explains queue status and mastery state.
- New regression tests protect review scheduling and placement compatibility.
- The SQLite feature remains a secondary local recovery snapshot, not a SQLite-first migration.

## Upgrade compatibility and device acceptance
Version code 5616 is greater than the previous 57.3 candidate (5615), so 57.4 is intended to install over 57.3 without uninstalling or clearing data. This compatibility intent has not yet been physically tested.

Before ARDYIL 100.0 can be approved, install 57.4 over the actual app on Infinix Smart 8 / Android 13 and complete `ARDYIL_100_DEVICE_ACCEPTANCE.md`. Device checks still need to verify account retention, real SQLite recovery, native TTS, microphone recording/playback, file export/import, notifications, offline operation, accessibility, and performance.

**Do not uninstall ARDYIL or clear app storage during the update test.** A GitHub Actions build and browser simulation do not substitute for real-device acceptance.
