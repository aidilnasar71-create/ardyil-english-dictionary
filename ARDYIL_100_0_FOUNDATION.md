# ARDYIL 100.0 — Foundation Upgrade Plan

**Target application version:** 100.0  
**Android version code:** 10000  
**Base checkpoint:** 57.2 on main, commit 07baf1269fb86871d7d0a7044f2d193d15e3c2a5  
**Working branch:** feature/ardyil-100-0-foundation  
**Status:** foundation work in progress; no 100.0 APK is claimed until CI creates and verifies it.

## Product direction

ARDYIL 100.0 is a quality and capability milestone, not a cosmetic version-number change. It must retain the offline-first learning experience and existing student records while improving visual consistency, learning depth, reliability, accessibility, and release verification.

The existing application identity and private signing key must remain stable so a verified 100.0 APK can update the currently installed ARDYIL app without erasing student data.

## Workstreams

### 1. Premium interface system
- One typography scale for titles, section headings, body copy, labels, examples, translations, helper text, and captions.
- Consistent button heights, touch targets, radii, spacing, disabled states, pressed states, focus indicators, and clear text contrast.
- Theme parity across Ivory, Midnight, and Amethyst, including quiz, dictionary, learning map, profile, dialogs, and forms.
- Responsive layouts for compact phones, standard phones, and landscape.
- Respect Android text scaling, reduced motion, high contrast, and forced-colors preferences.

### 2. Learning engine
- Preserve ordered progression and mastery checkpoints.
- Track completion, scores, errors, revision needs, and learning history by account.
- Recommendations must be based on recorded results, not fabricated activity.
- Keep core dictionary, lessons, and practice usable offline.

### 3. Content and practice
- Improve vocabulary, sentence patterns, listening, speaking, pronunciation, grammar, writing, and reading in clear learning sequences.
- Preserve the 10,000-entry dictionary validation.
- Improve Word Quest, Learning Campus, stories, and Comic Universe without claiming template content is equivalent to individually illustrated professional comics.
- Clearly distinguish shipped content from planned content.

### 4. Student records and privacy
- Maintain compatibility with existing local accounts and progress.
- Keep export/import backups and validate data before restore.
- Do not enable cloud sign-in or generative AI by embedding secrets in the APK.
- Any future backend requires authentication, access controls, data deletion, privacy documentation, and an appropriate review for younger learners.

### 5. Android reliability and release
- Preserve the WebViewAssetLoader origin boundary and native audio bridge.
- Verify microphone permission, Text-to-Speech, notification scheduling, file export/import, lifecycle handling, and app-update signature.
- Retain the existing application ID and signing certificate.
- Do not remove learning features merely to meet an APK size target.

## First 100.0 foundation slice

This branch starts with a unified visual layer that is applied after the current 57.2 system. It standardizes shared components and theme tokens without rewriting the learning engine or student-storage schema. A dedicated 100.0 release workflow promotes the visible app version and Android package metadata only after existing 57.2 checks and browser regression tests have passed.

## Definition of done

A release candidate is not complete until all of these are true:

1. Static checks pass for the shared design system, audio core, offline dictionary, and required learning features.
2. Browser interaction tests pass across the existing learning journeys, including responsive and accessibility checks.
3. Android release compilation succeeds.
4. APK signing verification succeeds and certificate identity matches the installed release lineage.
5. Package metadata reports versionName 100.0 and versionCode 10000.
6. The artifact checksum is recorded and the signed APK is retained as a downloadable GitHub Actions artifact.
7. The APK is installed as an update on the target Infinix Smart 8 / Android 13 without uninstalling the previous app or clearing data.
8. Login, student profile, XP, coins, completed lessons, offline dictionary, microphone, Text-to-Speech, notifications, and backup/restore are verified on the physical device.

## Explicitly not claimed complete

The 100.0 roadmap does not imply that all planned content is already produced, that a cloud AI tutor exists, that professional comic artwork is complete, or that physical handset testing has occurred. Each item must be evidenced by source, automated test, artifact inspection, or a recorded device test.
