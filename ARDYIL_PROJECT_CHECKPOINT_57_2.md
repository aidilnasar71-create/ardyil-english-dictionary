# ARDYIL Project Checkpoint — Version 57.2

Date: 4 December 2026  
Repository: aidilnasar71-create/ardyil-english-dictionary  
Branch: feature/ardyil-57-2-accessibility  
Base release: main / ARDYIL 57.1  
Release source commit: b0d37a60d8bab290498f50e5b5c9189f7d6eb037  
Version name: 57.2  
Android version code: 5614

## Scope

Add support for operating-system accessibility preferences without removing existing in-app settings or changing student data structures.

## Source changes

1. New final-loaded accessibility stylesheet is injected into the packaged WebView HTML.
2. `prefers-reduced-motion: reduce` disables animation, transition, and smooth-scroll motion, with selector priority above the pre-existing manual reduce-motion class.
3. `prefers-contrast: more` strengthens keyboard focus indication and removes faded text opacity.
4. `forced-colors: active` uses operating-system focus and disabled-control colors.
5. Existing in-app reduced-motion toggle, font scaling, themes, sound profiles, quiz contrast, account storage, and offline content are retained.
6. Android versionName 57.2 / versionCode 5614; application ID and private signing configuration are unchanged.

## CI and artifact evidence

- Source validation workflow: PASS — run ID 47289523092.
- APK build and signing workflow: PASS — run ID 47289523035, run number 334.
- Static source, storage, audio-core, dictionary, and 10,000-entry dictionary checks: PASS.
- Browser interaction suite, quiz contrast checks, and OS accessibility preference emulation: PASS.
- Android release APK compilation: PASS.
- APK signature verification: PASS for v1, v2, and v3 schemes.
- Package metadata inspected from the APK manifest:
  - Application ID: `com.ardyil.ultimate`
  - versionName: `57.2`
  - versionCode: `5614`
  - minSdk: 23
  - targetSdk: 36
  - compileSdk: 36
- APK size: 2,262,351 bytes.
- APK SHA-256: `f6b99caa26b0331d5bf953beddb33643bf4d8ff8da88c4730d9658ac6c11251e`.
- Signed artifact: `ARDYIL-57.2-Private-APK`, artifact ID 15819307065; expires 3 January 2027 at 07:32 UTC.
- Signing certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`; matches the ARDYIL 57.1 release certificate.

## Release gates

- [x] Source validation workflow passed.
- [x] Browser interaction and accessibility-preference tests passed.
- [x] Audio-core and dictionary checks passed.
- [x] Android release APK built.
- [x] APK signed and signature verified.
- [x] Artifact checksum recorded and checked against the downloaded APK.
- [x] APK package name and version metadata inspected.
- [x] Signature certificate compared with ARDYIL 57.1 and matched.
- [ ] Installed as an update on Infinix Smart 8 / Android 13.
- [ ] Student profile, XP, coins, and learning progress confirmed after the device update.
- [ ] Native TTS, microphone permission, file chooser, notifications, and system accessibility behavior checked on-device.

CI and APK verification are complete. Physical installation and update-data preservation still require a test on the target handset.
