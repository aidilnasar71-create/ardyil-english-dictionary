# ARDYIL Project Checkpoint — Version 57.4 Integration Candidate

Date: 5 December 2026  
Repository: aidilnasar71-create/ardyil-english-dictionary  
Branch: feature/ardyil-100-completion  
Pull request: #34  
Target product: ARDYIL Ultimate English Academy 100.0

## Android package
- Application ID: com.ardyil.ultimate
- Version name: 57.4
- Version code: 5616
- Minimum supported Android SDK: 23
- Compile / target SDK: 36 / 36 (from the Android release build workflow)
- The application ID and release signing keystore are retained by the existing build pipeline.

## Changes after the 57.3 candidate
- Added a 24-question written placement diagnostic covering A1 through C2, with four items per band.
- Existing stored version-1 placement results (12 questions, A1–B1) remain readable. New attempts use placement schema version 2.
- Added tests for the six-band level progression, incomplete/duplicate/invalid answers, and legacy-result compatibility.
- Adaptive vocabulary review now prioritizes the oldest overdue words and explains why a word is due; the end screen identifies the next scheduled word.
- Smart Mistake Review now explains due, overdue, failed-review, and mastered states.
- Added regression scripts for the adaptive review and expanded placement diagnostic.

## Upgrade compatibility
Version code 5616 is greater than the previous 57.3 integration candidate (5615), so the 57.4 candidate can be installed as an update over the prior candidate without uninstalling or clearing data.

## Verification status
- Latest source validation and Android release workflow results must be checked on PR #34 before installation.
- A successful GitHub Actions build does not prove physical device behavior.
- Device verification remains required on Infinix Smart 8 / Android 13, especially account retention, SQLite recovery, microphone, TTS, file export/import, notifications, and offline operation.

## Device test rule
Install as an update over the current ARDYIL installation. Do not uninstall ARDYIL or clear storage during the account-preservation test.
