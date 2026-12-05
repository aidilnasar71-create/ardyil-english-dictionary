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

## Verification boundaries

- CI and browser tests can verify the packaged assets, scripted UI behavior, APK compilation, and APK signature.
- The Device Health Center detects API availability; it does not prove that TTS voices work, microphone permission is granted, recording playback succeeds, or file export completes.
- Physical installation as an update, signature matching on the handset, Android 13 permission prompts, audio playback/recording, notifications, and data preservation still require testing on the target Infinix Smart 8.
- Do not describe the APK as ready to install until the 100.0 build and signature verification complete successfully.
- Do not claim the whole ARDYIL feature catalogue is complete solely because the release number is 100.0. Feature-by-feature acceptance remains an explicit release task.
