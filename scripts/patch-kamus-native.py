#!/usr/bin/env python3
from pathlib import Path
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
if "window.ArdyilNative.speak" not in s or "window.ArdyilNative.startRecording" not in s:raise SystemExit("native bridge patch validation failed")
p.write_text(s,encoding="utf-8")
print("Dictionary native audio bridge patch applied.")
