#!/usr/bin/env python3
"""Apply the ARDYIL 120.0 adaptive learning command center to packaged WebView HTML."""
from pathlib import Path
import sys

VERSION_LABEL_OLD = "ULTIMATE ENGLISH ACADEMY · 57.2"
VERSION_LABEL_NEW = "ULTIMATE ENGLISH ACADEMY · 120.0"
HOME_ANCHOR = ' <div class="sectionhead"><h2>Fokus hari ini</h2><span>CHECKLIST</span></div>'

STYLE = r"""
<style id="ardyil-120-command-center">
/* ARDYIL 120.0 — adaptive learning command center and refined navigation */
body[data-ardyil-theme] #ardyil120CommandCenter{
  position:relative;isolation:isolate;overflow:hidden;margin:18px 0 24px;
  padding:clamp(17px,3vw,26px);border:1px solid var(--line);border-radius:26px;
  background:linear-gradient(145deg,var(--paper),color-mix(in srgb,var(--accent-soft) 65%,var(--paper)));
  color:var(--ink);box-shadow:var(--shadow)
}
body[data-ardyil-theme] #ardyil120CommandCenter:before{
  content:"";position:absolute;z-index:-1;width:230px;height:230px;border-radius:50%;
  right:-92px;top:-125px;background:radial-gradient(circle,color-mix(in srgb,var(--accent) 25%,transparent),transparent 70%);
  pointer-events:none
}
body[data-ardyil-theme] .ardyil120-head{
  display:flex;align-items:flex-start;justify-content:space-between;gap:14px;margin-bottom:17px
}
body[data-ardyil-theme] .ardyil120-eyebrow{
  display:block;color:var(--accent);font-size:10px;letter-spacing:.14em;font-weight:900;text-transform:uppercase
}
body[data-ardyil-theme] .ardyil120-title{
  color:var(--ink);font:750 clamp(22px,4.2vw,30px)/1.18 var(--ardyil-display,Georgia,serif);
  letter-spacing:-.035em;margin:5px 0 6px
}
body[data-ardyil-theme] .ardyil120-description{
  max-width:650px;margin:0;color:var(--muted);font-size:12px;line-height:1.65
}
body[data-ardyil-theme] .ardyil120-live{
  display:inline-flex;align-items:center;gap:7px;flex:0 0 auto;padding:8px 10px;
  border:1px solid var(--line);border-radius:99px;background:var(--paper);
  color:var(--muted);font-size:9px;font-weight:850;letter-spacing:.08em;white-space:nowrap
}
body[data-ardyil-theme] .ardyil120-live i{
  width:7px;height:7px;border-radius:50%;background:#3cae91;box-shadow:0 0 0 4px rgba(60,174,145,.13)
}
body[data-ardyil-theme] .ardyil120-grid{
  display:grid;grid-template-columns:minmax(0,1.25fr) minmax(260px,.75fr);gap:12px
}
body[data-ardyil-theme] .ardyil120-focus{
  min-width:0;padding:19px;border-radius:21px;
  background:linear-gradient(135deg,var(--navy),color-mix(in srgb,var(--accent2) 32%,var(--navy)));
  color:#fff;box-shadow:0 12px 26px rgba(20,15,32,.13)
}
body[data-ardyil-theme] .ardyil120-focus-label{
  color:#e6d3a8;font-size:9px;font-weight:900;letter-spacing:.13em;text-transform:uppercase
}
body[data-ardyil-theme] .ardyil120-focus h3{
  color:#fff;font:750 clamp(20px,3.8vw,27px)/1.22 var(--ardyil-display,Georgia,serif);
  letter-spacing:-.025em;margin:9px 0 7px
}
body[data-ardyil-theme] .ardyil120-focus p{
  color:#e6e0ed;font-size:12px;line-height:1.65;margin:0;max-width:620px
}
body[data-ardyil-theme] .ardyil120-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:17px}
body[data-ardyil-theme] .ardyil120-action{
  min-height:43px;padding:10px 13px;border-radius:13px;border:1px solid rgba(255,255,255,.25);
  background:rgba(255,255,255,.10);color:#fff;font-size:11px;font-weight:850;line-height:1.3;
  transition:transform .16s ease,background .16s ease
}
body[data-ardyil-theme] .ardyil120-action.primary{
  color:#271f2b;background:linear-gradient(120deg,#d8bc83,#f0d9aa);border-color:#e1c88f
}
body[data-ardyil-theme] .ardyil120-action:active{transform:scale(.97)}
body[data-ardyil-theme] .ardyil120-metrics{
  display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;min-width:0
}
body[data-ardyil-theme] .ardyil120-metric{
  display:flex;flex-direction:column;justify-content:space-between;gap:8px;min-width:0;
  padding:14px;border:1px solid var(--line);border-radius:17px;background:var(--paper)
}
body[data-ardyil-theme] .ardyil120-metric small{
  color:var(--muted);font-size:9px;font-weight:900;letter-spacing:.09em;text-transform:uppercase
}
body[data-ardyil-theme] .ardyil120-metric strong{
  color:var(--ink);font-size:clamp(21px,3.8vw,28px);font-weight:900;line-height:1.05;
  letter-spacing:-.045em;overflow-wrap:anywhere
}
body[data-ardyil-theme] .ardyil120-metric em{
  color:var(--muted);font-size:10px;font-style:normal;line-height:1.4
}
body[data-ardyil-theme] .ardyil120-insight{
  display:flex;align-items:center;justify-content:space-between;gap:13px;flex-wrap:wrap;
  margin-top:12px;padding:13px 15px;border:1px solid var(--line);border-radius:17px;
  background:color-mix(in srgb,var(--paper) 82%,var(--accent-soft))
}
body[data-ardyil-theme] .ardyil120-insight-copy{min-width:180px;flex:1}
body[data-ardyil-theme] .ardyil120-insight-copy b{
  display:block;color:var(--ink);font-size:12px;font-weight:900;margin-bottom:3px
}
body[data-ardyil-theme] .ardyil120-insight-copy span{
  color:var(--muted);font-size:10px;line-height:1.55;display:block
}
body[data-ardyil-theme] .ardyil120-theme-picks{display:flex;flex-wrap:wrap;gap:6px}
body[data-ardyil-theme] .ardyil120-theme-picks button{
  min-height:34px;padding:7px 10px;border:1px solid var(--line);border-radius:99px;
  background:var(--paper);color:var(--muted);font-size:9px;font-weight:850
}
body[data-ardyil-theme] .ardyil120-theme-picks button[aria-pressed="true"]{
  background:var(--accent-soft);border-color:var(--accent);color:var(--ink)
}
/* Navigation receives clearer active states and stable mobile touch targets. */
body[data-ardyil-theme] #ardyilQuickAccess{
  display:flex;gap:7px;align-items:stretch;overflow-x:auto;overscroll-behavior-x:contain;
  scrollbar-width:none;padding:8px 2px 10px;margin:0 0 5px;
  border-bottom:1px solid var(--line);background:color-mix(in srgb,var(--bg) 90%,transparent);
  -webkit-overflow-scrolling:touch
}
body[data-ardyil-theme] #ardyilQuickAccess::-webkit-scrollbar{display:none}
body[data-ardyil-theme] #ardyilQuickAccess [data-go]{
  flex:0 0 auto;min-width:72px;min-height:48px;padding:7px 10px;border:1px solid transparent;
  border-radius:14px;background:transparent;color:var(--muted);font-size:10px;font-weight:850;
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;
  transition:background .16s ease,border-color .16s ease,color .16s ease
}
body[data-ardyil-theme] #ardyilQuickAccess [data-go] span{font-size:16px;line-height:1.1}
body[data-ardyil-theme] #ardyilQuickAccess [data-go].active,
body[data-ardyil-theme] #ardyilQuickAccess [data-go][aria-current="page"]{
  background:var(--accent-soft);border-color:var(--line);color:var(--ink);
  box-shadow:inset 0 -2px 0 var(--accent)
}
body[data-ardyil-theme] #navDrawer{
  border:1px solid var(--line);background:var(--paper);color:var(--ink);
  box-shadow:0 24px 70px rgba(10,7,20,.28)
}
body[data-ardyil-theme] #navDrawer .drawer-search{
  border:1px solid var(--line);background:var(--bg);border-radius:15px
}
body[data-ardyil-theme] #navDrawer .drawer-group summary{
  min-height:45px;border-radius:12px;color:var(--muted);font-size:10px;font-weight:900;letter-spacing:.1em
}
body[data-ardyil-theme] #navDrawer .drawer-link{
  min-height:48px;border:1px solid transparent;border-radius:13px
}
body[data-ardyil-theme] #navDrawer .drawer-link.active,
body[data-ardyil-theme] #navDrawer .drawer-link[aria-current="page"]{
  background:var(--accent-soft);border-color:var(--line);color:var(--ink)
}
body[data-ardyil-theme] #ardyil120CommandCenter button:focus-visible,
body[data-ardyil-theme] #ardyilQuickAccess button:focus-visible{
  outline:3px solid var(--accent)!important;outline-offset:3px!important
}
@media(max-width:720px){
  body[data-ardyil-theme] .ardyil120-head{display:block}
  body[data-ardyil-theme] .ardyil120-live{margin-top:10px}
  body[data-ardyil-theme] .ardyil120-grid{grid-template-columns:1fr}
  body[data-ardyil-theme] .ardyil120-focus{padding:17px}
  body[data-ardyil-theme] .ardyil120-metric{padding:12px}
  body[data-ardyil-theme] #ardyilQuickAccess [data-go]{min-width:66px}
}
@media(prefers-reduced-motion:reduce){
  #ardyil120CommandCenter *,#ardyilQuickAccess *{animation:none!important;transition:none!important;scroll-behavior:auto!important}
}
@media(prefers-contrast:more){
  body[data-ardyil-theme] #ardyil120CommandCenter,
  body[data-ardyil-theme] .ardyil120-metric,
  body[data-ardyil-theme] .ardyil120-insight{border-width:2px}
}
@media(forced-colors:active){
  body[data-ardyil-theme] #ardyil120CommandCenter,
  body[data-ardyil-theme] .ardyil120-metric,
  body[data-ardyil-theme] .ardyil120-insight{border:1px solid CanvasText}
  body[data-ardyil-theme] .ardyil120-action,
  body[data-ardyil-theme] .ardyil120-theme-picks button{border:1px solid ButtonText}
}
</style>
"""

