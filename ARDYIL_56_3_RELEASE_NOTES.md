# ARDYIL 56.3 — Persistent Intro and Learning Notifications

Date: 3 December 2026
Base: ARDYIL 56.2
Version name: 56.3
Android version code: 5604
Release type: onboarding correction and optional local reminders

## Included changes

### Intro that remains available
- First-time learners continue to receive the six-scene welcome and learning introduction, including the interactive Subject–Verb–Object demonstration.
- Returning learners are greeted with a personalized welcome line but are no longer forced into a short 3.2-second dismissal.
- The complete introduction remains available on every app launch and can be skipped manually.
- Reduced-motion settings continue to disable automatic scene transitions.

### In-app notification center
- Adds a notification bell and unread badge in the app header.
- Adds a notification panel with relevant learning updates, read/unread states, and a mark-all-read action.
- Notifications are derived locally from the student's daily quest, learning streak, and adaptive-review records.
- Read state is retained in the active learner's existing local account state.

### Optional Android daily reminder
- Adds an optional reminder toggle and time selector in Profile & Settings.
- Uses Android notification channels and the Android 13+ notification permission prompt.
- Schedules an inexact repeating daily local alarm; timing may be adjusted by Android battery and background policies.
- Opens ARDYIL when the reminder notification is tapped.
- Restores the reminder after device reboot when it remains enabled and notification permission is available.
- Adds a dedicated monochrome notification icon.
- No remote server, account sign-in, advertising, location, or internet connection is required for these reminders.

### Compatibility
- Existing student-account, XP, coin, lesson, quiz, comic, Word Quest, and backup identifiers are unchanged.
- The reminder is off by default and can be disabled at any time.
- Android notification sound/vibration behavior follows the device's notification-channel settings.

## Verification required
- Static checks and Playwright UI tests cover repeated intro, notification unread/read behavior, optional reminder preferences, and the JavaScript-to-Android reminder bridge.
- Android release build/signing must pass after the branch is merged.
- Physical-device validation is still required for permission prompts, notification delivery, reboot restoration, battery restrictions, sound/vibration, and install/update compatibility.
- The inexact daily reminder is not guaranteed to fire at the exact selected minute.
