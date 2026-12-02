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
- Adds the missing board scroll target so world selection can reach the crossword board.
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
- Android build patcher sets versionName 56.1 and versionCode 5602.
- Build workflow artifact labels use ARDYIL-56.1.
- Offline WebView and native bridge contracts are unchanged.

## Validation and release evidence
- Source-integrity validation and Playwright browser interaction tests: **passed**, GitHub Actions run 46928442685, on commit 913ee11fece41f439b0e7824c3209ea5f613c428.
- Browser coverage includes Word Quest world-to-board and clue-to-answer navigation, the five-world map, the comic catalogue and vertical reader, and mobile/landscape layouts.
- Android release build and APK signing: **passed**, GitHub Actions run 46928442633, on the same commit.
- APK signature verification passed for Android v1, v2, and v3 schemes.
- Signed artifact: `ARDYIL-56.1-Private-APK`, artifact ID 15632568318.
- APK size: 2,225,487 bytes (about 2.12 MiB).
- APK SHA-256: `cfdc059808c7a5c4863c291d16ac025f935d3ea8b6c35b2faac0844f07809617`.
- Signing certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`.
- The signing certificate fingerprint matches the ARDYIL 56.0 signed build (run 46916172329). This supports an in-place update from 56.0 without uninstalling, subject to physical-device confirmation.

## Remaining device checks
- Install ARDYIL 56.1 over the existing release on the target Android phone and confirm the upgrade path.
- Verify saved learner progress after update.
- Verify native Text-to-Speech, microphone recording permissions, touch response, scrolling, and performance on-device.
- Review actual light/dark theme contrast and sticky navigation overlap on the target handset.

## Scope note
The source-integrity checks, browser interaction suite, Android release build, and APK signature verification have passed. Physical installation and real-device behavior remain untested; this does not certify every previously requested ARDYIL feature as complete.
