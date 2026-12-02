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
- Inline application JavaScript passed a parser/syntax check after the changes.
- Browser interaction tests were updated to check the world map, locked progression, 30 sequential comic pages, three characters per illustration, and bilingual vocabulary examples.
- GitHub Actions browser validation and signed APK build remain to be run after this pull request is reviewed and merged.
- Physical installation, update-signature matching, audio behavior, and performance still require verification on the target Android phone.

## Scope note
This update focuses on the issues visible in the supplied screenshots. It does not certify every previously requested ARDYIL feature as complete, and it does not claim that an APK has already been built or released.
