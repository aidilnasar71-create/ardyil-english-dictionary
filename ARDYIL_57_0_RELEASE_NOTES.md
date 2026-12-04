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
## Verified CI build (4 December 2026)

- Source validation (push): run 47268870723 — success.
- Source validation (pull request): run 47268874544 — success.
- Android build and browser integration tests: run 47268870999 — success.
- Signing and APK verification job: run 47268870999 — success.
- Artifact: ARDYIL-57.0-Private-APK, artifact ID 15810771214.
- APK file size: 2,262,351 bytes.
- APK SHA-256: 6c1f74c5dca3d5786e4ebdce22047b9471ca17655d7d77b70eb7418748b2870b.
- Signing certificate SHA-256: b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64 (matches ARDYIL 56.9).
- APK signature schemes verified by apksigner: v1, v2, and v3.
- Merged to main by commit 73884276f10dedd39f9c62c8369ffcb51412385d.

## Remaining device verification

- Install/update test on Infinix Smart 8, Android 13.
- Confirm the saved student profile and learning progress survive in-place update.
- Verify actual touch layout, all three sound profiles, volume/mute, theme contrast, font scaling, offline learning, notifications, camera/gallery, and microphone playback on the handset.

The signed private APK is available for private testing. Physical-device verification is still pending; this is not a claim of Play Store readiness.

## Device verification still required

- Install the signed APK over ARDYIL 56.9 without uninstalling first.
- Confirm all student profiles and saved progress remain present.
- Test button placement and touch targets across the app on Infinix Smart 8 (Android 13).
- Test all three sound profiles, master mute, volume adjustment, reduced-motion mode, font scaling, and each of the three visual themes.
- Confirm offline lessons, dictionary, tutor, microphone, gallery/camera, and notification behavior remain intact.

A successful CI build does not replace real-device testing. This private APK is not being described as Play Store-ready until the remaining device and policy checks are complete.
