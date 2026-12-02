# ARDYIL 56.6 — Contextual Study Tutor & Profile Media

Date: 3 December 2026  
Version name: 56.6  
Android version code: 5607  
Release type: offline study conversation, profile photo, and optional approximate-area controls

## 1. Contextual Study Tutor

- Adds a "Saya belum paham · Tanya ARDYIL" action to each page of the core interactive textbook.
- Opens Tutor Offline Plus with the current lesson and page pinned as the conversation context.
- The tutor can simplify the current concept, explain key terms, restate the pattern, give examples from the current lesson, explain why a form is used, and discuss common corrections.
- Learners can release the pinned context and return to general offline tutor questions.
- Answers are composed from the lesson's locally installed pages, terms, patterns, examples, and correction notes. This is an offline rule-and-content tutor, not an unrestricted generative AI service; it does not claim knowledge beyond the installed curriculum.
- Fixes low-contrast textbook lead text on Midnight and Amethyst themes.

## 2. Student profile photo

- Adds a profile photo action with camera, system photo picker, and remove-photo options.
- Camera preview uses the Android WebView camera permission and requests CAMERA only when the learner opens the camera.
- Gallery uses Android ACTION_OPEN_DOCUMENT to select one image. ARDYIL does not request broad READ_MEDIA_IMAGES, READ_EXTERNAL_STORAGE, or file-system access.
- Selected photos are cropped and resized to 512×512 JPEG, then stored locally in the active student's profile. They are not uploaded to a server.
- Existing profile, account separation, and backup export/import structure remain in place. Photo data is part of the profile object in local backups.

## 3. Optional approximate location

- Adds ACCESS_COARSE_LOCATION only; ACCESS_FINE_LOCATION is not requested.
- A learner must first read the in-app notice and tap to use approximate location once to fill the profile's region/country fields.
- No background location tracking is implemented. Latitude/longitude are not sent to the WebView or saved in the profile.
- Android reverse-geocoding may not return a city when location services or the device's geocoder service are unavailable (including some offline cases). Manual region entry remains available.

## Privacy and compatibility safeguards

- Camera and approximate-location permissions are requested only from the corresponding user action.
- Gallery selection is scoped to the single image chosen in the Android system picker.
- Location use is optional and approximate; declining it does not block profile editing or learning.
- Existing microphone recording, Text-to-Speech, notifications, student account isolation, and local progress are preserved.
- No camera or location feature transmits profile data to a backend.

## Verification

- Source integrity validation and JavaScript syntax check.
- Browser regression for textbook-to-chat context, simplified explanation response, context release, profile photo picker callback, and approximate-area profile update.
- Android Release APK build and signing.
- Physical device checks remain required for camera preview permission, real image picker, actual photo orientation/quality, location permission/availability, and update compatibility on Infinix Smart 8 Android 13.
