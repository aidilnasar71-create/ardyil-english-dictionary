# ARDYIL 57.0 — Working checkpoint

Base: ARDYIL 56.9  
Repository: aidilnasar71-create/ardyil-english-dictionary  
Branch: feature/ardyil-57-0-design-sounds  
Status: implementation staged; CI result pending

## Agreed requirements
1. Simplify and standardize button and control layouts for a broad age range, using Duolingo as an interaction reference while retaining ARDYIL identity.
2. Align text scale, font family, hierarchy, and color contrast across Ivory, Midnight, and Amethyst themes.
3. Expand offline sound effects and expose sound previews in the existing sound settings.
4. Preserve prior learning features, profiles, saved progress, microphone recording, Android Text-to-Speech, and offline capability.

## Implementation
- Build-time integration script: scripts/integrate-57-0-design-system.py
- Static source checks: scripts/check-v57-design-system.sh
- Browser visual checks: scripts/test-ardyil-57-0-ui.py
- Android version target: versionName 57.0, versionCode 5700
- The integration script modifies the packaged HTML asset during CI; the source application and learning data remain the base.

## Pending evidence
- CI source validation: pending
- Browser regression: pending
- Android release APK build: pending
- APK signing and verification: pending
- APK SHA-256 and artifact ID: pending
- Physical install/update and progress-preservation test on Infinix Smart 8: pending

Do not report 57.0 as released until the build, signing, and artifact checks pass. Do not report device testing as complete without handset evidence.
