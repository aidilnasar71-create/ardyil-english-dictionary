#!/usr/bin/env python3
"""Apply ARDYIL 100.0 shared visual tokens after the preserved 57.x layer."""
from pathlib import Path
import re
import sys

STYLE = r"""
<style id="ardyil-100-design-system">
/* ARDYIL 100.0 — unified visual tokens and component rhythm */
:root {
  --ardyil100-radius-card: 22px;
  --ardyil100-radius-control: 15px;
  --ardyil100-space-unit: 4px;
  --ardyil100-body-size: 15px;
  --ardyil100-caption-size: 12px;
  --ardyil100-motion-fast: 150ms;
}
body[data-ardyil-theme="ivory"] {
  --ardyil100-surface: #fffdf8;
  --ardyil100-surface-raised: #ffffff;
  --ardyil100-text: #282238;
  --ardyil100-muted: #62596b;
  --ardyil100-border: #e5dac8;
  --ardyil100-accent: #8b693e;
  --ardyil100-focus: #79562f;
}
body[data-ardyil-theme="midnight"] {
  --ardyil100-surface: #1c1e2d;
  --ardyil100-surface-raised: #252638;
  --ardyil100-text: #f3eddf;
  --ardyil100-muted: #c8c0cf;
  --ardyil100-border: #4b455a;
  --ardyil100-accent: #ddbd7d;
  --ardyil100-focus: #f0d49b;
}
body[data-ardyil-theme="amethyst"] {
  --ardyil100-surface: #30233d;
  --ardyil100-surface-raised: #3a2b48;
  --ardyil100-text: #f7effc;
  --ardyil100-muted: #d8c9e1;
  --ardyil100-border: #665174;
  --ardyil100-accent: #c39ad5;
  --ardyil100-focus: #e2bff2;
}
body.darkmode {
  --ardyil100-surface: #222136;
  --ardyil100-surface-raised: #2b2942;
  --ardyil100-text: #f4f1ff;
  --ardyil100-muted: #c9c3d8;
  --ardyil100-border: #4d4862;
  --ardyil100-accent: #d9bd83;
  --ardyil100-focus: #ead19b;
}
body[data-ardyil-theme] {
  color: var(--ardyil100-text);
  font-size: var(--ardyil100-body-size);
  line-height: 1.65;
  text-rendering: optimizeLegibility;
  -webkit-font-smoothing: antialiased;
}
body[data-ardyil-theme] :is(button, input, select, textarea) {
  font: inherit;
}
body[data-ardyil-theme] :is(.page-title, .sectionhead h2, .surface h3, .modalhead h2, .v20-section-head h2) {
  color: var(--ardyil100-text);
  font-family: "Iowan Old Style", "Palatino Linotype", Georgia, serif;
  font-weight: 760;
  line-height: 1.24;
  letter-spacing: -.022em;
  text-wrap: balance;
}
body[data-ardyil-theme] .page-title {
  font-size: clamp(27px, 5.6vw, 38px);
}
body[data-ardyil-theme] .sectionhead h2 {
  font-size: clamp(19px, 4.4vw, 24px);
}
body[data-ardyil-theme] :is(.surface h3, .modalhead h2) {
  font-size: clamp(17px, 4vw, 21px);
}
body[data-ardyil-theme] :is(.page-intro, .sub, .muted, .profile-media-note, .setting small) {
  color: var(--ardyil100-muted) !important;
  font-size: 13px;
  line-height: 1.68;
}
body[data-ardyil-theme] :is(.eyebrow, .brandtag, .sectionhead > span) {
  color: var(--ardyil100-accent);
  letter-spacing: .075em;
}
body[data-ardyil-theme] :is(.surface, .feature, .lesson-card, .region, .home-action, .cefr-topic-button, .account-profile-card, .dash-panel) {
  border-color: var(--ardyil100-border);
  border-radius: var(--ardyil100-radius-card);
}
body[data-ardyil-theme] :is(.feature, .lesson-card, .region, .home-action, .cefr-topic-button) {
  color: var(--ardyil100-text);
}
body[data-ardyil-theme] :is(.feature b, .lesson-text b, .region b, .home-action b) {
  color: var(--ardyil100-text);
  font-size: 14px;
  line-height: 1.4;
  font-weight: 850;
}
body[data-ardyil-theme] :is(.feature p, .feature small, .lesson-text small, .region small, .home-action small) {
  color: var(--ardyil100-muted) !important;
  font-size: var(--ardyil100-caption-size);
  line-height: 1.62;
}
body[data-ardyil-theme] :is(.btn, .pill, .quiz-choice, .navbtn, .drawer-link) {
  min-height: 44px;
  border-radius: var(--ardyil100-radius-control);
  font-family: inherit;
  font-weight: 760;
  line-height: 1.38;
  touch-action: manipulation;
  -webkit-tap-highlight-color: transparent;
}
body[data-ardyil-theme] .btn {
  padding: 11px 16px;
  letter-spacing: .005em;
  transition: transform var(--ardyil100-motion-fast) ease,
              box-shadow var(--ardyil100-motion-fast) ease,
              background-color var(--ardyil100-motion-fast) ease,
              border-color var(--ardyil100-motion-fast) ease;
}
body[data-ardyil-theme] .btn:active,
body[data-ardyil-theme] .navbtn:active,
body[data-ardyil-theme] .drawer-link:active {
  transform: translateY(1px);
}
body[data-ardyil-theme] .btn.primary {
  background: linear-gradient(125deg, var(--ardyil100-accent), var(--ardyil100-focus)) !important;
  color: #ffffff !important;
  border: 1px solid var(--ardyil100-accent) !important;
}
body[data-ardyil-theme="midnight"] .btn.primary,
body[data-ardyil-theme="amethyst"] .btn.primary,
body.darkmode .btn.primary {
  color: #211a29 !important;
}
body[data-ardyil-theme] :is(.btn.soft, .btn.ghost, .pill, .quiz-choice) {
  border-color: var(--ardyil100-border);
  color: var(--ardyil100-text);
}
body[data-ardyil-theme] :is(.field, .search, input:not([type="checkbox"]):not([type="radio"]):not([type="range"]):not([type="file"]), textarea, select) {
  min-height: 46px;
  border-radius: 14px;
  border-color: var(--ardyil100-border);
  color: var(--ardyil100-text);
}
body[data-ardyil-theme] :is(input, textarea, select)::placeholder {
  color: var(--ardyil100-muted);
  opacity: .9;
}
body[data-ardyil-theme] :is(button, input, select, textarea, a):focus-visible {
  outline: 3px solid var(--ardyil100-focus) !important;
  outline-offset: 3px !important;
  box-shadow: 0 0 0 4px rgba(180, 145, 92, .18);
}
body[data-ardyil-theme] button:disabled {
  cursor: not-allowed;
}
body[data-ardyil-theme] #ardyilBottomNav .navbtn {
  min-height: 48px;
  border-radius: 15px;
}
body[data-ardyil-theme] #ardyilBottomNav .navbtn .nav-label {
  font-size: 10px;
  line-height: 1.2;
}
body[data-ardyil-theme] .drawer-link {
  min-height: 52px;
}
body[data-ardyil-theme] .toast {
  border: 1px solid rgba(255,255,255,.18);
  box-shadow: 0 12px 32px rgba(0,0,0,.24);
}
@media (max-width: 480px) {
  body[data-ardyil-theme] .shell {
    padding-left: max(14px, env(safe-area-inset-left));
    padding-right: max(14px, env(safe-area-inset-right));
  }
  body[data-ardyil-theme] :is(.btn, .quiz-choice) {
    white-space: normal;
    overflow-wrap: anywhere;
  }
}
@media (prefers-contrast: more) {
  body[data-ardyil-theme] :is(.surface, .feature, .lesson-card, .region, .home-action, .cefr-topic-button, .btn, .field, input, textarea, select) {
    border-width: 2px !important;
  }
  body[data-ardyil-theme] :is(.muted, .sub, .page-intro, .feature small, .lesson-text small) {
    color: var(--ardyil100-text) !important;
    opacity: 1 !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  body[data-ardyil-theme] *,
  body[data-ardyil-theme] *::before,
  body[data-ardyil-theme] *::after {
    scroll-behavior: auto !important;
    animation-duration: .01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: .01ms !important;
  }
}
@media (forced-colors: active) {
  body[data-ardyil-theme] :is(button, input, select, textarea, a):focus-visible {
    outline: 3px solid Highlight !important;
    outline-offset: 3px !important;
    box-shadow: none !important;
  }
  body[data-ardyil-theme] :is(.btn, .pill, .quiz-choice, .field, input, textarea, select) {
    border: 1px solid CanvasText !important;
    forced-color-adjust: auto;
  }
}
</style>
"""

def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: apply-100-design-system.py <packaged-index.html>")
    path = Path(sys.argv[1])
    if not path.is_file():
        raise SystemExit(f"Packaged HTML not found: {path}")
    html = path.read_text(encoding="utf-8")
    marker = 'id="ardyil-100-design-system"'
    if marker in html:
        raise SystemExit("ARDYIL 100.0 design system is already present; refusing to duplicate it.")
    match = re.search(r"</head\s*>", html, flags=re.IGNORECASE)
    if not match:
        raise SystemExit("Document head closing tag not found.")
    html = html[:match.start()] + STYLE + "\n" + html[match.start():]
    path.write_text(html, encoding="utf-8")
    print("ARDYIL 100.0 design system injected: theme tokens, typography, touch targets, controls, responsive spacing, and accessibility states.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
