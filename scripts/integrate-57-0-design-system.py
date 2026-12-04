#!/usr/bin/env python3
"""Apply the ARDYIL 57.0 accessible design system and offline sound palette."""
from pathlib import Path
import sys

STYLE = r"""
<style id="ardyil-57-0-design-system">
/* ARDYIL 57.0 — simple, readable, touch-friendly interface */
body[data-ardyil-theme]{
  --ardyil-ui-font:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  --ardyil-action-bg:#76501f;
  --ardyil-action-fg:#ffffff;
  --ardyil-action-shadow:#553914;
  font-family:var(--ardyil-ui-font)!important;
  font-size:16px!important;
  line-height:1.62!important;
}
body[data-ardyil-theme="ivory"]{
  --ink:#292437;--muted:#6c6474;--line:#e5dccd;
  --accent:#89632e;--accent-soft:#f2e9d8;
  --ardyil-action-bg:#76501f;--ardyil-action-fg:#ffffff;--ardyil-action-shadow:#553914;
}
body[data-ardyil-theme="midnight"]{
  --ink:#f7f2e8;--muted:#c8c1ce;--line:#403a4d;
  --accent:#e8cf98;--accent-soft:#393342;
  --ardyil-action-bg:#e8cf98;--ardyil-action-fg:#241e2c;--ardyil-action-shadow:#b79b62;
}
body[data-ardyil-theme="amethyst"]{
  --ink:#f8f1fb;--muted:#d0c3dc;--line:#51405e;
  --accent:#e2c2f3;--accent-soft:#44334f;
  --ardyil-action-bg:#d9b2ed;--ardyil-action-fg:#2c1d36;--ardyil-action-shadow:#ad82c5;
}
body[data-ardyil-theme] button,
body[data-ardyil-theme] input,
body[data-ardyil-theme] select,
body[data-ardyil-theme] textarea{font-family:var(--ardyil-ui-font)}
body[data-ardyil-theme] .page-title{
  font-family:var(--ardyil-ui-font)!important;color:var(--ink)!important;
  font-size:clamp(30px,6vw,37px)!important;line-height:1.18!important;
  font-weight:850!important;letter-spacing:-.035em!important;
}
body[data-ardyil-theme] .sectionhead h2,
body[data-ardyil-theme] .surface h3,
body[data-ardyil-theme] .feature b,
body[data-ardyil-theme] .lesson-text b{
  font-family:var(--ardyil-ui-font)!important;color:var(--ink)!important;
  line-height:1.35!important;
}
body[data-ardyil-theme] .sectionhead h2{font-size:clamp(20px,4.5vw,24px)!important;font-weight:850!important}
body[data-ardyil-theme] .surface h3{font-size:18px!important;font-weight:800!important}
body[data-ardyil-theme] .page-intro{color:var(--muted)!important;font-size:15px!important;line-height:1.72!important}
body[data-ardyil-theme] .muted,
body[data-ardyil-theme] .feature p,
body[data-ardyil-theme] .lesson-text small,
body[data-ardyil-theme] .setting small,
body[data-ardyil-theme] .drawer-link small,
body[data-ardyil-theme] .notification-item p,
body[data-ardyil-theme] .notification-item small,
body[data-ardyil-theme] .stat small{
  color:var(--muted)!important;font-size:13px!important;line-height:1.6!important;
}
body[data-ardyil-theme] .feature p,
body[data-ardyil-theme] .lesson-text small{font-size:13px!important}
body[data-ardyil-theme] .eyebrow,
body[data-ardyil-theme] .brandtag,
body[data-ardyil-theme] .sectionhead span{
  font-family:var(--ardyil-ui-font)!important;font-weight:850!important;
}
body[data-ardyil-theme] .btn{
  min-height:46px!important;padding:12px 16px!important;
  border:1px solid transparent!important;border-radius:14px!important;
  font-family:var(--ardyil-ui-font)!important;font-size:14px!important;
  line-height:1.25!important;font-weight:800!important;letter-spacing:0!important;
  box-shadow:0 2px 0 rgba(25,20,38,.10)!important;
  transition:background-color .16s ease,border-color .16s ease,transform .12s ease,box-shadow .16s ease!important;
}
body[data-ardyil-theme] .btn.primary{
  background:var(--ardyil-action-bg)!important;color:var(--ardyil-action-fg)!important;
  border-color:var(--ardyil-action-bg)!important;box-shadow:0 3px 0 var(--ardyil-action-shadow)!important;
}
body[data-ardyil-theme] .btn.soft,
body[data-ardyil-theme] .btn.ghost{
  background:var(--accent-soft)!important;color:var(--ink)!important;border-color:var(--line)!important;
}
body[data-ardyil-theme] .btn.mint{background:#dff7eb!important;color:#17654f!important;border-color:#bfe8d4!important}
body[data-ardyil-theme] .btn.danger{background:#fff0f2!important;color:#9e2944!important;border-color:#f0cbd3!important}
body[data-ardyil-theme] .btn.dark{background:#262239!important;color:#fff!important}
body[data-ardyil-theme] .btn.white{background:#fff!important;color:#176b59!important;border-color:#e4eee9!important}
body[data-ardyil-theme] .btn.glass{background:#ffffff22!important;color:#fff!important;border-color:#ffffff55!important}
body[data-ardyil-theme] .btn:disabled{opacity:.56!important;cursor:not-allowed!important;transform:none!important}
body[data-ardyil-theme] .btn:active:not(:disabled){transform:translateY(1px)!important}
body[data-ardyil-theme] .iconbtn,
body[data-ardyil-theme] .close{min-width:44px!important;min-height:44px!important;display:inline-grid;place-items:center;border-radius:13px!important}
body[data-ardyil-theme] .pill{min-height:42px!important;padding:9px 14px!important;font-family:var(--ardyil-ui-font)!important;font-size:12px!important;font-weight:800!important}
body[data-ardyil-theme] .quiz-choice{
  min-height:50px!important;padding:13px 15px!important;border-radius:14px!important;
  font-size:14px!important;line-height:1.45!important;color:var(--ink)!important;
}
body[data-ardyil-theme] .feature,
body[data-ardyil-theme] .lesson-card,
body[data-ardyil-theme] .region{min-height:76px!important;border-radius:18px!important}
body[data-ardyil-theme] .feature b,
body[data-ardyil-theme] .lesson-text b{font-size:15px!important;font-weight:800!important}
body[data-ardyil-theme] .drawer-link{min-height:50px!important}
body[data-ardyil-theme] .field,
body[data-ardyil-theme] .search,
body[data-ardyil-theme] input:not([type="checkbox"]):not([type="radio"]):not([type="range"]){
  min-height:46px;font-size:14px;line-height:1.45;
}
body[data-ardyil-theme] textarea.field{min-height:96px}
body[data-ardyil-theme] .setting{gap:12px;padding:15px 0}
body[data-ardyil-theme] .setting b{font-size:14px;line-height:1.45;color:var(--ink)}
body[data-ardyil-theme] .actions{gap:10px;align-items:stretch}
body[data-ardyil-theme] .actions>.btn{flex:1 1 140px}
body[data-ardyil-theme] button:focus-visible{outline:3px solid var(--accent)!important;outline-offset:3px!important}
body[data-ardyil-theme] #ardyilBottomNav .navbtn{
  min-height:60px!important;min-width:0!important;padding:5px 3px!important;
  border-radius:16px!important;font-family:var(--ardyil-ui-font)!important;
  font-size:11px!important;font-weight:850!important;line-height:1.2!important;
}
body[data-ardyil-theme] #ardyilBottomNav .navbtn .nicon{width:40px!important;height:31px!important;border-radius:11px!important}
body[data-ardyil-theme] #ardyilBottomNav .navbtn .nav-label{font-size:10px!important;line-height:1.2!important}
body[data-ardyil-theme] .ardyil-sound-preview{
  display:flex;flex-wrap:wrap;align-items:center;gap:7px;margin-top:10px;
  padding-top:10px;border-top:1px solid var(--line);
}
body[data-ardyil-theme] .ardyil-sound-preview-label{
  flex:0 0 100%;font-size:12px!important;font-weight:800;color:var(--muted)!important;
}
body[data-ardyil-theme] .ardyil-sound-preview .btn.sound-chip{
  min-height:38px!important;padding:8px 11px!important;border-radius:12px!important;
  font-size:12px!important;flex:0 0 auto;
}
@media(max-width:390px){
  body[data-ardyil-theme] .btn{padding:11px 13px!important;font-size:13px!important}
  body[data-ardyil-theme] .page-intro{font-size:14px!important}
  body[data-ardyil-theme] .setting{align-items:flex-start}
  body[data-ardyil-theme] #ardyilBottomNav .navbtn{min-height:58px!important}
}
@media(prefers-reduced-motion:reduce){
  body[data-ardyil-theme] .btn{transition:none!important}
  body[data-ardyil-theme] .btn:active:not(:disabled){transform:none!important}
}
</style>
"""

