#!/usr/bin/env python3
"""Apply ARDYIL's Duolingo-inspired navigation and local weekly leaderboard to packaged HTML."""
from pathlib import Path
import sys

STYLE = r"""
<style id="ardyil-duolingo-integration-css">
/* ARDYIL 57.2 — six-tab navigation, compact Back control, and local weekly leaderboard */
#ardyilQuickAccess{display:none!important}
#home-quick-launch [data-ardyil-launch="dashboard"]{display:none!important}
/* Reserve room for one compact Back control and the single six-tab navigation bar. */
html{scroll-padding-bottom:calc(112px + env(safe-area-inset-bottom,0px))}
.app{padding-bottom:calc(120px + var(--safe,0px))!important}
#ardyilNavDock{left:12px!important;right:auto!important;bottom:calc(88px + env(safe-area-inset-bottom,0px))!important;width:44px!important;transform:none!important;gap:0!important;z-index:46!important}
#ardyilNavDock #ardyilHomeAction.ardyil-nav-home{display:none!important}
#ardyilNavDock .ardyil-nav-action{width:44px!important;height:44px!important;min-height:44px!important;flex:0 0 44px!important;padding:0!important;border-radius:50%!important;display:grid!important;place-items:center!important;font-size:0!important;line-height:1!important}
#ardyilBackAction::before{content:"←";font-size:20px;font-weight:950;line-height:1}
.bottomnav.ardyil-bottomnav{
  display:grid!important;grid-template-columns:repeat(6,minmax(0,1fr))!important;
  position:fixed;left:50%;right:auto;bottom:calc(8px + var(--safe,0px));
  transform:translateX(-50%);width:calc(100% - 16px);max-width:760px;
  z-index:45;padding:6px 3px calc(7px + var(--safe,0px));gap:2px;
  border:1px solid var(--line);border-radius:22px;
  background:color-mix(in srgb,var(--paper) 94%,transparent);
  box-shadow:0 12px 34px rgba(20,16,35,.20);backdrop-filter:blur(18px);
}
.ardyil-bottomnav .navbtn{
  min-width:0;min-height:58px;padding:4px 2px;border:0;border-radius:15px;
  display:flex;flex-direction:column;align-items:center;justify-content:center;
  gap:3px;background:transparent;color:var(--muted);font-size:9px;font-weight:850;
}
.ardyil-bottomnav .navbtn .nicon{
  width:37px;height:29px;display:grid;place-items:center;border-radius:10px;
  color:var(--muted);background:transparent;font-size:0;
}
.ardyil-bottomnav .navbtn .nicon svg{
  width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:1.8;
  stroke-linecap:round;stroke-linejoin:round;
}
.ardyil-bottomnav .navbtn .nav-label{font-size:9px;line-height:1.2;color:inherit}
.ardyil-bottomnav .navbtn.active{color:var(--accent,#9c7b4b);background:var(--accent-soft,rgba(180,145,90,.12))}
.ardyil-bottomnav .navbtn.active .nicon{color:var(--accent,#9c7b4b)}
.ardyil-bottomnav .navbtn:focus-visible{outline:3px solid var(--accent,#9c7b4b);outline-offset:2px}
#page-leaderboard .ardyil-lb-hero{
  padding:20px;border:1px solid var(--line);border-radius:23px;
  background:linear-gradient(135deg,var(--paper),var(--bg));
  box-shadow:var(--shadow);margin:12px 0 16px;
}
#page-leaderboard .ardyil-lb-kicker{font-size:10px;letter-spacing:.13em;font-weight:900;color:var(--accent)}
#page-leaderboard .ardyil-lb-hero h2{margin:8px 0 5px;font-size:24px;line-height:1.2;color:var(--ink)}
#page-leaderboard .ardyil-lb-hero p{margin:0;color:var(--muted);font-size:12px;line-height:1.65}
#page-leaderboard .ardyil-lb-period{margin-top:15px;padding:10px 12px;border:1px solid var(--line);border-radius:14px;background:var(--paper);font-size:11px;font-weight:850;color:var(--ink)}
#page-leaderboard .ardyil-lb-summary{margin:12px 0;padding:12px 14px;border-radius:15px;background:var(--accent-soft);color:var(--ink);font-size:12px;font-weight:800}
#page-leaderboard .ardyil-lb-list{display:grid;gap:9px;margin-top:12px}
#page-leaderboard .ardyil-lb-row{
  display:grid;grid-template-columns:38px minmax(0,1fr) auto;align-items:center;gap:10px;
  padding:12px;border:1px solid var(--line);border-radius:16px;background:var(--paper);
}
#page-leaderboard .ardyil-lb-row.is-me{border-color:var(--accent);box-shadow:0 0 0 1px var(--accent-soft)}
#page-leaderboard .ardyil-lb-rank{
  width:34px;height:34px;border-radius:12px;display:grid;place-items:center;
  background:var(--accent-soft);color:var(--ink);font-weight:950;font-size:13px;
}
#page-leaderboard .ardyil-lb-name{min-width:0;color:var(--ink);font-size:12px;font-weight:900;overflow-wrap:anywhere}
#page-leaderboard .ardyil-lb-note{display:block;margin-top:3px;color:var(--muted);font-size:10px;font-weight:600}
#page-leaderboard .ardyil-lb-xp{white-space:nowrap;text-align:right;color:var(--ink);font-size:13px;font-weight:950}
#page-leaderboard .ardyil-lb-xp small{display:block;color:var(--muted);font-size:9px;font-weight:700}
#page-leaderboard .ardyil-lb-empty{padding:22px;text-align:center;border:1px dashed var(--line);border-radius:16px;color:var(--muted);font-size:12px;line-height:1.65}
#page-leaderboard .ardyil-lb-privacy{margin:13px 2px 0;color:var(--muted);font-size:10px;line-height:1.65}
@media(max-width:390px){
  .ardyil-bottomnav{width:calc(100% - 12px);padding-left:2px;padding-right:2px}
  .ardyil-bottomnav .navbtn{min-height:56px}
  .ardyil-bottomnav .navbtn .nav-label{font-size:8px}
  #page-leaderboard .ardyil-lb-row{grid-template-columns:34px minmax(0,1fr) auto;gap:7px;padding:10px}
}
@media(prefers-reduced-motion:reduce){
  .ardyil-bottomnav .navbtn{transition:none!important;transform:none!important}
}
</style>
"""

