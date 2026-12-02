# ARDYIL 56.1 — World Quest & Comic Studio Polish

Date: 2 December 2026  
Version name: 56.1  
Android version code: 5602  
Release type: incremental offline feature and navigation update

## Included changes

### Word Quest / W.O.W-inspired navigation
- Replaces the long world dropdown as the main entry point with a horizontal, illustrated five-world map.
- Uses original ARDYIL SVG scenery and cards; no Words of Wonders artwork or assets are copied.
- Shows each world's lock, active, completion, and word-progress state.
- Keeps the text-based world selector inside an accessible disclosure as a fallback.
- Selecting a world moves the learner directly to its crossword board.
- Selecting a clue or starting the daily challenge moves the learner directly to the answer wheel.
- Existing crossword words, scoring, XP, coins, daily reward, and account progress keys remain in place.

### Comic Universe
- Keeps the existing 20 series, 10 episodes per series, and 30 vertical panels per episode.
- Adds a distinct bilingual storyline profile to each series, with its own setting, goal, challenge, clues, evidence, setback, plan, result, and lesson.
- Adds two named supporting characters to every series; each illustrated panel shows the two leads plus one supporting character.
- Expands the SVG scene sequence to ten story-stage compositions and varies character poses and speaker emphasis.
- Adds subtle character motion with reduced-motion support.
- Adds a bilingual example block to each vocabulary panel.
- Preserves the reader's page identifiers, reading progress, completion quiz, audio controls, and account-specific persistence keys.

### Theme and legibility
- New presentation rules are scoped to Word Quest and Comic Studio.
- Existing Ivory, Midnight, and Amethyst theme variables are reused.
- Text colors are explicitly tied to the active theme tokens; unrelated screens are not globally recolored.

## Build configuration
- Android build patcher now sets versionName 56.1 and versionCode 5602.
- Build workflow artifact labels now use ARDYIL-56.1.
- Offline WebView and native bridge contracts are unchanged.

## Validation status
- Source-integrity validation: **passed** on GitHub Actions run 46927978549.
- Browser interaction regression: **passed** on the same run, including the new direct-jump Word Quest destination checks, no JavaScript page errors, 20 comic series × 10 episodes × 30 bilingual illustrated pages, three characters per scene, and mobile/landscape layouts.
- Android release build and APK signing: **passed** on GitHub Actions run 46927978569 (commit 8a336ceae0f21e54a6ef741041a589c21463e703).
- Signed artifact: `ARDYIL-56.1-Private-APK`, artifact ID 15631778168.
- APK size: 2,225,487 bytes (about 2.12 MiB).
- APK SHA-256: `6a560450d133bbd1536f5425a75c0d46dc4fab682c16a8817ace4557df2d76ac`.
- Signing certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`.
- Signing certificate fingerprint matches the ARDYIL 56.0 signed build (run 46916172329); the signing identity is unchanged, so an in-place update should be possible without uninstalling 56.0. Physical installation is still not tested here.
- Physical installation/update on the target Android phone, native TTS/microphone behavior, and real-device performance remain to be verified.

## Scope note
This build is compiled, signed, and browser-validated. It is not yet a claim that every previously requested ARDYIL feature is complete or that every hardware/device scenario has been tested.
