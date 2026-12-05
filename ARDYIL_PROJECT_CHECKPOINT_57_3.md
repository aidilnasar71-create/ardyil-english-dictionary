# ARDYIL Project Checkpoint — Version 57.3 Integration Candidate

Date: 5 December 2026  
Repository: aidilnasar71-create/ardyil-english-dictionary  
Branch: feature/ardyil-100-completion  
Pull request: #34  
Source commit: a8d5df73c78ed96e626a084a49e16a61c249519a

## Android package
- Application ID: com.ardyil.ultimate
- Version name: 57.3
- Version code: 5615
- Compile SDK / Target SDK: 36 / 36
- Minimum SDK: 23
- Signed APK size: 2,266,447 bytes
- APK SHA-256: e58d1920734870545cbdbdb0ab1d344eef002bb8c1469db197b1edfac6d69999

## CI evidence
- Source/browser validation (push): PASS — run 47485042515.
- Source/browser validation (PR): PASS — run 47485046008.
- Android build and signing: PASS — run 47485042498.
- APK metadata guard: PASS — application ID, version name, and version code verified from compiled APK.
- apksigner verification: PASS — v1, v2, and v3.
- Signing certificate SHA-256: b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64.
- Artifact name / ID: ARDYIL-57.3-Private-APK / 15918006885.
- No MP4/M4V assets included.

## Main code change
The new app-private SQLite table holds a bounded JSON copy of the existing account store. Existing localStorage remains the primary compatibility layer. If both browser stores are unusable, the valid private SQLite snapshot can restore the accounts. No destructive database migration, new permission, cloud endpoint, or password-format change was introduced.

## Safeguards
- Existing application ID and signing certificate retained.
- versionCode incremented from 5614 to 5615 to allow a real update over 57.2.
- Existing native TTS, microphone recorder, file export, notification receiver, and RECORD_AUDIO permission retained.
- No MP4/M4V assets.
- PR #34 remains open and is not merged.

## Device verification — not yet complete
The CI checks are not a substitute for a real device test. Install the signed 57.3 APK as an update over the existing 57.2 installation on Infinix Smart 8 / Android 13, without uninstalling or clearing data. Verify that the student account and learning progress remain intact, then test native SQLite recovery, TTS, microphone, file export/import, and notifications.
