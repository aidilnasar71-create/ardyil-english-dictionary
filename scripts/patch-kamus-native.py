#!/usr/bin/env python3
from pathlib import Path
import json
import re
import sys
p=Path(sys.argv[1]);s=p.read_text(encoding="utf-8")
def replace_between(source,start,end,replacement):
    a=source.find(start)
    if a<0: raise SystemExit("Missing anchor: "+start)
    b=source.find(end,a)
    if b<0: raise SystemExit("Missing end anchor: "+end)
    return source[:a]+replacement+source[b:]
audio=r"""
function speak(text,multiplier=1,repeats=1){
 text=String(text||'').trim();if(!text)return showToast('Masukkan kalimat yang ingin didengarkan.');
 const base=Number($('practiceRate').value||.85);const rate=Math.max(.5,Math.min(1.25,base*multiplier));
 if(window.ArdyilNative&&typeof window.ArdyilNative.speak==='function'){window.ArdyilNative.speak(text,$('accentSelect').value||'en-US',rate,repeats);return;}
 if(!('speechSynthesis'in window)||!window.SpeechSynthesisUtterance)return showToast('Suara tidak didukung pada browser ini.');
 const synth=window.speechSynthesis;synth.cancel();const voice=currentVoice();
 if($('offlineVoiceOnly').checked&&!voice){showToast('Paket suara English offline belum tersedia di HP.');return;}
 for(let i=0;i<repeats;i++){const u=new SpeechSynthesisUtterance(text);u.lang=$('accentSelect').value||'en-US';if(voice)u.voice=voice;u.rate=rate;u.onerror=()=>showToast('Suara gagal diputar. Periksa layanan Text-to-Speech.');synth.speak(u);}
}
function stopSpeech(){if(window.ArdyilNative&&typeof window.ArdyilNative.stopSpeech==='function')window.ArdyilNative.stopSpeech();if(window.speechSynthesis)window.speechSynthesis.cancel();showToast('Audio dihentikan.');}
window.ardyilNativeSpeechError=function(message){showToast(message||'Layanan suara belum siap.');};
window.ardyilNativeMicReady=function(){$('micStatus').textContent='Izin mikrofon Android aktif ✓';$('recordState').textContent='Mikrofon siap. Tekan Mulai rekam.';$('micHelp').hidden=true;showToast('Mikrofon siap digunakan.');};
window.ardyilNativeRecordStarted=function(){$('recordState').textContent='Sedang merekam melalui mikrofon Android…';$('startRecord').disabled=true;$('stopRecord').disabled=false;$('grantMic').disabled=true;};
window.ardyilNativeRecordComplete=function(url){$('recordPlayer').src=url;$('recordPlayer').style.display='block';$('downloadRecord').href=url;$('downloadRecord').style.display='inline-block';$('downloadRecord').download='ardyil-latihan.m4a';$('recordState').textContent='Rekaman selesai. Putar kembali atau simpan hasil latihan.';$('startRecord').disabled=false;$('stopRecord').disabled=true;$('grantMic').disabled=false;$('micStatus').textContent='Mikrofon siap ✓';};
window.ardyilNativeRecordError=function(message){$('recordState').textContent=message||'Perekaman gagal. Periksa izin mikrofon.';$('micStatus').textContent='Mikrofon belum siap';$('startRecord').disabled=false;$('stopRecord').disabled=true;$('grantMic').disabled=false;showToast(message||'Perekaman gagal.');};
"""
s=replace_between(s,"function speak(text,multiplier=1,repeats=1){","function updateRate(){",audio+"\n")
mic=r"""
function updateMicCapability(){
 const native=!!(window.ArdyilNative&&typeof window.ArdyilNative.startRecording==='function');
 const ok=native||!!(navigator.mediaDevices&&navigator.mediaDevices.getUserMedia);
 $('micStatus').textContent=native?'Perekam mikrofon Android tersedia. Tekan Tes & izinkan mikrofon.':(ok?'Browser mendukung akses mikrofon.':'Perekam native Android tidak tersedia.');
 if(native){$('micHelp').hidden=true;return;}
 if(!ok){$('micHelp').hidden=false;$('micHelp').textContent='Buka aplikasi ARDYIL melalui APK Android untuk memakai perekam native.';}
}
function micErrorMessage(err){const n=err?.name||'';if(n==='NotAllowedError'||n==='PermissionDeniedError')return 'Izin mikrofon ditolak. Aktifkan Setelan Android → Aplikasi → ARDYIL → Izin → Mikrofon.';if(n==='NotFoundError'||n==='DevicesNotFoundError')return 'Mikrofon tidak ditemukan.';if(n==='NotReadableError'||n==='TrackStartError')return 'Mikrofon sedang dipakai aplikasi lain.';return 'Akses mikrofon gagal. Periksa izin mikrofon ARDYIL.';}
function showMicHelp(message){$('micHelp').hidden=false;$('micHelp').textContent=message+' Buka Setelan Android → Aplikasi → ARDYIL → Izin → Mikrofon, lalu pilih Izinkan.';}
async function testMicAccess(){
 if(window.ArdyilNative&&typeof window.ArdyilNative.testMic==='function'){$('micStatus').textContent='Meminta izin mikrofon Android…';$('recordState').textContent='Menunggu izin mikrofon…';window.ArdyilNative.testMic();return;}
 if(!navigator.mediaDevices?.getUserMedia){const m='Perekam memerlukan aplikasi Android ARDYIL.';$('micStatus').textContent=m;showMicHelp(m);return;}
 try{const s=await navigator.mediaDevices.getUserMedia({audio:true});s.getTracks().forEach(t=>t.stop());$('micStatus').textContent='Izin mikrofon diberikan ✓';$('micHelp').hidden=true;$('recordState').textContent='Mikrofon siap.';showToast('Mikrofon siap.');}catch(err){const m=micErrorMessage(err);$('micStatus').textContent='Izin mikrofon belum berhasil';showMicHelp(m);$('recordState').textContent=m;}
}
async function startRecording(){
 if(window.ArdyilNative&&typeof window.ArdyilNative.startRecording==='function'){$('recordState').textContent='Meminta akses mikrofon Android…';$('startRecord').disabled=true;window.ArdyilNative.startRecording();return;}
 if(!navigator.mediaDevices?.getUserMedia||!window.MediaRecorder){const m='Perekaman membutuhkan aplikasi Android ARDYIL.';$('recordState').textContent=m;showMicHelp(m);return;}
 try{audioStream=await navigator.mediaDevices.getUserMedia({audio:true});const mime=MediaRecorder.isTypeSupported('audio/webm;codecs=opus')?'audio/webm;codecs=opus':'audio/webm';recorder=new MediaRecorder(audioStream,{mimeType:mime});const chunks=[];recorder.ondataavailable=e=>{if(e.data?.size)chunks.push(e.data)};recorder.onstop=()=>{recordedBlob=new Blob(chunks,{type:recorder.mimeType});if(recordedUrl)URL.revokeObjectURL(recordedUrl);recordedUrl=URL.createObjectURL(recordedBlob);$('recordPlayer').src=recordedUrl;$('recordPlayer').style.display='block';$('downloadRecord').href=recordedUrl;$('downloadRecord').style.display='inline-block';$('recordState').textContent='Rekaman siap diputar.';audioStream?.getTracks().forEach(t=>t.stop());};recorder.start();$('startRecord').disabled=true;$('stopRecord').disabled=false;$('grantMic').disabled=true;$('recordState').textContent='Sedang merekam…';}catch(err){const m=micErrorMessage(err);$('recordState').textContent=m;showMicHelp(m);$('startRecord').disabled=false;}
}
function stopRecording(){if(window.ArdyilNative&&typeof window.ArdyilNative.stopRecording==='function'){window.ArdyilNative.stopRecording();return;}if(recorder&&recorder.state!=='inactive'){recorder.stop();$('startRecord').disabled=false;$('stopRecord').disabled=true;$('grantMic').disabled=false;}}
"""
s=replace_between(s,"function updateMicCapability(){","function pickRandom(arr){",mic+"\n")

