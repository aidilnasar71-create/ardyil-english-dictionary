# ARDYIL 100.0 — Engineering Progress Checkpoint

Date: 6 December 2026  
Baseline: ARDYIL 57.2 on `main`  
Working branch: `feature/ardyil-100-0-foundation`  
Target Android identity: `com.ardyil.ultimate` · versionName `100.0` · versionCode `10001`

## Completed source work

- Added a separate 100.0 design layer for Ivory, Midnight, and Amethyst: semantic text/surface/accent colors, shared typography, control radii, button/touch sizing, focus states, responsive safe areas, and OS reduced-motion/high-contrast/forced-colors handling.
- Added the 100.0 Android version promotion script and static release gate.
- Added a separate GitHub Actions build/sign workflow for the 100.0 branch. It retains the 57.2 app ID and signing process, validates package metadata, and rejects a signing certificate that differs from the previous release lineage.
- Added a browser test for theme tokens, typography, control sizing, the existing theme/font settings, accessibility preferences, and phone-width overflow.
- Added a physical-device acceptance checklist for updating ARDYIL 57.2 on the Infinix Smart 8 without uninstalling or clearing data.
- Fixed backup compatibility for Word Quest's daily reward date: the older app writes unpadded values (for example `YYYY-M-D`), while the importer previously accepted only zero-padded dates. Import now validates the actual calendar date, accepts both valid legacy forms, and normalizes the date to the existing app format.
- Added static and browser regression coverage to make sure the legacy date survives backup restore.

## CI findings and current status

The source-preparation step has passed in recent runs. Browser validation surfaced test-harness assumptions, which have been corrected on the branch:

1. The backup importer rejected its own legacy Word Quest date format. The app importer, static guard, and restore regression test have been updated.
2. The first 100.0 visual test tried to open navigation while the account gate/intro hid the menu. The design test now exercises the existing theme and font event handlers directly; the full application browser suite continues to test visible menu/settings interaction after a QA account is created.

Latest 100.0 release candidate run: GitHub Actions run `47632117704` (run #21), commit `1d0c2c099001a8da94ced6fd848810abfcc8c0a9`. The Android release build, package metadata/SDK gate, APK alignment, signing, certificate-lineage check, and signed-artifact upload all completed successfully. The signed artifact was uploaded as `ARDYIL-100.0-Private-APK` (2,209,622 bytes). Its signer SHA-256 is `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`, matching the recorded ARDYIL 57.2 signing certificate. The overall workflow was marked failed only because the GitHub-hosted Android emulator could not launch: emulator 37.3 explicitly rejected software CPU emulation while the runner had acceleration disabled (`Software CPU emulation (-accel off) is not supported`). This is a CI emulator boot failure, not an APK signing failure.

The workflow has now been corrected to permit the emulator's TCG software fallback and to install the actual ARDYIL 57.2 baseline (versionCode 5614) before applying 100.0 (versionCode 10001). It also reports post-signing validation failures accurately. This correction commit still needs a new Actions run; physical installation on the Infinix Smart 8 remains unverified.

## Remaining release gates

- Latest 100.0 browser suite must pass, including backup restore and the new theme checks.
- 100.0 promotion must pass and the Gradle package identity must report versionName 100.0 / versionCode 10000.
- Android release compilation, APK metadata inspection, signing verification, and checksum recording must succeed.
- The signing certificate must match the installed 57.2 release.
- Install the signed APK as an update on Infinix Smart 8 / Android 13 and verify existing account, XP, coins, lessons, offline dictionary, TTS, microphone, notifications, and backup/restore.

Do not merge this branch into `main` or call 100.0 release-ready until the automated release gates pass. Physical-device acceptance remains a separate requirement.
