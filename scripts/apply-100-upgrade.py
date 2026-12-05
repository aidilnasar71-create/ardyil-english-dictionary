#!/usr/bin/env python3
"""Apply the ARDYIL 100.0 presentation layer and offline device health panel."""
from pathlib import Path
import sys

STYLE = r"""
<style id="ardyil-100-design-system">
/* ARDYIL 100.0 — refined hierarchy, adaptive surfaces, and accessible touch targets */
body[data-ardyil-theme] .page-title{
  font-size:clamp(1.55rem,5.6vw,2.15rem);
  line-height:1.16;letter-spacing:-.035em;text-wrap:balance;
}
body[data-ardyil-theme] .page-intro{max-width:66ch;line-height:1.72;text-wrap:pretty}
body[data-ardyil-theme] .surface,
body[data-ardyil-theme] .dash-panel,
body[data-ardyil-theme] .dash-kpi,
body[data-ardyil-theme] .wordquest-board-card,
body[data-ardyil-theme] .lesson-card{border-radius:21px}
body[data-ardyil-theme] .btn,
body[data-ardyil-theme] .navbtn,
body[data-ardyil-theme] .iconbtn{-webkit-tap-highlight-color:transparent;touch-action:manipulation}
body[data-ardyil-theme] .btn:focus-visible,
body[data-ardyil-theme] .navbtn:focus-visible,
body[data-ardyil-theme] .iconbtn:focus-visible{
  outline:3px solid var(--ardyil-focus-ring-color,var(--accent,#9b8056));outline-offset:3px;
}
#ardyil100DeviceCenter{
  margin:16px 0;padding:clamp(15px,3.5vw,22px);border:1px solid var(--line);
  border-radius:23px;color:var(--ink);background:linear-gradient(145deg,var(--paper),var(--bg));
  box-shadow:var(--shadow);
}
#ardyil100DeviceCenter .ardyil100-head{
  display:flex;align-items:flex-start;justify-content:space-between;gap:12px;margin-bottom:15px;
}
#ardyil100DeviceCenter .ardyil100-kicker{
  display:block;margin-bottom:5px;color:var(--accent,#9b8056);
  font-size:9px;font-weight:950;letter-spacing:.14em;
}
#ardyil100DeviceCenter h3{
  margin:0;color:var(--ink);font-size:clamp(17px,4vw,21px);line-height:1.25;letter-spacing:-.025em;
}
#ardyil100DeviceCenter .ardyil100-intro{margin:6px 0 0;color:var(--muted);font-size:11px;line-height:1.65}
#ardyil100DeviceCenter .ardyil100-version{
  flex:0 0 auto;padding:7px 10px;border:1px solid var(--line);border-radius:99px;
  background:var(--paper);color:var(--ink);font-size:9px;font-weight:950;white-space:nowrap;
}
#ardyil100DeviceCenter .ardyil100-health-grid{
  display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;
}
#ardyil100DeviceCenter .ardyil100-health-card{
  min-width:0;padding:12px;border:1px solid var(--line);border-radius:16px;background:var(--paper);
}
#ardyil100DeviceCenter .ardyil100-health-card strong{
  display:block;margin:0 0 4px;color:var(--ink);font-size:11px;
}
#ardyil100DeviceCenter .ardyil100-health-card small{
  display:block;color:var(--muted);font-size:9px;line-height:1.55;
}
#ardyil100DeviceCenter .ardyil100-health-state{
  display:inline-flex;align-items:center;gap:5px;margin-top:9px;color:var(--muted);font-size:9px;font-weight:900;
}
#ardyil100DeviceCenter .ardyil100-health-state:before{
  content:"";width:7px;height:7px;flex:0 0 7px;border-radius:50%;background:currentColor;
}
#ardyil100DeviceCenter .ardyil100-health-card.is-ok{border-color:color-mix(in srgb,#278b70 40%,var(--line))}
#ardyil100DeviceCenter .ardyil100-health-card.is-ok .ardyil100-health-state{color:#278b70}
#ardyil100DeviceCenter .ardyil100-health-card.is-missing .ardyil100-health-state{color:#b77927}
#ardyil100DeviceCenter .ardyil100-actions{display:flex;align-items:center;flex-wrap:wrap;gap:10px;margin-top:13px}
#ardyil100DeviceCenter .ardyil100-report{flex:1 1 150px;margin:0;color:var(--muted);font-size:9px;line-height:1.6}
@media(max-width:360px){
  #ardyil100DeviceCenter .ardyil100-health-grid{grid-template-columns:1fr}
  #ardyil100DeviceCenter .ardyil100-head{flex-wrap:wrap}
}
@media(prefers-reduced-motion:reduce){
  body[data-ardyil-theme] *,
  body[data-ardyil-theme] *:before,
  body[data-ardyil-theme] *:after{
    scroll-behavior:auto!important;animation-duration:0s!important;
    animation-iteration-count:1!important;transition-duration:0s!important;
  }
}
@media(prefers-contrast:more){
  #ardyil100DeviceCenter .ardyil100-health-card,
  #ardyil100DeviceCenter .ardyil100-version{border-width:2px}
  #ardyil100DeviceCenter .ardyil100-intro,
  #ardyil100DeviceCenter .ardyil100-health-card small,
  #ardyil100DeviceCenter .ardyil100-report{color:var(--ink)}
}
@media(forced-colors:active){
  #ardyil100DeviceCenter,
  #ardyil100DeviceCenter .ardyil100-health-card,
  #ardyil100DeviceCenter .ardyil100-version{
    border:1px solid CanvasText;background:Canvas;color:CanvasText;forced-color-adjust:auto;
  }
  #ardyil100DeviceCenter :focus-visible{outline:2px solid Highlight!important}
}

/* ARDYIL 100.0 — visible home and navigation redesign */
#ardyilQuickAccess{
  grid-template-columns:repeat(4,minmax(0,1fr))!important;
  gap:8px!important;
  padding-top:9px!important;padding-bottom:10px!important;
  border-bottom:1px solid var(--line)!important;
}
#ardyilQuickAccess [data-go="map"],
#ardyilQuickAccess [data-go="game"],
#ardyilQuickAccess [data-go="dashboard"]{display:none!important}
#ardyilQuickAccess button{
  min-height:44px!important;border-radius:14px!important;
  font-size:11px!important;font-weight:850!important;
  box-shadow:0 3px 9px rgba(31,24,45,.045);
}
#ardyilQuickAccess button.active,
#ardyilQuickAccess button[aria-current="page"]{
  background:linear-gradient(125deg,var(--accent,#8c7047),color-mix(in srgb,var(--accent,#8c7047) 72%,#fff))!important;
  border-color:var(--accent,#8c7047)!important;color:#fff!important;
}
#page-home .home-v2{
  padding:clamp(20px,4.5vw,30px)!important;
  min-height:unset;border-radius:28px!important;
  border:1px solid #bca26f!important;
  background:
    radial-gradient(circle at 92% 8%,rgba(218,190,130,.22),transparent 30%),
    linear-gradient(132deg,#201a30 0%,#3d3048 56%,#315b5a 100%)!important;
  box-shadow:0 8px 0 rgba(174,151,106,.23),0 18px 36px rgba(30,23,43,.13)!important;
}
#page-home .home-v2 h1{
  max-width:600px;font-size:clamp(29px,6vw,40px)!important;
  line-height:1.13!important;letter-spacing:-.045em!important;
  margin:17px 0 11px!important;text-wrap:balance;
}
#page-home .home-v2 .home-lead{
  max-width:58ch;font-size:13px!important;line-height:1.75!important;
  color:#f0e9df!important;
}
#page-home .home-progress-card{
  border:1px solid rgba(238,215,170,.42)!important;
  border-radius:20px!important;background:rgba(255,255,255,.105)!important;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.12);
}
#page-home .home-progress-card .btn.white{
  min-height:46px;background:linear-gradient(125deg,#f4dfb0,#d7b875)!important;
  color:#30243b!important;border:1px solid #e9d39d!important;
  box-shadow:0 4px 0 #8e744b!important;
}
#page-home #home-quick-launch{
  grid-template-columns:repeat(2,minmax(0,1fr))!important;
  gap:10px!important;margin:15px 0 18px!important;
}
#page-home #home-quick-launch button[data-ardyil-launch="dashboard"]{display:none!important}
#page-home #home-quick-launch button{
  position:relative;min-height:88px;padding:13px!important;
  border:1px solid var(--line)!important;border-radius:18px!important;
  background:linear-gradient(145deg,var(--paper),var(--bg))!important;
  box-shadow:0 4px 0 color-mix(in srgb,var(--line) 78%,transparent)!important;
  transition:transform .16s ease,box-shadow .16s ease,border-color .16s ease;
}
#page-home #home-quick-launch button:active{transform:translateY(2px);box-shadow:0 1px 0 var(--line)!important}
#page-home #home-quick-launch .launch-icon{
  display:grid;place-items:center;width:35px;height:35px;border-radius:12px;
  background:color-mix(in srgb,var(--accent,#92764e) 13%,var(--paper));
  font-size:19px!important;
}
#page-home #home-quick-launch button b{font-size:12px!important;line-height:1.3}
#page-home #home-quick-launch button small{font-size:10px!important;color:var(--muted)!important}
#page-home .guided-session-card{
  padding:clamp(16px,3.8vw,22px)!important;border-radius:22px!important;
  border:1px solid #a88a5b!important;
  box-shadow:0 8px 22px rgba(30,23,43,.09)!important;
}
#page-home .guided-session-card h2{font-size:clamp(20px,4.6vw,26px)!important;line-height:1.25!important}
#page-home .guided-session-bottom .btn{min-height:46px}
#page-home .surface,
body[data-ardyil-theme] .surface{
  border-radius:20px;
}
body[data-ardyil-theme] .page-heading{margin-bottom:18px}
body[data-ardyil-theme] .page-title{font-weight:900}
body[data-ardyil-theme] .page-intro{font-size:13px;line-height:1.7}
body[data-ardyil-theme] input:not([type="checkbox"]):not([type="radio"]):not([type="range"]),
body[data-ardyil-theme] select,
body[data-ardyil-theme] textarea{
  min-height:44px;border-radius:13px;
}
body[data-ardyil-theme] .btn{
  min-height:44px;border-radius:14px;
}
body[data-ardyil-theme] .lesson-card,
body[data-ardyil-theme] .feature,
body[data-ardyil-theme] .region{
  border-radius:18px;
}
body[data-ardyil-theme="midnight"] #page-home #home-quick-launch button,
body[data-ardyil-theme="amethyst"] #page-home #home-quick-launch button,
body.darkmode #page-home #home-quick-launch button{
  background:linear-gradient(145deg,var(--paper),color-mix(in srgb,var(--paper) 82%,var(--accent,#a78ac8)))!important;
  color:var(--ink)!important;border-color:var(--line)!important;
}
@media(max-width:430px){
  #ardyilQuickAccess{gap:6px!important;padding-left:14px!important;padding-right:14px!important}
  #ardyilQuickAccess button{min-height:43px!important;font-size:10px!important}
  #page-home .home-v2{padding:19px!important}
  #page-home .home-v2 h1{font-size:29px!important}
  #page-home #home-quick-launch{gap:9px!important}
  #page-home #home-quick-launch button{min-height:84px;padding:11px!important}
}
@media(min-width:720px){
  #ardyilQuickAccess{grid-template-columns:repeat(4,minmax(110px,150px))!important}
}

</style>
"""

