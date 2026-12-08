# ARDYIL Project Checkpoint — Version 125.0

Date: 8 December 2026  
Repository: `aidilnasar71-create/ardyil-english-dictionary`  
Branch: `feature/ardyil-125-0-upgrade`  
Base commit: `07baf1269fb86871d7d0a7044f2d193d15e3c2a5`  
Base release: ARDYIL 57.2  
Target versionName: `125.0`  
Target Android versionCode: `5615`  
Application ID: `com.ardyil.ultimate`

## Implemented source changes

- Added the offline Personal Learning Cockpit to the dashboard.
- Added selectable weekly goals, six learning focus categories, a seven-day session view, and manual local session logging.
- Added quick routes to existing Learning Map, practice, dictionary, and profile pages.
- Used existing theme variables so the panel adapts to current ARDYIL themes.
- Added reduced-motion and keyboard-focus support.
- Added static validation and browser-level regression checks.
- Updated the Android build preparation script and private release workflow metadata to versionName 125.0 / versionCode 5615.
- Kept package ID, existing signing secret references, native audio bridge, account data and dictionary pipeline unchanged.

## Release gates

- [ ] Source validation passes.
- [ ] Browser interaction tests pass.
- [ ] Android release APK build passes.
- [ ] APK signature and package metadata are verified.
- [ ] Artifact checksum is recorded.
- [ ] Install as an update on Infinix Smart 8 / Android 13.
- [ ] Existing student profile, XP, coins and learning progress are confirmed preserved.
- [ ] Text-to-Speech, microphone recording/playback, file export, notifications and navigation are checked on the device.

This checkpoint records source changes only until GitHub Actions provides build and signing evidence. Do not call the APK ready to install before CI and physical-device gates are complete.
