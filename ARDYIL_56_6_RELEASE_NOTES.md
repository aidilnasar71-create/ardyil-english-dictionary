# ARDYIL 56.6 — Contextual Tutor & Personal Profile Media

Date: 3 December 2026  
Version name: 56.6  
Android version code: 5607  
Release type: offline learning companion and privacy-conscious device access

## What changed

- Adds a contextual tutor chat to every interactive lesson textbook page and each guided learning stage.
- Tutor replies use the active lesson, guide terms, examples, formula, and correction notes so students can ask follow-up questions about the exact concept they are studying.
- Adds quick prompts for simpler explanations, additional examples, sentence breakdowns, and comprehension checks.
- Keeps tutor answers offline using ARDYIL lesson content and local explanation rules. This release does not claim cloud generative AI.
- Adds a personal profile photo using the Android system photo picker or camera intent. Images are center-cropped, resized to a 512×512 JPEG preview, and stored in the active local student profile.
- Uses the system photo picker without broad gallery/storage permission.
- Requests CAMERA only when the student chooses to take a photo.
- Adds optional ACCESS_COARSE_LOCATION only for the explicit "Isi daerah otomatis" action in profile editing. No background location permission or tracking is added.
- Adds a permission centre for microphone, camera, notifications, and location status, with a shortcut to Android app settings.
- Preserves per-account profile data, learning progress, audio bridge, notification settings, and backup ownership validation.

## Verification

- Static source checks for camera, photo picker, coarse location, and native permission bridges.
- Browser tests for textbook tutor chat, follow-up questions, profile photo persistence, and settings navigation.
- Android release build and APK signing verification.
- Physical camera, gallery, location, microphone, and notification validation remains required on the target phone. Camera intent uses a preview bitmap; select the original image from the gallery for higher resolution.