PANEL = r"""
  <article class="dash-panel ardyil100-device-panel" id="ardyil100DeviceCenter" aria-labelledby="ardyil100DeviceTitle">
    <div class="ardyil100-head">
      <div>
        <span class="ardyil100-kicker">ARDYIL 100.0 · OFFLINE DEVICE CHECK</span>
        <h3 id="ardyil100DeviceTitle">Pusat Pemeriksaan Perangkat</h3>
        <p class="ardyil100-intro">Periksa ketersediaan penyimpanan lokal dan jembatan fitur Android. Pemeriksaan ini tidak meminta izin baru dan tidak mengirim data.</p>
      </div>
      <span class="ardyil100-version">SYSTEM 100.0</span>
    </div>
    <div class="ardyil100-health-grid" aria-live="polite">
      <div class="ardyil100-health-card" data-health-card="shell">
        <strong>Aplikasi inti</strong><small>Beranda, dashboard, dan indikator mode offline.</small>
        <span class="ardyil100-health-state" data-health-state>Belum diperiksa</span>
      </div>
      <div class="ardyil100-health-card" data-health-card="storage">
        <strong>Penyimpanan lokal</strong><small>Uji tulis dan baca sementara tanpa mengubah progres akun.</small>
        <span class="ardyil100-health-state" data-health-state>Belum diperiksa</span>
      </div>
      <div class="ardyil100-health-card" data-health-card="speech">
        <strong>Suara instruktur</strong><small>Deteksi antarmuka Text-to-Speech Android.</small>
        <span class="ardyil100-health-state" data-health-state>Belum diperiksa</span>
      </div>
      <div class="ardyil100-health-card" data-health-card="microphone">
        <strong>Latihan mikrofon</strong><small>Deteksi fungsi uji izin dan rekaman native.</small>
        <span class="ardyil100-health-state" data-health-state>Belum diperiksa</span>
      </div>
      <div class="ardyil100-health-card" data-health-card="export">
        <strong>Ekspor file</strong><small>Deteksi jembatan simpan file Android.</small>
        <span class="ardyil100-health-state" data-health-state>Belum diperiksa</span>
      </div>
    </div>
    <div class="ardyil100-actions">
      <button class="btn soft" id="ardyil100RunHealthCheck" type="button">Periksa kesiapan</button>
      <p class="ardyil100-report" id="ardyil100HealthReport" role="status" aria-live="polite">Pemeriksaan belum dijalankan. Fitur native tetap perlu diuji langsung pada perangkat.</p>
    </div>
  </article>
"""

