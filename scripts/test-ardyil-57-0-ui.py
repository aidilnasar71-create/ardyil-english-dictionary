#!/usr/bin/env python3
"""Browser smoke checks for the ARDYIL 57.0 visual and sound controls."""
from __future__ import annotations
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys
import threading

from playwright.sync_api import sync_playwright

def rgb(value: str):
    import re
    match = re.search(r"rgba?\((\d+),\s*(\d+),\s*(\d+)", value)
    if not match:
        raise AssertionError("Could not read RGB color: " + value)
    return tuple(int(part) for part in match.groups())

def luminance(color):
    values=[]
    for channel in color:
        value=channel/255
        values.append(value/12.92 if value<=0.04045 else ((value+.055)/1.055)**2.4)
    return .2126*values[0]+.7152*values[1]+.0722*values[2]

def contrast(first, second):
    a,b=sorted((luminance(first),luminance(second)),reverse=True)
    return (a+.05)/(b+.05)

def main():
    if len(sys.argv)!=2:
        raise SystemExit("Usage: test-ardyil-57-0-ui.py <android-assets-directory>")
    root=Path(sys.argv[1]).resolve()
    if not (root/"index.html").is_file():
        raise SystemExit("Packaged ARDYIL index.html is missing.")
    handler=partial(SimpleHTTPRequestHandler,directory=str(root))
    server=ThreadingHTTPServer(("127.0.0.1",0),handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    errors=[]
    try:
        with sync_playwright() as playwright:
            browser=playwright.chromium.launch(headless=True)
            page=browser.new_page(viewport={"width":390,"height":844},device_scale_factor=1)
            page.on("pageerror",lambda error: errors.append(str(error)))
            page.goto("http://127.0.0.1:"+str(server.server_port)+"/index.html",wait_until="domcontentloaded")
            page.wait_for_selector("#ardyil-57-0-design-system")
            summary=page.evaluate("""() => {
              document.body.dataset.ardyilTheme="ivory";
              const css=(selector)=>{const node=document.querySelector(selector);return node?getComputedStyle(node):null;};
              const button=css('.btn.primary'),nav=css('#ardyilBottomNav .navbtn'),intro=css('.page-intro');
              return {
                buttonMin:parseFloat(button?.minHeight||'0'),
                buttonFont:parseFloat(button?.fontSize||'0'),
                navMin:parseFloat(nav?.minHeight||'0'),
                introFont:parseFloat(intro?.fontSize||'0'),
                navCount:document.querySelectorAll('#ardyilBottomNav .navbtn').length,
                previewCount:document.querySelectorAll('.ardyil-sound-preview [data-sfx]').length,
                settings:!!document.getElementById('effectsToggle')&&!!document.getElementById('effectsVolumeSetting')&&!!document.getElementById('fontScaleSetting'),
                soundFunction:typeof playUiSound==='function'
              };
            }""")
            if summary["buttonMin"]<46 or summary["buttonFont"]<13:
                raise AssertionError("Primary button sizing failed: "+str(summary))
            if summary["navMin"]<56 or summary["navCount"]!=5:
                raise AssertionError("Primary navigation layout failed: "+str(summary))
            if summary["introFont"]<14:
                raise AssertionError("Introductory text is too small: "+str(summary))
            if summary["previewCount"]<6 or not summary["settings"] or not summary["soundFunction"]:
                raise AssertionError("Sound/accessibility controls are incomplete: "+str(summary))

            palette=page.evaluate("""() => {
              const parse=(v)=>{v=v.trim();if(v.startsWith('#')){let h=v.slice(1);if(h.length===3)h=h.split('').map(c=>c+c).join('');if(h.length===6)return [parseInt(h.slice(0,2),16),parseInt(h.slice(2,4),16),parseInt(h.slice(4,6),16)];}const m=v.match(/\\d+/g);return m&&m.length>=3?m.slice(0,3).map(Number):null;};
              const l=(c)=>{const x=c.map(v=>{v/=255;return v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*x[0]+.7152*x[1]+.0722*x[2];};
              const ratio=(a,b)=>{const n=[l(a),l(b)].sort((x,y)=>y-x);return (n[0]+.05)/(n[1]+.05);};
              return ['ivory','midnight','amethyst'].map(theme=>{
                document.body.dataset.ardyilTheme=theme;
                const style=getComputedStyle(document.body);
                const actionBg=parse(style.getPropertyValue('--ardyil-action-bg'));
                const actionFg=parse(style.getPropertyValue('--ardyil-action-fg'));
                const ink=parse(style.getPropertyValue('--ink'));
                const bg=parse(style.getPropertyValue('--bg'));
                return {theme,actionContrast:ratio(actionBg,actionFg),textContrast:ratio(ink,bg)};
              });
            }""")
            for item in palette:
                if item["actionContrast"]<4.5 or item["textContrast"]<4.5:
                    raise AssertionError("Theme contrast below WCAG AA target: "+str(item))
            if errors:
                raise AssertionError("JavaScript page errors: "+" | ".join(errors))
            print("ARDYIL 57.0 browser UI OK:",summary)
            print("Theme contrast OK:",palette)
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    return 0

if __name__=="__main__":
    raise SystemExit(main())
