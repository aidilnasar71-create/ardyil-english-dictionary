# ARDYIL 57.1 — Quiz Contrast & Readability Fix

Date: 4 December 2026  
Base release: ARDYIL 57.0  
Version name: 57.1  
Android version code: 5613

## Issue addressed

A device screenshot of the general quiz showed low-contrast text on the light quiz card. The question, item-count label, question counter, correct-answer counter, and disabled next-question button were difficult to read.

## Changes

- Adds explicit high-contrast text colors for the quiz label, progress counter, score, question, intro and answer explanation.
- Applies theme-aware colors for Ivory, Midnight and Amethyst.
- Makes the disabled “Soal berikutnya” button readable without implying that it is active.
- Preserves the existing question bank, answer logic, scores, progress history, and sound effects.
- Increments Android versionName to 57.1 and versionCode to 5613 for in-place update eligibility.

## Quality checks

- Static validation requires the quiz contrast rules in all three themes.
- Browser regression check measures text/background contrast for the quiz eyebrow, question-count label, progress counter, score, question and intro; minimum ratio is 4.5:1.
- Browser regression check verifies the disabled next-question button is fully visible and has readable text.
- Existing browser, audio-core, dictionary, storage, and Android release checks remain required.

## Device verification

After CI produces a signed APK, install it over ARDYIL 57.0 on Infinix Smart 8 / Android 13 without uninstalling 57.0 first. Confirm that the quiz screen is readable in all themes and that saved profile/progress remain intact.

A successful CI build does not replace physical device verification.
