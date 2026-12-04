# ARDYIL Project Checkpoint — Version 56.9

Base checkpoint: 56.8  
Repository: aidilnasar71-create/ardyil-english-dictionary  
Branch: main  
Merge commit: 2b8c318421b744c64798d059c4d3996d716afbde  
Version name: 56.9  
Android version code: 5611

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
- [x] Existing dictionary, curriculum, account, theme, Word Quest, and UI regression checks pass.
- [x] Android release APK builds from `main`.
- [x] APK signing and `apksigner verify` pass (v1/v2/v3).
- [x] Source/storage validation workflow passes.
- [x] Signed APK artifact and SHA-256 are recorded.
- [ ] Physical installation/update and saved-progress preservation on Infinix Smart 8.
- [ ] Real-device microphone, camera/gallery, notification, touch, performance, and crash checks.

## Build evidence from main

- Build run: https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47260228635
- Source validation run: https://github.com/aidilnasar71-create/ardyil-english-dictionary/actions/runs/47260228556
- Build run ID: `47260228635` (success)
- Validation run ID: `47260228556` (success)
- Artifact name: `ARDYIL-56.9-Private-APK`
- Artifact ID: `15806177635`
- APK size: `2,258,255` bytes
- APK SHA-256: `f31b90be373e3eac76cfc789a51dcc59919bbda141fdb02d679314fad6fba9a3`
- Signer certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`

## Next required work

1. Back up student progress from the currently installed app before updating.
2. Install the signed 56.9 APK over the existing app; do not uninstall first.
3. Confirm the app updates successfully and all saved student accounts/progress remain present.
4. Exercise all five navigation destinations and confirm the tab bar does not cover lesson controls.
5. Check offline mode, camera/gallery, microphone recording/playback, and scheduled notifications on the handset.
6. Record any issues and create a follow-up patch plus a fresh signed build before declaring device validation complete.

A successful CI build and signature verification do not substitute for physical-device testing. Do not mark the release as Play Store-ready until the remaining compliance and device checks are completed.
