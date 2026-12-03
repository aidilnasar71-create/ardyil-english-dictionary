# ARDYIL 56.9 — Duolingo-Inspired Learning Navigation

Date: 3 December 2026  
Version name: 56.9  
Android version code: 5611  
Base checkpoint: ARDYIL 56.8, commit 5dee3bd416eca687a7ce792872fd5d4115ce6393

## Integrated learning experience

- Adds a persistent five-tab primary navigation: Belajar, Latihan, Peringkat, Misi, and Profil.
- Routes Belajar to the existing sequential Learning Journey Map.
- Routes Latihan to the existing Academy quiz mode.
- Routes Misi to the existing daily and exploration missions.
- Keeps all secondary tools in the existing three-dot drawer; the former seven-item quick strip is hidden to reduce navigation duplication.
- Keeps the four key home shortcuts visible; dashboard analytics remains available from the drawer.
- Adds a weekly XP leaderboard based only on activity records saved to local student profiles on the current device.
- Records XP awards with local timestamps and calculates the current Monday-to-Sunday weekly total.
- Clearly labels the leaderboard as local. It does not claim to provide an online/global ranking and does not upload student activity.
- Preserves ARDYIL's premium Ivory, Midnight, and Amethyst themes, dark-mode preference, existing learning path, XP, coins, streak, energy, lessons, quizzes, daily missions, profile, and offline content.

## Source basis

The navigation and learning-flow changes follow the user-provided references:
- Panduan_Tema_dan_Tombol_Duolingo.pdf
- Panduan_Sistem_dan_Fitur_Duolingo.pdf

Duolingo is used as a functional reference only. ARDYIL retains its own branding, artwork, lesson content, and premium theme system.

## Verification status

- Base ARDYIL 56.8 signed APK and browser checks were verified in GitHub Actions run 47032752935.
- ARDYIL 56.9 integration build: pending. This section must be updated only after the new workflow run reports a successful build, signature verification, and browser tests.
- Physical-device installation, touch response, and update preservation on Infinix Smart 8 must be checked separately.
