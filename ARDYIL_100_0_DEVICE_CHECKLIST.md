# ARDYIL 100.0 — Physical Device Acceptance Checklist

**Target device:** Infinix Smart 8 · Android 13  
**Update source:** installed ARDYIL 57.2 → candidate ARDYIL 100.0  
**Application ID expected:** \`com.ardyil.ultimate\`  
**Version expected:** \`100.0\` / versionCode \`10000\`

## Safety before installation

- [ ] Download only the signed \`ARDYIL-100.0-Private-APK\` artifact from the successful 100.0 GitHub Actions run.
- [ ] Verify that the checksum file is present and matches the APK downloaded from the artifact.
- [ ] Verify that the signing certificate matches the previous ARDYIL release.
- [ ] Export a backup of the current student account before installing.
- [ ] Do not uninstall ARDYIL 57.2 and do not clear application data.
- [ ] If Android reports a signature conflict, cancel installation and stop. Do not uninstall the existing app to work around it.

## Install/update and identity

- [ ] Android installs 100.0 as an update over the existing app.
- [ ] App opens without a crash.
- [ ] About/profile area displays ARDYIL 100.0.
- [ ] The Android app identity remains the same.
- [ ] Existing student account remains available without re-registration.

## Visual acceptance

For each theme — Ivory, Midnight, and Amethyst:

- [ ] Home, learning map, dictionary, lesson, quiz, profile, drawer, and modal layouts remain readable.
- [ ] Headings, section titles, body text, examples, translations, captions, and helper text follow a consistent hierarchy.
- [ ] Primary, secondary, disabled, and selected buttons have legible labels and consistent touch sizing.
- [ ] Quiz correct/incorrect states remain distinguishable.
- [ ] Settings text sizes Small, Normal, Large, and Extra Large all work.
- [ ] OS text scaling and contrast settings do not hide or clip essential controls.
- [ ] Reduced-motion setting and Android reduced-motion preference suppress nonessential animation.
- [ ] Portrait and landscape layouts do not cut off navigation, content, or primary actions.

## Existing learning and data preservation

- [ ] Student profile and chosen learner track are preserved.
- [ ] XP, coins, level unlocks, completed lessons, quiz scores, and learning history are preserved.
- [ ] Offline dictionary opens and searches with mobile data and Wi-Fi disabled.
- [ ] Favorites and sentence patterns remain available.
- [ ] Word Quest progress and daily challenge state remain intact.
- [ ] Learning Campus, stories, and Comic Universe progress remain intact.
- [ ] Export a fresh backup and confirm the saved file is nonempty.
- [ ] Test restore only with a separate test account or a duplicate backup; do not overwrite the primary student data during acceptance.

## Native Android behavior

- [ ] Text-to-Speech reads an English example using an installed system voice.
- [ ] TTS rate control and stop action behave correctly.
- [ ] Microphone permission appears only when speaking/recording is requested.
- [ ] Record a short test sample, stop, and play it back.
- [ ] Declining microphone permission leaves the rest of the app usable.
- [ ] Daily notification permission is requested appropriately on Android 13.
- [ ] Notification schedule can be enabled and cancelled.
- [ ] File picker can export and import the backup.
- [ ] App remains stable after backgrounding and reopening.

## Record results

- Test date:
- APK version and SHA-256:
- Android version:
- Theme(s) checked:
- Features tested:
- Pass/fail and exact observations:
- Crash or error text (remove personal data first):

**Release decision:** Do not call ARDYIL 100.0 fully accepted until update installation, account/progress preservation, and native audio have been checked on the physical target phone.