SCRIPT = r"""
<script id="ardyil-100-device-check">
(function(){
  "use strict";
  var panel=document.getElementById("ardyil100DeviceCenter");
  if(!panel||panel.dataset.ardyil100Bound==="true")return;
  panel.dataset.ardyil100Bound="true";
  var button=document.getElementById("ardyil100RunHealthCheck");
  var report=document.getElementById("ardyil100HealthReport");
  var nativeBridge=window.ArdyilNative||{};
  function storageAvailable(){
    var key="__ardyil100_probe_"+String(Date.now());
    try{
      window.localStorage.setItem(key,"ok");
      var passed=window.localStorage.getItem(key)==="ok";
      window.localStorage.removeItem(key);
      return passed;
    }catch(error){
      try{window.localStorage.removeItem(key);}catch(cleanupError){}
      return false;
    }
  }
  function setCard(name,passed){
    var card=panel.querySelector('[data-health-card="'+name+'"]');
    if(!card)return;
    card.classList.toggle("is-ok",!!passed);
    card.classList.toggle("is-missing",!passed);
    var state=card.querySelector("[data-health-state]");
    if(state)state.textContent=passed?"Terdeteksi":"Belum tersedia";
  }
  function runCheck(){
    var checks=[
      {name:"shell",ok:!!(document.getElementById("page-home")&&document.getElementById("page-dashboard")&&document.querySelector(".offline"))},
      {name:"storage",ok:storageAvailable()},
      {name:"speech",ok:typeof nativeBridge.speak==="function"&&typeof nativeBridge.stopSpeech==="function"},
      {name:"microphone",ok:typeof nativeBridge.testMic==="function"&&typeof nativeBridge.startRecording==="function"&&typeof nativeBridge.stopRecording==="function"},
      {name:"export",ok:typeof nativeBridge.saveFile==="function"}
    ];
    var passed=0;
    checks.forEach(function(item){
      if(item.ok)passed+=1;
      setCard(item.name,item.ok);
    });
    if(report){
      report.textContent=passed+" dari "+checks.length+" komponen terdeteksi · "+new Date().toLocaleTimeString("id-ID")+". Ini pemeriksaan antarmuka; TTS, izin mikrofon, rekaman, dan ekspor tetap perlu diuji di HP.";
    }
    if(button)button.textContent="Periksa ulang";
  }
  if(button)button.addEventListener("click",runCheck);
  runCheck();
})();
</script>
"""

