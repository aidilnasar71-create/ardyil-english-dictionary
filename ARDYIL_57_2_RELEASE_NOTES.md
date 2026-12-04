# ARDYIL 57.2 — Video-driven UI/UX fixes

Date: 4 December 2026  
Base release: ARDYIL 57.1  
Version name: 57.2  
Android version code: 5614

## Changes

- Simplifies the bottom navigation to six direct destinations, including Beranda.
- Replaces the wide floating Back/Beranda dock with one compact Back control so the lower part of lesson and game screens has more usable space.
- Fixes text contrast in the light-theme drawer headings, drawer descriptions, and adaptive-learning analytics panel.
- Updates remaining visible 56.8 adaptive-learning and curriculum labels to 57.2 in the packaged app.
- Uses the ARDYIL dark brand surface behind the WebView while the opening experience loads to reduce the initial white flash.
- Adds regression checks for six-tab navigation, compact Back control, adaptive-panel contrast tokens, and visible version labels.

## Verification

The browser and Android release workflows must complete successfully before this release is treated as build-ready. Automated browser tests do not substitute for physical-device testing.

## Device verification remaining

- Install 57.2 over 57.1 on Infinix Smart 8 / Android 13 without uninstalling first.
- Confirm the profile, XP, coins, lesson progress, and account data remain intact.
- Check all six tabs, Back behavior, drawer readability, adaptive analytics readability, and lower-page content clearance.
- Recheck startup and the complete opening sequence on the physical handset.
