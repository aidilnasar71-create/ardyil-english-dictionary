# ARDYIL 56.4 — First-launch intro migration fix

Date: 3 December 2026  
Version name: 56.4  
Android version code: 5605  
Release type: intro launch and upgrade reliability fix

## What changed

- Advances the intro completion key to `ardyil_cinematic_intro_seen_v3`.
- Treats existing `v1` and `v2` intro completion markers as legacy, so an installation updated from ARDYIL 56.0–56.3 receives the six-scene introduction again.
- Resets the saved intro rotation for the first 56.4 launch so the tour always begins at scene one.
- Keeps the existing Subject–Verb–Object mini lesson, manual navigation, final “Mulai perjalanan” action, and intro replay button.
- A returning learner receives the compact transition only after completing the new six-scene intro in this release.
- Updates Android versionName to 56.4 and versionCode to 5605.
- Extends automated browser tests to preseed both legacy intro keys plus a non-zero old scene position, then verifies the new tour starts at scene one and remains visible until the learner starts.

## Verification required

- CI must pass the source validator, browser interaction tests, Android release build, APK signing, and signature verification.
- On the target Android phone, install 56.4 over the existing 56.3 installation. Confirm the complete intro appears, navigate through all six scenes, use the interactive S–V–O lesson, and tap “Mulai perjalanan”.
- Reopen ARDYIL and confirm the normal returning transition appears after the intro has been completed.
- Recheck the notification center and daily reminder after updating.

A successful CI build does not replace installation and interaction testing on the target device.