PREVIEW = r"""
<div class="ardyil-sound-preview" role="group" aria-label="Pratinjau efek suara ARDYIL">
  <span class="ardyil-sound-preview-label">Contoh efek suara</span>
  <button class="btn soft sound-chip" type="button" data-sfx="tap" aria-label="Pratinjau suara klik">Klik</button>
  <button class="btn soft sound-chip" type="button" data-sfx="correct" aria-label="Pratinjau jawaban benar">Benar</button>
  <button class="btn soft sound-chip" type="button" data-sfx="wrong" aria-label="Pratinjau jawaban salah">Coba lagi</button>
  <button class="btn soft sound-chip" type="button" data-sfx="mission" aria-label="Pratinjau misi">Misi</button>
  <button class="btn soft sound-chip" type="button" data-sfx="achievement" aria-label="Pratinjau pencapaian">Pencapaian</button>
  <button class="btn soft sound-chip" type="button" data-sfx="unlock" aria-label="Pratinjau membuka level">Level terbuka</button>
</div>
"""

AUDIO_SYSTEM = r"""
let ardyilAudioContext=null;
function playUiSound(kind){
 if(typeof state!=='undefined'&&state.effectsEnabled===false)return;
 const requestedVolume=Number(state.effectsVolume??80);
 const volume=Math.max(0,Math.min(100,Number.isFinite(requestedVolume)?requestedVolume:80))/100;
 if(volume<=0)return;
 const AudioCtor=window.AudioContext||window.webkitAudioContext;
 if(!AudioCtor)return;
 try{
  if(!ardyilAudioContext)ardyilAudioContext=new AudioCtor();
  const ctx=ardyilAudioContext;
  if(ctx.state==='suspended')ctx.resume().catch(()=>{});
  const sounds={
   tap:{notes:[540],wave:'sine',duration:.08,spacing:.045,gain:.08},
   nav:{notes:[440,587],wave:'sine',duration:.11,spacing:.06,gain:.10},
   map:{notes:[392,494,659],wave:'triangle',duration:.12,spacing:.065,gain:.11},
   open:{notes:[659,784],wave:'sine',duration:.12,spacing:.06,gain:.10},
   lesson:{notes:[523,587,698],wave:'triangle',duration:.13,spacing:.065,gain:.11},
   panel:{notes:[392,494,587],wave:'sine',duration:.12,spacing:.065,gain:.10},
   bookmark:{notes:[659,880],wave:'sine',duration:.15,spacing:.07,gain:.10},
   coin:{notes:[784,988],wave:'triangle',duration:.14,spacing:.065,gain:.11},
   xp:{notes:[523,659,880],wave:'sine',duration:.14,spacing:.065,gain:.11},
   success:{notes:[523,659,784],wave:'triangle',duration:.15,spacing:.07,gain:.11},
   error:{notes:[220,175],wave:'triangle',duration:.16,spacing:.08,gain:.10},
   intro:{notes:[440,554,659],wave:'sine',duration:.17,spacing:.09,gain:.10},
   complete:{notes:[523,698,880],wave:'triangle',duration:.16,spacing:.075,gain:.11},
   correct:{notes:[523,659,784],wave:'sine',duration:.12,spacing:.06,gain:.12},
   wrong:{notes:[196,165],wave:'triangle',duration:.17,spacing:.085,gain:.10},
   reveal:{notes:[587,740],wave:'sine',duration:.13,spacing:.065,gain:.10},
   chat:{notes:[440,587],wave:'sine',duration:.12,spacing:.07,gain:.09},
   step:{notes:[440,523],wave:'triangle',duration:.11,spacing:.06,gain:.09},
   quizpass:{notes:[523,659,784,1047],wave:'sine',duration:.16,spacing:.065,gain:.11},
   level:{notes:[392,494,659,784],wave:'triangle',duration:.17,spacing:.075,gain:.11},
   celebrate:{notes:[523,659,784,1047],wave:'sine',duration:.18,spacing:.07,gain:.12},
   streak:{notes:[659,784,988],wave:'triangle',duration:.15,spacing:.07,gain:.11},
   mission:{notes:[392,523,659],wave:'sine',duration:.13,spacing:.07,gain:.10},
   achievement:{notes:[523,659,784,988],wave:'triangle',duration:.19,spacing:.075,gain:.12},
   unlock:{notes:[440,554,659,880],wave:'sine',duration:.17,spacing:.075,gain:.11},
   notification:{notes:[740,880],wave:'triangle',duration:.12,spacing:.08,gain:.085},
   hint:{notes:[587,740],wave:'triangle',duration:.12,spacing:.075,gain:.085},
   toggle:{notes:[480,640],wave:'sine',duration:.09,spacing:.05,gain:.075},
   back:{notes:[600,470],wave:'sine',duration:.10,spacing:.06,gain:.075},
   reward:{notes:[660,880,990],wave:'triangle',duration:.16,spacing:.07,gain:.11}
  };
  const sound=sounds[kind]||sounds.tap;
  sound.notes.forEach((frequency,index)=>{
   const start=ctx.currentTime+index*sound.spacing;
   const oscillator=ctx.createOscillator(),gainNode=ctx.createGain();
   oscillator.type=sound.wave;
   oscillator.frequency.setValueAtTime(frequency,start);
   gainNode.gain.setValueAtTime(.0001,start);
   gainNode.gain.exponentialRampToValueAtTime(Math.max(.0001,sound.gain*volume),start+.014);
   gainNode.gain.exponentialRampToValueAtTime(.0001,start+sound.duration);
   oscillator.connect(gainNode);gainNode.connect(ctx.destination);
   oscillator.start(start);oscillator.stop(start+sound.duration+.01);
  });
 }catch(error){}
}
document.addEventListener('click',event=>{
 const button=event.target.closest('button,[role="button"]');
 if(!button||button.disabled)return;
 let kind=button.dataset.sfx||'tap';
 if(button.dataset.page)kind='nav';
 if(button.dataset.journeyLesson)kind='map';
 if(button.id==='splashNext'||button.id==='splashPrev')kind='intro';
 if(button.id==='completeLesson'||button.id==='savePlacementResult')kind='complete';
 if(button.id==='dailyStartQuiz'||button.id==='dailyStartReview'||button.id==='dailyStartStory')kind='mission';
 if(/achievement|trophy/i.test(button.id||''))kind='achievement';
 if(/unlock/i.test(button.id||''))kind='unlock';
 playUiSound(kind);
},true);
"""

