# ARDYIL 56.8 — Word Quest 200-Level Expansion

Date: 3 December 2026
Version name: 56.8
Android version code: 5610

## Word Quest expansion

- Expands the offline game from five short worlds to 200 playable stages grouped into ten illustrated zones.
- Zones cover a city district, campus and library, nature and garden, coast and ocean, food and market, science lab, arts and culture, digital future city, world explorer, and mastery metropolis.
- Each generated stage contains a distinct crossword arrangement assembled from bilingual English-Indonesian vocabulary entries, an across answer, intersecting down answers, clues, and its own circular letter-wheel set.
- The first five level IDs and their existing student progress keys are retained for upgrade compatibility.
- The next zone remains locked until all 20 levels in the preceding zone are complete; levels inside a zone unlock sequentially.
- Existing tap-to-select, swipe/drag, shuffle, clear, hint, XP, coin, daily challenge, and account-specific save behavior remain in place.
- Zone illustrations and puzzle data are packaged locally; Word Quest does not require an internet connection.
- APK size is advisory. Required offline content is not removed merely to meet a small package target.

## Validation gates

- Static source checks must verify the ten zones and 200-level generator.
- Browser interaction checks verify the zone map, level selector, sequential lock state, crossword layout, wheel spacing, clue legibility, answer checking, and per-account progress.
- Android release APK build and signing must both complete successfully.
- Physical installation, screen response, and update compatibility still require a real handset test.

## Actual release verification — 3 December 2026

- GitHub Actions run: `47032752935` (commit `5dee3bd416eca687a7ce792872fd5d4115ce6393`).
- Source preparation and static feature checks: PASS.
- Browser interaction and theme contrast tests: PASS, including the 200-level/10-zone Word Quest checks and drag/swipe interaction.
- Android release APK build: PASS.
- APK signing and `apksigner verify`: PASS; one signer; Android signature schemes v1, v2, and v3 verified.
- Artifact: `ARDYIL-56.8-Private-APK`, artifact ID `15684236793`.
- APK size: 2,254,159 bytes. APK SHA-256: `f3f02dbd707578ea6bff820236e2b28e8016b17717043c58a1f48146f73cdfee`.
- Signing certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`.
- Version name 56.8; Android version code 5610.

## Remaining device checks

The CI run does not install the app on a physical phone. Verify installation/update over the previous ARDYIL build, retained student progress, letter-wheel touch behavior, notifications, microphone/audio, and camera/gallery permissions on the target handset before treating it as device-verified.
