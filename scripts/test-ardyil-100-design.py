#!/usr/bin/env python3
"""Browser regression checks for the ARDYIL 100.0 design layer."""
from __future__ import annotations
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
        raise SystemExit("Usage: test-ardyil-100-design.py <android-assets-directory>")
    asset_dir = Path(sys.argv[1]).resolve()
    index = asset_dir / "index.html"
    if not index.is_file():
        raise SystemExit(f"Packaged HTML is missing: {index}")
    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(asset_dir), **kwargs)
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    errors: list[str] = []
    passed: list[str] = []
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            context = browser.new_context(viewport={"width": 360, "height": 800})
            page = context.new_page()
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.add_init_script("""
              window.__ARDYIL_DISABLE_INTRO_AUTOPLAY__ = true;
              window.__ARDYIL_DISABLE_UI_SOUNDS__ = true;
              localStorage.setItem("ardyil_cinematic_intro_seen_v1", "1");
              localStorage.setItem("ardyil_cinematic_intro_seen_v2", "1");
              localStorage.setItem("ardyil_cinematic_intro_seen_v3", "1");
            """)
            page.goto(f"http://127.0.0.1:{server.server_port}/index.html", wait_until="domcontentloaded")
            page.wait_for_function("document.body && document.body.dataset.ardyilTheme")
            initial = page.evaluate("""() => ({
              styleCount: document.querySelectorAll('#ardyil-100-design-system').length,
              premiumStyleCount: document.querySelectorAll('#ardyil-100-premium-ui').length,
              theme: document.body.dataset.ardyilTheme,
              fontSize: getComputedStyle(document.body).fontSize,
              text: getComputedStyle(document.body).getPropertyValue('--ardyil100-text').trim(),
              surface: getComputedStyle(document.body).getPropertyValue('--ardyil100-surface').trim(),
              btn: document.querySelector('.btn'),
              nav: document.querySelector('#ardyilBottomNav .navbtn')
            })""")
            if initial["styleCount"] != 1:
                raise AssertionError(f"Expected one base ARDYIL 100.0 stylesheet, found {initial['styleCount']}.")
            if initial["premiumStyleCount"] != 1:
                raise AssertionError(f"Expected one ARDYIL 100.0 premium stylesheet, found {initial['premiumStyleCount']}.")
            if initial["fontSize"] != "15px":
                raise AssertionError(f"100.0 body type scale is not active: {initial['fontSize']}.")
            if not initial["text"] or not initial["surface"]:
                raise AssertionError("100.0 semantic text/surface tokens are not active.")
            if not initial["btn"] or not initial["nav"]:
                raise AssertionError("Required app button or bottom navigation was not rendered.")
            passed.append("100.0 design layer loads exactly once and activates its typography and semantic tokens")

            premium = page.evaluate("""() => {
              const launchGrid = document.querySelector('#page-home #home-quick-launch');
              const launches = launchGrid ? Array.from(launchGrid.querySelectorAll('button[data-ardyil-launch]')) : [];
              const visibleLaunches = launches.filter(node => getComputedStyle(node).display !== 'none');
              const dashboardLaunch = launches.find(node => node.dataset.ardyilLaunch === 'dashboard');
              const hero = document.querySelector('#page-home .home-v2');
              const panel = document.getElementById('ardyil100DeviceCenter');
              return {
                launchGrid: !!launchGrid,
                visibleLaunchCount: visibleLaunches.length,
                dashboardLaunchHidden: !!dashboardLaunch && getComputedStyle(dashboardLaunch).display === 'none',
                heroRadius: hero ? getComputedStyle(hero).borderRadius : '',
                panelCount: document.querySelectorAll('#ardyil100DeviceCenter').length,
                healthCardCount: panel ? panel.querySelectorAll('[data-health-card]').length : 0,
                healthButton: !!document.getElementById('ardyil100RunHealthCheck'),
                healthReport: !!document.getElementById('ardyil100HealthReport'),
                bottomNavigation: document.querySelectorAll('#ardyilBottomNav').length
              };
            }""")
            if not premium["launchGrid"] or premium["visibleLaunchCount"] != 4 or not premium["dashboardLaunchHidden"]:
                raise AssertionError(f"Premium home must show four primary feature launches and hide duplicate dashboard launch: {premium}.")
            if not premium["heroRadius"] or premium["panelCount"] != 1 or premium["healthCardCount"] != 5:
                raise AssertionError(f"Premium home hero or device health panel is incomplete: {premium}.")
            if not premium["healthButton"] or not premium["healthReport"] or premium["bottomNavigation"] != 1:
                raise AssertionError(f"Premium device controls or single bottom navigation are missing: {premium}.")
            page.evaluate("document.getElementById('ardyil100RunHealthCheck').click()")
            report = page.locator("#ardyil100HealthReport").inner_text()
            if "dari 5 komponen terdeteksi" not in report:
                raise AssertionError(f"Offline device health check did not complete: {report}.")
            passed.append("premium home has four core launches, one bottom navigation, and a working five-part offline device health check")

            theme_result = page.evaluate("""() => {
              const themes = ['ivory', 'midnight', 'amethyst'];
              const values = {};
              for (const theme of themes) {
                document.body.dataset.ardyilTheme = theme;
                document.documentElement.dataset.ardyilTheme = theme;
                const style = getComputedStyle(document.body);
                values[theme] = {
                  text: style.getPropertyValue('--ardyil100-text').trim(),
                  surface: style.getPropertyValue('--ardyil100-surface').trim(),
                  muted: style.getPropertyValue('--ardyil100-muted').trim(),
                  accent: style.getPropertyValue('--ardyil100-accent').trim(),
                  buttonMin: getComputedStyle(document.querySelector('.btn')).minHeight,
                  buttonRadius: getComputedStyle(document.querySelector('.btn')).borderRadius,
                  buttonBackground: getComputedStyle(document.querySelector('.btn.primary')).backgroundImage
                };
              }
              return values;
            }""")
            if any(not all(theme_result[t][k] for k in ("text", "surface", "muted", "accent")) for t in theme_result):
                raise AssertionError(f"A premium theme has incomplete design tokens: {theme_result}.")
            if len({theme_result[t]["surface"] for t in theme_result}) != 3:
                raise AssertionError("Ivory, Midnight, and Amethyst do not resolve to three distinct surfaces.")
            for theme, values in theme_result.items():
                if float(values["buttonMin"].replace("px", "")) < 44:
                    raise AssertionError(f"{theme} primary controls are smaller than the 44px touch-target baseline.")
                if values["buttonRadius"] == "0px":
                    raise AssertionError(f"{theme} controls have no rounded geometry.")
                if values["buttonBackground"] == "none":
                    raise AssertionError(f"{theme} primary button gradient is missing.")
            passed.append("Ivory, Midnight, and Amethyst each resolve distinct colors and premium control styling")

            # Account-gate overlays may hide the menu before a QA account is created.
            # Trigger the real existing settings handlers directly; the full app suite tests
            # visible interaction after registration/login.
            for theme in ("ivory", "midnight", "amethyst"):
                changed = page.evaluate("""(value) => {
                  const selector = document.getElementById("ardyilThemeSetting");
                  if (!selector) return false;
                  selector.value = value;
                  selector.dispatchEvent(new Event("change", { bubbles: true }));
                  return document.body.dataset.ardyilTheme === value;
                }""", theme)
                if not changed:
                    raise AssertionError(f"Existing theme handler did not apply {theme}.")
            page.evaluate("""() => {
              const selector = document.getElementById("fontScaleSetting");
              if (!selector) throw new Error("Font scale selector is missing.");
              selector.value = "xlarge";
              selector.dispatchEvent(new Event("change", { bubbles: true }));
            }""")
            zoom = page.evaluate("document.body.style.zoom")
            if zoom != "1.13":
                raise AssertionError(f"Existing extra-large text preference stopped applying: zoom={zoom}.")
            page.evaluate("""() => {
              const selector = document.getElementById("fontScaleSetting");
              selector.value = "normal";
              selector.dispatchEvent(new Event("change", { bubbles: true }));
            }""")
            passed.append("existing theme and four-level font-size preferences remain interactive")

            page.emulate_media(reduced_motion="reduce")
            reduced = page.evaluate("""() => {
              const target = document.querySelector('.btn');
              return {
                matches: matchMedia('(prefers-reduced-motion: reduce)').matches,
                transition: getComputedStyle(target).transitionDuration,
                animation: getComputedStyle(target).animationDuration
              };
            }""")
            if not reduced["matches"]:
                raise AssertionError("Reduced-motion preference did not reach the app.")
            def seconds(value: str) -> float:
                value = value.strip().split(",")[0]
                return float(value[:-2]) / 1000 if value.endswith("ms") else float(value[:-1])
            if seconds(reduced["transition"]) > 0.001 or seconds(reduced["animation"]) > 0.001:
                raise AssertionError(f"100.0 motion reduction did not suppress control motion: {reduced}.")
            passed.append("OS reduced-motion preference suppresses 100.0 control transitions and animations")

            page.emulate_media(forced_colors="active")
            forced = page.evaluate("""() => ({
              enabled: matchMedia('(forced-colors: active)').matches,
              focusRule: getComputedStyle(document.querySelector('.btn')).forcedColorAdjust
            })""")
            if not forced["enabled"] or forced["focusRule"] not in ("auto", ""):
                raise AssertionError(f"Forced-colors mode did not preserve system control adaptation: {forced}.")
            passed.append("forced-colors mode retains operating-system color adaptation")

            page.set_viewport_size({"width": 360, "height": 800})
            narrow = page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
            page.set_viewport_size({"width": 412, "height": 915})
            standard = page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
            if not narrow or not standard:
                raise AssertionError("100.0 design layer introduces horizontal page overflow on a phone viewport.")
            passed.append("compact and standard phone viewports remain free from horizontal page overflow")

            if errors:
                raise AssertionError("JavaScript exceptions occurred: " + " | ".join(errors[:5]))
            print("ARDYIL 100.0 browser design checks PASS:")
            for item in passed:
                print(" - " + item)
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