s=s.replace('<title>ARDYIL English Dictionary 2.0 — Offline</title>','<title>ARDYIL Word Studio — Offline</title>')
s=s.replace('ARDYIL ENGLISH DICTIONARY','ARDYIL ENGLISH ACADEMY')
s=s.replace('<div class="brandmark">A</div>','<div class="brandmark premium-brandmark"><img src="ardyil-logo.svg" alt="ARDYIL logo"/></div>')
premium_css=r"""
:root{--ink:#211d2d;--muted:#787181;--paper:#f4f0e7;--card:#fffdf8;--line:#e8e0d2;--violet:#72518f;--violet2:#a58a6d;--mint:#b99a61;--rose:#ba8790;--navy:#171427;--soft:#f1eadc;--shadow:0 13px 34px rgba(31,24,45,.09);--radius:22px}
body{background:radial-gradient(ellipse at 5% 0%,#fffaf0 0,transparent 36%),radial-gradient(ellipse at 100% 25%,#ebe3ef 0,transparent 32%),var(--paper);color:var(--ink)}
.topbar{border-bottom:1px solid #e5dccd;padding-top:15px}
.brandmark.premium-brandmark{overflow:hidden;width:44px;height:44px;border-radius:15px;background:#171427;border:1px solid #d5b56d;box-shadow:0 7px 17px #251a3133;padding:0}
.brandmark.premium-brandmark img{width:100%;height:100%;object-fit:cover;display:block}
.brandname{letter-spacing:.09em;font-weight:950;color:#211b30}.brandtag{color:#927a57;letter-spacing:.15em}
.offline-pill{background:#f7f0df;color:#8a6a30;border-color:#dfc98f}
.iconbtn{background:#fffdf8;border-color:#e6dccb;box-shadow:0 4px 12px #211a2a0b}
.hero{background:radial-gradient(circle at 90% 10%,#9d83ad55,transparent 28%),linear-gradient(125deg,#171427,#352744 62%,#5d4a60);border:1px solid #80694e;box-shadow:0 12px 30px #241a3326}
.hero:after{color:#e2c98916}.hero-kicker{color:#ead49b;border-color:#d5b56d65;background:#e5c77d14}
.hero h1{font-family:Georgia,"Times New Roman",serif;font-weight:700;color:#fff8e8}
.hero p{color:#e9dfd3}.hero-stat{background:#ffffff13;border-color:#e3cb8b4d;color:#f1e7d3}.hero-stat b{color:#f2d99c}
.tabs{background:#f4f0e7f2;border-bottom:1px solid #e6ddcf}
.tab{color:#85798b}.tab.active{background:linear-gradient(135deg,#2a203b,#4a3857);color:#f4e0ac;border-color:#c6a66a;box-shadow:0 5px 16px #2c20361c}
.search-panel,.practice-card,.sidecard,.pattern-card,.entry,.quiz-box{background:linear-gradient(145deg,#fffefa,#f8f3e9);border-color:#e7ddca;box-shadow:0 10px 27px rgba(38,28,48,.06)}
.searchbar{background:#fffdf8;border-color:#d8c8a8}.searchbar .magnify{color:#a17d43}.searchbar input{color:#292238}
.quick-label,.field label{color:#927a57}.quickchip{background:#f5efe3;border-color:#e3d7c2;color:#6d5635}
.field select,.field input,.settings-inline select{background:#fffdf8;border-color:#e5dccd;color:#292238}
.letter{background:#fffdf8;border-color:#e7dfd2;color:#756d7d}
.letter.active{background:linear-gradient(145deg,#d7bd7b,#a17c49);border-color:#b68f52;color:#251d2b;box-shadow:0 4px 10px #a8834650}
.result-title{color:#2a2337}.result-count{background:#eee6d6;color:#82653a}
.entry{border-radius:20px}.entry-en{color:#272036}.entry-id{color:#716879}.entry-tag{background:#f0e8d9;color:#81653e}
.smallbtn{background:#fffdf8;border-color:#e7dece;color:#695f6d}.smallbtn.primary{background:#30253f;color:#f0dca7;border-color:#9f8052}
.smallbtn.saved{background:#f6ebeb;border-color:#dfbdba;color:#995c5e}
.variant-list{background:#f5efe6}.variant-row span{color:#796f7b}.variant-row b{color:#31283d}
.morebtn{background:#fffdf8;color:#755b36;border-color:#d8c6a2}
.practice-card h3,.sidecard h3{color:#2a2337}
.practice-input{background:#fffdf8;border-color:#e4d7bf;color:#292239}
.translation-box{background:#edf1e8;border-color:#d6dfc8}.translation-box small{color:#71815d}.translation-box strong{color:#536d47}
.actionbtn{background:#efe8d9;color:#725432;border:1px solid #e0d0b3}
.actionbtn.dark{background:linear-gradient(125deg,#2b203d,#55415e);color:#f3dfad;border-color:#846b4d}
.actionbtn.soft{background:#f4eee5;color:#706578;border:1px solid #e8dfd2}
.sidecard{background:linear-gradient(145deg,#fffdf7,#f3eee7)}
.sidecard .note{background:#efe8f0;color:#6e5a7a}
.mic-permission{background:linear-gradient(135deg,#f5efe4,#f0eaf1);border-color:#e4d8c5}
.mic-icon{background:linear-gradient(145deg,#30263f,#78618a);color:#f1dba6}
.mic-help{background:#fff6e9;border-color:#e7d5b5;color:#826039}
.rate-control input{accent-color:#a98950}
.quiz-box{border-radius:24px}.quiz-badge{background:#eee5d6;color:#86683d}
.quiz-progress{background:#ede5d9}.quiz-progress span{background:linear-gradient(90deg,#b8995e,#ead7a2)}
.quiz-option{background:#fffdf8;border-color:#e5dccd;color:#2b2538}
.quiz-option.correct{background:#edf2e7;border-color:#a8bd91;color:#4e6847}
.quiz-option.wrong{background:#f7ebea;border-color:#d7aaa5;color:#985657}
.quiz-score{color:#8c6a40}
.pattern-number{color:#9c7843}.pattern-card .pattern-example{color:#5e4771}
.pattern-meaning{color:#726878}.pattern-hint{color:#9b8b75}
.fav-clear{background:#f8eded;border-color:#e9ceca;color:#9d5b61}
.footer{border-color:#e5dccd;color:#9a8d7c}.footer b{color:#806844}
.modal-back{background:#171427a6}.modal{background:#fffdf8;border:1px solid #d8c396}
.modal-close{background:#f1eadd;color:#6f5838}.modal-note{background:#f3ede5;color:#776b7f}
.toast{background:#241b31;color:#f7e9ca;border:1px solid #947548}
@media(max-width:720px){.hero{border-radius:23px}.entry{border-radius:19px}.tabs{backdrop-filter:blur(13px)}}
"""
idx=s.rfind("</style>")
if idx<0: raise SystemExit("Kamus CSS closing style not found")
s=s[:idx]+premium_css+s[idx:]


