#!/usr/bin/env python3
"""Inject the offline ARDYIL 120.0 Momentum 30-day learning program."""
from pathlib import Path
import sys

STYLE = r"""
<style id="ardyil-120-learning-program-style">
.ardyil120-card{margin-top:14px;border:1px solid var(--line);border-radius:20px;padding:18px;background:linear-gradient(135deg,var(--paper),var(--accent-soft));color:var(--ink)}
.ardyil120-card-top,.ardyil120-row,.ardyil120-day-top{display:flex;align-items:center;justify-content:space-between;gap:10px}
.ardyil120-kicker{font-size:10px;font-weight:900;letter-spacing:.12em;color:var(--accent);text-transform:uppercase}
.ardyil120-card h3{margin:7px 0 4px;font-size:19px;line-height:1.3}
.ardyil120-card p{margin:0;color:var(--muted);font-size:12px;line-height:1.55}
.ardyil120-meter{height:8px;border-radius:99px;background:var(--line);overflow:hidden;margin:13px 0 8px}
.ardyil120-meter>i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--accent),#4dbd9e);border-radius:inherit;transition:width .2s ease}
.ardyil120-meta{font-size:10px;color:var(--muted);font-weight:750}
.ardyil120-modal-hero{border-radius:18px;padding:16px;background:linear-gradient(130deg,#201b38,#51417f);color:#fff;margin-bottom:14px}
.ardyil120-modal-hero h3{font-size:20px;line-height:1.25;margin:5px 0}
.ardyil120-modal-hero p{font-size:11px;line-height:1.55;color:#e5def7;margin:0}
.ardyil120-week{margin:16px 0 8px;font-size:11px;font-weight:900;letter-spacing:.08em;color:var(--muted);text-transform:uppercase}
.ardyil120-day-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.ardyil120-day{min-width:0;text-align:left;border:1px solid var(--line);border-radius:14px;padding:11px;background:var(--paper);color:var(--ink);display:flex;flex-direction:column;gap:5px}
.ardyil120-day:disabled{opacity:.45}
.ardyil120-day small{font-size:9px;color:var(--muted);font-weight:800}
.ardyil120-day b{font-size:12px;line-height:1.35}
.ardyil120-day .ardyil120-status{font-size:9px;font-weight:850;color:var(--accent)}
.ardyil120-detail{border:1px solid var(--line);border-radius:17px;background:var(--paper);padding:15px;margin:12px 0}
.ardyil120-detail h3{font-size:18px;line-height:1.3;margin:5px 0}
.ardyil120-detail p{font-size:12px;color:var(--muted);line-height:1.6;margin:7px 0}
.ardyil120-task{display:flex;align-items:flex-start;gap:10px;border:1px solid var(--line);border-radius:13px;padding:11px;margin:8px 0;background:var(--paper)}
.ardyil120-task input{width:18px;height:18px;flex:0 0 auto;margin:2px 0 0;accent-color:var(--accent)}
.ardyil120-task b{display:block;font-size:12px;color:var(--ink)}
.ardyil120-task small{display:block;margin-top:3px;font-size:11px;color:var(--muted);line-height:1.5}
.ardyil120-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.ardyil120-actions .btn{flex:1 1 135px}
.ardyil120-stat-row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:12px 0}
.ardyil120-stat{padding:10px;border:1px solid var(--line);border-radius:13px;background:var(--paper);text-align:center}
.ardyil120-stat b{display:block;font-size:18px}
.ardyil120-stat small{display:block;font-size:9px;color:var(--muted);font-weight:850}
@media(min-width:620px){.ardyil120-day-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(prefers-reduced-motion:reduce){.ardyil120-meter>i{transition:none!important}}
</style>
"""