SECTION = r"""
<section id="ardyil120CommandCenter" aria-label="ARDYIL 120.0 Learning Control Center">
  <div class="ardyil120-head">
    <div>
      <span class="ardyil120-eyebrow">ARDYIL 120.0 · ADAPTIVE LEARNING ENGINE</span>
      <h2 class="ardyil120-title">Learning Control Center</h2>
      <p class="ardyil120-description">Satu pusat kendali untuk melihat progres, menemukan prioritas belajar, dan melanjutkan latihan tanpa kehilangan alur.</p>
    </div>
    <span class="ardyil120-live"><i aria-hidden="true"></i> OFFLINE LEARNING CORE</span>
  </div>
  <div class="ardyil120-grid">
    <article class="ardyil120-focus">
      <span class="ardyil120-focus-label" id="ardyil120FocusLabel">NEXT BEST STEP</span>
      <h3 id="ardyil120FocusTitle">Menyiapkan langkah belajarmu</h3>
      <p id="ardyil120FocusDetail">Rekomendasi akan mengikuti materi yang terbuka dan hasil checkpoint akun ini.</p>
      <div class="ardyil120-actions">
        <button class="ardyil120-action primary" type="button" data-ardyil-120-action="continue">Lanjutkan belajar →</button>
        <button class="ardyil120-action" type="button" data-ardyil-120-action="journey">Peta perjalanan</button>
      </div>
    </article>
    <div class="ardyil120-metrics" aria-label="Ringkasan belajar">
      <div class="ardyil120-metric"><small>Materi selesai</small><strong id="ardyil120Completed">0 / 50</strong><em id="ardyil120CompletedHint">Progres jalur berurutan</em></div>
      <div class="ardyil120-metric"><small>Total XP</small><strong id="ardyil120Xp">0</strong><em id="ardyil120Level">Level 1</em></div>
      <div class="ardyil120-metric"><small>Review jatuh tempo</small><strong id="ardyil120Due">0</strong><em>Kata untuk diulang</em></div>
      <div class="ardyil120-metric"><small>Learning streak</small><strong id="ardyil120Streak">0 hari</strong><em id="ardyil120Average">Latihan membangun konsistensi</em></div>
    </div>
  </div>
  <div class="ardyil120-insight">
    <div class="ardyil120-insight-copy">
      <b id="ardyil120InsightTitle">Learning insight</b>
      <span id="ardyil120InsightText">Selesaikan checkpoint untuk memperoleh analisis kemampuan dan rekomendasi berikutnya.</span>
    </div>
    <div class="ardyil120-actions" style="margin:0">
      <button class="ardyil120-action" type="button" data-ardyil-120-action="review">Review adaptif</button>
      <button class="ardyil120-action" type="button" data-ardyil-120-action="dashboard">Analitik</button>
      <button class="ardyil120-action" type="button" data-ardyil-120-action="quest">Game W.O.W</button>
      <button class="ardyil120-action" type="button" data-ardyil-120-action="dictionary">Kamus</button>
    </div>
  </div>
  <div class="ardyil120-insight" style="margin-top:9px">
    <div class="ardyil120-insight-copy"><b>Visual atmosphere</b><span>Ganti tema tanpa meninggalkan Beranda. Preferensi tetap memakai pengaturan tema ARDYIL yang sudah ada.</span></div>
    <div class="ardyil120-theme-picks" aria-label="Pilih tema ARDYIL">
      <button type="button" data-ardyil-120-theme="ivory" aria-pressed="true">Ivory</button>
      <button type="button" data-ardyil-120-theme="midnight" aria-pressed="false">Midnight</button>
      <button type="button" data-ardyil-120-theme="amethyst" aria-pressed="false">Amethyst</button>
    </div>
  </div>
</section>
"""

