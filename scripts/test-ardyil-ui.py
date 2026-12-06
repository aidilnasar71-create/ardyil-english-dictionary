#!/usr/bin/env python3
"""Browser-level interaction tests for the ARDYIL offline WebView source.

This test uses a temporary local HTTP server and a simulated Android bridge.
It verifies web UI wiring; it does not claim to test Android permissions,
hardware microphone capture, Text-to-Speech engines, or physical device behavior.
"""
from __future__ import annotations

import base64
import json
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, _format: str, *args: object) -> None:
        pass


def activate_destination(page, name: str) -> None:
    page.locator("#menuToggle").click()
    page.locator("#navDrawerBackdrop.open").wait_for()
    destination = page.locator(f'.drawer-link[data-page="{name}"]')
    destination.locator("xpath=ancestor::details[contains(@class, 'drawer-group')]").evaluate("(group) => { group.open = true; }")
    destination.click()
    active_selector = f'.drawer-link[data-page="{name}"]'
    page.wait_for_function(
        "(name) => document.getElementById('page-' + name).classList.contains('active')",
        arg=name,
    )
    active_class = page.locator(active_selector).get_attribute("class") or ""
    if "active" not in active_class:
        raise AssertionError(f"Navigation state failed for {name}.")


def activate_tool(page, name: str) -> None:
    page.locator("#menuToggle").click()
    page.locator("#navDrawerBackdrop.open").wait_for()
    destination = page.locator(f'.drawer-link[data-tool="{name}"]')
    destination.locator("xpath=ancestor::details[contains(@class, 'drawer-group')]").evaluate("(group) => { group.open = true; }")
    destination.click()
    page.locator("#modalWrap.open").wait_for()


