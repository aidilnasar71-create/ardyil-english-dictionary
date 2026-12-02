# ARDYIL 56.5 — Smart Mistake Review

Date: 3 December 2026  
Version name: 56.5  
Android version code: 5606  
Release type: account-scoped corrective learning and review scheduling

## What changed

- Adds Smart Mistake Review to the existing learning-tool and dashboard experience.
- Captures incorrect answers from lesson practice, guided practice, and independent checkpoints.
- Keeps question text, answer choices, correct answer, explanation, and review schedule inside the active student account on the device.
- Brings newly missed questions into the due queue immediately; after a wrong review answer, the item returns the next day.
- After a correct review, the learner chooses a 1-day, 3-day, or 7-day interval. Three consecutive correct reviews with a 7-day interval mark the item as mastered.
- Adds dashboard counts for due questions, active items, and completed review attempts.
- Adds account-scoped local notifications when a new mistake is saved.
- Retains the existing vocabulary Adaptive Spaced Review; Smart Mistake Review extends it rather than replacing it.
- Keeps all review data offline and preserves the current account-store format.

## Verification

- Static source validation and JavaScript syntax check.
- Browser interaction test: create a missed question, open the review, answer correctly, select the 3-day interval, and verify the schedule is saved to the active account.
- Android release build and APK signing verification.
- Physical installation/update testing on the Infinix Smart 8 remains a separate required release check; CI success alone does not establish device compatibility.