PAGE = r"""
<section class="page" id="page-leaderboard" aria-labelledby="ardyilLeaderboardTitle">
  <div class="eyebrow">WEEKLY LEARNING LEAGUE</div>
  <h1 class="page-title" id="ardyilLeaderboardTitle">Peringkat Belajar</h1>
  <p class="page-intro">Lihat konsistensi belajar berdasarkan XP yang dikumpulkan selama minggu berjalan.</p>
  <div class="ardyil-lb-hero">
    <span class="ardyil-lb-kicker">ARDYIL · LOCAL LEARNING LEAGUE</span>
    <h2>Belajar konsisten, berkembang bersama.</h2>
    <p>Peringkat diurutkan dari XP mingguan yang tercatat pada profil ARDYIL di perangkat ini.</p>
    <div class="ardyil-lb-period" id="ardyilLeaderboardWeek">Menghitung periode minggu ini…</div>
  </div>
  <div class="ardyil-lb-summary" id="ardyilLeaderboardSummary" role="status" aria-live="polite">Peringkat akan diperbarui setelah aktivitas belajar memperoleh XP.</div>
  <div class="surface" style="padding:14px">
    <div class="sectionhead" style="margin:0 0 10px"><h2>Urutan XP mingguan</h2><span>RESET SETIAP SENIN</span></div>
    <div class="ardyil-lb-list" id="ardyilLeaderboardList" role="list" aria-label="Peringkat XP mingguan">
      <div class="ardyil-lb-empty">Selesaikan pelajaran atau latihan untuk mulai mengumpulkan XP mingguan.</div>
    </div>
  </div>
  <p class="ardyil-lb-privacy">Privasi: data peringkat hanya membaca profil dan riwayat XP lokal. Tidak ada data yang dikirim ke server. Peringkat global dan teman online memerlukan layanan akun/server yang belum disediakan pada mode offline.</p>
</section>
"""

