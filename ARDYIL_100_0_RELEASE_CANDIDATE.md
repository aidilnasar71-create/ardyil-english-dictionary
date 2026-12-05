# ARDYIL 100.0 — Release Candidate Checkpoint

Date: 5 December 2026  
Base: main / ARDYIL 57.2  
Base commit: `07baf1269fb86871d7d0a7044f2d193d15e3c2a5`  
Working branch: `feature/ardyil-100-premium-upgrade`  
Draft pull request: #35

## Release identity

- Android application ID: `com.ardyil.ultimate`
- Android `versionName`: `100.0`
- Android `versionCode`: `100000`
- Existing release signing certificate retained.
- Offline-first content and local student data remain the default.

## Changes in this candidate

1. Reworks the visible home experience: clearer hero hierarchy and a compact four-feature launch grid (offline dictionary, curriculum, offline tutor, and comics). The duplicate seven-item quick strip is hidden; the existing five-tab bottom navigation remains the single primary navigation. Secondary destinations such as map, game, and analytics remain available through the full menu and their dedicated screens.
2. Extends the shared visual system across cards, page headings, inputs, buttons, and theme-aware surfaces, with visible focus states and reduced-motion / high-contrast / forced-colors support.
3. Adds a dashboard Device Health Center. It checks whether local storage works and detects the current Android TTS, microphone/recording, and file-export bridge methods. It does not request permissions, record audio, or send data.
4. Updates the visible application label and Android build metadata to 100.0.
5. Adds static regression checks for the redesigned home and navigation, and wires them into the existing release workflow.
6. Adds a direct compiled-APK metadata check using `aapt dump badging`, ensuring the final manifest contains the expected application ID, versionName, and versionCode.

APK size is not capped by this release work. Assets, offline content, and media should be retained or expanded when they add real learning value; no feature should be removed simply to meet a size target.

## Existing capabilities retained by the base

The 57.2 source already includes the offline dictionary and 10,000-entry dictionary validation, lessons and quizzes, XP and coins, Word Quest, guided learning/map progression, comics and stories, novels, analytics dashboard, local student accounts and recovery safeguards, themes and sound profiles, notifications, file export, Android Text-to-Speech, and microphone recording.

The 100.0 changes preserve the account and progress storage structure, native audio bridge, application ID, and signing identity. CI checks the dictionary, source, audio core, browser interactions, and release build. The successful build is not proof that every aspirational item from the full product roadmap—such as a generative offline LLM or every proposed content bank—has been newly implemented. That still requires a feature-by-feature acceptance review.

## CI and APK verification — PASS

Latest workflow run: [Build and sign ARDYIL 100.0 Private APK #391](https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47508446674)

- Source preparation and regression checks: PASS.
- Offline browser interaction and theme/accessibility suite: PASS.
- Android release APK compilation: PASS.
- Compiled APK manifest metadata check: PASS.
- Verified application ID: `com.ardyil.ultimate`.
- Verified versionName: `100.0`.
- Verified versionCode: `100000`.
- APK signing and `apksigner verify`: PASS for v1, v2, and v3 schemes.
- Signed artifact: `ARDYIL-100.0-Private-APK`, artifact ID `15928001575`.
- Signed APK size: 2,266,447 bytes.
- APK SHA-256: `9b3e7bb21073df1aae7645925e2bbf7d91f44e3086839b26277440c8924f5bb8`.
- Signing certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`; it matches the recorded ARDYIL 57.2 release certificate.
- Artifact ZIP SHA-256: `2eabc53aa31e89ca633d02be8fd1d1927d22cf79d81173a60916906047acf367`.
- Downloaded artifact ZIP and APK archive integrity checks: PASS. Expected manifest, DEX, app HTML, and dictionary assets are present.

## Remaining physical-device release gates

- [ ] Install as an update on Infinix Smart 8 / Android 13 without uninstalling the existing app first.
- [ ] Confirm Android accepts the update signature.
- [ ] Confirm student profile, XP, coins, saved lessons, and learning progress remain intact.
- [ ] Test native TTS output and instructor voice.
- [ ] Test microphone permission, recording, stop, and playback.
- [ ] Test file export, notifications, offline dictionary, and accessibility behavior on the handset.
- [ ] Complete a feature-by-feature acceptance review against the entire ARDYIL 100.0 product specification.

CI proves that the candidate compiles, passes the automated browser checks, and produces a signed APK with the intended manifest identity. It does not replace physical-device acceptance.
