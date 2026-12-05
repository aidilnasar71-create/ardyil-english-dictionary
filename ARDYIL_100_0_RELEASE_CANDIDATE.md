# ARDYIL 100.0 — Release Candidate Scope

Base: main / ARDYIL 57.2  
Base commit: 07baf1269fb86871d7d0a7044f2d193d15e3c2a5  
Working branch: feature/ardyil-100-premium-upgrade

## Release identity

- Android versionName: 100.0
- Android versionCode: 100000
- Application ID and existing private signing identity must remain unchanged.
- Offline-first operation and local student data remain the default.

## Implemented in this upgrade branch

1. Adds a final-loaded ARDYIL 100.0 presentation layer with theme-aware surfaces, refined typography, responsive spacing, stronger focus treatment, and system accessibility overrides.
2. Adds a dashboard Device Health Center that checks local storage and detects the existing native Android speech, microphone, and file-export bridge methods without requesting permissions or sending data.
3. Updates the visible in-app release label and Android build metadata to 100.0.
4. Adds a static gate for the 100.0 assets and retains the existing source, dictionary, audio-core, browser, release-build, and signing gates.

## Protected capabilities

The upgrade must retain existing student accounts and recovery safeguards, the 10,000-entry offline dictionary, lessons and quizzes, XP and coins, Word Quest, map progression, comics and stories, novels, dashboards, themes, sound profiles, notifications, Android file export, Text-to-Speech, and microphone recording.

No existing progress-storage key, account schema, application ID, or signing key is intentionally changed by this upgrade.

## Initial CI release evidence — 5 December 2026

- Workflow run #390: 47508128376 — SUCCESS.
- Browser interaction and theme/accessibility suite: PASS.
- Android release compilation and unsigned APK packaging: PASS.
- APK signing and `apksigner verify`: PASS for v1, v2, and v3 schemes.
- Artifact: `ARDYIL-100.0-Private-APK`, artifact ID `15927642618`.
- Signed APK size: 2,266,447 bytes.
- APK SHA-256: `9b3e7bb21073df1aae7645925e2bbf7d91f44e3086839b26277440c8924f5bb8`.
- Signed APK certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`, matching the recorded ARDYIL 57.2 release certificate.
- Downloaded artifact ZIP SHA-256: `22cb68dcb48d8d15570dcbb8dddd731f0951ad26fa667508ca7a41191a19686b`.
- The artifact ZIP was downloaded and inspected; it contains the signed APK, APK size note, and SHA-256 file. APK archive integrity check passed and the expected Android manifest, DEX, app HTML, and dictionary assets are present.
- A stricter follow-up workflow run #391 (`47508446674`) adds direct `aapt dump badging` verification of application ID and Android version metadata. It was still running when this checkpoint was recorded; do not mark that extra gate complete until its workflow result is successful.

## Remaining release gates

- [ ] Confirm run #391 direct APK manifest metadata check passes.
- [ ] Install as an update on Infinix Smart 8 / Android 13 without uninstalling the existing app.
- [ ] Confirm update signature compatibility on the physical handset.
- [ ] Confirm student profile, XP, coins, saved lessons, and progress remain intact after updating.
- [ ] Test native TTS, microphone permission, recording, playback, file export, notifications, offline dictionary, and accessibility settings on the handset.
- [ ] Complete a feature-by-feature review against the full ARDYIL 100.0 product specification. The successful CI build is not proof that every aspirational feature has been newly implemented or physically verified.

CI proves the current candidate can compile, pass its browser suite, and produce a signed APK. It does not replace physical-device acceptance.

## Verification boundaries

- CI and browser tests can verify the packaged assets, scripted UI behavior, APK compilation, and APK signature.
- The Device Health Center detects API availability; it does not prove that TTS voices work, microphone permission is granted, recording playback succeeds, or file export completes.
- Physical installation as an update, signature matching on the handset, Android 13 permission prompts, audio playback/recording, notifications, and data preservation still require testing on the target Infinix Smart 8.
- Do not describe the APK as ready to install until the 100.0 build and signature verification complete successfully.
- Do not claim the whole ARDYIL feature catalogue is complete solely because the release number is 100.0. Feature-by-feature acceptance remains an explicit release task.
