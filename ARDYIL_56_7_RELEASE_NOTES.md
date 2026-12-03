# ARDYIL 56.7 — Word Quest Swipe Gameplay & Premium Legibility

Date: 3 December 2026  
Version name: 56.7  
Android version code: 5608  
Release type: offline game-flow and accessibility refinement

## Included changes

- Word Quest keeps the original ARDYIL five-world adventure map, staged world unlocks, crossword grid, directional clues, daily target, and shared letter wheel.
- Adds touch/mouse swipe tracing across the circular letter wheel while retaining individual letter buttons for keyboard and accessibility use.
- Shuffles the shared letter ring once per world and keeps that order stable while the learner builds an answer.
- Validates a submitted word against the currently selected clue. A word belonging to another clue no longer completes the wrong crossword entry.
- Keeps clue selection, clear-answer, letter-hint, solved-word reveal, daily bonus, XP, coin awards, and account-specific progress.
- Preserves all existing Word Quest account-storage identifiers; no reset or migration of saved student progress is intended.
- Improves game typography, button targets, map-card status contrast, ring treatment, and light/dark theme colors. Text and clues use larger minimum sizes and explicit high-contrast colors.
- Uses original ARDYIL illustrations, puzzle words, and interface assets; only broad gameplay conventions are used as inspiration.

## Automated verification

- Static source checks confirm the 56.7 version metadata, swipe handler, stable letter wheel, and active-clue validation.
- Playwright regression covers world locking, map-to-board navigation, swipe input, wrong-clue rejection, letter selection/removal, answer submission, and account-scoped saved progress.
- Android release build and APK signing verification are triggered on the main branch after source QA.
- A successful CI build does not replace installation and touch testing on the target Android phone.
