# ARDYIL 120.0 — Device Acceptance Checklist

**Target:** Infinix Smart 8 · Android 13  
**Update path:** installed ARDYIL → signed ARDYIL 120.0  
**Expected package:** com.ardyil.ultimate  
**Expected version:** 120.0 / versionCode 12001

## Before installation

- [ ] Download only the ARDYIL-120.0-Private-APK artifact from the successful 120.0 Actions run.
- [ ] Check the supplied SHA-256 file against the downloaded APK.
- [ ] Confirm the signing certificate matches the existing ARDYIL release.
- [ ] Export a current ARDYIL backup and keep it outside the app's private storage.
- [ ] Do not uninstall the existing ARDYIL app and do not clear its data.
- [ ] If Android reports a signature mismatch or downgrade, cancel installation. Do not uninstall to bypass it.

## Update and account preservation

- [ ] Android installs 120.0 as an in-place update.
- [ ] The app opens without crashing.
- [ ] Existing account can log in without re-registration.
- [ ] Profile, XP, coins, completed lessons, quiz history, achievements, and preferences remain intact.
- [ ] Backup export and restore work with a test account or duplicate backup.

## ARDYIL 120.0 additions

- [ ] Dictionary summary displays 5,299 curated bilingual entries across 52 categories; no synthetic adjective+noun filler is present.
- [ ] Search by English term and Indonesian meaning returns the expected entry, and A–Z navigation covers every letter.
- [ ] Open Fitur Belajar → Ruang Belajar Pintar.
- [ ] Grammar Sprint opens in mixed mode and can complete a 10-question session.
- [ ] A1, A2, B1, and B2 filters open their available six-question sessions.
- [ ] Correct and incorrect responses display explanations.
- [ ] Grammar totals persist after leaving and reopening the module.
- [ ] Sentence Builder accepts word selections, checks ordering, and saves solved items.
- [ ] Weekly Planner shows the current Monday–Sunday week.
- [ ] Vocabulary, Grammar, Speaking, and Reading tasks can be checked and unchecked.
- [ ] Planner progress persists after closing and reopening the app.
- [ ] A second student account does not see the first student's 120.0 activity.

## Existing features and native behavior

- [ ] Offline dictionary search works with Wi-Fi and mobile data disabled.
- [ ] Lessons, flashcards, CEFR, quizzes, Learning Campus, and Word Quest open.
- [ ] Stories, comics, Smart Mistake Review, and the offline tutor remain available.
- [ ] Text-to-Speech speaks an English example.
- [ ] Microphone permission is requested only when the user starts a microphone feature.
- [ ] Record for at least three seconds, stop, and play the saved recording.
- [ ] File export uses the Android file picker and creates a nonempty backup.
- [ ] Notifications behave correctly on Android 13.
- [ ] Backgrounding and reopening the app does not lose progress or crash.

## Record evidence

- Test date:
- APK version:
- APK SHA-256:
- Android version:
- Existing app version before update:
- Account and progress preservation:
- 120.0 features tested:
- Native audio and export results:
- Errors or screenshots (remove personal information first):

**Release decision:** Mark the physical-device acceptance complete only after the update installation, data preservation, new modules, offline behavior, audio, and file export have all been checked on the actual target phone.
