# ARDYIL Project Checkpoint — Version 56.9

Base checkpoint: 56.8  
Repository: aidilnasar71-create/ardyil-english-dictionary  
Working branch: feature/ardyil-56-9-duolingo-navigation  
Version name: 56.9  
Android version code: 5611  
Branch synchronization commit: 6ef7452983aecafd6d2a9f8d10cd3340b495b559

## Integration scope

1. Five persistent navigation tabs: Belajar, Latihan, Peringkat, Misi, and Profil.
2. Learning tab opens the existing sequential Learning Journey Map.
3. Practice tab opens the existing Academy quiz mode.
4. Missions tab opens existing daily and exploration missions.
5. Leaderboard ranks local student profiles by XP earned since the current Monday.
6. XP history is stored in each student's local account; no online leaderboard or server upload is claimed.
7. The existing three-dot drawer remains the entry point for secondary tools.
8. Existing ARDYIL themes, onboarding, curriculum, dictionary, Tutor, comics, Word Quest, profile, permissions, and offline behavior are preserved.

## CI and release verification

- [x] Integration patcher runs against the packaged Android `index.html`.
- [x] Browser regression verifies five tabs, minimum touch areas, and all five navigation routes.
- [x] Weekly leaderboard period and list render without JavaScript exceptions.
- [x] Existing dictionary, curriculum, account, theme, Word Quest, and UI regression checks pass in the CI run.
- [x] Android release APK builds.
- [x] APK signing and `apksigner verify` pass (v1/v2/v3).
- [x] Signed APK artifact and SHA-256 are recorded.
- [ ] Physical installation/update and saved-progress preservation on Infinix Smart 8.
- [ ] Real-device microphone, camera/gallery, notification, touch, performance, and crash checks.

## Build evidence

- GitHub Actions run: https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47157250262
- Run ID: `47157250262`
- Artifact name: `ARDYIL-56.9-Private-APK`
- Artifact ID: `15752980610`
- APK size: `2,258,255` bytes
- APK SHA-256: `f31b90be373e3eac76cfc789a51dcc59919bbda141fdb02d679314fad6fba9a3`
- Signer certificate SHA-256 (same as 56.8): `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`

## Next required work

1. Install the signed APK on the target Infinix Smart 8 and verify it updates the existing installation without uninstalling or losing local progress.
2. Exercise the five navigation destinations and check that the tab bar does not cover lesson controls.
3. Check native microphone, camera/gallery, and scheduled notification behavior on the handset.
4. Record any issues and create a follow-up patch plus a fresh signed build before declaring device validation complete.

Do not mark the release as physically device-tested or Play Store-ready until those checks are actually completed.
