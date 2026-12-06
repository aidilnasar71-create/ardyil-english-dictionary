#!/usr/bin/env python3
"""Browser smoke tests for ARDYIL 120.0 offline learning tools."""
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, _format, *args):
        pass

def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: test-ardyil-120-learning-studio.py <android-assets-directory>")
    asset_dir = Path(sys.argv[1]).resolve()
    index = asset_dir / "index.html"
    if not index.is_file():
        raise SystemExit("Packaged ARDYIL index.html is missing.")
    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(asset_dir), **kwargs)
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    errors = []
    passed = []
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": 390, "height": 844})
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.add_init_script("""
              window.__ARDYIL_DISABLE_INTRO_AUTOPLAY__ = true;
              window.__ARDYIL_DISABLE_UI_SOUNDS__ = true;
              localStorage.setItem("ardyil_cinematic_intro_seen_v1", "1");
              localStorage.setItem("ardyil_cinematic_intro_seen_v2", "1");
              localStorage.setItem("ardyil_cinematic_intro_seen_v3", "1");
            """)
            page.goto("http://127.0.0.1:%d/index.html" % server.server_port, wait_until="domcontentloaded")
            # The Learning Studio is intentionally inside the Fitur Belajar page.
            # Navigate through the same drawer controls a student uses; do not
            # unhide the page in test code or bypass the app's routing behavior.
            page.locator("#menuToggle").click()
            page.locator("#navDrawerBackdrop.open").wait_for()
            destination = page.locator('.drawer-link[data-page="fitur"]')
            destination.locator(
                "xpath=ancestor::details[contains(@class, 'drawer-group')]"
            ).evaluate("(group) => { group.open = true; }")
            destination.click()
            page.wait_for_function(
                "document.getElementById('page-fitur').classList.contains('active')"
            )
            page.wait_for_selector("#ardyil120LearningStudio", state="visible")
            page.wait_for_function("typeof window.ardyil120LearningSnapshot === 'function'")

            page.evaluate("""() => {
              document.getElementById('ardyil120OpenGrammar').dispatchEvent(new MouseEvent('click',{bubbles:true}));
              document.getElementById('ardyil120StartGrammar').dispatchEvent(new MouseEvent('click',{bubbles:true}));
            }""")
            page.wait_for_function("document.querySelectorAll('#ardyil120Choices [data-120-option]').length === 4")
            answer = page.evaluate("""() => {
              const root=document.getElementById('ardyil120Choices');
              const index=Number(root.dataset.answerIndex);
              root.querySelector('[data-120-option="'+index+'"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));
              return document.getElementById('ardyil120GrammarFeedback').textContent;
            }""")
            snapshot = page.evaluate("window.ardyil120LearningSnapshot()")
            if snapshot["grammar"]["attempts"] != 1 or snapshot["grammar"]["correct"] != 1:
                raise AssertionError("Grammar Sprint did not record a correct answer: %r" % snapshot)
            if "Benar." not in answer:
                raise AssertionError("Grammar Sprint feedback was not displayed.")
            passed.append("Grammar Sprint loads a question, checks the selected answer, explains it, and records per-account progress")

            page.evaluate("""() => {
              document.getElementById('ardyil120OpenBuilder').dispatchEvent(new MouseEvent('click',{bubbles:true}));
              const tokens=document.querySelectorAll('#ardyil120BuilderTokens [data-120-token]');
              if(tokens.length<5)throw new Error('Sentence Builder tokens are missing');
              tokens[0].dispatchEvent(new MouseEvent('click',{bubbles:true}));
            }""")
            snapshot = page.evaluate("window.ardyil120LearningSnapshot()")
            selection = page.locator("#ardyil120BuilderSelection").evaluate("(node) => node.textContent")
            if not selection or selection == "Kata pilihanmu akan muncul di sini.":
                raise AssertionError("Sentence Builder did not accept a selected word.")
            passed.append("Sentence Builder renders a scrambled word bank and accepts interactive word selection")

            page.evaluate("""() => {
              document.getElementById('ardyil120OpenPlanner').dispatchEvent(new MouseEvent('click',{bubbles:true}));
              const task=document.querySelector('#ardyil120TaskList [data-120-task]');
              if(!task)throw new Error('Weekly Planner tasks are missing');
              task.dispatchEvent(new MouseEvent('click',{bubbles:true}));
            }""")
            snapshot = page.evaluate("window.ardyil120LearningSnapshot()")
            if snapshot["planner"]["done"] != 1:
                raise AssertionError("Weekly Planner did not save a completed task: %r" % snapshot)
            passed.append("Weekly Planner renders the week and stores selected daily tasks")

            if errors:
                raise AssertionError("Browser JavaScript errors: " + " | ".join(errors))
            print("ARDYIL 120.0 learning-studio browser tests PASS:")
            for item in passed:
                print(" - " + item)
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
