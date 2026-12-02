# ARDYIL Next Foundation — Stage 11

**Branch:** feature/ardyil-next-foundation  
**Target application version:** 50.9 / versionCode 5010  
**Purpose:** strengthen the existing Android + WebView foundation without breaking local student accounts or the offline learning experience.

## Implemented in this branch

1. **Account-store recovery snapshot**
   - The existing account store remains the primary data source so version 50.7/50.8 student accounts remain compatible.
   - A versioned local snapshot is written after a successful primary save.
   - If the primary account JSON is missing, malformed, or empty while a valid snapshot exists, ARDYIL restores the latest valid snapshot.
   - Account-store records are shape-checked before use; invalid and unsupported snapshots are rejected.
   - A failed snapshot write does not discard a successful primary save. The application records that the secondary snapshot is unavailable and asks the student to export a backup periodically.
   - Existing user-facing export/import remains the portable backup mechanism. The internal snapshot is local-device recovery, not cloud sync.

2. **Android WebView boundary**
   - Web content requests are restricted to the local appassets.androidplatform.net origin. External subresources are blocked.
   - File URL access from file-origin JavaScript is explicitly disabled.
   - Built-in WebView zoom controls are disabled to keep the application layout consistent; Android accessibility text settings remain available.
   - Native recording and speech playback are stopped when the Activity enters the background. WebView pause/resume follows the Activity lifecycle.

3. **Automated storage regression tests**
   - CI checks primary persistence, versioned snapshots, primary-store corruption recovery, quota fallback, and rejection of unsupported/corrupt snapshots.
   - The validation workflow also runs on pull requests targeting main; it does not expose signing secrets or build a distributable APK.

## Deliberately not claimed as complete

- **Room/SQLite migration:** not included in this stage. Moving existing localStorage accounts into a native database needs an explicit migration, rollback, and on-device compatibility test. The current store is retained to protect existing accounts.
- **Cloud synchronization:** not enabled. It requires a real authenticated backend, security rules, privacy policy, account deletion, and an appropriate age/privacy review.
- **Generative AI:** not enabled. A future online tutor requires a protected server-side API; API keys must never be embedded in the APK or HTML.
- **Full Webtoon artwork and video library:** remain separate content-production and downloadable-media projects.

## Release gate

The source changes must pass GitHub Actions, then the signed APK must be installed as an update on the Infinix Smart 8 (Android 13) without uninstalling the existing app or clearing its data. Verify login, account separation, saved XP/progress, offline dictionary, Word Quest, microphone, Text-to-Speech, backup export/import, and background/foreground behavior. A successful CI build is not a substitute for this physical-device test.