NAV = r"""
<nav class="bottomnav ardyil-bottomnav" id="ardyilBottomNav" aria-label="Navigasi utama ARDYIL">
  <button type="button" class="navbtn" data-page="home" data-go="home" aria-label="Beranda">
    <span class="nicon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1V10Z"/></svg></span><span class="nav-label">Beranda</span>
  </button>
  <button type="button" class="navbtn" data-page="map" data-go="map" aria-label="Jalur belajar">
    <span class="nicon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 19V5l5-2 6 2 5-2v14l-5 2-6-2-5 2Z"/><path d="M9 3v14M15 5v14"/></svg></span><span class="nav-label">Belajar</span>
  </button>
  <button type="button" class="navbtn" data-page="belajar" data-go="belajar" data-mode="quiz" aria-label="Latihan">
    <span class="nicon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 7h16M4 17h16M7 4v6M17 14v6"/><circle cx="7" cy="7" r="2"/><circle cx="17" cy="17" r="2"/></svg></span><span class="nav-label">Latihan</span>
  </button>
  <button type="button" class="navbtn" data-page="leaderboard" data-go="leaderboard" aria-label="Peringkat">
    <span class="nicon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0V4Z"/><path d="M7 7H4v2a4 4 0 0 0 4 4M17 7h3v2a4 4 0 0 1-4 4"/></svg></span><span class="nav-label">Peringkat</span>
  </button>
  <button type="button" class="navbtn" data-page="jelajah" data-go="jelajah" aria-label="Misi dan quests">
    <span class="nicon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3 14.2 8.2 20 9l-4.2 4 1 5.8L12 16l-4.8 2.8 1-5.8L4 9l5.8-.8L12 3Z"/></svg></span><span class="nav-label">Misi</span>
  </button>
  <button type="button" class="navbtn" data-page="profil" data-go="profil" aria-label="Profil">
    <span class="nicon" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg></span><span class="nav-label">Profil</span>
  </button>
</nav>
"""

SCRIPT = r"""
<script id="ardyil-duolingo-integration-js">
(function(){
  'use strict';
  function mondayStart(date){
    return new Date(date.getFullYear(),date.getMonth(),date.getDate()-((date.getDay()+6)%7));
  }
  function localDateLabel(date){
    try{return new Intl.DateTimeFormat('id-ID',{day:'numeric',month:'short'}).format(date);}
    catch(error){return date.getDate()+'/'+(date.getMonth()+1);}
  }
  function renderLocalLeaderboard(){
    var list=document.getElementById('ardyilLeaderboardList');
    var week=document.getElementById('ardyilLeaderboardWeek');
    var summary=document.getElementById('ardyilLeaderboardSummary');
    if(!list||!week||!summary)return;
    var start=mondayStart(new Date());
    var end=new Date(start.getFullYear(),start.getMonth(),start.getDate()+6);
    var startMs=start.getTime();
    week.textContent='Periode '+localDateLabel(start)+' – '+localDateLabel(end);
    var accounts=(typeof accountDb!=='undefined'&&accountDb&&typeof accountDb==='object')?Object.entries(accountDb):[];
    var rows=accounts.map(function(pair){
      var username=pair[0],account=pair[1]||{};
      var accountState=account.state&&typeof account.state==='object'?account.state:{};
      var events=Array.isArray(accountState.xpEvents)?accountState.xpEvents:[];
      var weeklyXp=events.reduce(function(total,event){
        var at=event&&typeof event.at==='number'?event.at:Date.parse(event&&event.at?event.at:'');
        var amount=Math.max(0,Number(event&&event.xp)||0);
        return Number.isFinite(at)&&at>=startMs&&at<=Date.now()?total+amount:total;
      },0);
      var profile=account.profile&&typeof account.profile==='object'?account.profile:{};
      var displayName=String(profile.displayName||profile.fullName||username).trim()||username;
      return {username:username,name:displayName,weeklyXp:weeklyXp};
    }).filter(function(row){return row.weeklyXp>0||row.username===activeAccountId;});
    rows.sort(function(a,b){return b.weeklyXp-a.weeklyXp||a.name.localeCompare(b.name,'id');});
    list.replaceChildren();
    if(!rows.length){
      var empty=document.createElement('div');
      empty.className='ardyil-lb-empty';
      empty.textContent='Belum ada XP minggu ini. Mulai satu pelajaran atau latihan untuk masuk ke papan peringkat.';
      list.appendChild(empty);
      summary.textContent='Belum ada aktivitas yang memperoleh XP pada minggu berjalan.';
      return;
    }
    var mine=rows.findIndex(function(row){return row.username===activeAccountId;});
    summary.textContent=mine>=0
      ?'Posisimu saat ini: #'+(mine+1)+' dari '+rows.length+' profil lokal · '+rows[mine].weeklyXp.toLocaleString('id-ID')+' XP minggu ini.'
      :'Terdapat '+rows.length+' profil lokal yang sudah memperoleh XP minggu ini.';
    rows.forEach(function(row,index){
      var item=document.createElement('div');
      item.className='ardyil-lb-row'+(row.username===activeAccountId?' is-me':'');
      item.setAttribute('role','listitem');
      var rank=document.createElement('span');
      rank.className='ardyil-lb-rank';
      rank.textContent=String(index+1).padStart(2,'0');
      var identity=document.createElement('div');
      identity.className='ardyil-lb-name';
      identity.textContent=row.name;
      var note=document.createElement('small');
      note.className='ardyil-lb-note';
      note.textContent=row.username===activeAccountId?'Profil aktif':'Profil pada perangkat ini';
      identity.appendChild(note);
      var xp=document.createElement('div');
      xp.className='ardyil-lb-xp';
      xp.textContent=row.weeklyXp.toLocaleString('id-ID')+' XP';
      var xpNote=document.createElement('small');
      xpNote.textContent='minggu ini';
      xp.appendChild(xpNote);
      item.append(rank,identity,xp);
      list.appendChild(item);
    });
  }
  window.renderArdyilLocalLeaderboard=renderLocalLeaderboard;
  var rankButton=document.querySelector('#ardyilBottomNav .navbtn[data-page="leaderboard"]');
  if(rankButton)rankButton.addEventListener('click',function(){window.setTimeout(renderLocalLeaderboard,0);});
  document.addEventListener('visibilitychange',function(){
    var page=document.getElementById('page-leaderboard');
    if(!document.hidden&&page&&page.classList.contains('active'))renderLocalLeaderboard();
  });
  renderLocalLeaderboard();
})();
</script>
"""

