#!/usr/bin/env python3
"""Browser regression tests for the ARDYIL 125.0 dashboard cockpit."""
from __future__ import annotations

import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, _format: str, *args: object) -> None:
        pass


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: test-ardyil-125-ui.py <android-assets-directory>", file=sys.stderr)
        return 2

    assets = Path(sys.argv[1]).resolve()
    if not (assets / "index.html").is_file():
        raise SystemExit("Packaged ARDYIL index.html is missing.")

    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(assets), **kwargs)
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    errors: list[str] = []

    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": 360, "height": 800})
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.add_init_script(
                """
                window.__ARDYIL_DISABLE_INTRO_AUTOPLAY__ = true;
                window.__ARDYIL_DISABLE_UI_SOUNDS__ = true;
                localStorage.setItem("ardyil_cinematic_intro_seen_v1", "1");
                localStorage.setItem("ardyil_cinematic_intro_seen_v2", "1");
                localStorage.setItem("ardyil_cinematic_intro_seen_v3", "1");
                localStorage.setItem("ardyil_intro_rotation_v1", "4");
                window.ArdyilNative = new Proxy({}, {
                  get: function (_target, property) {
                    if (property === "getDevicePermissionStatus") {
                      return function () {
                        if (typeof window.ardyilDevicePermissionStatusResult === "function") {
                          window.ardyilDevicePermissionStatusResult(
                            JSON.stringify({microphone:true,camera:false,notifications:true,location:false})
                          );
                        }
                      };
                    }
                    return function () {};
                  }
                });
                HTMLMediaElement.prototype.play = function () { return Promise.resolve(); };
                HTMLMediaElement.prototype.pause = function () {};
                """
            )

            url = f"http://127.0.0.1:{server.server_port}/index.html"
            page.goto(url, wait_until="domcontentloaded")
            page.locator("#ardyil125LearningCockpit").wait_for(timeout=15000)

            page.evaluate(
                """() => {
                  document.querySelectorAll(".page").forEach((node) => node.classList.remove("active"));
                  document.getElementById("page-dashboard").classList.add("active");
                }"""
            )
            page.locator("#v125Focus").select_option("listening")
            page.locator("#v125Goal").select_option("7")
            stored = page.evaluate(
                """() => JSON.parse(localStorage.getItem("ardyil_v125_study_plan_v1") || "{}")"""
            )
            if stored.get("focus") != "listening" or stored.get("goal") != 7:
                raise AssertionError("Focus and weekly goal must persist locally.")

            page.locator("#v125RecordSession").click()
            if page.locator("#v125Sessions").inner_text().strip() != "1":
                raise AssertionError("A manually recorded session must update the weekly count.")

            page.reload(wait_until="domcontentloaded")
            page.locator("#ardyil125LearningCockpit").wait_for(timeout=15000)
            if page.locator("#v125FocusCaption").inner_text().strip() != "Mendengarkan":
                raise AssertionError("Selected focus must survive a reload.")
            if page.locator("#v125Sessions").inner_text().strip() != "1":
                raise AssertionError("Session history must survive a reload.")

            page.emulate_media(reduced_motion="reduce")
            reduced_motion = page.evaluate(
                """() => matchMedia("(prefers-reduced-motion: reduce)").matches"""
            )
            if not reduced_motion:
                raise AssertionError("Reduced-motion browser preference was not applied.")

            page.locator('[data-v125-route="map"]').click()
            page.wait_for_function(
                "() => document.getElementById('page-map')?.classList.contains('active')",
                timeout=7000,
            )
            if errors:
                raise AssertionError("Browser JavaScript errors: " + " | ".join(errors))

            print("ARDYIL 125.0 browser tests: planner, focus, weekly goal, local persistence, reduced motion and quick navigation: PASS.")
            browser.close()
    finally:
        server.shutdown()
        thread.join(timeout=2)
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