word_studio_css = r"""
/* ARDYIL WORD STUDIO — MATCHING GLOBAL DESIGN SYSTEM */
:root{--ink:#282238;--muted:#7d7483;--paper:#f5f1e8;--card:#fffdf8;--line:#e7dece;--violet:#6d557e;--violet2:#a58a6d;--mint:#70816b;--rose:#b9858d;--navy:#191629;--soft:#f0e8dc;--shadow:0 13px 34px rgba(31,24,45,.08)}
body{background:radial-gradient(ellipse at 5% 0%,#fffaf0 0,transparent 36%),radial-gradient(ellipse at 100% 25%,#eee5ed 0,transparent 32%),var(--paper);color:var(--ink)}
.topbar{background:rgba(248,245,238,.94);border-bottom:1px solid var(--line);box-shadow:0 5px 18px rgba(31,24,45,.045)}
.brandname{color:#292238;letter-spacing:.1em}.brandtag{color:#947a52;letter-spacing:.16em}
.brandmark.premium-brandmark{border:1px solid #d5b56d;box-shadow:0 7px 17px rgba(33,24,43,.2),0 0 0 2px rgba(213,181,109,.16)}
.offline-pill{background:#f5eedf;color:#80633b;border-color:#e2d0a9}
.iconbtn{background:#fffdf8;color:#594a61;border-color:#e4dac9;box-shadow:0 5px 13px rgba(36,26,44,.06)}
.hero{background:radial-gradient(circle at 90% 10%,rgba(195,164,111,.2),transparent 28%),linear-gradient(120deg,#191629,#43334d 62%,#5d4a60);border:1px solid #80694e;box-shadow:0 13px 32px rgba(31,24,45,.14)}
.hero-kicker{border-color:#d6bd7d55;background:#e5cc8814;color:#f0e0b6}.hero h1{font-family:Georgia,'Times New Roman',serif;font-weight:700;color:#fff8e9;letter-spacing:-.035em}.hero p{color:#e6ddd6}
.hero-stat{background:#ffffff12;border-color:#d9c18b55;color:#f3eadc}.hero-stat b{color:#f0d99e}
.tabs{gap:7px;padding:11px 9px;top:0;background:rgba(245,241,232,.96);border:1px solid #e4d9c7;border-radius:18px;box-shadow:0 7px 20px rgba(31,24,45,.06);margin:15px 0 13px}
.tab{border:1px solid transparent;border-radius:13px;padding:10px 13px;background:transparent;color:#786f7e;font-weight:850;transition:all .18s}
.tab.active{background:linear-gradient(120deg,#302540,#5a426b);color:#f5e8c5;border-color:#785f4f;box-shadow:0 4px 12px #34244320}
.search-panel,.practice-card,.sidecard,.pattern-card,.entry,.quiz-box{background:linear-gradient(150deg,#fffefa,#f7f2e9);border-color:#e8dfd0;box-shadow:0 10px 26px rgba(38,29,48,.055);border-radius:21px}
.searchbar{background:#fffdf8;border-color:#e2d5c3;border-radius:15px}.searchbar .magnify{color:#927443}.searchbar input{color:#292238}.clearbtn{background:#f0e8dc;color:#766477}
.quick-label{color:#9a805b}.quickchip{background:#f5efe4;border-color:#e4d8c6;color:#725d3e}
.field select,.field input,.settings-inline select,.practice-input{background:#fffdf8;border-color:#e3d8c7;color:#292238;border-radius:13px}
.letter{background:#fffdf8;border-color:#e5dccd;color:#766d7e}.letter.active{background:linear-gradient(145deg,#d7bd7b,#a17c49);border-color:#b68f52;color:#251d2b;box-shadow:0 4px 10px #a8834650}
.result-title{color:#2a2337}.result-count{background:#eee6d6;color:#82653a}
.entry{border-radius:18px}.entry-en{color:#272036}.entry-id{color:#716879}.entry-tag{background:#f0e8d9;color:#81653e}
.smallbtn,.morebtn,.actionbtn{border-radius:11px;transition:transform .16s,box-shadow .16s,background .16s}
.smallbtn{background:#fffdf8;border-color:#e5dccd;color:#695f6d}.smallbtn.primary{background:#efe8d9;color:#725432;border-color:#e0d0b3}.smallbtn.saved{background:#f6ebeb;border-color:#dfbdba;color:#995c5e}
.variant-list{background:#f5efe6}.variant-row span{color:#796f7b}.variant-row b{color:#31283d}.variant-row button{background:#eee7dc;color:#725b39}
.actionbtn{background:#efe8d9;color:#725432;border:1px solid #e0d0b3;font-weight:900}.actionbtn.dark{background:linear-gradient(125deg,#2b203d,#55415e);color:#f3dfad;border-color:#846b4d}.actionbtn.soft{background:#f4eee5;color:#706578;border:1px solid #e8dfd2}
.actionbtn:active,.smallbtn:active,.morebtn:active{transform:scale(.98)}
.translation-box{background:#edf1e8;border-color:#d6dfc8}.translation-box small{color:#71815d}.translation-box strong{color:#536d47}
.quiz-option{background:#fffdf8;border-color:#e5dccd;color:#2b2538;border-radius:13px;transition:border-color .16s,transform .16s}.quiz-option.correct{background:#edf2e7;border-color:#a8bd91;color:#4e6847}.quiz-option.wrong{background:#f7ebea;border-color:#d7aaa5;color:#985657}
.practice-card h3,.sidecard h3{color:#2a2337}.pattern-number{color:#9c7843}.pattern-card .pattern-example{color:#5e4771}.pattern-meaning{color:#726878}.pattern-hint{color:#9b8b75}
.quiz-progress{background:#ede5d9}.quiz-progress span{background:linear-gradient(90deg,#b8995e,#ead7a2)}.quiz-score{color:#8c6a40}
.mic-permission{background:linear-gradient(135deg,#f5efe4,#f0eaf1);border-color:#e4d8c5}.mic-icon{background:linear-gradient(145deg,#30263f,#78618a);color:#f1dba6}.mic-help{background:#fff6e9;border-color:#e7d5b5;color:#826039}
.modal-back{background:#171427a6}.modal{background:linear-gradient(145deg,#fffdf8,#f5efe5);border:1px solid #d8c396;box-shadow:0 22px 60px rgba(20,15,25,.24)}.modal-close{background:#f1eadd;color:#6f5838}.modal-note{background:#f3ede5;color:#776b7f}.toast{background:#241b31;color:#f7e9ca;border:1px solid #947548}
.darkmode{--ink:#f3effb;--muted:#b7b0c5;--paper:#171626;--card:#242239;--line:#403a57;--soft:#302b45;--shadow:0 14px 34px rgba(0,0,0,.22);background:#171626;color:#f3effb}
.darkmode body{background:radial-gradient(ellipse at 5% 0%,#302b45 0,transparent 36%),#171626;color:#f3effb}
.darkmode .topbar,.darkmode .tabs{background:rgba(32,29,49,.96);border-color:#403a57}
.darkmode .brandname,.darkmode .hero h1,.darkmode .result-title,.darkmode .result-title,.darkmode .entry-en,.darkmode .practice-card h3,.darkmode .sidecard h3{color:#f3effb}
.darkmode .brandtag,.darkmode .quick-label,.darkmode .field label{color:#d4c091}
.darkmode .search-panel,.darkmode .practice-card,.darkmode .sidecard,.darkmode .pattern-card,.darkmode .entry,.darkmode .quiz-box{background:linear-gradient(145deg,#242239,#2d2942);border-color:#403a57;box-shadow:0 10px 26px rgba(0,0,0,.18)}
.darkmode .searchbar,.darkmode .field select,.darkmode .field input,.darkmode .settings-inline select,.darkmode .practice-input{background:#1d1b30;border-color:#48415f;color:#f3effb}
.darkmode .quickchip,.darkmode .letter,.darkmode .smallbtn,.darkmode .morebtn,.darkmode .actionbtn.soft{background:#302c45;border-color:#49435f;color:#e5dced}
.darkmode .letter.active{background:linear-gradient(145deg,#d7bd7b,#a17c49);color:#241d2d}
.darkmode .entry-id,.darkmode .variant-row span,.darkmode .pattern-meaning,.darkmode .pattern-hint,.darkmode .footer{color:#bbb3c8}
.darkmode .entry-tag,.darkmode .result-count,.darkmode .quiz-badge{background:#383149;color:#e4cb96}
.darkmode .variant-list,.darkmode .sidecard .note,.darkmode .modal-note{background:#353047;color:#d8cde2}
.darkmode .translation-box,.darkmode .quiz-option{background:#2c3540;border-color:#46564d;color:#edf2e9}
.darkmode .quiz-option.correct{background:#293b35;border-color:#688e70;color:#dcf3df}
.darkmode .quiz-option.wrong{background:#46323b;border-color:#976c78;color:#f2d9df}
.darkmode .modal{background:#242239;border-color:#786649;color:#f3effb}
.darkmode .modal-close{background:#3b354e;color:#ead8ad}
.darkmode .offline-pill{background:#3a3244;color:#eddaa8;border-color:#66533c}
@media(max-width:720px){.tabs{margin:12px 0;padding:8px 6px;border-radius:15px}.tab{padding:9px 11px;font-size:11px}.hero{border-radius:23px}.entry{border-radius:19px}}
"""