def replace_once(source: str, old: str, new: str, label: str) -> str:
    if new in source:
        return source
    if old not in source:
        raise SystemExit("Tidak dapat memasang integrasi: penanda sumber tidak ditemukan (" + label + ").")
    return source.replace(old, new, 1)

def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: integrate-duolingo-system.py <packaged-index.html>")
    path = Path(sys.argv[1])
    if not path.is_file():
        raise SystemExit("File HTML aplikasi tidak ditemukan: " + str(path))
    html = path.read_text(encoding="utf-8")
    if 'id="ardyil-duolingo-integration-css"' not in html:
        if "</head>" not in html:
            raise SystemExit("Tag </head> tidak ditemukan.")
        html = html.replace("</head>", STYLE + "\n</head>", 1)
    if 'id="page-leaderboard"' not in html:
        if "</main>" not in html:
            raise SystemExit("Titik sisip halaman utama tidak ditemukan.")
        html = html.replace("</main>", PAGE + "\n</main>", 1)
    if 'id="ardyilBottomNav"' not in html:
        marker = '<div class="modalwrap"'
        if marker not in html:
            raise SystemExit("Titik sisip navigasi utama tidak ditemukan.")
        html = html.replace(marker, NAV + "\n" + marker, 1)
    html = replace_once(
        html,
        "function award(xp,coins=0){state.xp+=xp;state.coins+=coins;save();",
        "function award(xp,coins=0){"
        "if(!Array.isArray(state.xpEvents))state.xpEvents=[];"
        "state.xpEvents.push({at:Date.now(),xp:Math.max(0,Number(xp)||0)});"
        "if(state.xpEvents.length>500)state.xpEvents=state.xpEvents.slice(-500);"
        "state.xp+=xp;state.coins+=coins;save();",
        "weekly XP ledger",
    )
    if 'id="ardyil-duolingo-integration-js"' not in html:
        if "</body>" not in html:
            raise SystemExit("Tag </body> tidak ditemukan.")
        body_close = html.rfind("</body>")
        if body_close < 0:
            raise SystemExit("Penutup body HTML tidak ditemukan.")
        html = html[:body_close] + SCRIPT + "\n" + html[body_close:]
    required = [
        'id="ardyilBottomNav"', 'data-page="home"', 'data-page="map"', 'data-page="belajar"',
        'data-page="leaderboard"', 'data-page="jelajah"', 'data-page="profil"',
        'id="page-leaderboard"', "state.xpEvents.push({at:Date.now()",
        "window.renderArdyilLocalLeaderboard=renderLocalLeaderboard",
    ]
    missing = [token for token in required if token not in html]
    if missing:
        raise SystemExit("Integrasi ARDYIL belum lengkap: " + ", ".join(missing))
    path.write_text(html, encoding="utf-8")
    print("ARDYIL 57.2 navigation: PASS — six main tabs, compact Back control, weekly local XP leaderboard, and XP event ledger.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
