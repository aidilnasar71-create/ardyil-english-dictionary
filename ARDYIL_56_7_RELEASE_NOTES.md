# ARDYIL 56.7 — Word Connect & Premium Theme Legibility

Date: 3 December 2026  
Version name: 56.7  
Android version code: 5609  
Release type: offline word-game interaction and visual accessibility refinement

## Word Quest — W.O.W.-inspired gameplay pattern

- Keeps the five illustrated ARDYIL worlds and their sequential unlock rules.
- Uses a crossword board with intersecting horizontal and vertical answers.
- Places the available letters in a circular wheel around the play area.
- Supports drag/swipe letter connection as well as tap-to-select, so the game remains usable with different touch styles.
- Shows the active clue, direction, answer length, selected-letter slots, and progress.
- Allows learners to remove a selected letter, clear the current answer, shuffle the wheel, or reveal a letter hint.
- Correct words reveal their crossing cells and award the existing XP/coin rewards.
- Completing a world unlocks the next world; the daily challenge and its bonus remain available.
- Preserves the existing per-student progress fields and offline game behavior.
- Uses original ARDYIL artwork and interface assets; no Words of Wonders artwork, branding, or proprietary assets are copied.

## Premium theme and text readability

- Reuses the Ivory Classic, Midnight Gold, and Amethyst Royal theme tokens.
- Keeps the board, answer area, clues, world map, and status panels tied to the active theme's paper, ink, muted, line, and accent colors.
- Increases the legibility of instructions, clues, progress labels, buttons, and feedback text.
- Uses the primary theme text color for labels placed on soft accent backgrounds, preventing low-contrast gold-on-pale text in Ivory.
- Maintains large touch targets on the letter wheel and action buttons.
- Adds clear keyboard focus outlines and retains reduced-motion support.
- Preserves the existing textbook modal text treatment for light and dark themes.

## Automated checks

- Extends the Word Quest browser test to exercise world locking, crossword navigation, clue selection, letter shuffle, mouse-drag letter connection, answer assembly, removable letters, word completion, and account-specific progress persistence.
- Adds contrast checks for key reading text across Ivory, Midnight, and Amethyst, targeting a minimum 4.5:1 text contrast ratio.
- Static source validation requires the game interaction and readability rules to remain present.

## Build configuration

- Android package preparation uses versionName 56.7 and versionCode 5609.
- APK build and signing are handled by the existing private GitHub Actions workflow.
- Build code 5609 is reserved for this installable update; it supersedes build code 5608 while retaining versionName 56.7 and the existing ARDYIL release signing identity.

This note records the source implementation and test coverage; APK build/test status is reported only from the actual workflow run below.

## Device validation still required

- Install the signed APK as an update over the previous release and verify saved progress remains intact.
- Check swipe accuracy, scrolling, wheel spacing, and touch response on the target Android phone.
- Review the three themes under actual device brightness and font-scale settings.
- Confirm native audio, microphone, camera/gallery, and notification behavior on-device.