SCRIPT = r"""
<script id="ardyil-120-learning-program-script">
(function initArdyil120LearningProgram(){
 'use strict';
 const PROGRAM_DAYS=[
  {day:1,week:1,title:'Introduce yourself',focus:'Speaking',minutes:12,goal:'Perkenalkan diri dengan kalimat sederhana dan runtut.',input:'Pelajari pola I am..., I live in..., I work as..., dan I like....',practice:'Susun lima kalimat tentang nama, tempat tinggal, kegiatan, dan minatmu.',output:'Ucapkan perkenalan singkat selama 30–45 detik.',tool:'practice',toolLabel:'Latihan Bicara'},
  {day:2,week:1,title:'Everyday action verbs',focus:'Vocabulary',minutes:10,goal:'Gunakan kata kerja yang sering muncul dalam kegiatan harian.',input:'Pelajari kata learn, work, make, take, bring, choose, dan improve.',practice:'Buat pasangan kata kerja dengan subjek I, you, we, dan they.',output:'Tulis lima kalimat tentang kegiatan yang kamu lakukan setiap hari.',tool:'review',toolLabel:'Review Adaptif'},
  {day:3,week:1,title:'Am, is, and are',focus:'Grammar',minutes:12,goal:'Memilih to be sesuai dengan subjek kalimat.',input:'Ingat: I am; he, she, it is; you, we, they are.',practice:'Perbaiki tiga kalimat sederhana yang memakai am, is, atau are.',output:'Tulis tiga kalimat positif dan dua kalimat negatif.',tool:'lesson',toolLabel:'Materi Belajar'},
  {day:4,week:1,title:'Talk about your routine',focus:'Speaking',minutes:12,goal:'Menceritakan rutinitas dengan simple present.',input:'Pelajari always, usually, sometimes, rarely, dan never.',practice:'Susun urutan kegiatan dari morning sampai evening.',output:'Jelaskan rutinitasmu dalam enam kalimat pendek.',tool:'dialog',toolLabel:'Dialog Bercabang'},
  {day:5,week:1,title:'Ask clear questions',focus:'Conversation',minutes:12,goal:'Membuat pertanyaan dasar dengan do, does, what, dan where.',input:'Pelajari pola Do you...?, Does she...?, What time...?, dan Where...?.',practice:'Ubah lima pernyataan menjadi pertanyaan.',output:'Buat tiga pertanyaan untuk mengenal teman baru.',tool:'dialog',toolLabel:'Dialog Bercabang'},
  {day:6,week:1,title:'Listen for familiar words',focus:'Listening',minutes:10,goal:'Menangkap kata kunci dari kalimat pendek.',input:'Dengarkan contoh kalimat pendek memakai suara perangkat.',practice:'Dengarkan ulang dan catat tiga kata yang kamu kenali.',output:'Tulis kembali inti informasi yang kamu dengar.',tool:'listening',toolLabel:'Listening Lab'},
  {day:7,week:1,title:'Review week one',focus:'Review',minutes:15,goal:'Menguatkan kosakata, to be, dan perkenalan.',input:'Buka kembali catatan dan kata yang belum lancar.',practice:'Ulangi kosakata dan periksa kesalahan latihan.',output:'Rekam ulang perkenalanmu dan bandingkan dengan hari pertama.',tool:'mistakes',toolLabel:'Smart Mistake Review'},
  {day:8,week:2,title:'People and relationships',focus:'Vocabulary',minutes:10,goal:'Mendeskripsikan orang dan hubungan sederhana.',input:'Pelajari family, colleague, neighbor, friendly, helpful, dan patient.',practice:'Pasangkan kata sifat dengan orang atau situasi yang tepat.',output:'Deskripsikan satu orang dalam empat kalimat.',tool:'review',toolLabel:'Review Adaptif'},
  {day:9,week:2,title:'Simple present accuracy',focus:'Grammar',minutes:12,goal:'Menggunakan verb-s/es dan do/does dengan tepat.',input:'Perhatikan perbedaan I work dan she works.',practice:'Buat kalimat positif, negatif, dan pertanyaan untuk he/she.',output:'Tulis lima kebiasaan seseorang yang kamu kenal.',tool:'lesson',toolLabel:'Materi Belajar'},
  {day:10,week:2,title:'Time and habits',focus:'Writing',minutes:12,goal:'Menulis jadwal harian dengan penanda waktu.',input:'Pelajari in the morning, at noon, in the evening, before, dan after.',practice:'Susun enam aktivitas ke dalam urutan waktu.',output:'Tulis paragraf singkat berjudul My Typical Day.',tool:'writing',toolLabel:'Writing Coach'},
  {day:11,week:2,title:'Places and directions',focus:'Conversation',minutes:12,goal:'Menanyakan dan memberi petunjuk arah.',input:'Pelajari next to, across from, between, turn left, dan go straight.',practice:'Latih pertanyaan Excuse me, how do I get to...?.',output:'Jelaskan rute dari rumah ke satu tempat umum.',tool:'dialog',toolLabel:'Dialog Bercabang'},
  {day:12,week:2,title:'Order food politely',focus:'Conversation',minutes:12,goal:'Memesan makanan dan menyampaikan permintaan sopan.',input:'Pelajari Could I have...?, I would like..., dan Anything else?.',practice:'Latih dialog pelanggan dan pelayan.',output:'Buat percakapan pemesanan makanan sebanyak enam baris.',tool:'dialog',toolLabel:'Dialog Bercabang'},
  {day:13,week:2,title:'Read for the main idea',focus:'Reading',minutes:12,goal:'Menemukan gagasan utama dari bacaan pendek.',input:'Baca satu cerita atau komik bilingual dari perpustakaan.',practice:'Tentukan siapa, di mana, dan apa masalah utamanya.',output:'Ringkas cerita dalam tiga kalimat bahasa Inggris.',tool:'reading',toolLabel:'Perpustakaan Cerita'},
  {day:14,week:2,title:'Weekly checkpoint two',focus:'Assessment',minutes:15,goal:'Memeriksa pemahaman minggu kedua.',input:'Tinjau kata, pola pertanyaan, arah, dan percakapan.',practice:'Kerjakan latihan atau checkpoint materi yang tersedia.',output:'Catat dua hal yang sudah dikuasai dan satu hal yang perlu diulang.',tool:'quiz',toolLabel:'Kuis & Materi'},
  {day:15,week:3,title:'Talk about the past',focus:'Grammar',minutes:12,goal:'Membedakan kegiatan sekarang dan pengalaman lampau.',input:'Pelajari yesterday, last week, ago, was/were, dan kata kerja lampau.',practice:'Ubah lima kalimat present menjadi past tense.',output:'Tulis empat kalimat tentang kegiatan kemarin.',tool:'lesson',toolLabel:'Materi Belajar'},
  {day:16,week:3,title:'Put a story in order',focus:'Reading',minutes:12,goal:'Menyusun peristiwa memakai first, then, after that, dan finally.',input:'Baca cerita pendek dan tandai urutan peristiwanya.',practice:'Susun ulang empat kejadian dari awal sampai akhir.',output:'Ceritakan kembali satu pengalaman dalam lima kalimat.',tool:'reading',toolLabel:'Perpustakaan Cerita'},
  {day:17,week:3,title:'Listen for details',focus:'Listening',minutes:12,goal:'Menangkap nama, waktu, tempat, dan tindakan dari audio.',input:'Dengarkan kalimat tanpa melihat teks terlebih dahulu.',practice:'Putar ulang dan catat detail yang terdengar.',output:'Tulis tiga fakta yang kamu tangkap dari audio.',tool:'listening',toolLabel:'Listening Lab'},
  {day:18,week:3,title:'Give an opinion politely',focus:'Conversation',minutes:12,goal:'Menyampaikan pendapat disertai alasan sederhana.',input:'Pelajari I think..., In my opinion..., because..., dan I agree.',practice:'Pilih respons yang sopan dalam skenario percakapan.',output:'Sampaikan satu pendapat dan dua alasan pendukung.',tool:'dialog',toolLabel:'Dialog Bercabang'},
  {day:19,week:3,title:'Write a clear message',focus:'Writing',minutes:15,goal:'Menyusun pesan singkat dengan tujuan yang jelas.',input:'Perhatikan salam, tujuan pesan, informasi penting, dan penutup.',practice:'Perbaiki pesan yang terlalu singkat atau tidak jelas.',output:'Tulis pesan singkat untuk meminta informasi secara sopan.',tool:'writing',toolLabel:'Writing Coach'},
  {day:20,week:3,title:'Pronunciation and word stress',focus:'Speaking',minutes:12,goal:'Melatih kejelasan pengucapan tanpa terburu-buru.',input:'Pilih lima kata yang sering salah diucapkan.',practice:'Dengarkan TTS, tirukan, lalu rekam suara sendiri.',output:'Ucapkan satu kalimat dengan jeda dan tekanan yang jelas.',tool:'practice',toolLabel:'Latihan Bicara'},
  {day:21,week:3,title:'Repair repeated mistakes',focus:'Review',minutes:15,goal:'Memahami alasan jawaban salah dan memperbaikinya.',input:'Buka daftar kesalahan yang tersimpan pada akun.',practice:'Jawab ulang soal dan baca penjelasan setiap jawaban.',output:'Tulis aturan atau pola yang sebelumnya sering tertukar.',tool:'mistakes',toolLabel:'Smart Mistake Review'},
  {day:22,week:4,title:'Make future plans',focus:'Grammar',minutes:12,goal:'Menyatakan rencana dengan be going to dan will.',input:'Pelajari perbedaan rencana dan keputusan spontan.',practice:'Ubah lima ide menjadi kalimat tentang masa depan.',output:'Tulis rencana untuk akhir pekan dalam lima kalimat.',tool:'lesson',toolLabel:'Materi Belajar'},
  {day:23,week:4,title:'Advice and polite requests',focus:'Grammar',minutes:12,goal:'Menggunakan should, could, can, dan have to.',input:'Perhatikan bentuk kata kerja setelah modal verbs.',practice:'Pilih ungkapan yang sesuai untuk saran dan permintaan.',output:'Buat tiga saran dan dua permintaan sopan.',tool:'dialog',toolLabel:'Dialog Bercabang'},
  {day:24,week:4,title:'Work and study vocabulary',focus:'Vocabulary',minutes:12,goal:'Memperluas kosakata sekolah dan lingkungan kerja.',input:'Pelajari schedule, deadline, customer, colleague, improve, dan explain.',practice:'Hubungkan kata dengan contoh situasi yang benar.',output:'Tulis lima kalimat tentang belajar atau pekerjaan.',tool:'review',toolLabel:'Review Adaptif'},
  {day:25,week:4,title:'Handle a simple work conversation',focus:'Conversation',minutes:15,goal:'Menyapa, meminta klarifikasi, dan menutup percakapan.',input:'Pelajari Could you repeat that?, Let me check, dan Thank you for your help.',practice:'Latih percakapan singkat dengan skenario kerja.',output:'Buat dialog enam sampai delapan baris.',tool:'dialog',toolLabel:'Dialog Bercabang'},
  {day:26,week:4,title:'Read and infer meaning',focus:'Reading',minutes:12,goal:'Memahami konteks saat tidak mengenal semua kata.',input:'Baca satu episode cerita dan perhatikan konteks kalimat.',practice:'Tebak arti dua kata dari kalimat di sekitarnya.',output:'Jelaskan pesan utama cerita dengan bahasamu sendiri.',tool:'reading',toolLabel:'Perpustakaan Cerita'},
  {day:27,week:4,title:'Support an idea with reasons',focus:'Writing',minutes:15,goal:'Mengembangkan paragraf dengan alasan dan contoh.',input:'Pelajari because, for example, however, dan therefore.',practice:'Susun kalimat utama, alasan, dan contoh.',output:'Tulis paragraf 60–80 kata tentang topik yang kamu sukai.',tool:'writing',toolLabel:'Writing Coach'},
  {day:28,week:4,title:'Mixed-skill challenge',focus:'Assessment',minutes:15,goal:'Menggabungkan vocabulary, grammar, reading, dan listening.',input:'Tinjau catatan empat minggu terakhir.',practice:'Kerjakan tantangan atau kuis campuran yang tersedia.',output:'Pilih satu keterampilan yang paling perlu ditingkatkan.',tool:'quiz',toolLabel:'Kuis & Materi'},
  {day:29,week:5,title:'Prepare a one-minute introduction',focus:'Speaking',minutes:15,goal:'Menyampaikan perkenalan dan tujuan dengan lebih lancar.',input:'Susun pembuka, informasi diri, pengalaman, dan tujuan.',practice:'Latih perkenalan satu menit sebanyak dua kali.',output:'Rekam versi terbaik dan evaluasi kejelasan suara.',tool:'practice',toolLabel:'Latihan Bicara'},
  {day:30,week:5,title:'Final review and reflection',focus:'Review',minutes:15,goal:'Meninjau perjalanan 30 hari dan menetapkan langkah berikutnya.',input:'Buka kembali ringkasan progres dan kesalahan yang pernah muncul.',practice:'Selesaikan review kosakata dan soal yang masih tertunda.',output:'Tulis tiga kemajuan, dua tantangan, dan target belajar berikutnya.',tool:'mistakes',toolLabel:'Smart Mistake Review'}
 ];
 const TASK_LABELS=['Pelajari dan pahami materi hari ini','Kerjakan latihan inti','Buat atau ucapkan hasil latihanmu'];
 function dateKey(date){
  const d=date||new Date();
  return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
 }
 function ensurePlan(){
  if(typeof state==='undefined')return null;
  if(!state.ardyil120Program||typeof state.ardyil120Program!=='object'||Array.isArray(state.ardyil120Program)){
   state.ardyil120Program={version:1,startedOn:'',completedDays:[],checklist:{},completedLog:[]};
  }
  const db=state.ardyil120Program;
  if(!Array.isArray(db.completedDays))db.completedDays=[];
  db.completedDays=Array.from(new Set(db.completedDays.map(Number).filter(n=>Number.isInteger(n)&&n>=1&&n<=30))).sort((a,b)=>a-b);
  if(!db.checklist||typeof db.checklist!=='object'||Array.isArray(db.checklist))db.checklist={};
  if(!Array.isArray(db.completedLog))db.completedLog=[];
  return db;
 }
 function savePlan(){
  if(typeof save==='function')save();
 }
 function nextDay(db){
  for(let day=1;day<=30;day++)if(!db.completedDays.includes(day))return day;
  return 30;
 }
 function progress(db){return Math.round(db.completedDays.length/30*100);}
 function safeText(value){
  return String(value).replace(/[&<>"']/g,function(ch){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch];});
 }
 function cardMarkup(db){
  const next=nextDay(db),done=db.completedDays.length,percent=progress(db),started=!!db.startedOn;
  const title=done===30?'Program 30 Hari Selesai':started?'Hari '+next+' · '+PROGRAM_DAYS[next-1].title:'Mulai program belajar 30 hari';
  const detail=done===30?'Kamu telah menuntaskan seluruh 30 sesi. Tetapkan target baru dan pertahankan kebiasaan belajarmu.':started?done+' dari 30 sesi selesai · lanjutkan satu langkah berikutnya.':'Rute belajar offline dengan latihan vocabulary, grammar, speaking, listening, reading, dan writing.';
  return '<article class="dash-panel ardyil120-card" id="ardyil120StudyPlanCard" aria-label="Program belajar 30 hari">'+
   '<div class="ardyil120-card-top"><span class="ardyil120-kicker">ARDYIL MOMENTUM · 30 HARI</span><span class="dash-range">'+done+'/30 SESI</span></div>'+
   '<h3>'+safeText(title)+'</h3><p>'+safeText(detail)+'</p>'+
   '<div class="ardyil120-meter" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="'+percent+'"><i style="width:'+percent+'%"></i></div>'+
   '<div class="ardyil120-row"><span class="ardyil120-meta">'+percent+'% perjalanan selesai</span><button class="btn primary" type="button" id="ardyil120OpenProgram">Buka program →</button></div>'+
  '</article>';
 }
 function renderCard(){
  const target=document.getElementById('mistakeReviewDashboardCard');
  if(!target||typeof state==='undefined')return;
  const old=document.getElementById('ardyil120StudyPlanCard');
  if(old)old.remove();
  const db=ensurePlan();
  target.insertAdjacentHTML('afterend',cardMarkup(db));
  const button=document.getElementById('ardyil120OpenProgram');
  if(button)button.addEventListener('click',function(){openProgram();});
 }
 function renderOverview(){
  const db=ensurePlan(),body=document.getElementById('modalBody');
  if(!db||!body)return;
  const done=db.completedDays.length,percent=progress(db),next=nextDay(db);
  let html='<div class="ardyil120-modal-hero"><span class="ardyil120-kicker">OFFLINE PERSONAL LEARNING ROUTE</span><h3>Program Momentum 30 Hari</h3><p>Langkah harian yang terarah untuk membangun vocabulary, grammar, speaking, listening, reading, dan writing. Progres tersimpan pada profil lokal ARDYIL.</p></div>'+
   '<div class="ardyil120-stat-row"><div class="ardyil120-stat"><b>'+done+'/30</b><small>SESI SELESAI</small></div><div class="ardyil120-stat"><b>'+percent+'%</b><small>PROGRES</small></div><div class="ardyil120-stat"><b>'+(done===30?'✓':'15 XP')+'</b><small>HADIAH PER SESI</small></div></div>';
  if(!db.startedOn){
   html+='<div class="ardyil120-detail"><h3>Mulai dari langkah pertama</h3><p>Setiap sesi membutuhkan sekitar 10–15 menit. Selesaikan tiga langkah kecil untuk menandai satu hari selesai. Tidak ada koneksi internet atau akun cloud yang diperlukan.</p><button class="btn primary" id="ardyil120Start" type="button">Mulai program 30 hari</button></div>';
  }else if(done===30){
   html+='<div class="ardyil120-detail"><h3>Perjalanan selesai. Hebat!</h3><p>Semua sesi sudah ditandai selesai. Gunakan materi dan review ARDYIL untuk mempertahankan kemampuan yang telah kamu latih.</p><button class="btn soft" id="ardyil120Review" type="button">Buka review akhir</button></div>';
  }else{
   const nextItem=PROGRAM_DAYS[next-1];
   html+='<div class="ardyil120-detail"><span class="ardyil120-kicker">SESI BERIKUTNYA</span><h3>Hari '+next+' · '+safeText(nextItem.title)+'</h3><p>'+safeText(nextItem.goal)+'</p><button class="btn primary" id="ardyil120Continue" type="button">Lanjutkan hari '+next+' →</button></div>';
  }
  for(let week=1;week<=5;week++){
   const list=PROGRAM_DAYS.filter(item=>item.week===week);
   const weekDone=list.filter(item=>db.completedDays.includes(item.day)).length;
   html+='<div class="ardyil120-week">Minggu '+week+' · '+weekDone+'/'+list.length+' sesi selesai</div><div class="ardyil120-day-grid">';
   list.forEach(function(item){
    const completed=db.completedDays.includes(item.day),unlocked=db.startedOn&&(item.day<=next||completed||done===30);
    html+='<button class="ardyil120-day" type="button" data-ardyil120-day="'+item.day+'" '+(unlocked?'':'disabled')+'>'+
      '<div class="ardyil120-day-top"><small>HARI '+item.day+'</small><span class="ardyil120-status">'+(completed?'SELESAI':unlocked?'TERBUKA':'TERKUNCI')+'</span></div>'+
      '<b>'+safeText(item.title)+'</b><small>'+safeText(item.focus)+' · '+item.minutes+' menit</small></button>';
   });
   html+='</div>';
  }
  body.innerHTML=html;
  const start=document.getElementById('ardyil120Start');
  if(start)start.addEventListener('click',function(){db.startedOn=dateKey();savePlan();renderOverview();renderCard();});
  const cont=document.getElementById('ardyil120Continue');
  if(cont)cont.addEventListener('click',function(){renderDay(next);});
  const review=document.getElementById('ardyil120Review');
  if(review)review.addEventListener('click',function(){closeModal();if(typeof openMistakeReview==='function')openMistakeReview();});
  body.querySelectorAll('[data-ardyil120-day]').forEach(function(button){
   button.addEventListener('click',function(){const day=Number(button.dataset.ardyil120Day);if(!button.disabled)renderDay(day);});
  });
 }
 function renderDay(dayNumber){
  const db=ensurePlan(),body=document.getElementById('modalBody'),item=PROGRAM_DAYS[dayNumber-1];
  if(!db||!body||!item)return;
  const isDone=db.completedDays.includes(dayNumber),next=nextDay(db),unlocked=db.startedOn&&(dayNumber<=next||isDone||db.completedDays.length===30);
  if(!unlocked){renderOverview();return;}
  const key=String(dayNumber),checked=Array.isArray(db.checklist[key])?db.checklist[key]:[];
  const descriptions=[item.input,item.practice,item.output];
  let html='<button class="btn ghost" type="button" id="ardyil120Back">← Kembali ke program</button>'+
   '<div class="ardyil120-detail"><span class="ardyil120-kicker">HARI '+item.day+' · MINGGU '+item.week+'</span><h3>'+safeText(item.title)+'</h3><p>'+safeText(item.goal)+'</p><div class="ardyil120-row"><span class="ardyil120-meta">'+safeText(item.focus)+'</span><span class="ardyil120-meta">'+item.minutes+' MENIT</span></div></div>'+
   '<p class="muted" style="font-size:11px">Centang tiga langkah setelah kamu mengerjakannya. Sesi hanya dapat diklaim satu kali.</p>';
  descriptions.forEach(function(description,index){
   html+='<label class="ardyil120-task"><input type="checkbox" data-ardyil120-task="'+index+'" '+(checked.includes(index)?'checked':'')+' '+(isDone?'disabled':'')+'><span><b>'+TASK_LABELS[index]+'</b><small>'+safeText(description)+'</small></span></label>';
  });
  html+='<div class="ardyil120-detail"><div class="ardyil120-row"><b id="ardyil120TaskCount">'+checked.length+'/3 langkah selesai</b><span class="ardyil120-meta">'+(isDone?'SESI TUNTAS':'TARGET HARI INI')+'</span></div>'+
   '<div class="ardyil120-actions"><button class="btn soft" type="button" id="ardyil120LaunchTool">'+safeText(item.toolLabel)+' →</button>'+
   '<button class="btn primary" type="button" id="ardyil120CompleteDay" '+(checked.length===3&&!isDone?'':'disabled')+'>'+(isDone?'Sudah selesai':'Selesaikan sesi · +15 XP')+'</button></div></div>';
  body.innerHTML=html;
  document.getElementById('ardyil120Back').addEventListener('click',renderOverview);
  body.querySelectorAll('[data-ardyil120-task]').forEach(function(input){
   input.addEventListener('change',function(){
    const list=Array.isArray(db.checklist[key])?db.checklist[key]:[];
    const index=Number(input.dataset.ardyil120Task),has=list.includes(index);
    db.checklist[key]=input.checked?(has?list:list.concat([index])):list.filter(function(value){return value!==index;});
    savePlan();
    const count=db.checklist[key].length;
    document.getElementById('ardyil120TaskCount').textContent=count+'/3 langkah selesai';
    document.getElementById('ardyil120CompleteDay').disabled=count!==3||isDone;
    renderCard();
   });
  });
  document.getElementById('ardyil120LaunchTool').addEventListener('click',function(){launchTool(item.tool);});
  document.getElementById('ardyil120CompleteDay').addEventListener('click',function(){
   if(isDone||!Array.isArray(db.checklist[key])||db.checklist[key].length!==3)return;
   db.completedDays.push(dayNumber);db.completedDays.sort(function(a,b){return a-b;});
   db.completedLog.push({day:dayNumber,completedAt:new Date().toISOString()});
   state.xp=Math.max(0,Number(state.xp)||0)+15;
   state.coins=Math.max(0,Number(state.coins)||0)+3;
   savePlan();
   if(typeof playUiSound==='function')playUiSound('success');
   if(typeof toast==='function')toast('Hari '+dayNumber+' selesai · +15 XP dan +3 koin');
   renderCard();renderOverview();
  });
 }
 function launchTool(tool){
  if(typeof closeModal==='function')closeModal();
  if(tool==='review'&&typeof openAdaptiveReview==='function'){openAdaptiveReview();return;}
  if(tool==='mistakes'&&typeof openMistakeReview==='function'){openMistakeReview();return;}
  if(typeof go==='function'){
   if(tool==='lesson'||tool==='quiz'){go('belajar');if(tool==='quiz')requestAnimationFrame(function(){const tab=document.querySelector('#studyTabs [data-mode="campus"]');if(tab)tab.click();});return;}
   if(tool==='reading'){go('studio');return;}
   if(tool==='practice'){go('home');requestAnimationFrame(function(){const lab=document.getElementById('pronunciationLab');if(lab)lab.scrollIntoView({behavior:'auto',block:'center'});});return;}
   go('fitur');
   requestAnimationFrame(function(){
    const button=document.querySelector('[data-tool="'+tool+'"]');
    if(button)button.click();
    else if(typeof toast==='function')toast('Buka menu Fitur Belajar untuk memilih latihan terkait.');
   });
  }
 }
 function openProgram(dayNumber){
  if(typeof openModal!=='function')return;
  openModal('Program Momentum 30 Hari','');
  if(dayNumber&&Number.isInteger(Number(dayNumber)))renderDay(Number(dayNumber));
  else renderOverview();
 }
 window.openArdyil120Program=openProgram;
 window.ardyil120ProgramSnapshot=function(){
  const db=ensurePlan();
  return db?{started:!!db.startedOn,completedDays:db.completedDays.slice(),progress:progress(db),nextDay:nextDay(db),xp:Number(state.xp)||0,coins:Number(state.coins)||0}:null;
 };
 renderCard();
})();
</script>
"""

