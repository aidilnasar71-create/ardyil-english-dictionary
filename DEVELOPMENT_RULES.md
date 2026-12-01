# ARDYIL development rules — protected audio core

## Non-negotiable rule

**Do not remove, replace with a browser-only implementation, rename without updating every caller, or silently disable the audio and microphone features.** They are core ARDYIL capabilities and must remain available in every future APK unless the project owner explicitly asks to remove them.

## Canonical audio implementation

- `native-android/MainActivity.java` is the source of truth for the native Android bridge. The APK workflow copies this file into the extracted Android project's `MainActivity.java`.
- `index.html` calls the bridge through `window.ArdyilNative`.
- `AndroidManifest.xml` must retain `android.permission.RECORD_AUDIO`.
- The native bridge uses Android `MediaRecorder` with MPEG-4/AAC, serves the saved recording to the WebView player, and uses Android `TextToSpeech` for spoken examples.

## Required bridge contract

The following JavaScript methods must keep working:

- `ArdyilNative.testMic()`
- `ArdyilNative.startRecording()`
- `ArdyilNative.stopRecording()`
- `ArdyilNative.speak(text, language, rate, repeats)`
- `ArdyilNative.stopSpeech()`
- `ArdyilNative.saveFile(fileName, mimeType, base64Data)`

The WebView callbacks for microphone readiness, recording start/completion/errors, and speech errors must also remain connected to the page.

## Rules for future feature work

1. Keep the native audio bridge and recording playback endpoint intact when editing `MainActivity.java`.
2. Keep the recording controls and native-bridge calls intact when editing `index.html`.
3. Do not remove the `RECORD_AUDIO` permission from the manifest.
4. Keep the Android Storage Access Framework export bridge intact. Student backups and certificates must use the system document picker, validate account ownership on restore, and never export plaintext passwords or recovery codes.
5. Run `bash scripts/check-audio-core.sh .` before building. GitHub Actions runs this guard automatically and the build must fail if a required audio or file-export component is missing.
6. After any change to the audio code, test on a real Android phone: grant microphone permission, record for at least 3 seconds, stop, play the saved recording, play an English TTS example, and stop speech.
7. Test the native file picker separately by exporting a backup and a certificate to user-selected storage on the target Android device.
8. Do not claim audio or file exports have been device-tested unless those tests were actually performed on a physical device.

## Student account and recovery safeguards

- Each student profile and learning state must remain isolated by username. Login must not unlock a different student's data.
- Recovery codes are generated locally, shown only once, and stored only as a salted password hash. Password reset must verify the code and rotate it after use.
- Existing accounts created before recovery codes were introduced must be able to create one from Profile > Keamanan Akun after a successful login.
- Progress backups must include the owner username and reject imports into a different logged-in account. Never put plaintext passwords or plaintext recovery codes in a backup.
- Progress backup imports must require the supported app name and backup version, exact owner-account match, a valid profile object, and all required progress arrays. Reject oversized or malformed files and filter restored lesson, region, story, and quiz-history IDs against known app data.
- The current account and backup design is local to the device. Restoring a progress backup requires an existing account with the same username on that device; do not claim cloud sync or account recovery after app data has been erased.

## Device and data safeguards

- Keep the app compatible with Android 13 and the existing Android WebView asset origin.
- Keep recordings in app-private storage unless a separate export feature is deliberately implemented.
- Do not introduce camera access or unrelated permissions as part of audio maintenance.
- A missing English TTS voice package must produce a clear user message; it must not break recording.

**Any future UI redesign, game, novel, music, dictionary, or settings update must preserve this audio core.**