def apply(source: str) -> str:
    if 'id="ardyil-57-0-design-system"' not in source:
        close = source.rfind("</body>")
        if close < 0:
            raise SystemExit("Closing body tag is missing.")
        source = source[:close] + STYLE + "\n" + source[close:]

    sound_button = '<button class="btn soft" id="soundTestButton" type="button">Uji suara</button>'
    if 'class="ardyil-sound-preview"' not in source:
        if sound_button not in source:
            raise SystemExit("Sound settings anchor is missing; refusing to append detached controls.")
        source = source.replace(sound_button, sound_button + PREVIEW, 1)

    old_start = source.find("let ardyilAudioContext=null;")
    if old_start >= 0 and "achievement:{notes:" not in source[old_start:]:
        old_end = source.find("},true);", old_start)
        if old_end < 0:
            raise SystemExit("Original sound event listener could not be located.")
        source = source[:old_start] + AUDIO_SYSTEM + source[old_end + len("},true);"):]
    elif "function playUiSound(kind)" not in source:
        raise SystemExit("The existing sound engine was not found; audio core must be preserved.")

    source = source.replace("ARDYIL OFFLINE EDITION · 56.8", "ARDYIL OFFLINE EDITION · 57.0", 1)
    return source

def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: integrate-57-0-design-system.py <packaged-index.html>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        raise SystemExit(f"Packaged HTML not found: {path}")
    original = path.read_text(encoding="utf-8")
    updated = apply(original)
    if updated == original:
        print("ARDYIL 57.0 design system already present; no duplicate patch applied.")
    else:
        path.write_text(updated, encoding="utf-8")
        print("ARDYIL 57.0 design tokens, touch-friendly controls, readable typography, and sound previews integrated.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