def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: apply-120-learning-program.py <packaged-index.html>")
    path = Path(sys.argv[1])
    if not path.is_file():
        raise SystemExit(f"Packaged HTML not found: {path}")
    html = path.read_text(encoding="utf-8")
    if 'id="mistakeReviewDashboardCard"' not in html:
        raise SystemExit("ARDYIL 120.0 dashboard anchor was not found; refusing an unsafe injection.")
    if 'id="ardyil-120-learning-program-style"' in html or 'id="ardyil-120-learning-program-script"' in html:
        raise SystemExit("ARDYIL 120.0 learning program is already injected; refusing a duplicate.")
    if "</head>" not in html or "</body>" not in html:
        raise SystemExit("HTML document closing tags are missing.")
    html = html.replace("</head>", STYLE + "\n</head>", 1)
    # The certificate HTML is embedded in a JavaScript string and contains its own
    # literal </body>. Insert before the document's final closing body tag, not the
    # first textual occurrence, or the injected script corrupts the main app script.
    body_end = html.rfind("</body>")
    if body_end < 0:
        raise SystemExit("HTML body closing tag was not found for the learning-program injection.")
    html = html[:body_end] + SCRIPT + "\n" + html[body_end:]
    path.write_text(html, encoding="utf-8")
    print("ARDYIL 120.0 Momentum 30-day program injected into the offline academy.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