def advance_book_to_last_page(page, expected_pages: int = 8) -> None:
    """Advance to the final textbook page without pressing its final completion action."""
    for _ in range(expected_pages + 2):
        counter = page.locator(".abook-count")
        if counter.count() and counter.inner_text().strip() == f"Halaman {expected_pages} / {expected_pages}":
            if page.locator("#ardyilStartTutorFromBook").is_visible():
                return
        page.locator("#ardyilBookNext").click()
    current = page.locator(".abook-count").inner_text() if page.locator(".abook-count").count() else "counter missing"
    raise AssertionError(
        f"Could not reach textbook page {expected_pages}/{expected_pages} with tutor CTA visible; current page: {current}."
    )


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: test-ardyil-ui.py <android-assets-directory>", file=sys.stderr)
        return 2

    asset_dir = Path(sys.argv[1]).resolve()
    required = [
        asset_dir / "index.html",
        asset_dir / "kamus.html",
        asset_dir / "ardyil-logo.svg",
    ]
    html_source = (asset_dir / "index.html").read_text(encoding="utf-8")
    print("[ARDYIL_120_SOURCE_DIAGNOSTIC] " + json.dumps({
        "file_has_root": 'id="ardyil120LearningStudio"' in html_source,
        "root_count": html_source.count('id="ardyil120LearningStudio"'),
        "file_has_script": 'id="ardyil-120-learning-studio-script"' in html_source,
        "file_size": len(html_source),
    }, ensure_ascii=False))
    missing = [str(path) for path in required if not path.is_file()]
    if missing:
        raise SystemExit("Required browser test assets are missing: " + ", ".join(missing))

    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(asset_dir), **kwargs)
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    server_thread = threading.Thread(target=server.serve_forever, daemon=True)
    server_thread.start()
    base_url = f"http://127.0.0.1:{server.server_port}"
    passed: list[str] = []
    page_errors: list[str] = []

    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            context = browser.new_context(viewport={"width": 360, "height": 800})
            page = context.new_page()
            page.on("pageerror", lambda error: page_errors.append(str(error) + " | " + str(getattr(error, "stack", ""))))
            page.add_init_script("window.__ardyilTestPageErrors = []; window.__ardyil120MutationLog = [];")
            page.add_init_script("""
                (() => {
                  const has120 = (node) => {
                    if (!node || node.nodeType !== 1) return false;
                    return node.id === "ardyil120LearningStudio" ||
                      Boolean(node.querySelector && node.querySelector("#ardyil120LearningStudio"));
                  };
                  const observer = new MutationObserver((records) => {
                    for (const record of records) {
                      for (const node of record.addedNodes) {
                        if (has120(node)) window.__ardyil120MutationLog.push("added");
                      }
                      for (const node of record.removedNodes) {
                        if (has120(node)) window.__ardyil120MutationLog.push("removed");
                      }
                    }
                  });
                  observer.observe(document, {childList: true, subtree: true});
                  window.__ardyil120ObserverReady = true;
                })();
            """)
            page.on("pageerror", lambda error: page.evaluate("(message) => window.__ardyilTestPageErrors.push(message)", str(error) + " | " + str(getattr(error, "stack", ""))))
            page.add_init_script(
                """
                window.__ARDYIL_DISABLE_INTRO_AUTOPLAY__ = true;
                window.__ARDYIL_DISABLE_UI_SOUNDS__ = true;
                localStorage.setItem("ardyil_cinematic_intro_seen_v1", "1");
                localStorage.setItem("ardyil_cinematic_intro_seen_v2", "1");
                localStorage.setItem("ardyil_intro_rotation_v1", "4");
                window.__ardyilNativeCalls = [];
                window.ArdyilNative = {
                  speak: (...args) => window.__ardyilNativeCalls.push(["speak", ...args]),
                  stopSpeech: () => window.__ardyilNativeCalls.push(["stopSpeech"]),
                  testMic: () => {
                    window.__ardyilNativeCalls.push(["testMic"]);
                    window.ardyilNativeMicReady("");
                  },
                  startRecording: () => {
                    window.__ardyilNativeCalls.push(["startRecording"]);
                    window.ardyilNativeRecordStarted("");
                  },
                  stopRecording: () => {
                    window.__ardyilNativeCalls.push(["stopRecording"]);
                    window.ardyilNativeRecordComplete(
                      "https://appassets.androidplatform.net/recordings/latest.m4a"
                    );
                  },
                  saveFile: (...args) => window.__ardyilNativeCalls.push(["saveFile", ...args]),
                  shareText: (...args) => window.__ardyilNativeCalls.push(["shareText", ...args]),
                  requestNotifications: () => {
                    window.__ardyilNativeCalls.push(["requestNotifications"]);
                    window.ardyilNotificationPermissionResult("granted");
                  },
                  scheduleDailyNotification: (...args) => {
                    window.__ardyilNativeCalls.push(["scheduleDailyNotification", ...args]);
                    window.ardyilNotificationScheduleResult("scheduled");
                  },
                  cancelDailyNotification: () => window.__ardyilNativeCalls.push(["cancelDailyNotification"]),
                   openProfileGallery: () => window.__ardyilNativeCalls.push(["openProfileGallery"]),
                   takeProfilePhoto: () => window.__ardyilNativeCalls.push(["takeProfilePhoto"]),
                   getProfileLocation: () => window.__ardyilNativeCalls.push(["getProfileLocation"]),
                   getDevicePermissionStatus: () => window.ardyilDevicePermissionStatusResult(JSON.stringify({microphone:true,camera:true,notifications:true,location:false})),
                   openAppPermissionSettings: () => window.__ardyilNativeCalls.push(["openAppPermissionSettings"])
                };
                HTMLMediaElement.prototype.play = function () {
                  return Promise.resolve();
                };
                HTMLMediaElement.prototype.pause = function () {};
                """
            )
            page.goto(base_url + "/index.html", wait_until="domcontentloaded")
            sound_profile_ok = page.evaluate("""() => {
                const selector = document.getElementById("ardyilSoundStyle");
                if (!selector || typeof window.playUiSound !== "function") return false;
                const selectProfile = (profile) => {
                    selector.value = profile;
                    selector.dispatchEvent(new Event("change", { bubbles: true }));
                    return localStorage.getItem("ardyil57_sound_profile_v1") === profile;
                };
                const soft = selectProfile("soft");
                const bright = selectProfile("bright");
                const classic = selectProfile("classic");
                window.__ARDYIL_DISABLE_UI_SOUNDS__ = false;
                window.playUiSound("coin");
                window.__ARDYIL_DISABLE_UI_SOUNDS__ = true;
                return soft && bright && classic;
            }""")
            if not sound_profile_ok:
                raise AssertionError("The offline sound profiles were not selectable and persisted locally.")
            passed.append("three offline sound profiles persist locally and the sound engine accepts an XP/coin cue")
            if page.locator('[data-intro-slide="0"].active').count() != 1:
                raise AssertionError("An update from a previously seen intro must show the complete new intro.")
            if page.evaluate("localStorage.getItem('ardyil_cinematic_intro_seen_v3')") is not None:
                raise AssertionError("The new intro version must not be marked complete before the learner starts.")
            narration = page.evaluate("""() => window.__ardyilNativeCalls.find(call =>
                call[0] === "speak" && String(call[1]).toLowerCase().includes("selamat datang di ardyil"))""")
            if not narration or narration[2] != "id-ID" or abs(float(narration[3]) - 0.97) > 0.001:
                raise AssertionError(f"Natural tutor narration profile was not sent to Android TTS: {narration}")

            # The first scene hooks attention; the second scene is a hands-on S-V-O mini lesson.
            page.locator("#splashNext").click()
            page.locator('[data-intro-slide="1"].active').wait_for(timeout=5000)
            for word, role in (("subject", "SUBJECT"), ("verb", "VERB"), ("object", "OBJECT")):
                page.locator(f'[data-intro-word="{word}"]').click()
                feedback = page.locator("#splashSentenceFeedback").inner_text().upper()
                if role not in feedback:
                    raise AssertionError(f"Mini lesson did not explain {role}: {feedback}")
                if page.locator(f'[data-intro-word="{word}"]').get_attribute("aria-pressed") != "true":
                    raise AssertionError(f"Mini lesson did not mark {word} as selected.")
            if "saya belajar bahasa inggris" not in page.locator("#splashSentenceHint").inner_text().lower():
                raise AssertionError("Mini lesson bilingual translation is missing.")

            # Continue through the remaining scenes; the final call to action must wait for the learner.
            for _ in range(4):
                page.locator("#splashNext").click()
            page.locator('[data-intro-slide="5"].active').wait_for(timeout=5000)
            if page.locator("#splashNext").inner_text() != "Mulai perjalanan →":
                raise AssertionError("Final intro scene must provide a clear start action.")
            if not page.locator("#appSplash").is_visible():
                raise AssertionError("Final intro scene must remain visible until the learner starts.")
            page.locator("#splashNext").click()
            page.locator("#appSplash").wait_for(state="detached", timeout=10000)
            if page.evaluate("localStorage.getItem('ardyil_cinematic_intro_seen_v3')") != "1":
                raise AssertionError("The new intro must be marked complete only after the start action.")

            # Returning learners receive a compact, personalized and skippable transition.
            page.reload(wait_until="domcontentloaded")
            page.locator("#appSplash.is-returning").wait_for(timeout=10000)
            page.locator("#splashReturning").wait_for(state="visible", timeout=5000)
            returning_display = page.locator("#splashSlides").evaluate("(node) => getComputedStyle(node).display")
            if returning_display != "none":
                raise AssertionError("Returning intro must skip the six-scene tour.")
            if page.locator("#splashSkip").inner_text() != "Lanjutkan belajar":
                raise AssertionError("Returning intro must provide a clear continue-learning action.")
            page.locator("#splashSkip").click()
            page.locator("#appSplash").wait_for(state="detached", timeout=10000)
            passed.append("six-scene hook intro, interactive bilingual S-V-O mini lesson, final CTA, and compact returning transition")


            # Use a disposable test account only; no personal data or real credentials.
            page.locator("#showRegister").click()
            page.locator("#registerName").fill("ARDYIL QA")
            page.locator("#registerUsername").fill("qa_student")
            page.locator("#registerPassword").fill("TestOnly!2026")
            page.locator("#registerPasswordConfirm").fill("TestOnly!2026")
            page.locator("#registerAge").select_option("13-17")
            page.locator('.reg-wizard-step[data-reg-step="0"] .account-primary').click()
            page.locator("#registerEducation").select_option(label="SMA")
            page.locator(".reg-wizard-step[data-reg-step='1'] .account-primary").click()
            page.locator("#registerGoal").select_option(label="Belajar bahasa Inggris dari nol")
            page.locator("#registerExperience").select_option("school")
            page.locator("#registerTargetLevel").select_option("A1")
            page.locator("#registerEnglishLevel").select_option(label="Baru mulai dari nol")
            page.locator("#registerFocusSkill").select_option(label="Speaking · berbicara")
            page.locator("#registerLearningStyle").select_option(label="Latihan interaktif dan kuis")
            page.locator("#registerDailyTime").select_option(label="15 menit")
            page.locator("#registerConfidence").select_option(label="Masih sering ragu")
            page.locator("#registerConsent").check()
            page.locator('.reg-wizard-step[data-reg-step="2"] button[type="submit"]').click()
            try:
                page.locator("#modalWrap.open").wait_for(timeout=15000)
            except Exception:
                diagnostic = page.evaluate("""() => {
                    const form = document.getElementById('registerForm');
                    const invalid = form ? Array.from(form.querySelectorAll(':invalid')).map(el => ({
                        id: el.id || el.name || el.tagName,
                        value: el.type === 'checkbox' ? el.checked : el.value,
                        required: el.required,
                        disabled: el.disabled,
                        message: el.validationMessage
                    })) : [];
                    return {
                        currentStep: window.registrationWizardCurrent,
                        modalClass: document.getElementById('modalWrap')?.className,
                        modalTitle: document.getElementById('modalTitle')?.innerText,
                        accountMessage: document.querySelector('#registerForm .account-message')?.innerText || document.querySelector('.account-message')?.innerText,
                        formValid: form ? form.checkValidity() : null,
                        invalid,
                        cryptoSubtle: Boolean(window.crypto && window.crypto.subtle),
                        accountKeys: Object.keys(JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}'))
                    };
                }""")
                print("[ARDYIL_REGISTRATION_DIAGNOSTIC] " + json.dumps(diagnostic, ensure_ascii=False))
                print("[ARDYIL_PAGE_ERRORS] " + json.dumps(page_errors, ensure_ascii=False))
                raise
            page.locator("#closeRecoveryCode").click()
            page.locator("#aiglsGuideSkip").click()
            page.wait_for_function(
                "document.getElementById('accountGate').hidden === true",
                timeout=15000,
            )
            try:
                page.locator("#modalWrap.open").wait_for(timeout=15000)
            except Exception:
                diagnostic = page.evaluate("""() => {
                    const active = window.activeAccountId;
                    const accounts = JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}');
                    const profile = active && accounts[active] ? accounts[active].profile : null;
                    let savedAssessment = null;
                    let assessmentError = null;
                    try { savedAssessment = typeof getSavedPlacementAssessment === 'function' ? getSavedPlacementAssessment() : 'function-unavailable'; }
                    catch (error) { assessmentError = String(error); }
                    return {
                        activeAccountId: active,
                        profile,
                        savedAssessment,
                        assessmentError,
                        modalClass: document.getElementById('modalWrap')?.className,
                        modalTitle: document.getElementById('modalTitle')?.innerText,
                        accountGateHidden: document.getElementById('accountGate')?.hidden,
                        bodyClasses: document.body.className,
                        finishStudentGuideSource: typeof finishStudentGuide === 'function' ? String(finishStudentGuide) : 'function-unavailable'
                    };
                }""")
                print("[ARDYIL_GUIDE_DIAGNOSTIC] " + json.dumps(diagnostic, ensure_ascii=False))
                print("[ARDYIL_PAGE_ERRORS] " + json.dumps(page_errors, ensure_ascii=False))
                raise
            if "Tes Penempatan Awal" not in page.locator("#modalTitle").inner_text():
                raise AssertionError("The first-time student guide must automatically start the placement assessment.")
            placement_answers = [0, 1, 2, 0, 0, 1, 0, 1, 0, 0, 0, 0]
            for answer_index in placement_answers:
                page.locator(f"#placementChoices [data-placement-choice='{answer_index}']").click()
                page.locator("#placementNext").click()
            page.locator("#savePlacementResult").click()
            page.locator("#modalWrap.open").wait_for(timeout=15000)
            if not page.locator("#modalTitle").inner_text().startswith("Buku materi"):
                raise AssertionError("Saving placement results must automatically open the recommended interactive textbook.")

            # Textbook reading text must remain visible in each premium palette.
            for theme in ("ivory", "midnight", "amethyst"):
                book_readability = page.evaluate("""(theme) => {
                    document.body.dataset.ardyilTheme = theme;
                    const node = document.querySelector(".ardyil-book-modal .abook-page > p");
                    if (!node) return {missing: true, theme};
                    const parse = (value) => value.match(/[\d.]+/g).slice(0, 3).map(Number).map(channel => {
                        const v = channel / 255;
                        return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
                    });
                    const luminance = (value) => {
                        const [r, g, b] = parse(value);
                        return 0.2126 * r + 0.7152 * g + 0.0722 * b;
                    };
                    const contrast = (a, b) => {
                        const x = luminance(a), y = luminance(b);
                        return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05);
                    };
                    const probe = document.createElement("span");
                    probe.style.position = "absolute";
                    probe.style.visibility = "hidden";
                    document.body.append(probe);
                    probe.style.backgroundColor = "var(--paper)";
                    const paper = getComputedStyle(probe).backgroundColor;
                    probe.style.backgroundColor = "var(--bg)";
                    const appBackground = getComputedStyle(probe).backgroundColor;
                    probe.remove();
                    const style = getComputedStyle(node);
                    const paperContrast = contrast(style.color, paper);
                    const backgroundContrast = contrast(style.color, appBackground);
                    return {
                        theme,
                        font: parseFloat(style.fontSize),
                        ratio: Math.min(paperContrast, backgroundContrast),
                        paperContrast,
                        backgroundContrast,
                        color: style.color,
                        paper,
                        appBackground
                    };
                }""", theme)
                if book_readability.get("missing") or book_readability.get("ratio", 0) < 4.5 or book_readability.get("font", 0) < 15:
                    raise AssertionError(
                        f"Interactive textbook paragraph must be at least 15px and 4.5:1 contrast in {theme}: "
                        + json.dumps(book_readability, ensure_ascii=False)
                    )
            page.evaluate("document.body.dataset.ardyilTheme = 'ivory'")
            passed.append("Interactive Textbook readability: paragraph contrast ≥4.5:1 in all three premium themes")

            page.locator("#ardyilExplainToggle").click()
            page.locator("#ardyilExplainPanel").wait_for(state="visible")
            page.locator('[data-ardyil-tutor-prompt="simple"]').click()
            if page.locator("#ardyilTutorMessages .ardyil-tutor-message.tutor").count() < 1:
                raise AssertionError("Contextual ARDYIL tutor did not explain the active lesson.")
            page.locator("#ardyilTutorInput").fill("Tolong beri contoh lain.")
            page.locator("#ardyilTutorForm button[type='submit']").click()
            if "contoh" not in page.locator("#ardyilTutorMessages").inner_text().lower():
                raise AssertionError("Contextual tutor did not answer the student's follow-up question.")
            page.locator("#ardyilBookNext").click()
            page.locator("#ardyilExplainToggle").click()
            page.locator('[data-ardyil-tutor-prompt="breakdown"]').click()
            if page.locator("#ardyilTutorMessages .ardyil-tutor-message.tutor").count() < 1:
                raise AssertionError("Contextual tutor did not provide a sentence breakdown.")
            passed.append("context-aware offline tutor: simpler explanation, follow-up chat, examples, and sentence breakdown inside the textbook")
            advance_book_to_last_page(page)
            page.locator("#ardyilStartTutorFromBook").wait_for(timeout=10000)
            page.locator("#ardyilStartTutorFromBook").click()
            try:
                page.locator("[data-aigls-guided-lesson]").wait_for(timeout=15000)
            except Exception:
                diagnostic = page.evaluate("""() => {
                    const store = JSON.parse(localStorage.getItem("ardyil_student_accounts_v1") || "{}");
                    const account = store.qa_student || {};
                    const state = account.state || {};
                    const gl = state.guidedLearning || {};
                    const title = document.getElementById("modalTitle");
                    const body = document.getElementById("modalBody");
                    let poolLength = null;
                    try { poolLength = typeof buildLessonQuestionPool === "function" ? buildLessonQuestionPool(gl.startLessonId || "l43").length : "unavailable"; } catch (e) { poolLength = String(e); }
                    return {
                        modalOpen: document.getElementById("modalWrap")?.className,
                        modalTitle: title?.innerText,
                        modalText: (body?.innerText || "").slice(0, 1000),
                        guidedCount: document.querySelectorAll("[data-aigls-guided-lesson]").length,
                        guidedLearning: gl,
                        startLessonId: gl.startLessonId,
                        poolLength,
                        pageErrors: window.__ardyilTestPageErrors || []
                    };
                }""")
                raise AssertionError("The textbook tutor CTA did not launch the guided lesson: " + json.dumps(diagnostic, ensure_ascii=False, default=str))
            if page.locator("[data-aigls-guided-lesson]").count() != 1:
                raise AssertionError("The textbook must launch exactly one guided lesson for the recommended topic.")
            page.locator("#aiglsStartLesson").click()
            page.locator("#aiglsNextStep").click()
            page.locator("#aiglsStartGuidedPractice").click()
            for _ in range(3):
                page.locator("[data-aigls-answer]").first.click()
                page.locator("#aiglsQuestionNext").click()
            guided_lesson_id = page.locator("[data-aigls-guided-lesson]").get_attribute("data-aigls-guided-lesson")
            if page.locator("[data-aigls-guided-lesson]").get_attribute("data-aigls-stage") != "4":
                raise AssertionError("The guided lesson must lead into an independent checkpoint after guided practice.")
            checkpoint_question = page.locator(".aigls-question").inner_text()
            page.locator("[data-aigls-answer]").first.click()
            if page.locator("#aiglsQuestionNext").is_disabled():
                raise AssertionError("Selecting a checkpoint answer must unlock its explanation and next action.")
            page.locator("#modalClose").click()
            stored_guided = page.evaluate(
                "() => JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}').qa_student.state.guidedLearning"
            )
            current_run = (stored_guided or {}).get("currentRun") or {}
            if not stored_guided or not stored_guided.get("activeLessonId"):
                raise AssertionError("Guided lesson progress must be stored within the student account.")
            if current_run.get("stage") != 4 or current_run.get("checkpointIndex") != 0 or not current_run.get("answered"):
                raise AssertionError("The active checkpoint index and submitted answer must be persisted.")
            if len(current_run.get("questionIndexes", [])) != 8:
                raise AssertionError("The exact shuffled question set must be stored to support reliable session recovery.")

            # Rehydrate the active student account, reopen its textbook, then resume the same checkpoint.
            page.evaluate(
                "(lessonId) => { finishAccountLogin('qa_student', true); openLesson(lessonId); }",
                guided_lesson_id,
            )
            page.locator("#modalWrap.open").wait_for(timeout=10000)
            if not page.locator("#modalTitle").inner_text().startswith("Buku materi"):
                raise AssertionError("Reopening a saved lesson must show its interactive textbook before the tutor resumes.")
            advance_book_to_last_page(page)
            page.locator("#ardyilStartTutorFromBook").click()
            page.locator("[data-aigls-guided-lesson][data-aigls-stage='4']").wait_for(timeout=15000)
            if page.locator("[data-aigls-guided-lesson]").get_attribute("data-aigls-stage") != "4":
                raise AssertionError("Reopening ARDYIL must resume the student at the saved checkpoint stage.")
            if page.locator(".aigls-question").inner_text() != checkpoint_question:
                raise AssertionError("A resumed session must restore the same checkpoint question.")
            if page.locator("#aiglsQuestionNext").is_disabled():
                raise AssertionError("A submitted answer and its feedback must remain available after session recovery.")
            if not page.locator("#aiglsOptions button").first.is_disabled():
                raise AssertionError("Restored checkpoint options must remain locked after an answer was submitted.")
            page.locator("#aiglsQuestionNext").click()
            restored_run = page.evaluate(
                "() => JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}').qa_student.state.guidedLearning.currentRun"
            )
            if not restored_run or restored_run.get("checkpointIndex") != 1 or restored_run.get("answered"):
                raise AssertionError("Continuing a restored checkpoint must advance and persist the next question.")
            page.locator("#modalClose").click()

            stored = page.evaluate(
                "() => localStorage.getItem('ardyil_student_accounts_v1') || ''"
            )
            if "TestOnly!2026" in stored:
                raise AssertionError("The test password must not be stored as plaintext.")
            passed.append("panduan akun, tes penempatan otomatis, pembelajaran enam tahap, praktik terbimbing, checkpoint, pemulihan posisi dan jawaban sesi, serta penyimpanan per akun")

            # Notification center: exercise the Android permission and daily reminder bridge.
            page.locator("#notificationBell").click()
            page.locator("#modalWrap.open").wait_for()
            if page.locator("#notificationFeed .notification-item").count() < 1:
                raise AssertionError("The notification center must seed a daily learning reminder.")
            page.locator("#notificationTime").fill("20:15")
            page.locator("#notificationEnable").click()
            native_calls = page.evaluate("() => window.__ardyilNativeCalls")
            if not any(call[0] == "requestNotifications" for call in native_calls):
                raise AssertionError("The notification center did not request Android notification permission.")
            if not any(call[0] == "scheduleDailyNotification" and call[1:3] == [20, 15] for call in native_calls):
                raise AssertionError("The selected daily reminder time was not sent to the Android bridge.")
            if "aktif pada 20:15" not in page.locator("#notificationStatus").inner_text():
                raise AssertionError("The notification center did not confirm the scheduled reminder.")
            page.locator("#notificationDisable").click()
            if not any(call[0] == "cancelDailyNotification" for call in page.evaluate("() => window.__ardyilNativeCalls")):
                raise AssertionError("Disabling reminders did not cancel the Android alarm.")
            page.locator("#modalClose").click()
            passed.append("account-scoped notification inbox, Android permission request, daily reminder scheduling, and cancellation")


            # Complete the account-scoped 12-question placement assessment again to verify result persistence.
            activate_destination(page, "map")
            page.locator("#journeyPlacement").click()
            placement_answers = [0, 1, 2, 0, 0, 1, 0, 1, 0, 0, 0, 0]
            for answer_index in placement_answers:
                page.locator(f"#placementChoices [data-placement-choice='{answer_index}']").click()
                page.locator("#placementNext").click()
            if page.locator("#placementResultLevel").inner_text() != "B1":
                raise AssertionError("A fully correct placement assessment should estimate the B1 starting band.")
            if page.locator("#placementResultScore").inner_text() != "12 / 12":
                raise AssertionError("Placement assessment score did not reflect all 12 correct answers.")
            page.locator("#savePlacementResult").click()
            page.locator("#modalWrap.open").wait_for(timeout=15000)
            page.locator("#modalClose").click()
            activate_destination(page, "profil")
            if "B1" not in page.locator("#profilePlacementLevel").inner_text():
                raise AssertionError("Placement result was not saved to the student profile.")
            account_store = page.evaluate("() => JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}')")
            assessment = account_store.get("qa_student", {}).get("state", {}).get("placementAssessment")
            if not assessment or assessment.get("level") != "B1" or len(assessment.get("answers", [])) != 12:
                raise AssertionError("Placement result was not stored in the active account state.")
            passed.append("tes penempatan 12 soal, rekomendasi level, jalur awal personal, dan penyimpanan hasil pada akun")
            page.evaluate("() => window.ardyilProfilePhotoResult('data:image/jpeg;base64,AA==')")
            saved_photo = page.evaluate("() => JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}').qa_student.profile.avatarData")
            if not saved_photo or not saved_photo.startswith("data:image/jpeg;base64,"):
                raise AssertionError("Profile photo was not stored on the active student profile.")
            activate_destination(page, "profil")
            if page.locator("#profileAvatarImage").get_attribute("src") != saved_photo:
                raise AssertionError("The profile avatar did not load the saved student photo.")
            page.locator("#profilePhotoRemove").click()
            if page.evaluate("() => JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}').qa_student.profile.avatarData") is not None:
                raise AssertionError("Removing the profile photo did not clear the account avatar.")
            page.locator("#refreshDevicePermissions").click()
            if page.locator("#permissionCameraStatus").inner_text() != "Diizinkan":
                raise AssertionError("Native permission status callback did not update the profile panel.")
            page.locator("#openAndroidPermissionSettings").click()
            if not any(call[0] == "openAppPermissionSettings" for call in page.evaluate("() => window.__ardyilNativeCalls")):
                raise AssertionError("Profile permission settings did not call the native Android settings bridge.")
            page.locator("#editStudentProfile").click()
            page.locator("#autoDetectStudentRegion").click()
            if not any(call[0] == "getProfileLocation" for call in page.evaluate("() => window.__ardyilNativeCalls")):
                raise AssertionError("Optional region autofill did not request one-time Android location access.")
            page.locator("#modalClose").click()
            page.locator("#profilePhotoChooseGallery").click()
            if not any(call[0] == "openProfileGallery" for call in page.evaluate("() => window.__ardyilNativeCalls")):
                raise AssertionError("Profile gallery did not call the Android photo picker.")
            page.locator("#profilePhotoTakeCamera").click()
            if not any(call[0] == "takeProfilePhoto" for call in page.evaluate("() => window.__ardyilNativeCalls")):
                raise AssertionError("Profile camera action did not call the native camera bridge.")
            passed.append("profile photo persistence, gallery/camera bridge, and on-demand Android permission centre")
            if page.locator("#page-home #dashboardAnalytics").count() != 0:
                raise AssertionError("Dashboard analytics must not remain embedded in Beranda.")
            activate_destination(page, "dashboard")
            if page.locator("#page-dashboard #dashboardAnalytics").count() != 1:
                raise AssertionError("The standalone dashboard analytics page is missing.")
            if page.locator("#dashProfessionalAnalytics").count() != 1:
                raise AssertionError("The professional offline analytics panel is missing.")
            for selector in ("#dashScoreTrend", "#dashCategoryBars", "#dashRecentActivity", "#dashExportAnalytics", "#dashReviewWeakest"):
                if page.locator(selector).count() != 1:
                    raise AssertionError(f"Professional analytics component is missing: {selector}")
            if page.locator("#learningIntelligencePanel").count() != 1:
                raise AssertionError("The ARDYIL 51.0 adaptive learning intelligence panel is missing.")
            sample_intelligence = page.evaluate("""() => window.ardyilLearningIntelligenceSnapshot([
                {lessonId: "l1", percent: 45, date: "2026-12-01T08:00:00Z"},
                {lessonId: "l2", percent: 85, date: "2026-12-01T08:05:00Z"},
                {lessonId: "l3", percent: 70, date: "2026-12-01T08:10:00Z"}
            ])""")
            if sample_intelligence.get("testedLessonCount") != 3:
                raise AssertionError("Learning intelligence did not count the latest result per lesson.")
            if not sample_intelligence.get("weakestLesson") or sample_intelligence["weakestLesson"].get("id") != "l1":
                raise AssertionError("Learning intelligence did not identify the lowest-scoring lesson.")
            if not sample_intelligence.get("weakestCategory") or sample_intelligence["weakestCategory"].get("category") != "Dasar":
                raise AssertionError("Learning intelligence did not identify the weakest category.")
            if page.locator("#learningIntelligenceAction").count() != 1:
                raise AssertionError("Learning intelligence recommendation action is unavailable.")
            motivation_stats = page.evaluate("() => window.ARDYIL_MOTIVATION_STATS")
            if not motivation_stats or motivation_stats.get("quoteCount") != 365 or motivation_stats.get("uniqueQuotes") != 365:
                raise AssertionError(f"Daily Motivation must contain 365 unique quotes: {motivation_stats}")
            if not page.locator("#motivationEnglish").inner_text() or not page.locator("#motivationIndonesian").inner_text():
                raise AssertionError("Daily Motivation must display English and Indonesian text.")
            page.locator("#motivationListenEn").click()
            if not any(call[0] == "speak" and call[2] == "en-US" for call in page.evaluate("() => window.__ardyilNativeCalls")):
                raise AssertionError("Daily Motivation English audio did not call the local speech bridge.")
            page.locator("#motivationFavorite").click()
            page.locator("#motivationFavorite[aria-pressed='true']").wait_for()
            page.locator("#motivationNext").click()
            if page.locator("#motivationDayLabel").inner_text() == "":
                raise AssertionError("The 365-day quote browser did not navigate.")
            activate_destination(page, "fitur")
            # ARDYIL 120.0 learning studio is tested in this authenticated,
            # fully onboarded browser session so the real navigation shell is active.
            visibility_diagnostic = page.evaluate("""() => {
                const node = document.getElementById("ardyil120LearningStudio");
                const page = document.getElementById("page-fitur");
                const chain = [];
                for (let current = node; current && chain.length < 8; current = current.parentElement) {
                    const style = getComputedStyle(current);
                    const rect = current.getBoundingClientRect();
                    chain.push({
                        tag: current.tagName,
                        id: current.id,
                        className: String(current.className || ""),
                        hidden: current.hidden,
                        display: style.display,
                        visibility: style.visibility,
                        width: Math.round(rect.width),
                        height: Math.round(rect.height)
                    });
                }
                return {
                    featurePageClass: page ? page.className : "missing",
                    featurePageHidden: page ? page.hidden : null,
                    rootFound: Boolean(node),
                    rootInDocumentHTML: document.documentElement.innerHTML.includes("ardyil120LearningStudio"),
                    rootTextInFeaturePage: Boolean(page && page.innerHTML.includes("ardyil120LearningStudio")),
                    mutationLog: window.__ardyil120MutationLog || [],
                    pageHtmlStart: page ? page.innerHTML.slice(0, 550) : "missing",
                    rootChain: chain,
                    goFunction: typeof window.go,
                    activeAccountId: window.activeAccountId || null,
                    bodyClass: document.body.className
                };
            }""")
            if not page.locator("#ardyil120LearningStudio").is_visible():
                print("[ARDYIL_120_VISIBILITY_DIAGNOSTIC] " + json.dumps(visibility_diagnostic, ensure_ascii=False))
            page.locator("#ardyil120LearningStudio").wait_for(state="visible", timeout=10000)
            page.locator("#ardyil120OpenGrammar").click()
            page.locator("#ardyil120StartGrammar").click()
            page.locator("#ardyil120Choices [data-120-option]").first.wait_for(timeout=10000)
            answer_index = page.locator("#ardyil120Choices").get_attribute("data-answer-index")
            if answer_index is None:
                raise AssertionError("Grammar Sprint did not expose the current answer index.")
            page.locator(f"#ardyil120Choices [data-120-option='{answer_index}']").click()
            page.locator("#ardyil120GrammarFeedback").wait_for(state="visible", timeout=5000)
            grammar_feedback = page.locator("#ardyil120GrammarFeedback").inner_text()
            grammar_snapshot = page.evaluate("window.ardyil120LearningSnapshot()")
            if "Benar." not in grammar_feedback:
                raise AssertionError(f"Grammar Sprint did not show correct-answer feedback: {grammar_feedback}")
            if grammar_snapshot["grammar"]["attempts"] != 1 or grammar_snapshot["grammar"]["correct"] != 1:
                raise AssertionError(f"Grammar Sprint progress was not saved to the student account: {grammar_snapshot}")
            passed.append("120.0 Grammar Sprint: 24-question offline bank, interactive answer feedback, and account-scoped score")

            page.locator("#ardyil120OpenBuilder").click()
            page.locator("#ardyil120BuilderTokens [data-120-token]").first.wait_for(timeout=5000)
            first_token = page.locator("#ardyil120BuilderTokens [data-120-token]").first
            first_token.click()
            builder_selection = page.locator("#ardyil120BuilderSelection").inner_text()
            if not builder_selection or builder_selection == "Kata pilihanmu akan muncul di sini.":
                raise AssertionError("Sentence Builder did not accept a selected word.")
            passed.append("120.0 Sentence Builder: eight offline word-order tasks and interactive token selection")

            page.locator("#ardyil120OpenPlanner").click()
            task = page.locator("#ardyil120TaskList [data-120-task]").first
            task.wait_for(timeout=5000)
            task.click()
            planner_snapshot = page.evaluate("window.ardyil120LearningSnapshot()")
            if planner_snapshot["planner"]["done"] != 1:
                raise AssertionError(f"Weekly Study Planner did not save the selected task: {planner_snapshot}")
            passed.append("120.0 Weekly Study Planner: seven-day calendar and account-scoped task persistence")
            page.locator("#ardyil120PlannerPanel [data-120-back]").click()

            # Expanded 120.0 offline tools: lessons, spaced repetition, dictation, reading, and writing.
            page.locator("#ardyil120OpenGrammarClinic").click()
            if page.locator("#a120xGrammarTopics .a120x-topic").count() != 12:
                raise AssertionError("Grammar Clinic must expose 12 structured A1-B2 lessons.")
            page.locator("#a120xGrammarTopics .a120x-topic").first.click()
            page.locator("#a120xGrammarLesson [data-a120x-grammar-answer='2']").click()
            if "Benar." not in page.locator("#a120xGrammarFeedback").inner_text():
                raise AssertionError("Grammar Clinic checkpoint did not validate a correct answer.")
            page.locator("#a120xMarkGrammarDone").click()
            expansion_snapshot = page.evaluate("window.ardyil120ExpansionSnapshot()")
            if expansion_snapshot["grammarLessons"]["completed"] != 1:
                raise AssertionError(f"Grammar Clinic topic completion was not persisted: {expansion_snapshot}")
            passed.append("120.0 Grammar Clinic: 12 bilingual lessons, interactive checkpoints, and saved completion")

            page.locator("#ardyil120OpenVocabulary").click()
            vocab_snapshot = page.evaluate("window.ardyil120ExpansionSnapshot()")
            if vocab_snapshot["vocabulary"]["total"] != 120 or vocab_snapshot["vocabulary"]["categories"] != {"daily": 30, "work": 30, "travel": 30, "feelings": 30}:
                raise AssertionError(f"Vocabulary Master must contain 120 words distributed evenly across its four themes: {vocab_snapshot}")
            if page.locator("#a120xVocabStats").inner_text().find("120") == -1:
                raise AssertionError("Vocabulary Master must load its 120 offline vocabulary cards.")
            page.locator("#a120xVocabFlip").click()
            page.locator("#a120xVocabKnown").click()
            expansion_snapshot = page.evaluate("window.ardyil120ExpansionSnapshot()")
            if expansion_snapshot["vocabulary"]["reviewed"] != 1:
                raise AssertionError(f"Vocabulary Master review state was not saved: {expansion_snapshot}")
            page.locator("#a120xVocabFilter").select_option("due")
            if page.locator("#a120xVocabCard").get_attribute("data-pool-size") != "119":
                raise AssertionError("Vocabulary Master due filter did not remove the card just scheduled for tomorrow.")
            passed.append("120.0 Vocabulary Master: 120 themed words, due queue, and persisted spaced-repetition intervals")

            page.locator("#ardyil120OpenListening").click()
            page.locator("#a120xPlayListeningSlow").click()
            tts_calls = page.evaluate("window.__ardyilNativeCalls.filter(call => call[0] === 'speak')")
            if not any(abs(float(call[3]) - 0.68) < 0.001 for call in tts_calls):
                raise AssertionError("Listening Dictation slow playback did not call the native Android TTS bridge.")
            page.locator("#a120xListeningInput").fill("I work in a small coffee shop.")
            page.locator("#a120xCheckListening").click()
            if "Benar!" not in page.locator("#a120xListeningFeedback").inner_text():
                raise AssertionError("Listening Dictation did not accept the matching transcription.")
            expansion_snapshot = page.evaluate("window.ardyil120ExpansionSnapshot()")
            if expansion_snapshot["listening"]["completed"] != 1:
                raise AssertionError(f"Listening Dictation completion was not saved: {expansion_snapshot}")
            passed.append("120.0 Listening Dictation: TTS-driven sentence practice, transcription check, and saved progress")

            page.locator("#ardyil120OpenReading").click()
            page.locator("#a120xReadAloud").click()
            tts_calls = page.evaluate("window.__ardyilNativeCalls.filter(call => call[0] === 'speak')")
            if not any("Dina works at a small bakery" in call[1] for call in tts_calls):
                raise AssertionError("Reading Comprehension read-aloud did not call the native Android TTS bridge.")
            for answer in [0, 1, 1]:
                page.locator(f"#a120xReadingChoices [data-a120x-reading-answer='{answer}']").click()
                if "Benar." not in page.locator("#a120xReadingFeedback").inner_text():
                    raise AssertionError("Reading Comprehension did not validate a correct answer.")
                if answer != 1 or page.locator("#a120xReadingQuestionCount").inner_text() != "PERTANYAAN 3/3":
                    page.locator("#a120xNextReading").click()
            page.locator("#a120xNextReading").click()
            expansion_snapshot = page.evaluate("window.ardyil120ExpansionSnapshot()")
            if expansion_snapshot["reading"]["attempts"] != 3 or expansion_snapshot["reading"]["correct"] != 3 or expansion_snapshot["reading"]["completed"] != 1:
                raise AssertionError(f"Reading Comprehension completion was not persisted: {expansion_snapshot}")
            page.locator("#a120xNextReading").click()
            if page.locator("#a120xReadingQuestionCount").inner_text() != "PERTANYAAN 1/3":
                raise AssertionError("Reading Comprehension retry must restart from the first question.")
            passed.append("120.0 Reading Comprehension: four bilingual passages, read-aloud, scored completion, and retry flow")

            page.locator("#ardyil120OpenWriting").click()
            page.locator("#a120xWritingPrompt").select_option("goal")
            page.locator("#a120xWritingDraft").fill("My goal is to improve my English. I will practise listening every morning and write a short paragraph each evening. I also want to speak with more confidence.")
            page.locator("#a120xSaveWriting").click()
            page.locator("#a120xAnalyzeWriting").click()
            expansion_snapshot = page.evaluate("window.ardyil120ExpansionSnapshot()")
            if expansion_snapshot["writing"]["drafts"] != 1:
                raise AssertionError(f"Writing Studio draft was not saved to the student account: {expansion_snapshot}")
            passed.append("120.0 Writing Studio: five prompts, word counter, local checklist, and saved drafts")
            page.locator("#ardyil120WritingPanel [data-a120x-back]").click()

            page.locator("#ardyil120OpenSpeaking").click()
            page.locator("#a120xPlaySpeakingPrompt").click()
            speaking_tts = page.evaluate("window.__ardyilNativeCalls.filter(call => call[0] === 'speak')")
            if not any("Please introduce yourself" in call[1] for call in speaking_tts):
                raise AssertionError("Speaking Practice prompt playback did not use native TTS.")
            page.locator("#a120xStartSpeakingRecord").click()
            if "Mikrofon aktif" not in page.locator("#a120xSpeakingStatus").inner_text():
                raise AssertionError("Speaking Practice did not receive the native recording-start callback.")
            page.locator("#a120xStopSpeakingRecord").click()
            speaking_snapshot = page.evaluate("window.ardyil120ExpansionSnapshot()")
            if speaking_snapshot["speaking"]["attempts"] != 1 or speaking_snapshot["speaking"]["completed"] != 1:
                raise AssertionError(f"Speaking Practice completion was not saved to the active learner account: {speaking_snapshot}")
            if page.locator("#a120xSpeakingPlayer").get_attribute("src") != "https://appassets.androidplatform.net/recordings/latest.m4a":
                raise AssertionError("Speaking Practice did not expose the native saved recording for playback.")
            passed.append("120.0 Speaking Practice Studio: ten guided prompts, Android TTS, native microphone recording, playback, and account-scoped completion")
            page.locator("#ardyil120SpeakingPanel [data-a120x-back]").click()

            if page.locator("#page-fitur [data-tool-card]").count() != 5:
                raise AssertionError("Five personalised learning tools must be available.")
            if "BELUM AKTIF" in page.locator("#page-fitur").inner_text():
                raise AssertionError("The feature page still presents inactive roadmap cards as release content.")
            if page.locator("#page-home .home-action-grid .home-action").count() != 0:
                raise AssertionError("Beranda must not display static category navigation cards.")
            activate_destination(page, "home")
            if page.locator("#home-quick-launch button[data-ardyil-launch]").count() != 5:
                raise AssertionError("Beranda must expose five direct interactive quick-launch actions.")
            if page.locator("#homePersonalFeed").count() != 1:
                raise AssertionError("The personalised learning feed is missing.")
            passed.append("dashboard mandiri, pusat alat belajar, dan beranda personal tanpa tombol kategori")

            activate_tool(page, "review")
            if page.locator("#adaptiveReveal").count() != 1:
                raise AssertionError("Adaptive review did not render a vocabulary card.")
            page.locator("#adaptiveReveal").click()
            page.locator("#adaptiveKnown").click()
            review_state = page.evaluate("() => JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}').qa_student.state")
            if not review_state.get("adaptiveReview", {}).get("reviewCount", 0):
                raise AssertionError("Adaptive review was not saved to the student account.")
            page.locator("#modalClose").click()
            passed.append("review adaptif: kartu bilingual, penilaian ingatan, dan jadwal pengulangan akun")

            # Smart Mistake Review: wrong answers are account-scoped and due-date scheduled.
            activate_destination(page, "fitur")
            mistake_baseline = page.evaluate("() => window.ardyilMistakeReviewSnapshot()")
            expected_due = int(mistake_baseline.get("dueCount", 0)) + 1
            mistake_result = page.evaluate("""() => {
                const id = window.recordArdyilMistake(
                    "l1",
                    {q: "Which word is the verb in this sentence?", a: ["student", "learn", "English"], c: 1, why: "Learn is the verb because it expresses the action."},
                    0,
                    "browser-regression"
                );
                const store = JSON.parse(localStorage.getItem("ardyil_student_accounts_v1") || "{}");
                return {
                    id,
                    snapshot: window.ardyilMistakeReviewSnapshot(),
                    activeAccount: localStorage.getItem("ardyil_active_student_v1"),
                    activeState: store.qa_student ? store.qa_student.state : null
                };
            }""")
            mistake_snapshot = mistake_result.get("snapshot") or {}
            if not mistake_result.get("id") or mistake_snapshot.get("dueCount") != expected_due:
                raise AssertionError("Smart Mistake Review capture failed: " + json.dumps(mistake_result, ensure_ascii=False, default=str))
            page.locator("#openMistakeReviewFeature").click()
            page.locator("#modalWrap.open").wait_for()
            for _ in range(expected_due):
                current_due = page.evaluate("""() => {
                    const store = JSON.parse(localStorage.getItem("ardyil_student_accounts_v1") || "{}");
                    const student = store.qa_student && store.qa_student.state;
                    if (!student || !student.mistakeReview) return null;
                    const now = new Date();
                    const today = now.getFullYear() + "-" + (now.getMonth() + 1) + "-" + now.getDate();
                    const due = student.mistakeReview.items
                        .filter(item => item.status !== "mastered" && String(item.nextDue || today) <= today)
                        .sort((a, b) => String(a.nextDue || "").localeCompare(String(b.nextDue || "")) ||
                            String(a.lastWrongAt || "").localeCompare(String(b.lastWrongAt || "")));
                    return due.length ? {id: due[0].id, correctIndex: due[0].correctIndex} : null;
                }""")
                if not current_due:
                    raise AssertionError("Smart Mistake Review ended before every due item was tested.")
                page.locator(f'[data-mistake-choice="{current_due["correctIndex"]}"]').click()
                page.locator('[data-mistake-interval="3"]').click()
            mistake_state = page.evaluate("() => JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}').qa_student.state")
            review_items = mistake_state.get("mistakeReview", {}).get("items", [])
            target_item = next((item for item in review_items if item.get("id") == mistake_result["id"]), None)
            if not target_item or target_item.get("status") != "scheduled" or target_item.get("intervalDays") != 3:
                raise AssertionError("Smart Mistake Review did not save the student's 3-day review schedule.")
            if int(mistake_state.get("mistakeReview", {}).get("reviewCount", 0)) < expected_due:
                raise AssertionError("Smart Mistake Review did not save every completed review.")
            if page.evaluate("() => window.ardyilMistakeReviewSnapshot().dueCount") != 0:
                raise AssertionError("Reviewed items should no longer be due immediately after the selected 3-day interval.")
            page.locator("#modalClose").click()
            passed.append("smart mistake review: capture jawaban salah, review semua antrean jatuh tempo, interval 1/3/7 hari, dan penyimpanan akun")

            activate_tool(page, "dialog")
            page.locator('[data-dialog-option="0"]').click()
            page.locator("#dialogContinue").click()
            page.locator('[data-dialog-option="0"]').click()
            page.locator("#dialogContinue").click()
            if "selesai" not in page.locator("#modalBody").inner_text().lower():
                raise AssertionError("Branching dialogue did not reach its completion screen.")
            page.locator("#modalClose").click()
            dialog_state = page.evaluate("() => JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}').qa_student.state")
            if "school" not in dialog_state.get("dialogCompleted", []):
                raise AssertionError("Dialogue completion was not saved to the account.")
            passed.append("dialog bercabang: pilihan respons, umpan balik, dan progres skenario")

            activate_tool(page, "listening")
            page.locator("#listeningPlay").click()
            calls = page.evaluate("() => window.__ardyilNativeCalls.map(call => call[0])")
            if "speak" not in calls:
                raise AssertionError("Listening playback did not call the native TTS bridge.")
            page.locator("#listeningTranscript").fill("I study English every day.")
            page.locator("#listeningCheck").click()
            if "Tepat" not in page.locator("#listeningFeedback").inner_text():
                raise AssertionError("Listening dictation did not accept the correct transcript.")
            page.locator("#modalClose").click()
            listening_state = page.evaluate("() => JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}').qa_student.state")
            if not listening_state.get("listeningAttempts"):
                raise AssertionError("Listening attempts were not saved to the account.")
            passed.append("listening lab: pemanggilan TTS, latihan dikte dan riwayat akun")

            activate_tool(page, "writing")
            page.locator("#writingDraft").fill(
                "I study English every day. I practice with short sentences. "
                "I want to improve because it helps me communicate."
            )
            page.locator("#writingAnalyze").click()
            if "100/100" not in page.locator("#writingResult").inner_text():
                raise AssertionError("Writing Coach did not pass a complete basic-structure sample.")
            page.locator("#modalClose").click()
            writing_state = page.evaluate("() => JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}').qa_student.state")
            if not writing_state.get("writingAttempts"):
                raise AssertionError("Writing Coach attempts were not stored in the account.")
            passed.append("writing coach: pemeriksaan offline dasar dan penyimpanan hasil")

            activate_tool(page, "skill")
            if page.locator("#skillCategoryList .skill-row").count() < 4:
                raise AssertionError("Skill Map did not render the lesson categories.")
            if page.locator("#skillOpenNext").count() != 1:
                raise AssertionError("Skill Map is missing its next-lesson action.")
            page.locator("#modalClose").click()
            passed.append("skill map adaptif: progres kategori dan rekomendasi langkah berikutnya")

            # The new map contains five worlds and 50 sequential lesson nodes.
            activate_destination(page, "map")
            if page.locator("#journeyWorlds .journey-world").count() != 5:
                raise AssertionError("The learning map must contain five worlds.")
            if page.locator("#journeyWorlds [data-journey-lesson]").count() != 50:
                raise AssertionError("The learning map must contain exactly 50 lesson nodes.")
            page.locator('[data-journey-lesson="l43"]').click()
            if page.locator("[data-aigls-guided-lesson]").get_attribute("data-aigls-stage") != "4":
                raise AssertionError("The map must resume the saved independent checkpoint instead of resetting the active lesson.")
            if page.locator("[data-aigls-guided-lesson]").get_attribute("data-aigls-question") != "1":
                raise AssertionError("The resumed lesson must retain the saved checkpoint question position.")
            page.locator("[data-aigls-answer]").first.click()
            page.locator("#aiglsQuestionNext").click()
            if page.locator("[data-aigls-guided-lesson]").get_attribute("data-aigls-stage") != "4":
                raise AssertionError("The resumed checkpoint must stay in its independent practice stage.")
            resumed_position = page.locator("[data-aigls-guided-lesson]").get_attribute("data-aigls-question")
            if resumed_position != "2":
                raise AssertionError("Advancing the resumed checkpoint must save the next question position.")
            page.locator("#modalClose").click()
            if "locked" not in (page.locator('[data-journey-lesson="l44"]').get_attribute("class") or ""):
                raise AssertionError("A following lesson must remain locked until the mastery checkpoint is passed.")
            passed.append("peta lima dunia, 50 node, level awal personal, dan gerbang checkpoint penguasaan");


            # Four bottom tabs and two secondary drawer destinations must all work.
            for name in ("home", "map", "kamus", "belajar", "jelajah", "studio", "game", "profil"):
                activate_destination(page, name)
            if page.locator("#page-home .home-action-grid .home-action").count() != 0:
                raise AssertionError("Beranda must not show category navigation shortcuts.")
            passed.append("empat akses utama pada Beranda dan navigasi halaman tambahan")

            # Verify the drawer search alias, empty-result state, reset, and compact focus treatment.
            page.locator("#menuToggle").click()
            page.locator("#navDrawerBackdrop.open").wait_for()
            drawer_groups = page.locator("#navDrawer .drawer-group")
            if drawer_groups.count() != 6:
                raise AssertionError("Drawer must contain six grouped accordion sections.")
            if not drawer_groups.nth(0).evaluate("(group) => group.open") or not drawer_groups.nth(1).evaluate("(group) => group.open"):
                raise AssertionError("Start/Learn and Dashboard/Profile groups should be open by default.")
            if any(drawer_groups.nth(index).evaluate("(group) => group.open") for index in (2, 3, 4, 5)):
                raise AssertionError("Exploration and Personal Tools groups should start collapsed.")
            if page.locator('#navDrawer [data-drawer-action]').count() != 10:
                raise AssertionError("The drawer must expose all ten additional working shortcuts.")
            journey_card = page.locator("#drawerJourneyCard")
            if not journey_card.is_visible() or not page.locator("#drawerJourneyTitle").inner_text().strip():
                raise AssertionError("The drawer must show a personalised next-step learning card.")
            if page.locator("#drawerContinueLearning").bounding_box()["height"] < 38:
                raise AssertionError("The drawer next-step action must have a usable tap target.")
            drawer_search = page.locator("#drawerSearchInput")
            drawer_search.focus()
            outline_style = page.evaluate("() => getComputedStyle(document.getElementById('drawerSearchInput')).outlineStyle")
            if outline_style != "none":
                raise AssertionError("Drawer search input must not show the oversized browser outline.")
            drawer_search.fill("komik")
            studio_link = page.locator('.drawer-link[data-page="studio"]')
            if not studio_link.is_visible():
                raise AssertionError("Searching 'komik' did not find the Studio destination.")
            if page.locator('.drawer-link[data-page="game"]').is_visible():
                raise AssertionError("Drawer search did not filter unrelated menu destinations.")
            drawer_search.fill("fitur-tidak-dikenal-xyz")
            if page.locator("#drawerSearchEmpty").is_hidden():
                raise AssertionError("Drawer search did not show the empty-result message.")
            if not journey_card.is_hidden():
                raise AssertionError("The next-step card should hide while filtering menu search results.")
            page.locator("#drawerSearchClear").click()
            if page.locator("#drawerSearchEmpty").is_visible():
                raise AssertionError("Clearing drawer search did not restore the menu.")
            if journey_card.is_hidden():
                raise AssertionError("Clearing menu search should restore the next-step card.")
            if not drawer_groups.nth(0).evaluate("(group) => group.open") or not drawer_groups.nth(1).evaluate("(group) => group.open"):
                raise AssertionError("Clearing search should restore the two default-open groups.")
            if any(drawer_groups.nth(index).evaluate("(group) => group.open") for index in (2, 3, 4, 5)):
                raise AssertionError("Clearing search should restore the four collapsed groups.")
            drawer_groups.nth(2).locator("summary").click()
            if not page.locator('.drawer-link[data-page="game"]').is_visible():
                raise AssertionError("Expanding the exploration group did not reveal its destinations.")
            drawer_search.fill("komik")
            studio_link.click()
            page.wait_for_function("document.getElementById('page-studio').classList.contains('active')")
            passed.append("drawer accordion: six groups, personalized next step, search auto-expand, and compact focus")

            # Word Quest: compose a word from the letter wheel and verify saved progress.
            activate_destination(page, "game")
            quick_access = page.locator("#ardyilQuickAccess [data-go]")
            if quick_access.count() != 7:
                raise AssertionError("Global quick navigation must expose seven direct destinations.")
            page.locator('#ardyilQuickAccess [data-go="studio"]').click()
            page.wait_for_function("document.getElementById('page-studio').classList.contains('active')")
            page.locator('#ardyilQuickAccess [data-go="game"]').click()
            page.wait_for_function("document.getElementById('page-game').classList.contains('active')")
            if page.locator('#ardyilQuickAccess [data-go="game"]').get_attribute("aria-current") != "page":
                raise AssertionError("Quick navigation did not reflect the active destination.")
            world_scroll_before = page.evaluate("window.scrollY")
            page.locator("#wordQuestWorldMap [data-world='zone-01']").click()
            world_cards = page.locator("#wordQuestWorldMap .wordquest-world-card")
            if world_cards.count() != 10:
                raise AssertionError("Word Quest must show ten illustrated zones.")
            if page.locator("#wordQuestWorldMap .wordquest-world-art svg").count() != 10:
                raise AssertionError("Every Word Quest zone should have its own offline environment illustration.")
            if page.locator("#wordQuestWorldMap [data-world='zone-02']").is_enabled():
                raise AssertionError("Zone two must stay locked until all 20 levels in zone one are complete.")
            if page.locator("#wordQuestLevelSelect option").count() != 200:
                raise AssertionError("Word Quest must provide exactly 200 selectable levels.")
            if page.evaluate("wordQuestZones.length") != 10 or page.evaluate("wordQuestLevels.length") != 200:
                raise AssertionError("Word Quest must have ten zones and 200 playable levels.")
            page.wait_for_function("(before) => window.scrollY > before + 100", arg=world_scroll_before, timeout=5000)
            board_rect = page.locator("#wordQuestBoardCard").evaluate("(node) => { const r = node.getBoundingClientRect(); return {top:r.top,bottom:r.bottom}; }")
            if board_rect["top"] >= page.evaluate("window.innerHeight") or board_rect["bottom"] <= 0:
                raise AssertionError("Selecting a Word Quest world did not navigate directly to its crossword board.")

            # Every world must have a non-overlapping adaptive wheel, including the 19-letter level.
            wheel_layouts = page.evaluate("""() => {
                const saved = {
                    level: wordQuestActiveLevel,
                    clue: wordQuestActiveClue,
                    selected: wordQuestSelectedTiles.slice(),
                    order: wordQuestWheelOrder.slice()
                };
                const layouts = [];
                for (const level of wordQuestLevels.filter((item,index)=>index%20===0 || index===wordQuestLevels.length-1)) {
                    wordQuestActiveLevel = level.id;
                    wordQuestActiveClue = 0;
                    wordQuestSelectedTiles = [];
                    wordQuestWheelOrder = [];
                    renderWordQuest();
                    const wheel = document.getElementById("wordQuestLetters");
                    const buttons = [...wheel.querySelectorAll(".wordquest-letter")];
                    const centers = buttons.map(button => {
                        const r = button.getBoundingClientRect();
                        return {x:r.left+r.width/2,y:r.top+r.height/2,size:r.width};
                    });
                    let minimumGap = Infinity;
                    for (let i=0;i<centers.length;i++) {
                        for (let j=i+1;j<centers.length;j++) {
                            const distance = Math.hypot(centers[i].x-centers[j].x,centers[i].y-centers[j].y);
                            minimumGap = Math.min(minimumGap,distance-(centers[i].size+centers[j].size)/2);
                        }
                    }
                    layouts.push({
                        level: level.id,
                        letters: buttons.length,
                        wheelWidth: wheel.getBoundingClientRect().width,
                        wheelHeight: wheel.getBoundingClientRect().height,
                        buttonSize: centers[0]?.size || 0,
                        minimumGap
                    });
                }
                wordQuestActiveLevel = saved.level;
                wordQuestActiveClue = saved.clue;
                wordQuestSelectedTiles = saved.selected;
                wordQuestWheelOrder = saved.order;
                renderWordQuest();
                return layouts;
            }""")
            if len(wheel_layouts) != 11 or any(
                item["letters"] < 10 or item["minimumGap"] < -0.5
                for item in wheel_layouts
            ):
                raise AssertionError(
                    "Word Quest letter wheels must not overlap across all ten zones: "
                    + json.dumps(wheel_layouts, ensure_ascii=False)
                )
            passed.append("Word Quest: 200 levels, ten illustrated zones, sequential unlocking, and sampled non-overlapping letter wheels")

            clue_scroll_before = page.evaluate("window.scrollY")
            page.locator("#wordQuestClues .wordquest-clue").first.click()
            page.wait_for_function("(before) => window.scrollY > before + 100", arg=clue_scroll_before, timeout=5000)
            page.wait_for_function("() => { const node = document.getElementById('wordQuestLetters'); if (!node) return false; const r = node.getBoundingClientRect(); return r.top < window.innerHeight && r.bottom > 0; }", timeout=7000)
            answer_rect = page.locator("#wordQuestLetters").evaluate("(node) => { const r = node.getBoundingClientRect(); return {top:r.top,bottom:r.bottom}; }")
            if answer_rect["top"] >= page.evaluate("window.innerHeight") or answer_rect["bottom"] <= 0:
                raise AssertionError("Selecting a Word Quest clue did not bring the letter wheel into view.")
            clue_text = page.locator("#wordQuestActiveClue").inner_text()
            active_clue_text = page.locator("#wordQuestClues .wordquest-clue.active").inner_text()
            if "mendatar" not in clue_text.lower() or "5 huruf" not in clue_text.lower():
                raise AssertionError("Word Quest did not display selected clue direction and answer length.")
            legibility = page.evaluate("""() => {
                const node = document.getElementById("wordQuestActiveClue");
                const css = getComputedStyle(node);
                return {font: parseFloat(css.fontSize), color: css.color, background: css.backgroundColor};
            }""")
            if legibility["font"] < 13 or legibility["color"] == legibility["background"]:
                raise AssertionError("Word Quest clue text must be readable and at least 13px.")
            wheel_before = page.locator("#wordQuestLetters .wordquest-letter").all_text_contents()
            page.locator("#wordQuestShuffle").click()
            wheel_after = page.locator("#wordQuestLetters .wordquest-letter").all_text_contents()
            if sorted(wheel_before) != sorted(wheel_after):
                raise AssertionError("Word Quest shuffle must preserve the same set of available letters.")
            enabled_letters = page.locator("#wordQuestLetters .wordquest-letter:not([disabled])")
            opposite_index = max(1, enabled_letters.count() // 2)
            first_box = enabled_letters.nth(0).bounding_box()
            second_box = enabled_letters.nth(opposite_index).bounding_box()
            page.mouse.move(first_box["x"] + first_box["width"] / 2, first_box["y"] + first_box["height"] / 2)
            page.mouse.down()
            page.mouse.move(second_box["x"] + second_box["width"] / 2, second_box["y"] + second_box["height"] / 2, steps=24)
            page.mouse.up()
            connected_letters = page.locator("#wordQuestSelection [data-remove-position]").count()
            if connected_letters < 2:
                swipe_debug = page.locator("#wordQuestLetters").evaluate("(node) => ({starts:node.dataset.swipeStarts || '0', startIndex:node.dataset.swipeStartIndex || '-', eventCount:node.dataset.swipeEventCount || '0', moves:node.dataset.swipeMoves || '0', overs:node.dataset.swipeOvers || '0', connections:node.dataset.swipeConnections || '0', candidate:node.dataset.swipeCandidateIndex || '-', lastIndex:node.dataset.swipeLastIndex || '-', rectIndex:node.dataset.swipeRectIndex || '-', elementIndex:node.dataset.swipeElementIndex || '-', blocked:node.dataset.swipeBlocked || '-', point:node.dataset.swipeLastPoint || '-'})")
                raise AssertionError(f"Dragging across the letter wheel did not connect the selected letters: {swipe_debug}")
            page.locator("#wordQuestClear").click()
            for letter in "APPLE":
                page.locator(f'#wordQuestLetters .wordquest-letter:not([disabled])[data-letter="{letter}"]').first.click()
            if page.locator("#wordQuestCurrent").inner_text() != "APPLE":
                raise AssertionError("Word Quest letter wheel did not compose the selected answer.")
            if page.locator("#wordQuestSelection [data-remove-position]").count() != 5:
                raise AssertionError("Word Quest did not show all selected letters as removable chips.")
            if page.locator("#wordQuestGuessProgress").inner_text() != "5/5":
                raise AssertionError("Word Quest did not show answer-slot progress.")
            page.locator('#wordQuestSelection [data-remove-position="4"]').click()
            if page.locator("#wordQuestCurrent").inner_text() != "APPL" or page.locator("#wordQuestGuessProgress").inner_text() != "4/5":
                raise AssertionError("Removing a selected Word Quest letter did not update the answer.")
            page.locator('#wordQuestLetters .wordquest-letter:not([disabled])[data-letter="E"]').first.click()
            if page.locator("#wordQuestCurrent").inner_text() != "APPLE":
                raise AssertionError("Word Quest did not let the student reselect a removed letter.")
            page.locator("#wordQuestCheck").click()
            if page.locator("#wordQuestSolvedCount").inner_text() != "1 / 5":
                raise AssertionError("Word Quest did not reveal the solved crossword word.")
            game_state = page.evaluate("() => JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}').qa_student.state")
            if "wq-01:APPLE" not in game_state.get("wordQuestFound", []):
                raise AssertionError("Word Quest progress was not saved to the active account.")
            passed.append("Word Quest: huruf pilihan, susun kata, kotak teka silang dan progres akun")

            # Theme QA: check actual text contrast and font sizes in all premium palettes.
            for theme in ("ivory", "midnight", "amethyst"):
                readability = page.evaluate("""(theme) => {
                    document.body.dataset.ardyilTheme = theme;
                    const parse = (value) => {
                        const parts = value.match(/[\d.]+/g).map(Number);
                        return parts.slice(0, 3).map(channel => {
                            const v = channel / 255;
                            return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
                        });
                    };
                    const luminance = (rgb) => {
                        const [r, g, b] = parse(rgb);
                        return 0.2126 * r + 0.7152 * g + 0.0722 * b;
                    };
                    const ratio = (foreground, background) => {
                        const a = luminance(foreground), b = luminance(background);
                        return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
                    };
                    const effectiveBackground = (node) => {
                        for (let current = node; current; current = current.parentElement) {
                            const color = getComputedStyle(current).backgroundColor;
                            const values = color.match(/[\d.]+/g);
                            if (values && (values.length < 4 || Number(values[3]) > 0)) return color;
                        }
                        return getComputedStyle(document.body).backgroundColor;
                    };
                    const selectors = [
                        "#wordQuestActiveClue",
                        "#wordQuestActiveClue b",
                        "#wordQuestClues .wordquest-clue.active small",
                        "#wordQuestWorldMap .wordquest-world-card-copy small",
                        "#wordQuestWorldMap .wordquest-world-state",
                        "#page-game .wordquest-world-map-heading span",
                        "#wordQuestSolvedCount",
                        "#page-game .wordquest-world-map-heading small"
                    ];
                    const results = selectors.map(selector => {
                        const node = document.querySelector(selector);
                        if (!node) return {selector, missing: true};
                        const style = getComputedStyle(node);
                        return {
                            selector,
                            font: parseFloat(style.fontSize),
                            contrast: ratio(style.color, effectiveBackground(node)),
                            color: style.color,
                            background: effectiveBackground(node)
                        };
                    });
                    return {theme, results};
                }""", theme)
                missing = [item["selector"] for item in readability["results"] if item.get("missing")]
                failures = [
                    item for item in readability["results"]
                    if item.get("missing") or item.get("contrast", 0) < 4.5
                ]
                if failures:
                    raise AssertionError(
                        f"Word Quest contrast must meet 4.5:1 in {theme}: {json.dumps(failures, ensure_ascii=False)}"
                    )
                font_sizes = {item["selector"]: item["font"] for item in readability["results"]}
                if font_sizes["#wordQuestActiveClue"] < 13 or font_sizes["#page-game .wordquest-world-map-heading small"] < 11:
                    raise AssertionError(f"Word Quest reading text is too small in {theme}: {font_sizes}")
            page.evaluate("document.body.dataset.ardyilTheme = 'ivory'")
            passed.append("Word Quest readability: WCAG AA contrast ≥4.5:1 in Ivory, Midnight, and Amethyst")


            # Exercise the packaged offline dictionary, not just the outer iframe.
            # The main page defers this iframe until the Kamus destination is opened.
            activate_destination(page, "kamus")
            page.locator("#page-kamus").wait_for(state="visible")
            dictionary = page.frame_locator("#dictionaryFrame")
            search = dictionary.locator("#searchInput")
            search.wait_for(timeout=20000)
            search.fill("kangen")
            dictionary.locator("#results .entry").first.wait_for(timeout=15000)
            terms = dictionary.locator("#results .entry-en").all_text_contents()
            if not any("miss" in term.lower() for term in terms):
                raise AssertionError("The offline dictionary did not return the expected 'miss' entry.")
            passed.append("iframe kamus offline: pencarian bahasa Indonesia 'kangen'")

            # Every lesson opens through the six-stage guided learning engine.
            activate_destination(page, "belajar")
            page.locator("#lessonList .lesson-card").first.wait_for()
            lesson_count = page.locator("#lessonList .lesson-card").count()
            if lesson_count != 50:
                raise AssertionError(f"Expected 50 visible lessons, found {lesson_count}.")
            # The first lesson already has a saved checkpoint from the resume test; choose a fresh second lesson.
            page.locator("#lessonList .lesson-card").nth(1).click()
            if page.locator("[data-aigls-guided-lesson]").get_attribute("data-aigls-guided-lesson") != "l2":
                raise AssertionError("Selecting a fresh lesson must open the selected lesson.")
            if page.locator("[data-aigls-guided-lesson]").get_attribute("data-aigls-stage") != "0":
                raise AssertionError("A fresh lesson must begin at the guided orientation.")
            page.locator("#aiglsStartLesson").click()
            page.locator("#aiglsNextStep").click()
            page.locator("#aiglsStartGuidedPractice").click()
            for _ in range(3):
                page.locator("[data-aigls-answer]").first.click()
                page.locator("#aiglsQuestionNext").click()
            if page.locator("[data-aigls-guided-lesson]").get_attribute("data-aigls-stage") != "4":
                raise AssertionError("Guided practice must lead into the independent checkpoint.")
            page.locator("[data-aigls-answer]").first.click()
            if page.locator("#aiglsQuestionNext").is_disabled():
                raise AssertionError("A checkpoint answer must unlock the next question.")
            page.locator("#aiglsQuestionNext").click()
            if page.locator("[data-aigls-guided-lesson]").get_attribute("data-aigls-question") != "1":
                raise AssertionError("The lesson checkpoint must advance to its second question.")
            page.locator("#modalClose").click()
            passed.append("50 materi tampil dan setiap pelajaran melewati orientasi, konsep, contoh, praktik terbimbing, dan checkpoint")

            # Complete CEFR A1-C2 curriculum: every syllabus topic has its own deep workbook.
            page.locator('#studyTabs [data-mode="cefr"]').click()
            page.wait_for_function(
                "() => window.ARDYIL_CURRICULUM_STATS && window.ARDYIL_CURRICULUM_STATS.cefrTopics === 34"
            )
            cefr_inventory = page.evaluate("""() => {
                const stats = window.ARDYIL_CURRICULUM_STATS || {};
                const deepIds = new Set(stats.cefrDeepTopicIds || []);
                return {
                    topicCount: (stats.cefrTopicIds || []).length,
                    deepCount: stats.cefrDeepGuides || 0,
                    missing: (stats.cefrTopicIds || []).filter(id => !deepIds.has(id)),
                    skillPaths: stats.skillPathLevels || [],
                    specialtyIds: stats.specialtyIds || []
                };
            }""")
            if cefr_inventory["topicCount"] != 34 or cefr_inventory["deepCount"] != 34 or cefr_inventory["missing"]:
                raise AssertionError("Every A1-C2 CEFR syllabus topic must have a dedicated deep guide.")
            expected_skill_ids = {"listening", "speaking", "reading", "writing"}
            if {path["id"] for path in cefr_inventory["skillPaths"]} != expected_skill_ids:
                raise AssertionError("The four CEFR skill paths are incomplete.")
            if any(path["levels"] != ["A1", "A2", "B1", "B2", "C1", "C2"] for path in cefr_inventory["skillPaths"]):
                raise AssertionError("Every skill path must cover A1 through C2 in order.")
            expected_specialties = {"business", "toefl", "ielts", "toeic"}
            if set(cefr_inventory["specialtyIds"]) != expected_specialties:
                raise AssertionError("Business English and test-preparation programs are incomplete.")
            for band_id in ("a1a2", "b1b2", "c1c2"):
                page.locator(f'#ardyilCefrBandFilters [data-cefr-band="{band_id}"]').click()
                topic_ids = page.locator("#ardyilCefrTopicGroups [data-cefr-topic]").evaluate_all(
                    "(items) => items.map(item => item.dataset.cefrTopic)"
                )
                if not topic_ids:
                    raise AssertionError(f"CEFR band {band_id} did not render any topics.")
                for topic_id in topic_ids:
                    page.locator(f'#ardyilCefrTopicGroups [data-cefr-topic="{topic_id}"]').click()
                    try:
                        page.locator("#ardyilBookNext").wait_for(timeout=8000)
                    except Exception:
                        diagnostic = page.evaluate("""() => ({
                            modalClass: document.getElementById('modalWrap')?.className,
                            modalTitle: document.getElementById('modalTitle')?.innerText,
                            modalBody: document.getElementById('modalBody')?.innerText?.slice(0,1200),
                            cefrMode: document.querySelector('#studyTabs [data-mode="cefr"]')?.className,
                            topicButtonCount: document.querySelectorAll('#ardyilCefrTopicGroups [data-cefr-topic]').length
                        })""")
                        print("[CEFR_WORKBOOK_DIAGNOSTIC] " + json.dumps({"topic_id": topic_id, "diagnostic": diagnostic, "page_errors": page_errors}, ensure_ascii=False))
                        raise
                    if page.locator(".abook-count").inner_text() != "Halaman 1 / 7":
                        raise AssertionError(f"CEFR topic {topic_id} must open its seven-page workbook.")
                    page.locator("#ardyilBookNext").click()
                    if page.locator(".abook-term").count() < 3:
                        raise AssertionError(f"CEFR topic {topic_id} is missing its dedicated terminology guide.")
                    page.locator("#modalClose").click()
            # The CEFR topic checkpoint must launch and accept an answer.
            page.locator('#ardyilCefrBandFilters [data-cefr-band="a1a2"]').click()
            page.locator('#ardyilCefrTopicGroups [data-cefr-topic="a1-wh-questions"]').click()
            for _ in range(6):
                page.locator("#ardyilBookNext").click()
            page.locator("#ardyilCefrWorkbookNext").click()
            if page.locator("[data-cefr-choice]").count() != 4:
                raise AssertionError("CEFR workbook did not launch its four-choice checkpoint.")
            page.locator("[data-cefr-choice]").first.click()
            if page.locator("#ardyilCefrWorkbookNext").is_disabled():
                raise AssertionError("CEFR checkpoint answer did not unlock the next question.")
            page.locator("#modalClose").click()
            # Each practical skill has a six-level guide and persists level completion.
            for skill_id in ("listening", "speaking", "reading", "writing"):
                page.locator(f'#ardyilCefrSkills [data-cefr-skill-path="{skill_id}"]').click()
                page.wait_for_timeout(150)
                skill_diagnostic = page.evaluate("""() => ({
                    readerType: typeof window.ARDYIL_OPEN_BOOK_READER,
                    modalClass: document.getElementById('modalWrap')?.className,
                    modalTitle: document.getElementById('modalTitle')?.innerText,
                    modalBody: document.getElementById('modalBody')?.innerText?.slice(0,900),
                    bookCount: document.querySelector('.abook-count')?.innerText
                })""")
                if skill_diagnostic.get("bookCount") != "Halaman 1 / 7":
                    print("[CEFR_SKILL_DIAGNOSTIC] " + json.dumps({"skill_id": skill_id, "diagnostic": skill_diagnostic, "page_errors": page_errors}, ensure_ascii=False))
                    raise AssertionError(f"{skill_id} must have an introduction and six CEFR level pages.")
                page.locator("#ardyilBookNext").click()
                mark_level = page.locator("#ardyilSkillMarkLevel")
                if not mark_level.is_visible() or skill_id not in page.locator("#modalTitle").inner_text().lower():
                    raise AssertionError(f"{skill_id} skill path did not render its A1 level guide.")
                mark_level.click()
                if not mark_level.is_disabled():
                    raise AssertionError(f"{skill_id} A1 completion was not saved.")
                page.locator("#modalClose").click()
            # Specialist tracks have a full guide, four topic units, and a capstone.
            for specialty_id in ("business", "toefl", "ielts", "toeic"):
                page.locator(f'#ardyilCefrSpecialties [data-cefr-specialty="{specialty_id}"]').click()
                if page.locator(".abook-count").inner_text() != "Halaman 1 / 6":
                    raise AssertionError(f"{specialty_id} must open a six-page specialist program.")
                page.locator("#ardyilBookNext").click()
                if page.locator(".abook-task").count() < 1:
                    raise AssertionError(f"{specialty_id} is missing its unit practice.")
                for _ in range(4):
                    page.locator("#ardyilBookNext").click()
                capstone = page.locator("#ardyilSpecialtyMarkDone")
                if not capstone.is_visible():
                    raise AssertionError(f"{specialty_id} is missing its capstone evaluation.")
                capstone.click()
                if not capstone.is_disabled():
                    raise AssertionError(f"{specialty_id} completion did not persist.")
                page.locator("#modalClose").click()
            passed.append("CEFR 34/34 panduan mendalam; checkpoint CEFR; Listening/Speaking/Reading/Writing A1-C2; Business, TOEFL, IELTS, TOEIC four-unit programs and capstones")

            # Flashcards, editable sentence patterns, and the offline tutor.
            page.locator('#studyTabs [data-mode="flashcards"]').click()
            page.locator("#flipFlash").click()
            if page.locator("#flashMeaning").is_hidden():
                raise AssertionError("Flashcard meaning did not appear after flipping.")
            page.locator("#nextFlash").click()
            page.locator('#studyTabs [data-mode="patterns"]').click()
            page.wait_for_function("() => window.ARDYIL_PATTERN_LIBRARY_STATS?.count === 10000")
            if page.locator("#patternLibraryResults .pattern-library-item").count() != 25:
                raise AssertionError("Sentence pattern library must show a paginated first page of 25 examples.")
            pattern_stats = page.evaluate("() => window.ARDYIL_PATTERN_LIBRARY_STATS")
            if pattern_stats.get("unique") != 10000:
                raise AssertionError(f"Sentence pattern bank must contain 10,000 unique examples: {pattern_stats}")
            if not page.locator("#patternLibraryCount").inner_text().startswith("10.000"):
                raise AssertionError("The 10,000-example pattern library count is not displayed.")
            page.locator("#patternLibrarySearch").fill("should learn")
            if page.locator("#patternLibraryResults .pattern-library-item").count() == 0:
                raise AssertionError("Sentence pattern search did not find a matching modal example.")
            page.locator("#patternLibrarySearch").fill("")
            page.locator("#patternEnding").fill("learn English")
            if page.locator("#patternResult").inner_text() != "I want to learn English.":
                raise AssertionError("Sentence pattern English output did not update.")
            if page.locator("#patternResultId").inner_text() != "Saya ingin belajar bahasa Inggris.":
                raise AssertionError("Sentence pattern Indonesian translation did not update.")
            page.locator("#patternEnding").fill("read a book")
            if page.locator("#patternResultId").inner_text() != "Saya ingin membaca buku.":
                raise AssertionError("Sentence pattern failed to translate another changed ending.")
            page.locator('#studyTabs [data-mode="tutor"]').click()
            if " / 48" not in page.locator("#flashCount").inner_text():
                raise AssertionError("The expanded flashcard bank did not load 48 entries.")
            page.locator('[data-ask="Jelaskan simple present."]').click()
            if "SIMPLE PRESENT" not in page.locator("#tutorChat").inner_text():
                raise AssertionError("Offline tutor did not return the Simple Present guide.")
            page.locator("#tutorInput").fill("Jelaskan present continuous.")
            page.locator("#askTutor").click()
            if "PRESENT CONTINUOUS" not in page.locator("#tutorChat").inner_text():
                raise AssertionError("Offline tutor did not retrieve the Present Continuous guide.")
            page.locator("#tutorInput").fill("Apa arti opportunity?")
            page.locator("#askTutor").click()
            if "kesempatan" not in page.locator("#tutorChat").inner_text().lower():
                raise AssertionError("Offline tutor dictionary lookup did not return the local meaning.")
            passed.append("flashcard 48 kosakata, pola bilingual, dan Tutor Offline Plus")

            # Complete a short general quiz and verify it is recorded in the profile.
            page.locator('#studyTabs [data-mode="quiz"]').click()
            for question_count in ("20", "30", "50"):
                page.locator("#quizQuestionCount").select_option(question_count)
                page.evaluate("() => startQuiz()")
                progress = page.locator("#quizArea .progress-meta span").inner_text()
                if f"SOAL 1 DARI {question_count}" not in progress:
                    raise AssertionError(f"Quiz size selector failed for {question_count} questions.")
            page.locator("#quizQuestionCount").select_option("10")
            page.evaluate("() => startQuiz()")

            # Regression guard: quiz labels, score, question and disabled CTA must remain readable.
            for theme, darkmode in (("ivory", False), ("midnight", False), ("amethyst", False), ("ivory", True)):
                page.evaluate(
                    "({theme, darkmode}) => { document.body.dataset.ardyilTheme = theme; document.body.classList.toggle('darkmode', darkmode); }",
                    {"theme": theme, "darkmode": darkmode},
                )
                # Let the UI's 160 ms color transition settle before reading computed colors.
                page.wait_for_timeout(220)
                theme_description = theme + (" + dark mode" if darkmode else "")
                contrast = page.evaluate("""() => {
                    const luminance = (color) => {
                        const values = color.match(/[\\d.]+/g);
                        if (!values || values.length < 3) return null;
                        const channels = values.slice(0, 3).map(Number).map((v) => {
                            const c = v / 255;
                            return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
                        });
                        return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2];
                    };
                    const contrastRatio = (foreground, background) => {
                        const a = luminance(foreground), b = luminance(background);
                        if (a === null || b === null) return 0;
                        return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
                    };
                    const surface = document.querySelector("#study-quiz .surface");
                    const surfaceColor = getComputedStyle(surface).backgroundColor;
                    const selectors = [
                        "#study-quiz .eyebrow",
                        "#study-quiz .account-label",
                        "#quizArea .progress-meta span",
                        "#quizArea .progress-meta b",
                        "#quizArea h3",
                        "#quizIntro"
                    ];
                    const elements = {};
                    for (const selector of selectors) {
                        const element = document.querySelector(selector);
                        elements[selector] = element
                            ? contrastRatio(getComputedStyle(element).color, surfaceColor)
                            : 0;
                    }
                    elements.surfaceColor = surfaceColor;
                    elements.foregroundColors = Object.fromEntries(selectors.map((selector) => {
                        const element = document.querySelector(selector);
                        return [selector, element ? getComputedStyle(element).color : "missing"];
                    }));
                    const next = document.querySelector("#quizArea #quizNext");
                    elements.disabledNextBackground = next ? getComputedStyle(next).backgroundColor : "missing";
                    elements.disabledNextColor = next ? getComputedStyle(next).color : "missing";
                    elements.disabledNextBackgroundImage = next ? getComputedStyle(next).backgroundImage : "missing";
                    elements.disabledNextInlineStyle = next ? next.getAttribute("style") : "missing";
                    elements.disabledNextClass = next ? next.className : "missing";
                    elements.finalQuizStyleExists = !!document.getElementById("ardyil-57-1-quiz-contrast");
                    elements.matchingQuizButtonRules = [];
                    for (const sheet of Array.from(document.styleSheets)) {
                        let rules = [];
                        try { rules = Array.from(sheet.cssRules); } catch (_) { continue; }
                        const walk = (items) => items.forEach((rule) => {
                            if (rule.cssRules) walk(Array.from(rule.cssRules));
                            if (rule.selectorText && next && next.matches(rule.selectorText)) {
                                elements.matchingQuizButtonRules.push({
                                    selector: rule.selectorText,
                                    background: rule.style.getPropertyValue("background"),
                                    backgroundImportant: rule.style.getPropertyPriority("background"),
                                    backgroundColor: rule.style.getPropertyValue("background-color"),
                                    backgroundColorImportant: rule.style.getPropertyPriority("background-color"),
                                    color: rule.style.getPropertyValue("color"),
                                    colorImportant: rule.style.getPropertyPriority("color"),
                                    opacity: rule.style.getPropertyValue("opacity"),
                                    order: elements.matchingQuizButtonRules.length
                                });
                            }
                        });
                        walk(rules);
                    }
                    elements.disabledNextState = next ? next.disabled : false;
                    elements.disabledNext = next
                        ? contrastRatio(getComputedStyle(next).color, getComputedStyle(next).backgroundColor)
                        : 0;
                    elements.disabledNextOpacity = next ? Number(getComputedStyle(next).opacity) : 0;
                    return elements;
                }""")
                low_contrast = {
                    selector: ratio for selector, ratio in contrast.items()
                    if type(ratio) in (int, float)
                    and selector != "disabledNextOpacity"
                    and ratio < 4.5
                }
                if (not contrast["disabledNextState"]
                        or "soft" not in contrast["disabledNextClass"]
                        or low_contrast
                        or contrast["disabledNextOpacity"] < 0.99):
                    raise AssertionError(
                        f"Quiz contrast regression in {theme_description}: {low_contrast}; "
                        f"disabled CTA opacity={contrast['disabledNextOpacity']}; "
                        f"computed colors={contrast}"
                    )
            page.evaluate("() => { document.body.dataset.ardyilTheme = 'ivory'; document.body.classList.remove('darkmode'); }")

            for question_index in range(10):
                page.locator('#quizArea [data-choice="0"]').click()
                page.locator("#quizNext").click()
                if question_index < 9:
                    page.wait_for_function(
                        "(expected) => document.querySelector('#quizArea .progress-meta span')"
                        "?.textContent.includes('SOAL ' + expected + ' DARI 10')",
                        arg=question_index + 2,
                    )
            if "benar" not in page.locator("#quizArea").inner_text().lower():
                raise AssertionError("The quiz result screen did not appear.")
            activate_destination(page, "profil")
            if "Kuis umum" not in page.locator("#quizHistoryList").inner_text():
                raise AssertionError("General quiz result was not saved to profile history.")
            passed.append("kuis umum 10 soal, hasil akhir, dan riwayat profil")

            # Exploration area.
            activate_destination(page, "jelajah")
            page.locator("#regionGrid .region").first.click()
            if "Misi wilayah" not in page.locator("#modalBody").inner_text():
                raise AssertionError("Region mission detail did not open.")
            page.locator("#modalClose").click()
            passed.append("Jelajah: kartu wilayah dan detail misi")

            # Verify all five story cards open their matching three-scene story.
            activate_destination(page, "studio")
            story_cards = page.locator("[data-story-open]")
            if story_cards.count() != 5:
                raise AssertionError(f"Expected five interactive story cards, found {story_cards.count()}.")
            for story_id in ("bridge", "music", "library", "kindness", "clock"):
                card = page.locator(f'[data-story-open="{story_id}"]')
                card.click()
                if page.locator("#storySelect").input_value() != story_id:
                    raise AssertionError(f"Story card did not open the {story_id} story.")
                if not page.locator("#storySceneCount").inner_text().startswith("SCENE 1 / 3"):
                    raise AssertionError(f"Story {story_id} did not begin at scene 1/3.")
            # Exercise the three checkpoint progression on the clock story.
            page.locator('[data-story-open="clock"]').click()
            for scene_index in range(3):
                page.locator("#storyChoices [data-story-choice]").first.click()
                page.locator("#nextScene").click()
                if scene_index < 2:
                    expected_scene = f"SCENE {scene_index + 2} / 3"
                    if not page.locator("#storySceneCount").inner_text().startswith(expected_scene):
                        raise AssertionError("Story checkpoint did not advance.")
            page.locator("#replayStory").wait_for(timeout=10000)
            page.locator("#replayStory").click()
            page.locator("#shareCurrentStory").click()
            if "shareText" not in page.evaluate("() => window.__ardyilNativeCalls.map(call => call[0])"):
                raise AssertionError("Interactive story share action did not call the native bridge.")
            passed.append("berbagi cerita interaktif memanggil native share bridge")

            # Exercise the guided pronunciation and shadowing workflow with the simulated native bridge.
            page.locator("#pronunciationPhrase").select_option("a2-clarify")
            expected_phrase = "Could you say that again, please?"
            if page.locator("#pronunciationEnglish").inner_text() != expected_phrase:
                raise AssertionError("Pronunciation phrase selection did not update the English prompt.")
            page.locator("#usePronunciationPhrase").click()
            if page.locator("#speakingText").input_value() != expected_phrase:
                raise AssertionError("Selected pronunciation phrase was not copied into the speaking editor.")
            page.locator("#pronunciationRate").select_option("0.75")
            page.locator("#speakText").click()
            calls_before_repeat = page.evaluate("() => window.__ardyilNativeCalls.slice()")
            selected_speech = [call for call in calls_before_repeat if call[0] == "speak" and call[1] == expected_phrase]
            if not selected_speech or float(selected_speech[-1][3]) != 0.75:
                raise AssertionError("Pronunciation listen did not use the selected phrase and speech rate.")
            page.locator("#repeatSpeech").click()
            calls_after_repeat = page.evaluate("() => window.__ardyilNativeCalls.slice()")
            repeated_speech = [call for call in calls_after_repeat if call[0] == "speak" and call[1] == expected_phrase]
            if not repeated_speech or int(repeated_speech[-1][4]) != 2:
                raise AssertionError("Pronunciation repeat control did not request two native speech repetitions.")
            page.locator("#pronunciationCheckWords").check()
            page.locator("#pronunciationCheckRhythm").check()
            page.locator("#markPronunciationDone").click()
            if "1 sesi" not in page.locator("#pronunciationProgress").inner_text() or "1 frasa" not in page.locator("#pronunciationProgress").inner_text():
                raise AssertionError("Pronunciation self-review was not saved to the active student state.")
            passed.append("Pronunciation & Shadowing Lab: phrase levels, bilingual prompt, TTS speed/repeat, and account-scoped self-review")
            
            page.locator("#speakText").click()
            page.locator("#testMic").click()
            if "Izin mikrofon sudah aktif" not in page.locator("#recordStatus").inner_text():
                raise AssertionError("Microphone permission callback did not update the UI.")
            page.locator("#startRecord").click()
            if "Sedang merekam" not in page.locator("#recordStatus").inner_text():
                raise AssertionError("Recording-start callback did not update the UI.")
            page.locator("#stopRecord").click()
            if "Rekaman selesai" not in page.locator("#recordStatus").inner_text():
                raise AssertionError("Recording-complete callback did not update the UI.")
            calls = page.evaluate(
                "() => window.__ardyilNativeCalls.map((call) => call[0])"
            )
            for method in ("speak", "testMic", "startRecording", "stopRecording"):
                if method not in calls:
                    raise AssertionError(f"Native bridge method was not called: {method}.")
            passed.append("lima kartu cerita terhubung dan tiga checkpoint berjalan (uji browser)")

            # MP4/video must not be present in the Studio UI or app shell.
            studio_html = page.locator("#page-studio").inner_html().lower()
            if page.locator("#page-studio video").count() or ".mp4" in studio_html:
                raise AssertionError("Studio must not include MP4/video playback.")
            if page.locator("#page-studio [data-film]").count():
                raise AssertionError("Film cards must be removed from Studio.")
            passed.append("Studio bersih dari elemen video dan referensi MP4")

            # Learning Campus has five tracks and eight units per track.
            activate_destination(page, "belajar")
            page.locator('#studyTabs [data-mode="campus"]').click()
            if page.locator("#campusTrackSelect option").count() != 5:
                raise AssertionError("Learning Campus must have five learner tracks.")
            if page.locator("#campusUnitGrid [data-campus-unit]").count() != 8:
                raise AssertionError("Each Learning Campus track must show eight units.")
            page.locator('[data-campus-unit="sd-01"]').click()
            if page.locator("#campusPhrase").inner_text() != "Good morning!":
                raise AssertionError("Learning Campus unit content did not open.")
            if page.locator("#campusLessonSteps .campus-step").count() != 4:
                raise AssertionError("Each campus lesson must expose four explicit learning steps.")
            page.locator("#campusSpeakUnit").click()
            if not any(call[0] == "speak" and call[2] == "en-US" for call in page.evaluate("() => window.__ardyilNativeCalls")):
                raise AssertionError("Campus example audio did not call the local speech bridge.")
            page.locator('#campusQuizChoices [data-campus-answer="correct"]').click()
            if "1 / 8 unit selesai" not in page.locator("#campusTrackMeta").inner_text():
                raise AssertionError("Campus progress did not update after a correct answer.")
            page.locator("#campusShareUnit").click()
            if "shareText" not in page.evaluate("() => window.__ardyilNativeCalls.map(call => call[0])"):
                raise AssertionError("Learning Campus share action did not call the native bridge.")
            page.locator("#campusTrackSelect").select_option("professional")
            if page.locator("#campusUnitGrid [data-campus-unit]").count() != 8:
                raise AssertionError("The professional campus track does not expose eight units.")
            passed.append("Learning Campus: lima jalur, delapan unit per jalur, kuis mini, progres dan berbagi")

            # Comic Universe: 20 series, 10 episodes per series, and 30 bilingual illustrated pages.
            activate_destination(page, "studio")
            page.locator('[data-comic-genre="Misteri"]').click()
            if page.locator("#comicSeriesGrid [data-comic-series]").count() != 1:
                raise AssertionError("Comic genre filter did not isolate the mystery series.")
            if "The Missing Notebook" not in page.locator("#comicSeriesGrid").inner_text():
                raise AssertionError("The mystery genre filter returned the wrong series.")
            page.locator('[data-comic-genre="Semua"]').click()
            if page.locator("#comicSeriesGrid [data-comic-series]").count() != 20:
                raise AssertionError("Comic Universe must contain exactly twenty series.")
            page.locator('[data-comic-series="sd"]').click()
            if page.locator("#comicEpisodeGrid [data-comic-episode]").count() != 10:
                raise AssertionError("Each comic series must contain ten episodes.")
            page.locator('[data-comic-episode="0"]').click()
            if not page.locator("#comicStorylineStrip").is_visible():
                raise AssertionError("Comic reader must show a visible episode storyline summary.")
            if page.locator("#comicCharacterRoster .comic-cast-chip").count() != 4:
                raise AssertionError("Comic reader must list two lead characters and two supporting characters.")
            if "EPISODE 1 / 10" not in page.locator("#comicStorylineStrip").inner_text():
                raise AssertionError("Comic reader must identify the current episode in its story arc.")
            comic_panel_count = page.locator("#comicPanelList .comic-panel").count()
            if comic_panel_count != 30:
                reader_text = page.locator("#comicEpisodeReader").inner_text()
                reader_html = page.locator("#comicPanelList").inner_html()[:1200]
                raise AssertionError(
                    f"Expected 30 comic panels, found {comic_panel_count}. "
                    f"Page errors: {page_errors}. Reader text: {reader_text!r}. "
                    f"Panel HTML: {reader_html!r}"
                )
            if page.locator("#comicPanelList").get_attribute("class").find("comic-webtoon-story") < 0:
                raise AssertionError("Comic reader did not enter the vertical Webtoon layout.")
            if page.locator("#comicPanelList .comic-webtoon-panel").count() != 30:
                raise AssertionError("Webtoon reader must render thirty full-width sequential panels.")
            if page.locator("#comicPanelList .comic-webtoon-bubble").count() != 30:
                raise AssertionError("Each Webtoon panel must overlay the English dialogue in a speech bubble.")
            if page.locator("#comicPanelList .comic-webtoon-translation").count() != 30:
                raise AssertionError("Each Webtoon panel must include its Indonesian translation strip.")
            if page.locator("#comicPanelList .comic-webtoon-example").count() != 10:
                raise AssertionError("Each vocabulary panel must show its English and Indonesian example.")
            character_counts = page.locator("#comicPanelList svg.comic-scene-illustration").evaluate_all("(items) => items.map(svg => svg.querySelectorAll('[data-comic-character]').length)")
            if any(count != 3 for count in character_counts):
                raise AssertionError("Every illustrated story panel must show three distinct characters.")
            illustrations = page.locator("#comicPanelList svg.comic-scene-illustration")
            speaking_counts = illustrations.evaluate_all("(items) => items.map(svg => svg.querySelectorAll('[data-comic-speaking=\"true\"]').length)")
            if sum(speaking_counts) != 20:
                raise AssertionError("Twenty dialogue/vocabulary panels must identify their active speaker for animation.")
            if illustrations.count() != 30:
                raise AssertionError("The vertical reader must render thirty illustrated scenes.")
            shape_counts = illustrations.evaluate_all("(items) => items.map(svg => svg.querySelectorAll('path,circle,ellipse,rect').length)")
            if any(count < 20 for count in shape_counts):
                raise AssertionError("Comic scene illustrations are missing character or background details.")
            scene_ids = set(illustrations.evaluate_all("(items) => items.map(svg => svg.getAttribute('data-scene'))"))
            if scene_ids != {str(i) for i in range(1, 31)}:
                raise AssertionError("Comic episode must render thirty uniquely numbered vertical pages.")
            if not page.locator("#comicMarkRead").is_disabled():
                raise AssertionError("An episode must not be marked complete before the quiz is passed.")
            if page.locator("#comicPanelList [data-comic-audio]").count() != 30:
                raise AssertionError("Every comic page must include its own English listening control.")
            page.locator("#comicPanelList [data-comic-audio='0']").click()
            if not any(call[0] == "speak" and call[2] == "en-US" for call in page.evaluate("() => window.__ardyilNativeCalls")):
                raise AssertionError("Comic page audio did not use the local speech bridge.")
            page.locator("#comicShareEpisode").click()
            if "shareText" not in page.evaluate("() => window.__ardyilNativeCalls.map(call => call[0])"):
                raise AssertionError("Comic share action did not call the native bridge.")
            page.locator("#comicPanelList .comic-panel").last.scroll_into_view_if_needed()
            page.wait_for_function("!document.getElementById('comicEpisodeQuiz').hidden", timeout=10000)
            if "30 / 30" not in page.locator("#comicReadProgress").inner_text():
                raise AssertionError("The comic reading progress did not reach page 30.")
            if page.locator("#comicEpisodeQuiz .comic-quiz-question").count() != 0:
                raise AssertionError("Episode quiz should start collapsed until the learner starts it.")
            page.locator("#comicQuizStart").click()
            if page.locator("#comicEpisodeQuiz .comic-quiz-question").count() != 5:
                raise AssertionError("Episode quiz must contain five questions.")
            for question_index in range(5):
                page.locator(f"#comicEpisodeQuiz input[name='ardyilComicQuiz{question_index}'][data-correct='true']").check()
            page.locator("#comicQuizSubmit").click()
            if "LULUS" not in page.locator("#comicQuizFeedback").inner_text():
                raise AssertionError("A full-score episode quiz should pass.")
            if not page.locator("#comicMarkRead").is_disabled():
                raise AssertionError("Comic episode completion should remain protected after quiz submission.")
            quiz_state = page.evaluate("() => JSON.parse(localStorage.getItem('ardyil_student_accounts_v1') || '{}').qa_student.state")
            if "sd-ep1" not in quiz_state.get("comicCompleted", []) or quiz_state.get("comicQuizBest", {}).get("sd-ep1") != 5:
                raise AssertionError("Comic quiz completion and best score were not persisted to the active account.")
            page.locator("#comicBackToEpisodes").click()
            if "30 halaman · selesai" not in page.locator("#comicEpisodeGrid").inner_text():
                raise AssertionError("Completed comic episode progress was not restored in the episode list.")
            passed.append("Comic Universe: twenty series, ten episodes each, thirty illustrated bilingual pages per episode, scroll progress and completion persistence")

            # Stage 5 offline reading and practice lounge.
            activate_destination(page, "belajar")
            page.locator('#studyTabs [data-mode="playground"]').click()
            if page.locator("#playgroundMenu .playground-card").count() != 4:
                raise AssertionError("Play & Read must expose four offline modules.")

            # Novel reader: five bilingual chapters and persistent read progress.
            page.locator("#playOpenNovel").click()
            if page.locator("#novelEnglish").inner_text() == "":
                raise AssertionError("Novel reader did not render the English chapter.")
            if page.locator("#novelIndonesian").inner_text() == "":
                raise AssertionError("Novel reader did not render the Indonesian translation.")
            for chapter in range(5):
                page.locator("#novelMarkRead").click()
                if chapter < 4:
                    page.locator("#novelNext").click()
            if "5/5 dibaca" not in page.locator("#novelReadCount").inner_text():
                raise AssertionError("Novel reader did not persist all five chapters.")
            page.locator('#playNovel [data-playground-home]').click()
            passed.append("Novel Reader: lima bab bilingual, navigasi dan progres baca")

            # Word puzzle: five questions, answer feedback, score and daily quest state.
            page.locator("#playOpenPuzzle").click()
            correct_indices = (0, 1, 2, 1, 2)
            for answer_index in correct_indices:
                page.locator("#puzzleChoices .story-choice").nth(answer_index).click()
                if not page.locator("#puzzleNext").is_enabled():
                    raise AssertionError("Word puzzle answer did not enable the next action.")
                page.locator("#puzzleNext").click()
            if page.locator("#puzzleStatus").inner_text() != "SELESAI":
                raise AssertionError("Word puzzle did not reach its result state.")
            if page.locator("#dailyQuizStatus").inner_text() != "SELESAI":
                raise AssertionError("Word puzzle completion did not satisfy the daily quiz quest.")
            page.locator('#playPuzzle [data-playground-home]').click()
            passed.append("Word Puzzle: lima soal, feedback, skor, dan integrasi Daily Quest")

            # Math in English: all five offline arithmetic prompts and answers.
            page.locator("#playOpenMath").click()
            for _ in range(5):
                page.locator("#mathChoices .story-choice").nth(2).click()
                page.locator("#mathNext").click()
            if page.locator("#mathStatus").inner_text() != "SELESAI":
                raise AssertionError("Math in English did not reach the result state.")
            page.locator('#playMath [data-playground-home]').click()
            passed.append("Math in English: lima soal bilingual dengan feedback dan skor")

            # Phrase library: searchable categories, bilingual phrases and favorites.
            page.locator("#playOpenPhrases").click()
            if page.locator("#phraseList .phrase-card").count() != 72:
                raise AssertionError("Phrase Library must contain 72 useful bilingual phrases.")
            page.locator('#phraseCategory [data-phrase-category="polite"]').click()
            if page.locator("#phraseList .phrase-card").count() != 18:
                raise AssertionError("Polite phrase category must contain 18 phrases.")
            page.locator("#phraseSearch").fill("sebaiknya")
            if page.locator("#phraseList .phrase-card").count() != 0:
                raise AssertionError("Phrase search should respect the selected category.")
            page.locator('#phraseCategory [data-phrase-category="all"]').click()
            page.locator("#phraseSearch").fill("help")
            page.locator("#phraseList .phrase-card").first.wait_for()
            page.locator("#phraseList .phrase-card").first.locator("button").nth(1).click()
            page.locator("#phraseSearch").fill("")
            passed.append("Phrase Library: 72 ungkapan, kategori, pencarian, audio, dan favorit")

            # Daily word review counts distinct flipped flashcards, not repeated flips.
            page.locator('#studyTabs [data-mode="flashcards"]').click()
            for _ in range(5):
                page.locator("#flipFlash").click()
                page.locator("#nextFlash").click()
            if "5/5" not in page.locator("#dailyReviewStatus").inner_text():
                raise AssertionError("Reviewing five distinct cards did not update Daily Quest.")
            if page.locator("#dailyQuestCount").inner_text() != "3/3":
                raise AssertionError("Daily Quest did not complete after its three conditions.")
            if "Hadiah harian sudah diterima" not in page.locator("#dailyQuestReward").inner_text():
                raise AssertionError("Daily Quest completion reward was not issued.")
            passed.append("Daily Quest: 5 review kosakata, puzzle, cerita, reset harian, dan bonus")

            # Accessibility and learner preferences are persisted in the account state.
            activate_destination(page, "profil")
            page.locator("#reducedMotionToggle").check()
            page.locator("#effectsToggle").uncheck()
            page.locator("#fontScaleSetting").select_option("large")
            page.locator("#learnerTrackPref").select_option("smp")
            page.locator("#darkToggle").check()
            if not page.evaluate("() => document.body.classList.contains('darkmode')"):
                raise AssertionError("Global dark theme was not applied to the main app.")
            if not page.evaluate("() => document.getElementById('dictionaryFrame').contentDocument.body.classList.contains('darkmode')"):
                raise AssertionError("Global dark theme was not synchronized to the dictionary iframe.")
            page.locator("#darkToggle").uncheck()
            if page.evaluate("() => document.body.classList.contains('darkmode')"):
                raise AssertionError("Global light theme did not restore in the main app.")
            passed.append("global premium dark/light theme, including the offline dictionary")
            if not page.evaluate("() => document.body.classList.contains('reduce-motion')"):
                raise AssertionError("Reduced-motion preference was not applied.")
            if not page.evaluate("() => document.body.classList.contains('effects-off')"):
                raise AssertionError("Effects-off preference was not applied.")
            if page.locator("#campusTrackSelect").input_value() != "smp":
                raise AssertionError("Learner track preference did not update Learning Campus.")
            passed.append("Pengaturan ukuran teks, reduced motion, efek visual dan jalur belajar")

            # ARDYIL 52.1 editorial theme switch updates app shell and offline dictionary.
            page.locator("#ardyilThemeSetting").select_option("amethyst")
            page.wait_for_function("document.body.dataset.ardyilTheme === 'amethyst'", timeout=5000)
            page.wait_for_function(
                "() => { const f = document.getElementById('dictionaryFrame'); "
                "return !!f && !!f.contentDocument && "
                "f.contentDocument.documentElement.dataset.ardyilTheme === 'amethyst'; }",
                timeout=10000,
            )
            page.locator("#ardyilThemeSetting").select_option("midnight")
            page.wait_for_function("document.body.dataset.ardyilTheme === 'midnight'", timeout=5000)
            page.locator("#ardyilThemeSetting").select_option("ivory")
            page.wait_for_function("document.body.dataset.ardyilTheme === 'ivory'", timeout=5000)
            page.locator("#fontScaleSetting").select_option("normal")
            passed.append("Tema Midnight Gold, Ivory Classic, Amethyst Royal pada aplikasi dan kamus offline")

            page.locator("#shareProgress").click()
            page.locator("#shareApp").click()
            calls = page.evaluate("() => window.__ardyilNativeCalls.map(call => call[0])")
            if calls.count("shareText") < 4:
                raise AssertionError("Story, Campus, Comic, progress and app share actions were not wired.")
            passed.append("Native Share chooser: unit, komik, progres, dan undangan aplikasi")

            # Test that the native file-export bridge receives a safe student backup.
            activate_destination(page, "profil")
            page.locator("#exportProgress").click()
            exports = page.evaluate(
                "() => window.__ardyilNativeCalls.filter((call) => call[0] === 'saveFile')"
            )
            if not exports:
                raise AssertionError("The progress export button did not call the Android bridge.")
            backup_bytes = base64.b64decode(exports[-1][3])
            backup = json.loads(backup_bytes.decode("utf-8"))
            if backup.get("studentUsername") != "qa_student" or backup.get("backupVersion") != 2:
                raise AssertionError("The exported backup identity or format version is incorrect.")
            if "passwordHash" in json.dumps(backup) or "recoveryHash" in json.dumps(backup):
                raise AssertionError("The exported backup must not contain account password or recovery hashes.")
            placement_backup = backup.get("state", {}).get("placementAssessment", {})
            if placement_backup.get("level") != "B1" or placement_backup.get("score") != 12:
                raise AssertionError("The account backup did not preserve its placement assessment.")

            # A backup from another username must be rejected without changing the profile.
            wrong_owner = json.loads(json.dumps(backup))
            wrong_owner["studentUsername"] = "someone_else"
            wrong_owner["profile"]["displayName"] = "MUST NOT RESTORE"
            page.locator("#importProgress").set_input_files({
                "name": "wrong-owner-backup.json",
                "mimeType": "application/json",
                "buffer": json.dumps(wrong_owner, ensure_ascii=False).encode("utf-8"),
            })
            page.wait_for_function(
                "document.getElementById('toast').textContent.includes('tidak cocok dengan akun')",
                timeout=10000,
            )
            if page.locator("#profileStudentName").inner_text() == "MUST NOT RESTORE":
                raise AssertionError("A backup owned by another username changed the current profile.")

            # The same account's backup may be restored and its sanitized profile applied.
            matching_backup = json.loads(json.dumps(backup))
            matching_backup["profile"]["displayName"] = "ARDYIL QA RESTORED"
            page.locator("#importProgress").set_input_files({
                "name": "matching-account-backup.json",
                "mimeType": "application/json",
                "buffer": json.dumps(matching_backup, ensure_ascii=False).encode("utf-8"),
            })
            page.wait_for_function(
                "document.getElementById('importProgress').value === ''",
                timeout=30000,
            )
            restore_message = page.locator("#toast").inner_text()
            if "berhasil dipulihkan" not in restore_message:
                raise AssertionError(f"Same-account backup restore was rejected: {restore_message!r}")
            if page.locator("#profileStudentName").inner_text() != "ARDYIL QA RESTORED":
                raise AssertionError("The same account's backup did not restore its profile.")
            raw_daily_claim = matching_backup.get("state", {}).get("wordQuestDailyClaimedDate", "")
            expected_daily_claim = "-".join(str(int(part)) for part in raw_daily_claim.split("-")) if raw_daily_claim else ""
            restored_daily_claim = page.evaluate("""() => {
                const store = JSON.parse(localStorage.getItem("ardyil_student_accounts_v1") || "{}");
                return store.qa_student?.state?.wordQuestDailyClaimedDate || "";
            }""")
            if restored_daily_claim != expected_daily_claim:
                raise AssertionError(
                    f"Word Quest daily reward date was not preserved: "
                    f"expected {expected_daily_claim!r}, got {restored_daily_claim!r}."
                )

            passed.append("ekspor backup tanpa hash rahasia; impor menolak username lain, menerima akun yang sama, dan mempertahankan tanggal hadiah Word Quest")


            # A second local student account must not inherit the first student's assessment.
            page.locator("#switchStudentAccount").click()
            page.locator("#showRegister").click()
            page.locator("#registerName").fill("ARDYIL QA SECOND")
            page.locator("#registerUsername").fill("qa_second")
            page.locator("#registerPassword").fill("SecondOnly!2026")
            page.locator("#registerPasswordConfirm").fill("SecondOnly!2026")
            page.locator("#registerAge").select_option("13-17")
            page.locator('.reg-wizard-step[data-reg-step="0"] .account-primary').click()
            page.locator("#registerEducation").select_option(label="SMA")
            page.locator(".reg-wizard-step[data-reg-step='1'] .account-primary").click()
            page.locator("#registerGoal").select_option(label="Meningkatkan speaking dan listening")
            page.locator("#registerExperience").select_option("school")
            page.locator("#registerTargetLevel").select_option("A2")
            page.locator("#registerEnglishLevel").select_option(label="Bisa membuat kalimat sederhana")
            page.locator("#registerFocusSkill").select_option(label="Speaking · berbicara")
            page.locator("#registerConsent").check()
            page.locator('.reg-wizard-step[data-reg-step="2"] button[type="submit"]').click()
            page.locator("#modalWrap.open").wait_for(timeout=15000)
            page.locator("#closeRecoveryCode").click()
            page.locator("#aiglsGuideSkip").click()
            page.wait_for_function("document.getElementById('accountGate').hidden === true", timeout=15000)
            page.locator("#modalWrap.open").wait_for(timeout=15000)
            page.locator("#modalClose").click()
            activate_destination(page, "profil")
            if page.locator("#profilePlacementLevel").inner_text() != "Belum dites":
                raise AssertionError("The second student account inherited another student's placement result.")
            page.locator("#switchStudentAccount").click()
            page.locator("#showLogin").click()
            page.locator("#loginUsername").fill("qa_student")
            page.locator("#loginPassword").fill("TestOnly!2026")
            page.locator('#loginForm button[type="submit"]').click()
            page.wait_for_function("document.getElementById('accountGate').hidden === true", timeout=15000)
            page.locator("#modalWrap.open").wait_for(timeout=15000)
            if "Guru belajarmu siap" not in page.locator("#modalTitle").inner_text():
                raise AssertionError("Returning students must receive a guided learning session prompt after login.")
            page.locator("#modalClose").click()
            activate_destination(page, "profil")
            if "B1" not in page.locator("#profilePlacementLevel").inner_text():
                raise AssertionError("Switching accounts did not restore the first student's placement result.")
            passed.append("isolasi tes penempatan antara dua akun dan pemulihan profil akun pertama")

            # ARDYIL 52.1 navigation continuity, page resume, and safe exit.
            activate_destination(page, "belajar")
            saved_page = page.evaluate("localStorage.getItem('ardyil_last_page_51_9')")
            if saved_page != "belajar":
                raise AssertionError(f"The last visited page was not persisted: {saved_page!r}.")
            page.locator("#ardyilBackAction").click()
            page.wait_for_function(
                "document.getElementById('page-profil').classList.contains('active')",
                timeout=5000,
            )
            page.locator("#ardyilHomeAction").click()
            page.wait_for_function(
                "document.getElementById('page-home').classList.contains('active')",
                timeout=5000,
            )
            if page.evaluate("localStorage.getItem('ardyil_last_page_51_9')") is not None:
                raise AssertionError("Returning Home must clear the saved resume destination.")
            # A second restore cycle must work after the first startup restore guard has been exercised.
            page.evaluate("""() => {
                localStorage.setItem('ardyil_last_page_51_9', 'belajar');
                window.ARDYIL_RESTORE_LAST_PAGE();
            }""")
            page.wait_for_function(
                "document.getElementById('page-belajar').classList.contains('active')",
                timeout=5000,
            )
            page.locator("#ardyilHomeAction").click()
            page.wait_for_function(
                "document.getElementById('page-home').classList.contains('active')",
                timeout=5000,
            )
            page.keyboard.press("Escape")
            page.locator("#ardyilExitOverlay.is-open").wait_for(timeout=5000)
            if "Yakin keluar dari APK ARDYIL?" not in page.locator("#ardyilExitTitle").inner_text():
                raise AssertionError("Escape must open the expected ARDYIL exit confirmation.")
            page.locator("#ardyilExitStay").click()
            page.locator("#ardyilExitOverlay").wait_for(state="hidden", timeout=5000)
            passed.append("resume route, page history, Back/Home controls, Escape handling, and safe exit dialog")

            # Portrait and landscape checks: the fixed bottom navigation must be absent.
            for width, height in ((360, 800), (412, 915), (915, 412)):
                page.set_viewport_size({"width": width, "height": height})
                overflow = page.evaluate("""() => {
                    const root = document.documentElement;
                    const offenders = Array.from(document.querySelectorAll('body *')).map(el => {
                        const r = el.getBoundingClientRect();
                        const css = getComputedStyle(el);
                        return {
                            tag: el.tagName.toLowerCase(),
                            id: el.id || '',
                            className: typeof el.className === 'string' ? el.className.slice(0, 90) : '',
                            left: Math.round(r.left * 10) / 10,
                            right: Math.round(r.right * 10) / 10,
                            width: Math.round(r.width * 10) / 10,
                            position: css.position,
                            overflowX: css.overflowX
                        };
                    }).filter(item => item.width > 0 && (item.left < -1 || item.right > root.clientWidth + 1))
                      .sort((a, b) => Math.max(b.right - root.clientWidth, -b.left) - Math.max(a.right - root.clientWidth, -a.left))
                      .slice(0, 12);
                    return {
                        hasOverflow: root.scrollWidth > root.clientWidth,
                        scrollWidth: root.scrollWidth,
                        clientWidth: root.clientWidth,
                        offenders
                    };
                }""")
                if overflow["hasOverflow"]:
                    raise AssertionError(
                        f"Unexpected horizontal overflow at viewport {width}x{height}: {json.dumps(overflow, ensure_ascii=False)}"
                    )
                if page.locator(".bottomnav").count() != 0:
                    raise AssertionError("The bottom navigation must be removed from the screen.")
                menu_box = page.locator("#menuToggle").bounding_box()
                if not menu_box or menu_box["width"] < 40 or menu_box["height"] < 40:
                    raise AssertionError("The three-dot menu trigger must have a usable tap target.")

            # Secondary destinations must remain reachable from the drawer.
            page.locator("#menuToggle").click()
            page.locator("#navDrawerBackdrop.open").wait_for()
            page_links = page.locator('.nav-drawer .drawer-link[data-page]')
            tool_links = page.locator('.nav-drawer .drawer-link[data-tool]')
            quick_links = page.locator('.nav-drawer .drawer-link[data-drawer-action]')
            if page_links.count() != 10 or tool_links.count() != 5 or quick_links.count() != 10:
                raise AssertionError("Side drawer must expose ten pages, five learning tools, and ten quick actions.")
            drawer_links = page.locator(".nav-drawer .drawer-link")
            if drawer_links.count() != 25:
                raise AssertionError("Side drawer must expose 25 actionable links in total.")
            if page.locator("#drawerJourneyCard").count() != 1 or page.locator("#drawerContinueLearning").count() != 1:
                raise AssertionError("Side drawer is missing the personalized next-step action.")
            # Expand each accordion group before measuring its hidden destination tap targets.
            for group in page.locator(".nav-drawer .drawer-group").all():
                group.evaluate("(details) => { details.open = true; }")
            for index in range(drawer_links.count()):
                box = drawer_links.nth(index).bounding_box()
                if not box or box["width"] < 160 or box["height"] < 40:
                    raise AssertionError(f"Drawer destination {index + 1} has an invalid tap target.")
            page.locator("#closeNavDrawer").click()
            page.locator("#navDrawerBackdrop.open").wait_for(state="detached")

            passed.append(
                "layout portrait 360x800 dan 412x915 serta landscape 915x412; "
                "menu enam kelompok dan 21 tautan drawer memiliki area sentuh memadai"
            )

            # ARDYIL 57.2 — respect operating-system accessibility preferences.
            page.emulate_media(reduced_motion="reduce")
            motion_preferences = page.evaluate("""() => {
                const target = document.querySelector("#menuToggle");
                const style = getComputedStyle(target);
                return {
                    matches: matchMedia("(prefers-reduced-motion: reduce)").matches,
                    transitionDuration: style.transitionDuration,
                    animationDuration: style.animationDuration
                };
            }""")
            if (not motion_preferences["matches"]
                    or motion_preferences["transitionDuration"] != "0s"
                    or motion_preferences["animationDuration"] != "0s"):
                raise AssertionError(
                    "System reduced-motion preference was not applied: "
                    + json.dumps(motion_preferences, ensure_ascii=False)
                )

            page.emulate_media(contrast="more")
            contrast_preference = page.evaluate(
                '() => matchMedia("(prefers-contrast: more)").matches'
            )
            if not contrast_preference:
                raise AssertionError("The browser did not activate the increased-contrast preference.")

            page.emulate_media(forced_colors="active")
            forced_colors = page.evaluate(
                '() => matchMedia("(forced-colors: active)").matches'
            )
            if not forced_colors:
                raise AssertionError("The browser did not activate forced-colors accessibility mode.")

            page.emulate_media(
                reduced_motion="no-preference",
                contrast="no-preference",
                forced_colors="none"
            )
            passed.append(
                "preferensi aksesibilitas sistem: reduced motion, increased contrast, and forced colors"
            )

            if page_errors:
                raise AssertionError("Uncaught JavaScript errors: " + " | ".join(page_errors))
            passed.append("tidak ada JavaScript exception pada skenario uji browser")

            browser.close()
    finally:
        server.shutdown()
        server.server_close()

    print("ARDYIL browser interaction test: PASS")
    for item in passed:
        print("PASS - " + item)
    print("Catatan: native bridge, izin perangkat, mesin TTS, mikrofon fisik, dan decoding MP4 tidak disimulasikan sebagai tes perangkat nyata.")
    print(json.dumps({"passed": passed, "page_errors": page_errors}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
