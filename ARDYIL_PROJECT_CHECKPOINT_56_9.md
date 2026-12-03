# ARDYIL Project Checkpoint — Version 56.9

Base checkpoint: 56.8  
Repository: aidilnasar71-create/ardyil-english-dictionary  
Branch: feature/ardyil-56-9-duolingo-navigation  
Version name: 56.9  
Android version code: 5611

## Integration scope

1. Five persistent navigation tabs: Belajar, Latihan, Peringkat, Misi, and Profil.
2. Learning tab opens the existing sequential journey map.
3. Practice tab opens the existing Academy quiz mode.
4. Quests tab opens the existing daily and exploration missions.
5. Leaderboard ranks local student profiles by XP earned since the current Monday.
6. XP history is stored in each student's local account; no online leaderboard or server upload is claimed.
7. The existing three-dot drawer remains the entry point for secondary tools.
8. Existing ARDYIL themes, onboarding, curriculum, dictionary, Tutor, comics, Word Quest, profile, permissions, and offline behavior are preserved.

## Release verification checklist

- [ ] Integration patcher runs successfully against the packaged Android index.html.
- [ ] Browser regression verifies five tabs, touch target sizes, and all five routes.
- [ ] Weekly leaderboard period and list render without JavaScript exceptions.
- [ ] Existing source, storage, curriculum, and Word Quest tests pass.
- [ ] Android release APK builds.
- [ ] APK signing and apksigner verify pass.
- [ ] Signed APK artifact and SHA-256 are recorded.
- [ ] Physical installation/update, saved progress, microphone, camera/gallery, and notification behavior are checked on the target handset.

Do not mark the release complete until the CI run and device checks are separately recorded.