OLD_LABEL = "ULTIMATE ENGLISH ACADEMY · 57.2"
NEW_LABEL = "ULTIMATE ENGLISH ACADEMY · 100.0"


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: apply-100-upgrade.py <packaged-index.html>")
    path = Path(sys.argv[1])
    if not path.is_file():
        raise SystemExit(f"Packaged HTML not found: {path}")
    html = path.read_text(encoding="utf-8")

    if html.count(OLD_LABEL) == 1:
        html = html.replace(OLD_LABEL, NEW_LABEL, 1)
    elif html.count(NEW_LABEL) != 1:
        raise SystemExit("Could not find exactly one ARDYIL version label to migrate to 100.0.")

    if html.count('id="ardyil100DeviceCenter"') == 0:
        anchor = '  <article class="dash-panel motivation-365" id="motivation365Card"'
        if html.count(anchor) != 1:
            raise SystemExit("Dashboard insertion point for the device health panel was not found uniquely.")
        html = html.replace(anchor, PANEL + "\n" + anchor, 1)
    elif html.count('id="ardyil100DeviceCenter"') != 1:
        raise SystemExit("Duplicate ARDYIL 100.0 device health panel detected.")

    if html.count('id="ardyil-100-design-system"') == 0:
        if html.count("</head>") < 1:
            raise SystemExit("No closing head tag was found.")
        html = html.replace("</head>", STYLE + "\n</head>", 1)
    elif html.count('id="ardyil-100-design-system"') != 1:
        raise SystemExit("Duplicate ARDYIL 100.0 design system detected.")

    if html.count('id="ardyil-100-device-check"') == 0:
        if html.count("</body>") < 1:
            raise SystemExit("No closing body tag was found.")
        body_end = html.rfind("</body>")
        html = html[:body_end] + SCRIPT + "\n" + html[body_end:]
    elif html.count('id="ardyil-100-device-check"') != 1:
        raise SystemExit("Duplicate ARDYIL 100.0 device check script detected.")

    path.write_text(html, encoding="utf-8")
    print("ARDYIL 100.0 presentation and local device health panel applied.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