SCRIPT = r"""
<script id="ardyil-120-command-center-script">
(function(){
  'use strict';
  const byId = id => document.getElementById(id);
  const put = (id, value) => { const node=byId(id); if(node) node.textContent=String(value); };
  const safeCall = (fn, fallback) => { try { return fn(); } catch (_) { return fallback; } };

  function renderArdyil120ControlCenter(){
    if(!byId('ardyil120CommandCenter')) return;
    const snapshot = safeCall(() => getProgressSnapshot(), {totalCompleted:0,sequentialCompleted:0});
    const recommendation = safeCall(() => getHomeRecommendedLesson(), null);
    const intelligence = safeCall(() => getLearningIntelligenceSnapshot(), null);
    const due = safeCall(() => getDueAdaptiveWords().length, 0);
    const appState = (typeof state !== 'undefined' && state && typeof state === 'object') ? state : {};
    const xp = Math.max(0, Number(appState.xp)||0);
    const streak = Math.max(0, Number(appState.streak)||0);
    const currentLevel = safeCall(() => typeof level === 'function' ? level() : 1, 1);
    const next = recommendation && recommendation.lesson ? recommendation.lesson : null;
    const review = Boolean(recommendation && recommendation.review);
    const completed = Number(snapshot.totalCompleted)||0;
    const sequential = Number(snapshot.sequentialCompleted)||0;

    put('ardyil120Completed', sequential+' / 50');
    put('ardyil120CompletedHint', completed+' materi unik diselesaikan');
    put('ardyil120Xp', xp.toLocaleString('id-ID'));
    put('ardyil120Level', 'Level '+currentLevel);
    put('ardyil120Due', due);
    put('ardyil120Streak', streak+' hari');

    if(next){
      put('ardyil120FocusLabel', review ? 'SMART MISTAKE REVIEW' : 'NEXT BEST STEP');
      put('ardyil120FocusTitle', (review ? 'Perkuat: ' : 'Lanjutkan: ')+next.title);
      put('ardyil120FocusDetail', review
        ? 'Checkpoint terakhir pada materi ini '+recommendation.percent+'%. Ulangi konsep, dengarkan contoh, lalu coba lagi.'
        : 'Materi terbuka berikutnya berada di kategori '+(next.cat||'English practice')+'. Selesaikan satu langkah untuk membuka urutan berikutnya.');
    } else {
      put('ardyil120FocusLabel','ACADEMY MILESTONE');
      put('ardyil120FocusTitle','50 materi inti selesai');
      put('ardyil120FocusDetail','Lanjutkan pengayaan melalui review adaptif, latihan speaking, peta perjalanan, dan analitik kemampuan.');
    }

    if(intelligence && intelligence.testedLessonCount){
      const average = intelligence.averageScore===null ? '—' : intelligence.averageScore+'%';
      put('ardyil120Average', intelligence.testedLessonCount+' materi diuji · rata-rata '+average);
      if(intelligence.weakestCategory){
        put('ardyil120InsightTitle','Prioritas penguatan · '+intelligence.weakestCategory.category);
        put('ardyil120InsightText','Rata-rata kategori terlemah '+intelligence.weakestCategory.average+'%. Rekomendasi mengikuti hasil checkpoint terbaru, bukan tebakan acak.');
      } else {
        put('ardyil120InsightTitle','Learning insight tersedia');
        put('ardyil120InsightText','Hasil latihan mulai terkumpul. Selesaikan latihan di beberapa materi agar analisis kategori semakin berguna.');
      }
    } else {
      put('ardyil120Average','Menunggu hasil checkpoint');
      put('ardyil120InsightTitle','Bangun learning profile');
      put('ardyil120InsightText','Selesaikan latihan materi untuk memetakan kekuatan, area yang perlu diperkuat, dan langkah belajar selanjutnya.');
    }

    const theme = document.body.dataset.ardyilTheme || 'ivory';
    document.querySelectorAll('[data-ardyil-120-theme]').forEach(button => {
      button.setAttribute('aria-pressed', String(button.getAttribute('data-ardyil-120-theme')===theme));
    });
  }

  function runAction(action){
    if(action==='continue'){
      const next = safeCall(() => getHomeRecommendedLesson(), null);
      if(next && next.lesson && typeof openLesson==='function'){ openLesson(next.lesson.id); return; }
      if(typeof go==='function') go('dashboard');
      return;
    }
    if(action==='review'){
      const count = safeCall(() => getDueAdaptiveWords().length, 0);
      if(count>0 && typeof openAdaptiveReview==='function'){ openAdaptiveReview(); return; }
      if(typeof toast==='function') toast('Belum ada kosakata yang jatuh tempo untuk review.');
      return;
    }
    const routes={journey:'map',dashboard:'dashboard',quest:'game',dictionary:'kamus'};
    if(routes[action] && typeof go==='function') go(routes[action]);
  }

  document.querySelectorAll('[data-ardyil-120-action]').forEach(button => {
    button.addEventListener('click', () => runAction(button.getAttribute('data-ardyil-120-action')));
  });
  document.querySelectorAll('[data-ardyil-120-theme]').forEach(button => {
    button.addEventListener('click', () => {
      const setting=byId('ardyilThemeSetting');
      if(!setting) return;
      const theme=button.getAttribute('data-ardyil-120-theme');
      setting.value=theme;
      if(typeof state!=='undefined' && state) state.designTheme=theme;
      if(typeof applyExperiencePreferences==='function') applyExperiencePreferences();
      if(typeof save==='function') save();
      else setting.dispatchEvent(new Event('change',{bubbles:true}));
      if(typeof toast==='function') toast('Tema ARDYIL diperbarui.');
      renderArdyil120ControlCenter();
    });
  });

  function wrapRefresh(name){
    const original=window[name];
    if(typeof original!=='function' || original.__ardyil120Wrapped) return;
    const wrapped=function(){
      const result=original.apply(this,arguments);
      window.requestAnimationFrame(renderArdyil120ControlCenter);
      return result;
    };
    wrapped.__ardyil120Wrapped=true;
    window[name]=wrapped;
  }
  ['renderStats','renderHomeFeed','go'].forEach(wrapRefresh);
  window.renderArdyil120ControlCenter=renderArdyil120ControlCenter;
  window.addEventListener('focus',renderArdyil120ControlCenter);
  window.setTimeout(renderArdyil120ControlCenter,120);
})();
</script>
"""

