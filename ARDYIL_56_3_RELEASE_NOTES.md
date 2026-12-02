# ARDYIL 56.3 — Intro & Offline Notification Update

Date: 3 December 2026  
Version name: 56.3  
Android version code: 5604  
Release type: incremental onboarding and native reminder update

## Included changes

### Intro
- Advances the cinematic intro completion key to v2 so an existing 56.0/56.1/56.2 install receives the complete six-scene introduction once after updating.
- Keeps the intro interactive Subject–Verb–Object mini lesson and final start action.
- Adds a replay action in the notification center so the full intro can be opened again at any time.
- Returning launches keep the compact transition after the new intro has been completed.

### Notifications
- Adds a top-bar notification bell and an account-scoped in-app notification inbox.
- Seeds a daily learning reminder and records earned XP/coin progress as inbox activity.
- Adds an Android notification permission request for Android 13 and newer.
- Adds an optional daily reminder using Android AlarmManager inexact repeating scheduling.
- Registers a notification channel and boot receiver so an enabled reminder is restored after device restart.
- Adds controls to update the reminder time or turn it off.
- Reminders are stored locally. No server, account tracking, or internet connection is required.

## Validation requirements
- Browser interaction tests verify the v1-to-v2 intro migration, notification inbox, permission request bridge, scheduling time, and cancellation.
- Android release build must compile the native bridge and manifest receiver registrations.
- Signed APK must pass apksigner verification and retain the same signing certificate as the prior release.

## Device checks still required
- Confirm the full intro appears once after updating an existing installation, and can be replayed from the notification center.
- Grant notification permission on Android 13+, schedule a reminder, close ARDYIL, and verify the reminder appears at the selected local time.
- Restart the phone and confirm the reminder remains scheduled.
- Verify that disabling the reminder cancels future alerts.
- Confirm behavior on the target Infinix Smart 8. Automated CI cannot replace these physical-device checks.

## Scope note
These changes implement the intro migration and local Android learning reminders. They do not represent a claim that every feature ever requested for ARDYIL is complete, and physical-device behavior remains to be verified.
