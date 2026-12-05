# ARDYIL 100.0 — Product Roadmap and Release Gates

**Target:** ARDYIL Ultimate English Academy 100.0  
**Current verified baseline:** 57.2 (4 December 2026)  
**Development branch:** feature/ardyil-100-completion  
**Release policy:** Build toward one coherent 100.0 release. Internal engineering checkpoints do not imply separate public releases.

## Product direction

ARDYIL 100.0 is an offline-first English academy for Android phones, including lower-memory Android 13 devices. It must feel like a complete learning product, not merely a large feature list. A feature is not considered complete until it has an implementation, meaningful regression coverage, clear limitations, and device verification where native hardware is involved.

## Protected product decisions

- Preserve existing student accounts, password/recovery hashes, XP, coins, lessons, quiz history, achievements, themes, and learner preferences.
- Keep the app usable without an internet connection. Online services, if ever introduced, must be optional and must never block core lessons.
- Keep native Android Text-to-Speech, microphone recording/playback, file export/import, and the RECORD_AUDIO permission.
- Keep the existing application ID and signing identity for upgrade compatibility.
- Do not add MP4/M4V assets or video playback to the APK.
- Do not pretend that local rule/content-based tutoring is a generative AI model, that self-review is automated phoneme scoring, or that a browser simulation proves Android hardware works.
- Never export plain-text passwords or recovery codes. Do not add cloud authentication or account sync until security, deletion, consent, and child/mixed-audience requirements are designed and reviewed.

## 100.0 workstreams

### A. Reliable student data
- [x] Keep the existing WebView account database and local recovery snapshot unchanged as the compatibility baseline.
- [x] Add a private Android SQLite recovery snapshot as a second copy, without deleting or migrating the original data.
- [x] Recover from the Android copy only when both browser account stores cannot provide a valid account store.
- [x] Add bounded JSON size checks and regression guards for the native storage bridge.
- [ ] Test recovery from a real app-private database on Android 13.
- [ ] Test fresh install, update install, low storage, malformed snapshot, and interrupted write scenarios.
- [ ] Only after successful device validation, design a transactional SQLite-first migration with explicit schema versions and rollback.
- [ ] Verify backup export/import, account ownership checks, and progress integrity on physical devices.

### B. Learning intelligence
- [ ] Audit the adaptive review scheduler against real study sessions and spaced-review rules.
- [x] Explain why current adaptive vocabulary cards and Smart Mistake Review items are new, due, overdue, or mastered; the current vocabulary card bank remains a small curated set and still needs broader scheduler/content review.
- [ ] Add mastery evidence per skill, not only XP or lesson completion.
- [ ] Ensure quiz question banks measure the stated learning objective; generated distractors must not introduce ambiguous answers.
- [x] Keep placement results explicitly diagnostic, not an official CEFR certificate; expand the internal written diagnostic to 24 questions across A1–C2 while retaining version-1 saved-result compatibility.

### C. Curriculum and language quality
- [ ] Editorially review the 50 core lessons and all CEFR A1–C2 guides.
- [ ] Audit dictionary definitions, Indonesian senses, examples, inflections, duplicates, and contextual accuracy; structural uniqueness alone is not a content-quality certificate.
- [ ] Distinguish root vocabulary from inflections, multiword expressions, and derived forms in all counts.
- [ ] Replace repetitive template content with reviewed, level-appropriate examples and exercises.
- [ ] Track content provenance and licensing for all text, illustrations, and audio.

### D. Speaking, listening, and feedback
- [ ] Validate native TTS voice availability and graceful fallback on Android 13.
- [ ] Validate microphone permission, minimum recording length, playback, stop behavior, and interruption handling on physical devices.
- [ ] Improve speaking practice with guided self-review and clear rubrics.
- [ ] Automated pronunciation scoring is a separate research/implementation task; do not imply it exists until an actual speech-evaluation engine is implemented and validated.

### E. Performance, accessibility, and usability
- [ ] Measure cold start, memory, APK size, storage growth, and responsiveness on a low-memory handset.
- [ ] Test small screens, landscape, keyboard navigation, large text, reduced motion, increased contrast, and Android forced-colors behavior.
- [ ] Audit every navigation destination and every action for useful empty, loading, success, and error states.
- [ ] Make optional large learning packs downloadable only when the user chooses; keep the base app small and offline-ready.

### F. Privacy and optional online capabilities
- [ ] Document what student data is stored and where it lives.
- [ ] Review camera, approximate location, notification, and file-picker behavior against data-minimization principles.
- [ ] Cloud sync, online AI, Google sign-in, and cross-device restore remain disabled until a secure backend, consent, account deletion, data retention, and mixed-age policy review exist.
- [ ] Do not embed private API keys in the Android APK or WebView source.

## Release gates for ARDYIL 100.0

1. **Source gate:** all static checks, storage checks, audio-core checks, dictionary structural checks, and browser interaction tests pass.
2. **Android build gate:** release APK compiles, signs, verifies, and keeps the existing package ID and signing certificate.
3. **Data gate:** a pre-existing student account upgrades without losing profile, XP, coins, lesson completion, quiz history, and preferences.
4. **Native gate:** TTS, microphone capture, recording playback, file export/import, notifications, and permissions are tested on the target handset.
5. **Offline gate:** core academy, dictionary, lessons, quizzes, review, and local account access work with network disabled.
6. **Content gate:** editorial review resolves known duplicate, ambiguity, and template-quality issues; structural entry counts are not enough.
7. **Privacy/accessibility gate:** permissions, backup content, age messaging, reduced motion, contrast, and text scaling are reviewed.
8. **Owner acceptance:** no release is described as ARDYIL 100.0 until the gates above are documented.

## Current implementation note

The first 100.0 foundation change adds an app-private SQLite snapshot while retaining localStorage as the primary store. It is a recovery mirror, **not yet a completed SQLite-first migration**. The feature is under CI review in PR #34. Physical Android validation has not been performed.


## Direct 100.0 Android candidate

The release candidate is configured directly as Android `versionName 100.0` and `versionCode 10000`, retaining application ID `com.ardyil.ultimate` and the existing release signing identity. The main academy header and GitHub Actions workflow are aligned to this version. The 100.0 APK must still pass its own build/signature workflow and physical-device acceptance; changing version metadata does not by itself close curriculum, data-integrity, native hardware, privacy, or accessibility gates.
