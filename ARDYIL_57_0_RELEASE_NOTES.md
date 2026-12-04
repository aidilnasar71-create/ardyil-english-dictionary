# ARDYIL 57.0 — Unified Interface & Offline Sound Profiles

Date: 4 December 2026  
Version name: 57.0  
Android version code: 5612  
Base release: ARDYIL 56.9

## Main changes

### Unified button and control layout
- Applies one shared interaction standard to primary, secondary, ghost, icon, card, lesson, navigation, drawer, quiz, and form controls.
- Sets consistent control height, corner treatment, spacing, typography weight, focus indication, and disabled state.
- Preserves the purpose and hierarchy of primary, secondary, destructive, and transparent actions.
- Improves minimum touch-area sizing for common Android phone controls while keeping dedicated learning cards and navigation layouts intact.

### Text and color system
- Establishes a unified type hierarchy for page titles, section headings, card titles, body text, helper text, labels, and learning instructions.
- Uses theme-aware strong and muted text colors with consistent contrast behavior in Ivory, Midnight, Amethyst, and dark mode.
- Keeps the existing student text-size preference (Small, Normal, Large, Extra Large).
- Preserves reduced-motion preferences and makes transitions respect the setting.

### Offline sound effects
- Adds three selectable sound profiles: Soft (Lembut), Classic (Klasik), and Bright (Ceria).
- Adds 22 synthesized offline sound cues for navigation, buttons, lessons, panels, coins, XP, correct/incorrect answers, quiz completion, levels, streaks, and celebrations.
- Retains the existing master effects switch and 0–100% volume slider.
- Saves the selected sound profile locally on the device; no sound file downloads or network connection are required.
- Keeps teacher narration and pronunciation playback separate from interface sound effects.

## Build and verification

- Build pipeline sets versionName=57.0 and versionCode=5612.
- The private APK build applies the Duolingo-inspired navigation integration first, then the ARDYIL 57.0 design and sound system.
- Static UI checks verify all three themes, control styles, typography settings, sound selector, and the 22 sound cue patterns.
- Existing audio-core, dictionary, account-storage, and browser interaction checks remain required.
- CI build, APK signature verification, and artifact checksum are recorded in this file after the run completes.

## Device verification still required

- Install the signed APK over ARDYIL 56.9 without uninstalling first.
- Confirm all student profiles and saved progress remain present.
- Test button placement and touch targets across the app on Infinix Smart 8 (Android 13).
- Test all three sound profiles, master mute, volume adjustment, reduced-motion mode, font scaling, and each of the three visual themes.
- Confirm offline lessons, dictionary, tutor, microphone, gallery/camera, and notification behavior remain intact.

A successful CI build does not replace real-device testing. This private APK is not being described as Play Store-ready until the remaining device and policy checks are complete.
