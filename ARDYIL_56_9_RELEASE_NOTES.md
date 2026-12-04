# ARDYIL 56.9 — Duolingo-Inspired Learning Navigation

Date: 4 December 2026  
Version name: 56.9  
Android version code: 5611  
Base checkpoint: ARDYIL 56.8, commit 5dee3bd416eca687a7ce792872fd5d4115ce6393

## Integrated learning experience

- Adds a persistent five-tab primary navigation: Belajar, Latihan, Peringkat, Misi, and Profil.
- Routes Belajar to the existing sequential Learning Journey Map.
- Routes Latihan to the existing Academy quiz mode.
- Routes Misi to the existing daily and exploration missions.
- Keeps secondary tools in the existing three-dot drawer and removes the duplicate seven-item quick strip.
- Keeps the four key home shortcuts visible; dashboard analytics remains available from the drawer.
- Adds a weekly XP leaderboard based only on activity records saved to local student profiles on the current device.
- Records XP awards with local timestamps and calculates the current Monday-to-Sunday weekly total.
- Clearly labels the leaderboard as local. It does not claim to provide an online/global ranking and does not upload student activity.
- Preserves ARDYIL's premium Ivory, Midnight, and Amethyst themes, dark-mode preference, existing learning path, XP, coins, streak, energy, lessons, quizzes, daily missions, profile, and offline content.
- Uses Duolingo only as a functional interaction reference; ARDYIL retains its own branding, artwork, and learning content.

## Source basis

The navigation and learning-flow changes follow:
- Panduan_Tema_dan_Tombol_Duolingo.pdf
- Panduan_Sistem_dan_Fitur_Duolingo.pdf

## Verification status

<badge placeholder>

- GitHub Actions run 47157250262 completed successfully: https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47157250262
- Browser interaction tests and premium-theme contrast checks passed. The test run confirmed five-tab navigation, all five routes, weekly leaderboard rendering, responsive portrait/landscape layouts, and no JavaScript page errors.
- Android release APK build passed.
- APK signing and `apksigner verify` passed for APK signature schemes v1, v2, and v3.
- Signing certificate SHA-256 matches the ARDYIL 56.8 APK: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`.
- Signed artifact: `ARDYIL-56.9-Private-APK`, artifact ID `15752980610`.
- APK size: 2,258,255 bytes.
- APK SHA-256: `f31b90be373e3eac76cfc789a51dcc59919bbda141fdb02d679314fad6fba9a3`.
- The source integration was subsequently synced with the current `main` history in merge commit `6ef7452983aecafd6d2a9f8d10cd3340b495b559`; that sync only reconciled the two 56.8 documentation files and did not change the application source used for the successful build.

## Remaining device checks

- Physical installation/update on Infinix Smart 8, Android 13.
- Confirm saved progress survives an in-place update.
- Check real touch response, camera/gallery, microphone recording/playback, and notification scheduling on the handset.
- Check runtime performance and crash behavior on the target handset.

A successful CI build and signature verification do not substitute for physical-device testing.
