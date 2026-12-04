# ARDYIL 57.2 — System Accessibility Support

Date: 4 December 2026  
Base release: ARDYIL 57.1  
Version name: 57.2  
Android version code: 5614

## Focus

Make the existing premium interface respond to accessibility preferences configured at the operating-system level, while preserving ARDYIL's existing in-app controls and offline-first behavior.

## Changes

- Respect `prefers-reduced-motion: reduce`: application transitions, animations, and smooth scrolling are disabled when the device requests reduced motion.
- Respect `prefers-contrast: more`: focus indicators become more explicit and muted supporting text is no longer faded.
- Respect `forced-colors: active`: keyboard focus uses system highlight colors; form controls retain system color adaptation and disabled controls use the system disabled-text color.
- Preserve the existing manual reduced-motion toggle, font-size selector, themes, sound settings, accounts, XP, coins, lessons, and learning progress.
- Increment Android versionName to 57.2 and versionCode to 5614 for in-place update eligibility. The existing application ID and private signing configuration remain unchanged.

## Quality checks

- Static validation requires all three operating-system accessibility media rules in the packaged WebView HTML.
- Browser regression emulates reduced motion, increased contrast, and forced-colors mode and checks the resulting media preferences and computed animation/transition durations.
- The full offline browser interaction, quiz contrast, audio-core, dictionary, storage, and Android release checks remain required.
- The signed APK workflow must complete and verify the Android APK signature before an artifact is shared.

## Device verification

Install 57.2 as an update over the existing ARDYIL installation on Infinix Smart 8 / Android 13. Do not uninstall the previous version or clear app data before confirming a safe backup. Verify account login, saved profile, XP, coins, lesson progress, offline dictionary, themes, audio, microphone permission, file chooser, and system reduced-motion behavior.

CI cannot verify the physical handset. Do not treat browser tests as proof of native-device behavior.