def fail(message: str) -> None:
    raise SystemExit(f"::error::ARDYIL 120.0 upgrade failed: {message}")

def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: apply-120-upgrade.py <packaged-index.html>")
    path=Path(sys.argv[1])
    if not path.is_file():
        fail(f"Packaged HTML not found: {path}")
    html=path.read_text(encoding="utf-8")

    if 'id="ardyil-120-command-center"' in html or 'id="ardyil120CommandCenter"' in html:
        fail("The ARDYIL 120.0 upgrade appears to have been applied already.")
    if html.count(VERSION_LABEL_OLD)!=1:
        fail("Expected exactly one visible 57.2 version label before upgrade.")
    if html.count(HOME_ANCHOR)!=1:
        fail("Could not identify the unique Home focus checklist insertion point.")
    if html.rfind("</body>")<0:
        fail("The closing body element was not found.")

    html=html.replace(VERSION_LABEL_OLD,VERSION_LABEL_NEW,1)
    html=html.replace(HOME_ANCHOR,SECTION+"\n"+HOME_ANCHOR,1)
    head_close=html.find("</head>")
    if head_close<0:
        fail("The document head is incomplete.")
    html=html[:head_close]+STYLE+"\n"+html[head_close:]
    body_close=html.rfind("</body>")
    html=html[:body_close]+SCRIPT+"\n"+html[body_close:]

    if 'id="ardyil-120-command-center"' not in html:
        fail("The new responsive design stylesheet was not injected.")
    if 'id="ardyil120CommandCenter"' not in html or 'id="ardyil-120-command-center-script"' not in html:
        fail("The Learning Control Center markup or script is missing.")
    if VERSION_LABEL_NEW not in html:
        fail("The visible application version is not 120.0.")

    path.write_text(html,encoding="utf-8")
    print("ARDYIL 120.0 upgrade applied: adaptive learning command center, theme shortcuts, refreshed quick navigation, and responsive contrast-aware styling.")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
