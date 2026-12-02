# ARDYIL 56.2 — Quick Access and Living Comic Episodes

Date: 2 December 2026
Base release: ARDYIL 56.1
Version name: 56.2
Android version code: 5603
Release type: offline navigation, storytelling, and visual polish

## Included changes

### One-touch global navigation
- Adds seven persistent destinations below the app header: Beranda, Belajar, Peta, Kamus, Komik, Game, and Data.
- Every destination uses the existing app router, preserves active-page highlighting, and remains reachable without opening the three-dot drawer.
- The compact two-row phone layout keeps all destinations visible without a horizontal menu carousel.

### Comic Universe story continuity
- Adds an episode-level story card showing genre, goal, challenge, location, previous episode, and next episode.
- Adds a cast roster with the two lead characters and two named supporting characters assigned to each series.
- Opening and closing narration now link the current episode to its previous/next chapter while retaining the existing genre-specific story profile.
- Character SVGs identify the active dialogue speaker and animate subtly during dialogue/vocabulary panels.
- Reduced-motion preference disables the speaking animation.
- Preserves 20 comic series, 10 episodes per series, 30 bilingual panels per episode, audio controls, quizzes, and account-specific reading progress.

### Word Quest presentation
- Refines the existing five illustrated destination cards with clearer artwork scale, status contrast, and active selection treatment.
- Retains the W.O.W-inspired world map, unlock progression, crossword board, clue jump, and letter-wheel quick destination.
- Uses original ARDYIL SVG scenery and game assets only.

### Theme and legibility
- New rules are scoped to the quick-navigation bar, Word Quest destination cards, and Comic reader additions.
- Uses current theme variables and explicit dark-mode surfaces; unrelated pages retain their component colors.

## Compatibility and limitations
- Account records, XP, coins, curriculum completion, Word Quest answers, comic completion, reading positions, quizzes, and backups keep their existing storage keys.
- Comic panels remain offline SVG compositions rather than hand-painted raster artwork or full-motion video.
- Active-speaker animation is CSS/SVG motion, not lip-synced animation or recorded human voice.
- English audio continues to use the Android Text-to-Speech engine.

## Release gates
- Static feature checks enforce versionName 56.2/versionCode 5603 and the new navigation/story elements.
- Browser regression covers direct route navigation, the existing five-world map, crossword/clue/letter-wheel actions, comic roster, story continuity, and active-speaker indicators.
- Android release build, signing continuity, and APK size must be checked by GitHub Actions.
- Physical install/update, TTS voice quality, microphone hardware, and real-device scrolling/performance still require the target handset.