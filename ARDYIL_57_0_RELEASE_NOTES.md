# ARDYIL 57.0 — Simple UI, readable typography, and sound palette

Status: implementation branch; CI build and browser validation pending  
Base version: 56.9  
Branch: feature/ardyil-57-0-design-sounds

## Scope
- Standardize buttons, interactive cards, input controls, and navigation touch targets.
- Use a consistent sans-serif type system with a readable body baseline and clearer heading hierarchy.
- Improve foreground/background contrast for Ivory, Midnight, and Amethyst themes.
- Preserve the five-tab Duolingo-inspired navigation and ARDYIL branding.
- Expand offline UI sound patterns with distinct feedback for missions, achievements, unlocking, hints, notifications, and rewards.
- Add six sound preview controls to the existing sound settings area.
- Preserve the existing sound enable/disable setting, volume slider, font-size selector, Android Text-to-Speech, recording bridge, student accounts, curriculum, and offline content.

## Validation plan
- Run existing source, storage, protected audio, and browser regression checks.
- Run the new ARDYIL 57.0 static integration check.
- Run browser checks for touch target sizes, type sizes, five-tab navigation, sound settings, and contrast in all three themes.
- Build a release APK, sign it, and verify the APK signature and SHA-256.
- Physical installation, saved-progress preservation, audio playback, and interaction checks on Infinix Smart 8 remain separate required device checks.

No APK build, signing, or device test is claimed complete until the corresponding workflow evidence exists.
