# ARDYIL Project Checkpoint — Version 56.6

Repository: aidilnasar71-create/ardyil-english-dictionary  
Base: ARDYIL 56.5  
Target release: ARDYIL 56.6  
Android version code: 5607  
Branch: feature/ardyil-56-6-study-chat-profile-media

## Implementation

1. The core interactive textbook appends a "Saya belum paham · Tanya ARDYIL" action to each page.
2. The button opens Tutor Offline Plus and pins the current lesson/page as context.
3. The contextual tutor is grounded in the installed lesson content: target, glossary terms, pattern, examples, and correction notes. It remains offline and makes no claim to be a general generative AI model.
4. The student profile can use a camera capture or a single image selected with Android's system document picker. Photos are resized to 512×512 JPEG and stored in the active account's local profile.
5. CAMERA is requested only when the camera preview is opened. Gallery access uses ACTION_OPEN_DOCUMENT; no broad media/storage permission is added.
6. The optional area-fill action requests approximate location only (ACCESS_COARSE_LOCATION). It reverse-geocodes a one-time fix to region/country; coordinates are not stored or exposed to page code, and no background tracking is implemented.
7. The interactive textbook lead text is corrected for readability on dark themes.

## Verification gates

- Browser test: textbook context handoff, plain-language response, context release, photo picker bridge, and approximate location callback.
- Source validator: verify camera and coarse-location permissions, native bridge callbacks, and preserved audio/file-export core.
- Android build: versionName 56.6 / versionCode 5607, signed APK.
- Physical phone: update over prior ARDYIL without uninstalling; verify camera permission prompt/preview; pick a gallery image; check profile photo persists after app restart; test location allow/deny and manual region fallback; verify microphone, TTS, notification, backup, and account separation.

## Important limitations

- Tutor responses use the locally installed curriculum, deterministic matching, and authored explanations. No online generative AI is embedded.
- Reverse geocoding can fail when Android's geocoder or location services are unavailable. Manual region entry remains supported.
- Browser tests simulate native bridge callbacks; they do not prove camera hardware, Android permission UI, GPS, or photo provider behavior on a physical phone.
