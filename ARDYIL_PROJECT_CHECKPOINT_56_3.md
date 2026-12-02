# ARDYIL Project Checkpoint — Version 56.3

Repository: https://github.com/aidilnasar71-create/ardyil-english-dictionary
Branch: feature/ardyil-56-3-intro-notifications
Base: ARDYIL 56.2
Target release: ARDYIL 56.3
Version name: 56.3
Version code: 5604

## Implemented in branch

1. Returning learners continue to receive the full six-scene introduction with a personalized welcome instead of the old short auto-dismiss transition.
2. Added an in-app notification bell, unread badge, notification panel, derived learning updates, and read-state persistence.
3. Added a Profile & Settings control for an optional daily reminder with a selected local time.
4. Added Android notification channel and Android 13+ runtime permission handling.
5. Added an inexact repeating AlarmManager reminder and a notification receiver that opens ARDYIL.
6. Added reboot restoration for reminders that were already enabled.
7. Added a monochrome Android notification icon and a build-time manifest patcher.
8. Updated Android version metadata and workflow artifact names to 56.3 / 5604.
9. Added browser assertions for the returning intro, notification read state, and JavaScript-to-native reminder call.

## Safety and compatibility notes

- Daily reminder starts disabled and requires the learner to opt in.
- Denied notification permission disables the local reminder instead of repeatedly prompting.
- Existing learner account and progress storage identifiers remain unchanged.
- Reminder schedule is stored by the Android app installation and restored after reboot; Android may delay an inexact repeating alarm due to power policies.
- Notification sound and vibration remain subject to the Android notification-channel settings.

## Not yet verified

- The feature branch must pass source checks and browser interaction tests.
- A signed release APK has not yet been produced from this branch.
- The Android 13+ permission dialog, notification delivery, alarm behavior, reboot restoration, and update installation require physical-device testing.