# Stage 2: extend the packaged offline dictionary with commonly requested phrases.
dictionary_stage2_marker = "<!-- ARDYIL STAGE 2 DICTIONARY ENRICHMENT -->"
if dictionary_stage2_marker not in s:
    data_pattern = re.compile(
        r'(<script\b[^>]*\bid=["\']dictionaryData["\'][^>]*>)([\s\S]*?)(</script>)',
        re.IGNORECASE,
    )
    data_match = data_pattern.search(s)
    if not data_match:
        raise SystemExit("Kamus JSON data element (#dictionaryData) not found.")
    try:
        dictionary_entries = json.loads(data_match.group(2))
    except json.JSONDecodeError as exc:
        raise SystemExit("Kamus JSON data tidak valid: " + str(exc))
    if not isinstance(dictionary_entries, list):
        raise SystemExit("Kamus JSON harus berupa daftar entri.")

    additions = [
        {"en": "miss someone", "id": "kangen / merindukan seseorang", "category": "Culture, Society & Relationships"},
        {"en": "homesick", "id": "rindu rumah / kangen rumah", "category": "Character, Personality & Emotions"},
        {"en": "I am homesick.", "id": "Saya rindu rumah / saya kangen rumah.", "category": "Character, Personality & Emotions"},
        {"en": "it seems", "id": "sepertinya / tampaknya", "category": "Beliefs, Doubts & Probability"},
        {"en": "seemingly", "id": "tampaknya / seolah-olah", "category": "Beliefs, Doubts & Probability"},
        {"en": "longing", "id": "kerinduan / rasa rindu", "category": "Nouns"},
    ]
    def norm_entry(value):
        value = str(value or "").casefold()
        value = re.sub(r"[^a-z0-9]+", " ", value)
        return " ".join(value.split())

    known_english = {
        norm_entry(item.get("en"))
        for item in dictionary_entries
        if isinstance(item, dict)
    }
    next_page = max(
        [int(item.get("page", 0) or 0) for item in dictionary_entries if isinstance(item, dict)]
        + [0]
    ) + 1
    for item in additions:
        normalized_english = norm_entry(item["en"])
        if normalized_english in known_english:
            continue
        first_letter = re.search(r"[A-Za-z]", item["en"])
        dictionary_entries.append({
            **item,
            "letter": first_letter.group(0).upper() if first_letter else "#",
            "variants": [],
            "page": next_page,
        })
        known_english.add(normalized_english)
    updated_json = json.dumps(dictionary_entries, ensure_ascii=False, separators=(",", ":"))
    s = s[:data_match.start(2)] + updated_json + s[data_match.end(2):]
    s = s.replace(
        "count.textContent='4.000 entri tersimpan';",
        "count.textContent=DICTIONARY.length.toLocaleString('id-ID')+' entri tersimpan';",
    )
    if "count.textContent='4.000 entri tersimpan';" in s:
        raise SystemExit("Label jumlah entri kamus masih statis.")
    if "byId.length.toLocaleString('id-ID')" not in s and "DICTIONARY.length.toLocaleString('id-ID')" not in s:
        raise SystemExit("Penghitung kamus tidak mengambil jumlah entri secara dinamis.")
    s = s.replace("</body>", dictionary_stage2_marker + "\n</body>", 1)

if "/* ARDYIL WORD STUDIO — MATCHING GLOBAL DESIGN SYSTEM */" not in s:
    head_close = s.find("</head>")
    if head_close < 0:
        raise SystemExit("Kamus HTML head closing tag not found")
    s = s[:head_close] + '<style id="ardyil-word-studio-stage1">\n' + word_studio_css + '\n</style>\n' + s[head_close:]

if "window.ArdyilNative.speak" not in s or "window.ArdyilNative.startRecording" not in s:raise SystemExit("native bridge patch validation failed")
p.write_text(s,encoding="utf-8")
print("Dictionary native audio bridge patch applied.")
