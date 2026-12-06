#!/usr/bin/env python3
"""Add the ARDYIL 120.0 offline Grammar Sprint, Sentence Builder, and weekly planner."""
from pathlib import Path
import sys

STYLE = r"""
<style id="ardyil-120-learning-studio-style">
#ardyil120LearningStudio{
  margin:18px 0;padding:clamp(15px,3.8vw,24px);border:1px solid var(--line,#e8dfd2);
  border-radius:26px;background:linear-gradient(145deg,var(--paper,#fffdf8),var(--bg,#f7f3ed));
  color:var(--ink,#282238);box-shadow:0 12px 30px rgba(36,29,48,.08);
}
#ardyil120LearningStudio .a120-kicker{display:block;color:var(--accent,#947446);font-size:9px;font-weight:950;letter-spacing:.14em}
#ardyil120LearningStudio .a120-head{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
#ardyil120LearningStudio h2{margin:5px 0 7px;font-size:clamp(21px,4.8vw,28px);line-height:1.18;letter-spacing:-.035em}
#ardyil120LearningStudio h3{margin:0 0 7px;font-size:16px;line-height:1.3}
#ardyil120LearningStudio p{line-height:1.65}
#ardyil120LearningStudio .a120-lead{max-width:64ch;margin:0;color:var(--muted,#716a7c);font-size:12px}
#ardyil120LearningStudio .a120-version{flex:0 0 auto;padding:7px 10px;border:1px solid var(--line,#e8dfd2);border-radius:99px;background:var(--paper,#fffdf8);font-size:9px;font-weight:950}
#ardyil120LearningStudio .a120-stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:16px 0}
#ardyil120LearningStudio .a120-stat{padding:12px;border:1px solid var(--line,#e8dfd2);border-radius:16px;background:var(--paper,#fffdf8);min-width:0}
#ardyil120LearningStudio .a120-stat strong{display:block;font-size:21px;line-height:1.2}
#ardyil120LearningStudio .a120-stat small{display:block;margin-top:4px;color:var(--muted,#716a7c);font-size:9px;font-weight:900;letter-spacing:.055em}
#ardyil120LearningStudio .a120-launch-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px}
#ardyil120LearningStudio .a120-launch{
  display:flex;flex-direction:column;align-items:flex-start;gap:7px;min-width:0;min-height:132px;
  padding:13px;border:1px solid var(--line,#e8dfd2);border-radius:18px;
  background:var(--paper,#fffdf8);color:var(--ink,#282238);text-align:left;
  box-shadow:0 4px 0 color-mix(in srgb,var(--line,#e8dfd2) 78%,transparent);
  cursor:pointer;font:inherit;touch-action:manipulation;
}
#ardyil120LearningStudio .a120-launch:active{transform:translateY(2px);box-shadow:0 1px 0 var(--line,#e8dfd2)}
#ardyil120LearningStudio .a120-launch-icon{display:grid;place-items:center;width:35px;height:35px;border-radius:12px;background:color-mix(in srgb,var(--accent,#947446) 13%,var(--paper,#fffdf8));font-size:18px}
#ardyil120LearningStudio .a120-launch b{font-size:12px;line-height:1.35}
#ardyil120LearningStudio .a120-launch small{color:var(--muted,#716a7c);font-size:10px;line-height:1.5}
#ardyil120LearningStudio .a120-panel{margin-top:14px;padding:15px;border:1px solid var(--line,#e8dfd2);border-radius:20px;background:var(--paper,#fffdf8)}
#ardyil120LearningStudio .a120-panel[hidden]{display:none!important}
#ardyil120LearningStudio .a120-panel-top{display:flex;align-items:flex-start;justify-content:space-between;gap:10px;margin-bottom:12px}
#ardyil120LearningStudio .a120-panel-top p{margin:4px 0 0;color:var(--muted,#716a7c);font-size:11px}
#ardyil120LearningStudio .a120-back{border:0;background:transparent;color:var(--accent,#947446);font-size:11px;font-weight:900;cursor:pointer;white-space:nowrap}
#ardyil120LearningStudio .a120-select{width:100%;min-height:44px;margin:7px 0 11px;padding:10px 12px;border:1px solid var(--line,#e8dfd2);border-radius:13px;background:var(--paper,#fffdf8);color:var(--ink,#282238);font:inherit}
#ardyil120LearningStudio .a120-question{margin:12px 0;padding:15px;border-radius:16px;background:color-mix(in srgb,var(--accent,#947446) 8%,var(--paper,#fffdf8));border:1px solid var(--line,#e8dfd2)}
#ardyil120LearningStudio .a120-question-text{font-size:16px;font-weight:850;line-height:1.55}
#ardyil120LearningStudio .a120-meta{display:flex;justify-content:space-between;gap:8px;color:var(--muted,#716a7c);font-size:10px;font-weight:850}
#ardyil120LearningStudio .a120-progress{height:7px;margin:10px 0;border-radius:99px;background:var(--line,#e8dfd2);overflow:hidden}
#ardyil120LearningStudio .a120-progress i{display:block;height:100%;width:0;background:var(--accent,#947446);border-radius:inherit;transition:width .18s ease}
#ardyil120LearningStudio .a120-choices{display:grid;gap:8px;margin:12px 0}
#ardyil120LearningStudio .a120-choice{
  min-height:45px;padding:11px 13px;border:1px solid var(--line,#e8dfd2);border-radius:13px;
  background:var(--paper,#fffdf8);color:var(--ink,#282238);text-align:left;font:inherit;font-size:12px;cursor:pointer;
}
#ardyil120LearningStudio .a120-choice.is-correct{border-color:#278b70;background:color-mix(in srgb,#278b70 12%,var(--paper,#fffdf8))}
#ardyil120LearningStudio .a120-choice.is-wrong{border-color:#bc684f;background:color-mix(in srgb,#bc684f 11%,var(--paper,#fffdf8))}
#ardyil120LearningStudio .a120-feedback{margin:10px 0;padding:11px 12px;border:1px solid var(--line,#e8dfd2);border-radius:13px;background:var(--bg,#f7f3ed);font-size:11px;line-height:1.65}
#ardyil120LearningStudio .a120-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
#ardyil120LearningStudio .a120-actions .btn{min-height:43px}
#ardyil120LearningStudio .a120-token-list{display:flex;flex-wrap:wrap;gap:8px;margin:13px 0}
#ardyil120LearningStudio .a120-token{
  min-height:42px;padding:9px 12px;border:1px solid var(--line,#e8dfd2);border-radius:12px;
  background:var(--paper,#fffdf8);color:var(--ink,#282238);font-weight:800;font-size:12px;cursor:pointer;
}
#ardyil120LearningStudio .a120-token:disabled{opacity:.35;cursor:default}
#ardyil120LearningStudio .a120-built{min-height:56px;padding:12px;border:1px dashed var(--accent,#947446);border-radius:14px;background:var(--bg,#f7f3ed);font-size:13px;line-height:1.6}
#ardyil120LearningStudio .a120-week{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:5px;margin:10px 0 14px}
#ardyil120LearningStudio .a120-day{
  min-width:0;padding:8px 2px;border:1px solid var(--line,#e8dfd2);border-radius:12px;
  background:var(--paper,#fffdf8);color:var(--ink,#282238);font-size:9px;font-weight:900;cursor:pointer;
}
#ardyil120LearningStudio .a120-day span{display:block;margin-top:4px;font-size:12px}
#ardyil120LearningStudio .a120-day[aria-pressed="true"]{border-color:var(--accent,#947446);background:color-mix(in srgb,var(--accent,#947446) 12%,var(--paper,#fffdf8))}
#ardyil120LearningStudio .a120-task-list{display:grid;gap:8px}
#ardyil120LearningStudio .a120-task{
  display:flex;align-items:center;gap:10px;width:100%;min-height:48px;padding:10px 12px;
  border:1px solid var(--line,#e8dfd2);border-radius:13px;background:var(--paper,#fffdf8);
  color:var(--ink,#282238);text-align:left;font:inherit;cursor:pointer;
}
#ardyil120LearningStudio .a120-task-dot{display:grid;place-items:center;width:23px;height:23px;flex:0 0 23px;border:1px solid var(--line,#e8dfd2);border-radius:8px;font-size:12px}
#ardyil120LearningStudio .a120-task[aria-pressed="true"] .a120-task-dot{background:var(--accent,#947446);color:white;border-color:var(--accent,#947446)}
#ardyil120LearningStudio .a120-task-copy{display:grid;gap:2px;flex:1}
#ardyil120LearningStudio .a120-task-copy b{font-size:11px}
#ardyil120LearningStudio .a120-task-copy small{color:var(--muted,#716a7c);font-size:9px}
#ardyil120LearningStudio .a120-task-min{color:var(--muted,#716a7c);font-size:9px}
#ardyil120LearningStudio :is(button,select):focus-visible{outline:3px solid var(--ardyil100-focus,var(--accent,#947446));outline-offset:3px}
#ardyil120LearningStudio .a120-note{margin:11px 0 0;color:var(--muted,#716a7c);font-size:9px;line-height:1.6}
@media(max-width:560px){
  #ardyil120LearningStudio .a120-launch-grid{grid-template-columns:1fr}
  #ardyil120LearningStudio .a120-launch{min-height:90px;display:grid;grid-template-columns:40px 1fr;align-items:center;column-gap:10px}
  #ardyil120LearningStudio .a120-launch-icon{grid-row:span 2}
  #ardyil120LearningStudio .a120-launch small{grid-column:2}
}
@media(max-width:360px){
  #ardyil120LearningStudio .a120-stats{gap:5px}
  #ardyil120LearningStudio .a120-stat{padding:9px}
  #ardyil120LearningStudio .a120-stat strong{font-size:18px}
  #ardyil120LearningStudio .a120-week{gap:3px}
  #ardyil120LearningStudio .a120-day{font-size:8px}
}
@media(prefers-reduced-motion:reduce){
  #ardyil120LearningStudio *,#ardyil120LearningStudio *:before,#ardyil120LearningStudio *:after{
    animation-duration:0s!important;transition-duration:0s!important;scroll-behavior:auto!important;
  }
}
</style>
"""

PANEL = r"""
  <section class="ardyil120-studio" id="ardyil120LearningStudio" aria-labelledby="ardyil120Title">
    <div class="a120-head">
      <div>
        <span class="a120-kicker">ARDYIL 120.0 · PERSONAL LEARNING STUDIO</span>
        <h2 id="ardyil120Title">Ruang Belajar Pintar</h2>
        <p class="a120-lead">Latihan grammar bertingkat, susun kalimat, dan rencana mingguan yang tersimpan pada akun siswa. Ketiga alat ini berjalan lokal tanpa koneksi internet.</p>
      </div>
      <span class="a120-version">120.0</span>
    </div>
    <div class="a120-stats" aria-live="polite">
      <div class="a120-stat"><strong id="ardyil120GrammarStat">0/0</strong><small>GRAMMAR BENAR</small></div>
      <div class="a120-stat"><strong id="ardyil120BuilderStat">0/8</strong><small>KALIMAT TERSUSUN</small></div>
      <div class="a120-stat"><strong id="ardyil120PlannerStat">0/7</strong><small>HARI AKTIF MINGGU INI</small></div>
    </div>
    <div class="a120-launch-grid" aria-label="Pilih aktivitas belajar">
      <button class="a120-launch" type="button" data-120-panel="grammar" id="ardyil120OpenGrammar">
        <span class="a120-launch-icon">🧠</span><b>Grammar Sprint</b><small>24 soal A1–B2 dengan pembahasan langsung dan sesi 10 soal.</small>
      </button>
      <button class="a120-launch" type="button" data-120-panel="builder" id="ardyil120OpenBuilder">
        <span class="a120-launch-icon">🧩</span><b>Sentence Builder</b><small>Susun delapan kalimat bilingual dari kata-kata yang diacak.</small>
      </button>
      <button class="a120-launch" type="button" data-120-panel="planner" id="ardyil120OpenPlanner">
        <span class="a120-launch-icon">🗓️</span><b>Weekly Study Planner</b><small>Atur rutinitas vocabulary, grammar, speaking, dan reading.</small>
      </button>
    </div>

    <section class="a120-panel" id="ardyil120Overview">
      <h3>Mulai dari langkah kecil</h3>
      <p class="a120-lead">Selesaikan sesi grammar, latih urutan kalimat, lalu tandai target harian. Riwayat alat 120.0 menjadi bagian dari data progres akun yang sama.</p>
      <p class="a120-note">Catatan: Grammar Sprint berisi bank latihan offline buatan ARDYIL, bukan ujian sertifikasi CEFR. Hasilnya menjadi catatan latihan, bukan klaim tingkat bahasa resmi.</p>
    </section>

    <section class="a120-panel a120-panel" id="ardyil120GrammarPanel" hidden>
      <div class="a120-panel-top"><div><span class="a120-kicker">10 QUESTIONS · INSTANT FEEDBACK</span><h3>Grammar Sprint</h3><p>Pilih tingkat latihan. Sesi campuran berisi 10 soal, sedangkan sesi khusus level berisi enam soal pada bank saat ini.</p></div><button class="a120-back" type="button" data-120-back>← Ringkasan</button></div>
      <label for="ardyil120GrammarLevel"><b style="font-size:11px">Tingkat latihan</b></label>
      <select class="a120-select" id="ardyil120GrammarLevel">
        <option value="all">Campuran A1–B2</option><option value="A1">A1 · Beginner</option><option value="A2">A2 · Elementary</option><option value="B1">B1 · Intermediate</option><option value="B2">B2 · Upper-intermediate</option>
      </select>
      <div class="a120-actions"><button class="btn primary" type="button" id="ardyil120StartGrammar">Mulai 10 soal →</button></div>
      <div id="ardyil120QuestionArea" hidden>
        <div class="a120-meta"><span id="ardyil120QuestionCount">SOAL 1/10</span><span id="ardyil120QuestionLevel">A1</span></div>
        <div class="a120-progress"><i id="ardyil120QuestionProgress"></i></div>
        <div class="a120-question"><div class="a120-question-text" id="ardyil120QuestionTitle"></div></div>
        <div class="a120-choices" id="ardyil120Choices"></div>
        <div class="a120-feedback" id="ardyil120GrammarFeedback" aria-live="polite" hidden></div>
        <div class="a120-actions"><button class="btn primary" type="button" id="ardyil120NextGrammar" hidden>Soal berikutnya →</button></div>
      </div>
      <p class="a120-note">Bank latihan terdiri dari 24 soal pilihan ganda level A1, A2, B1, dan B2. Satu jawaban benar tidak otomatis berarti sudah menguasai seluruh level.</p>
    </section>

    <section class="a120-panel" id="ardyil120BuilderPanel" hidden>
      <div class="a120-panel-top"><div><span class="a120-kicker">WORD ORDER · 8 TASKS</span><h3>Sentence Builder</h3><p>Sentuh kata sesuai urutan kalimat. Gunakan petunjuk bahasa Indonesia bila diperlukan.</p></div><button class="a120-back" type="button" data-120-back>← Ringkasan</button></div>
      <div class="a120-meta"><span id="ardyil120BuilderCount">KALIMAT 1/8</span><span>ENGLISH · WORD ORDER</span></div>
      <div class="a120-question"><div class="a120-question-text" id="ardyil120BuilderHint">Susun kalimat bahasa Inggris yang benar.</div></div>
      <div class="a120-built" id="ardyil120BuilderSelection" aria-live="polite">Kata pilihanmu akan muncul di sini.</div>
      <div class="a120-token-list" id="ardyil120BuilderTokens"></div>
      <div class="a120-feedback" id="ardyil120BuilderFeedback" aria-live="polite">Pilih kata satu per satu, lalu periksa susunannya.</div>
      <div class="a120-actions">
        <button class="btn soft" type="button" id="ardyil120ResetBuilder">Ulangi susunan</button>
        <button class="btn primary" type="button" id="ardyil120CheckBuilder">Periksa kalimat</button>
        <button class="btn primary" type="button" id="ardyil120NextBuilder" hidden>Kalimat berikutnya →</button>
      </div>
      <p class="a120-note">Latihan ini memeriksa urutan kata untuk delapan contoh. Gunakan materi grammar utama untuk mempelajari variasi kalimat yang lebih luas.</p>
    </section>

    <section class="a120-panel" id="ardyil120PlannerPanel" hidden>
      <div class="a120-panel-top"><div><span class="a120-kicker">YOUR WEEK · 30 MINUTES A DAY</span><h3>Weekly Study Planner</h3><p>Pilih hari, lalu tandai aktivitas yang selesai. Target harian dapat disesuaikan lewat kebiasaan belajarmu.</p></div><button class="a120-back" type="button" data-120-back>← Ringkasan</button></div>
      <div class="a120-meta"><span id="ardyil120WeekSummary">0 aktivitas selesai minggu ini</span><span id="ardyil120PlannerProgress">0%</span></div>
      <div class="a120-progress"><i id="ardyil120PlannerBar"></i></div>
      <div class="a120-week" id="ardyil120WeekGrid" aria-label="Pilih tanggal dalam minggu ini"></div>
      <div class="a120-task-list" id="ardyil120TaskList"></div>
      <p class="a120-note">Rencana mingguan bersifat pribadi dan tersimpan pada akun aktif di perangkat ini. Tidak ada pengingat cloud atau sinkronisasi server.</p>
    </section>
  </section>
"""

SCRIPT = r"""
<script id="ardyil-120-learning-studio-script">
(function initArdyil120LearningStudio(){
  "use strict";
  var root=document.getElementById("ardyil120LearningStudio");
  if(!root||root.dataset.bound==="true")return;
  root.dataset.bound="true";

  var questions=[
    {id:"g01",level:"A1",q:"She ___ to work every day.",o:["go","goes","going","gone"],a:1,e:"She adalah orang ketiga tunggal. Dalam Simple Present, kata kerja go berubah menjadi goes."},
    {id:"g02",level:"A1",q:"They ___ playing football now.",o:["is","am","are","be"],a:2,e:"Subjek they memakai are dalam Present Continuous: they are playing."},
    {id:"g03",level:"A1",q:"He can ___ very fast.",o:["runs","running","ran","run"],a:3,e:"Setelah modal can, gunakan kata kerja bentuk dasar tanpa -s atau -ing."},
    {id:"g04",level:"A1",q:"There isn't ___ milk left.",o:["some","many","any","few"],a:2,e:"Any lazim dipakai dalam kalimat negatif untuk menyatakan jumlah yang tidak ada."},
    {id:"g05",level:"A1",q:"My sister ___ a student.",o:["are","is","am","be"],a:1,e:"My sister adalah subjek tunggal, jadi pasangan to be yang benar adalah is."},
    {id:"g06",level:"A1",q:"We ___ breakfast at seven yesterday.",o:["have","has","had","having"],a:2,e:"Yesterday menunjukkan masa lampau. Bentuk lampau have adalah had."},
    {id:"g07",level:"A2",q:"I have lived here ___ 2020.",o:["for","since","during","from"],a:1,e:"Since diikuti titik awal waktu, sedangkan for diikuti durasi."},
    {id:"g08",level:"A2",q:"She is interested ___ learning languages.",o:["on","at","in","for"],a:2,e:"Kolokasi yang tepat adalah interested in."},
    {id:"g09",level:"A2",q:"I have never ___ sushi.",o:["eat","ate","eaten","eating"],a:2,e:"Present Perfect memakai have atau has diikuti past participle. Bentuk ketiga eat adalah eaten."},
    {id:"g10",level:"A2",q:"If it rains tomorrow, we ___ at home.",o:["stayed","stay yesterday","will stay","would stayed"],a:2,e:"First Conditional memakai if + Simple Present, lalu will + kata kerja dasar."},
    {id:"g11",level:"A2",q:"The book ___ I borrowed is exciting.",o:["who","where","which","whose"],a:2,e:"Which dapat merujuk pada benda dalam relative clause."},
    {id:"g12",level:"A2",q:"We ___ dinner when the phone rang.",o:["have","had","were having","are having"],a:2,e:"Past Continuous menggambarkan kegiatan yang sedang berlangsung ketika kejadian lain terjadi di masa lampau."},
    {id:"g13",level:"B1",q:"By the time we arrived, the train ___.",o:["leaves","has left","had left","was leave"],a:2,e:"Past Perfect menandai kejadian yang sudah selesai sebelum kejadian lampau lainnya."},
    {id:"g14",level:"B1",q:"He suggested ___ a taxi.",o:["to take","taking","take","took"],a:1,e:"Suggest umumnya diikuti gerund (-ing), bukan infinitive dengan to."},
    {id:"g15",level:"B1",q:"Despite ___ tired, she finished the report.",o:["be","was","being","to be"],a:2,e:"Despite adalah preposisi dan diikuti noun atau gerund. Being tired berarti dalam keadaan lelah."},
    {id:"g16",level:"B1",q:"If I ___ you, I would apologize.",o:["am","was","were","be"],a:2,e:"Dalam ungkapan pengandaian formal If I were you, were digunakan untuk semua subjek."},
    {id:"g17",level:"B1",q:"The report must ___ by Friday.",o:["finish","be finished","finished","be finish"],a:1,e:"Modal passive memakai modal + be + past participle: must be finished."},
    {id:"g18",level:"B1",q:"I look forward to ___ from you.",o:["hear","hearing","heard","be hear"],a:1,e:"Dalam frasa look forward to, kata to adalah preposisi sehingga diikuti gerund."},
    {id:"g19",level:"B2",q:"Not only ___ late, but he also forgot the documents.",o:["he was","was he","he is","did he was"],a:1,e:"Not only di awal klausa formal memicu inversi: auxiliary atau be mendahului subjek."},
    {id:"g20",level:"B2",q:"She denied ___ the confidential document before.",o:["to see","see","having seen","to have saw"],a:2,e:"Deny diikuti gerund. Having seen menekankan bahwa tindakan melihat terjadi sebelumnya."},
    {id:"g21",level:"B2",q:"Hardly ___ the meeting begun when the alarm rang.",o:["did","has","had","was"],a:2,e:"Pola Hardly had + subject + past participle + when digunakan untuk dua kejadian lampau."},
    {id:"g22",level:"B2",q:"The proposal was rejected because it was not financially ___.",o:["viable","visible","valuable","variable"],a:0,e:"Viable berarti layak atau dapat dijalankan, termasuk dari sisi keuangan."},
    {id:"g23",level:"B2",q:"The more you practice, the ___ you become.",o:["confident","most confident","more confident","confidently"],a:2,e:"Pola perbandingan berpasangan adalah the more ..., the more ... ." },
    {id:"g24",level:"B2",q:"No sooner ___ the announcement made than questions began.",o:["was","had","has","did"],a:0,e:"Pola No sooner was the announcement made than ... memakai inversi pasif; was + past participle."}
  ];

  var sentences=[
    {id:"s01",hint:"Dia minum segelas air setiap pagi.",words:["She","drinks","a","glass","of","water","every","morning"],answer:"She drinks a glass of water every morning."},
    {id:"s02",hint:"Mereka sedang belajar bahasa Inggris di perpustakaan.",words:["They","are","studying","English","at","the","library"],answer:"They are studying English at the library."},
    {id:"s03",hint:"Saya belum pernah mengunjungi Bali.",words:["I","have","never","visited","Bali"],answer:"I have never visited Bali."},
    {id:"s04",hint:"Bisakah kamu membuka jendela, tolong?",words:["Could","you","please","open","the","window"],answer:"Could you please open the window?"},
    {id:"s05",hint:"Jika saya selesai lebih awal, saya akan meneleponmu.",words:["If","I","finish","early","I","will","call","you"],answer:"If I finish early, I will call you."},
    {id:"s06",hint:"Buku yang kamu pinjamkan kepadaku menarik.",words:["The","book","that","you","lent","me","is","interesting"],answer:"The book that you lent me is interesting."},
    {id:"s07",hint:"Kami sedang makan malam ketika telepon berdering.",words:["We","were","having","dinner","when","the","phone","rang"],answer:"We were having dinner when the phone rang."},
    {id:"s08",hint:"Belajar bahasa membutuhkan waktu dan latihan.",words:["Learning","a","language","takes","time","and","practice"],answer:"Learning a language takes time and practice."}
  ];

  var tasks=[
    {id:"vocabulary",title:"Vocabulary review",desc:"Ulangi 5–10 kata yang sudah dipelajari.",minutes:10},
    {id:"grammar",title:"Grammar practice",desc:"Kerjakan latihan dan baca pembahasannya.",minutes:10},
    {id:"speaking",title:"Speaking practice",desc:"Ucapkan 5 kalimat menggunakan suara perangkat.",minutes:5},
    {id:"reading",title:"Reading time",desc:"Baca satu cerita atau satu bagian komik.",minutes:5}
  ];

  var grammarRun=null;
  var builderIndex=0;
  var builderSelection=[];
  var builderOrder=[];
  var selectedDay=dateKey(new Date());

  function escapeHtml(value){
    return String(value).replace(/[&<>"']/g,function(ch){
      return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch];
    });
  }
  function dateKey(date){
    var d=new Date(date.getFullYear(),date.getMonth(),date.getDate());
    return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");
  }
  function today(){
    var now=new Date();
    return new Date(now.getFullYear(),now.getMonth(),now.getDate());
  }
  function getStore(){
    if(typeof state==="undefined"||!state||typeof state!=="object")return null;
    if(!state.ardyil120||typeof state.ardyil120!=="object"||Array.isArray(state.ardyil120)){
      state.ardyil120={version:1,grammar:{attempts:0,correct:0,sessions:0,bestStreak:0},builder:{attempts:0,solved:[]},planner:{days:{}}};
    }
    var s=state.ardyil120;
    if(!s.grammar||typeof s.grammar!=="object")s.grammar={attempts:0,correct:0,sessions:0,bestStreak:0};
    if(!s.builder||typeof s.builder!=="object")s.builder={attempts:0,solved:[]};
    if(!Array.isArray(s.builder.solved))s.builder.solved=[];
    if(!s.planner||typeof s.planner!=="object")s.planner={days:{}};
    if(!s.planner.days||typeof s.planner.days!=="object"||Array.isArray(s.planner.days))s.planner.days={};
    ["attempts","correct","sessions","bestStreak"].forEach(function(k){s.grammar[k]=Math.max(0,Number(s.grammar[k])||0);});
    s.builder.attempts=Math.max(0,Number(s.builder.attempts)||0);
    return s;
  }
  function persist(){
    if(typeof save==="function")save();
  }
  function el(id){return root.querySelector("#"+id);}
  function setPanel(name){
    var panels={
      overview:"ardyil120Overview",
      grammar:"ardyil120GrammarPanel",
      builder:"ardyil120BuilderPanel",
      planner:"ardyil120PlannerPanel"
    };
    Object.keys(panels).forEach(function(key){
      var node=el(panels[key]);
      if(node)node.hidden=(key!==name);
    });
    root.querySelectorAll("[data-120-panel]").forEach(function(btn){
      btn.setAttribute("aria-pressed",btn.getAttribute("data-120-panel")===name?"true":"false");
    });
  }
  function weeklyDates(){
    var start=today();
    start.setDate(start.getDate()-((start.getDay()+6)%7));
    return Array.from({length:7},function(_,i){
      var d=new Date(start);d.setDate(start.getDate()+i);return d;
    });
  }
  function dayDoneCount(date){
    var s=getStore();if(!s)return 0;
    var entries=s.planner.days[dateKey(date)];
    return Array.isArray(entries)?entries.length:0;
  }
  function renderStats(){
    var s=getStore();if(!s)return;
    var g=el("ardyil120GrammarStat"),b=el("ardyil120BuilderStat"),p=el("ardyil120PlannerStat");
    if(g)g.textContent=s.grammar.correct+"/"+s.grammar.attempts;
    if(b)b.textContent=s.builder.solved.length+"/"+sentences.length;
    if(p){
      var active=weeklyDates().filter(function(d){return dayDoneCount(d)>0;}).length;
      p.textContent=active+"/7";
    }
  }
  function shuffled(items){
    var copy=items.slice();
    for(var i=copy.length-1;i>0;i--){
      var j=Math.floor(Math.random()*(i+1)),tmp=copy[i];copy[i]=copy[j];copy[j]=tmp;
    }
    return copy;
  }
  function openGrammar(){
    grammarRun=null;
    el("ardyil120QuestionArea").hidden=true;
    el("ardyil120StartGrammar").hidden=false;
    el("ardyil120StartGrammar").textContent="Mulai sesi latihan →";
    setPanel("grammar");
  }
  function renderGrammarQuestion(){
    if(!grammarRun)return;
    var q=grammarRun.items[grammarRun.index];
    el("ardyil120QuestionCount").textContent="SOAL "+(grammarRun.index+1)+"/"+grammarRun.items.length+" · SKOR "+grammarRun.score;
    el("ardyil120QuestionLevel").textContent=q.level;
    el("ardyil120QuestionProgress").style.width=Math.round((grammarRun.index+1)/grammarRun.items.length*100)+"%";
    el("ardyil120QuestionTitle").textContent=q.q;
    el("ardyil120Choices").innerHTML=q.o.map(function(option,index){
      return '<button class="a120-choice" type="button" data-120-option="'+index+'">'+escapeHtml(String.fromCharCode(65+index)+". "+option)+'</button>';
    }).join("");
    el("ardyil120Choices").dataset.answerIndex=String(q.a);
    el("ardyil120GrammarFeedback").hidden=true;
    el("ardyil120NextGrammar").hidden=true;
    el("ardyil120NextGrammar").textContent=grammarRun.index===grammarRun.items.length-1?"Lihat hasil sesi →":"Soal berikutnya →";
    grammarRun.answered=false;
  }
  function startGrammar(){
    var level=el("ardyil120GrammarLevel").value;
    var pool=questions.filter(function(q){return level==="all"||q.level===level;});
    if(!pool.length){
      el("ardyil120GrammarFeedback").hidden=false;
      el("ardyil120GrammarFeedback").textContent="Soal untuk tingkat ini belum tersedia.";
      return;
    }
    var sessionSize=Math.min(10,pool.length);
    grammarRun={items:shuffled(pool).slice(0,sessionSize),index:0,score:0,streak:0,answered:false};
    el("ardyil120StartGrammar").hidden=true;
    el("ardyil120QuestionArea").hidden=false;
    renderGrammarQuestion();
  }
  function answerGrammar(index){
    if(!grammarRun||grammarRun.answered)return;
    var q=grammarRun.items[grammarRun.index],correct=index===q.a;
    grammarRun.answered=true;
    var s=getStore();
    if(s){
      s.grammar.attempts++;
      if(correct){s.grammar.correct++;grammarRun.score++;grammarRun.streak++;s.grammar.bestStreak=Math.max(s.grammar.bestStreak,grammarRun.streak);}
      else grammarRun.streak=0;
      persist();
    }
    root.querySelectorAll("[data-120-option]").forEach(function(btn){
      var optionIndex=Number(btn.getAttribute("data-120-option"));
      btn.disabled=true;
      if(optionIndex===q.a)btn.classList.add("is-correct");
      else if(optionIndex===index)btn.classList.add("is-wrong");
    });
    var feedback=el("ardyil120GrammarFeedback");
    feedback.hidden=false;
    feedback.textContent=(correct?"Benar. ":"Belum tepat. Jawaban yang benar: "+q.o[q.a]+". ")+q.e;
    el("ardyil120NextGrammar").hidden=false;
    renderStats();
  }
  function nextGrammar(){
    if(!grammarRun||!grammarRun.answered)return;
    if(grammarRun.index<grammarRun.items.length-1){
      grammarRun.index++;renderGrammarQuestion();return;
    }
    var finalScore=grammarRun.score;
    var finalTotal=grammarRun.items.length;
    var s=getStore();if(s){s.grammar.sessions++;persist();}
    grammarRun=null;
    el("ardyil120QuestionArea").hidden=false;
    el("ardyil120QuestionCount").textContent="SESI SELESAI";
    el("ardyil120QuestionLevel").textContent="HASIL";
    el("ardyil120QuestionProgress").style.width="100%";
    el("ardyil120QuestionTitle").textContent="Hasil sesi: "+finalScore+" dari "+finalTotal+" jawaban benar.";
    el("ardyil120Choices").innerHTML="";
    el("ardyil120GrammarFeedback").hidden=false;
    el("ardyil120GrammarFeedback").textContent="Periksa kembali pembahasan soal. Ulangi latihan pada tingkat yang sama di sesi berikutnya untuk memperkuat ingatan.";
    el("ardyil120NextGrammar").hidden=true;
    el("ardyil120StartGrammar").hidden=false;
    el("ardyil120StartGrammar").textContent="Mulai sesi baru →";
    renderStats();
  }
  function currentSentence(){
    var s=getStore();if(!s)return null;
    var solved=s.builder.solved;
    for(var i=0;i<sentences.length;i++){
      if(solved.indexOf(sentences[i].id)===-1)return sentences[i];
    }
    return null;
  }
  function renderBuilder(){
    var sentence=currentSentence();
    builderSelection=[];
    if(!sentence){
      el("ardyil120BuilderCount").textContent="SELESAI · 8/8";
      el("ardyil120BuilderHint").textContent="Semua delapan kalimat berhasil kamu susun. Bagus!";
      el("ardyil120BuilderSelection").textContent="Kamu dapat kembali lagi untuk mengulang materi.";
      el("ardyil120BuilderTokens").innerHTML="";
      el("ardyil120BuilderFeedback").textContent="Latihan Sentence Builder telah selesai.";
      el("ardyil120CheckBuilder").hidden=true;
      el("ardyil120ResetBuilder").hidden=true;
      el("ardyil120NextBuilder").hidden=true;
      return;
    }
    builderIndex=sentences.indexOf(sentence);
    builderOrder=shuffled(sentence.words.map(function(word,index){return {word:word,index:index};}));
    el("ardyil120BuilderCount").textContent="KALIMAT "+(builderIndex+1)+"/"+sentences.length;
    el("ardyil120BuilderHint").textContent=sentence.hint;
    el("ardyil120BuilderSelection").textContent="Kata pilihanmu akan muncul di sini.";
    el("ardyil120BuilderTokens").innerHTML=builderOrder.map(function(item,index){
      return '<button class="a120-token" type="button" data-120-token="'+index+'">'+escapeHtml(item.word)+'</button>';
    }).join("");
    el("ardyil120BuilderFeedback").textContent="Pilih kata satu per satu, lalu periksa susunannya.";
    el("ardyil120CheckBuilder").hidden=false;
    el("ardyil120ResetBuilder").hidden=false;
    el("ardyil120NextBuilder").hidden=true;
  }
  function chooseBuilderToken(tokenIndex){
    var sentence=currentSentence();
    if(!sentence||builderSelection.some(function(item){return item.tokenIndex===tokenIndex;}))return;
    var item=builderOrder[tokenIndex];if(!item)return;
    builderSelection.push({tokenIndex:tokenIndex,word:item.word});
    var button=root.querySelector('[data-120-token="'+tokenIndex+'"]');if(button)button.disabled=true;
    el("ardyil120BuilderSelection").textContent=builderSelection.map(function(item){return item.word;}).join(" ")||"Kata pilihanmu akan muncul di sini.";
  }
  function resetBuilder(){
    builderSelection=[];
    root.querySelectorAll("[data-120-token]").forEach(function(btn){btn.disabled=false;});
    el("ardyil120BuilderSelection").textContent="Kata pilihanmu akan muncul di sini.";
    el("ardyil120BuilderFeedback").textContent="Susunan diulang. Coba lagi.";
    el("ardyil120NextBuilder").hidden=true;
  }
  function checkBuilder(){
    var sentence=currentSentence();if(!sentence)return;
    var s=getStore();if(!s)return;
    s.builder.attempts++;
    var actual=builderSelection.map(function(item){return item.word;}).join(" ").replace(/[.,?!]$/,"").trim().toLowerCase();
    var expected=sentence.words.join(" ").replace(/[.,?!]$/,"").trim().toLowerCase();
    if(actual===expected){
      if(s.builder.solved.indexOf(sentence.id)===-1)s.builder.solved.push(sentence.id);
      persist();renderStats();
      el("ardyil120BuilderFeedback").textContent="Tepat! "+sentence.answer;
      el("ardyil120NextBuilder").hidden=false;
      el("ardyil120CheckBuilder").hidden=true;
    }else{
      persist();
      el("ardyil120BuilderFeedback").textContent="Urutannya belum tepat. Perhatikan subjek, kata kerja, dan keterangan. Kamu dapat mengulang susunan.";
      el("ardyil120NextBuilder").hidden=true;
    }
  }
  function renderPlanner(){
    var days=weeklyDates(),grid=el("ardyil120WeekGrid"),s=getStore();
    if(!s)return;
    grid.innerHTML=days.map(function(date){
      var key=dateKey(date),done=dayDoneCount(date);
      var names=["Min","Sen","Sel","Rab","Kam","Jum","Sab"];
      return '<button class="a120-day" type="button" data-120-date="'+key+'" aria-pressed="'+(selectedDay===key?'true':'false')+'">'+names[date.getDay()]+'<span>'+date.getDate()+(done?" · "+done:"")+'</span></button>';
    }).join("");
    var activeDays=days.filter(function(d){return dayDoneCount(d)>0;}).length;
    var completed=days.reduce(function(total,d){return total+dayDoneCount(d);},0);
    var possible=days.length*tasks.length;
    var percent=Math.round(completed/possible*100);
    el("ardyil120WeekSummary").textContent=completed+" dari "+possible+" aktivitas selesai minggu ini";
    el("ardyil120PlannerProgress").textContent=percent+"%";
    el("ardyil120PlannerBar").style.width=percent+"%";
    var selected=Array.isArray(s.planner.days[selectedDay])?s.planner.days[selectedDay]:[];
    el("ardyil120TaskList").innerHTML=tasks.map(function(task){
      var checked=selected.indexOf(task.id)!==-1;
      return '<button class="a120-task" type="button" data-120-task="'+task.id+'" aria-pressed="'+(checked?'true':'false')+'"><span class="a120-task-dot">'+(checked?"✓":"")+'</span><span class="a120-task-copy"><b>'+task.title+'</b><small>'+task.desc+'</small></span><span class="a120-task-min">'+task.minutes+' min</span></button>';
    }).join("");
    renderStats();
  }
  function togglePlannerTask(taskId){
    var task=tasks.find(function(item){return item.id===taskId;});if(!task)return;
    var s=getStore();if(!s)return;
    var done=Array.isArray(s.planner.days[selectedDay])?s.planner.days[selectedDay].slice():[];
    var index=done.indexOf(taskId);
    if(index===-1)done.push(taskId);else done.splice(index,1);
    s.planner.days[selectedDay]=done;
    s.planner.updatedAt=new Date().toISOString();
    persist();renderPlanner();
  }
  function openPlanner(){
    selectedDay=dateKey(today());
    setPanel("planner");
    renderPlanner();
  }

  root.addEventListener("click",function(event){
    var button=event.target.closest("button");
    if(!button||!root.contains(button))return;
    var panelName=button.getAttribute("data-120-panel");
    if(panelName==="grammar"){openGrammar();return;}
    if(panelName==="builder"){setPanel("builder");renderBuilder();return;}
    if(panelName==="planner"){openPlanner();return;}
    if(button.hasAttribute("data-120-back")){setPanel("overview");return;}
    if(button.id==="ardyil120StartGrammar"){startGrammar();return;}
    if(button.hasAttribute("data-120-option")){answerGrammar(Number(button.getAttribute("data-120-option")));return;}
    if(button.id==="ardyil120NextGrammar"){nextGrammar();return;}
    if(button.hasAttribute("data-120-token")){chooseBuilderToken(Number(button.getAttribute("data-120-token")));return;}
    if(button.id==="ardyil120ResetBuilder"){resetBuilder();return;}
    if(button.id==="ardyil120CheckBuilder"){checkBuilder();return;}
    if(button.id==="ardyil120NextBuilder"){renderBuilder();return;}
    if(button.hasAttribute("data-120-date")){
      selectedDay=button.getAttribute("data-120-date");renderPlanner();return;
    }
    if(button.hasAttribute("data-120-task")){togglePlannerTask(button.getAttribute("data-120-task"));return;}
  });

  function init(){
    getStore();
    renderStats();
    setPanel("overview");
    renderPlanner();
  }
  window.ardyil120LearningSnapshot=function(){
    var s=getStore();if(!s)return null;
    return {
      grammar:{attempts:s.grammar.attempts,correct:s.grammar.correct,sessions:s.grammar.sessions,bestStreak:s.grammar.bestStreak},
      builder:{attempts:s.builder.attempts,solved:s.builder.solved.length},
      planner:{days:Object.keys(s.planner.days).length,selectedDay:selectedDay,done:dayDoneCount(new Date(selectedDay+"T00:00:00"))}
    };
  };
  init();
})();
</script>
"""

def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: apply-120-learning-studio.py <packaged-index.html>")
    path = Path(sys.argv[1])
    if not path.is_file():
        raise SystemExit(f"Packaged HTML not found: {path}")
    html = path.read_text(encoding="utf-8")
    if html.count('id="ardyil-120-learning-studio-style"') or html.count('id="ardyil-120-learning-studio-script"') or html.count('id="ardyil120LearningStudio"'):
        raise SystemExit("ARDYIL 120.0 learning studio markers already exist; refusing duplicate injection.")
    anchor = ' <h2 class="release-section-title">Alat belajar personal</h2>'
    if html.count(anchor) != 1:
        raise SystemExit(
            "Unique Fitur Belajar heading was not found "
            f"(matches={html.count(anchor)})."
        )
    html = html.replace(anchor, PANEL + "\n" + anchor, 1)
    head = html.lower().find("</head>")
    if head < 0:
        raise SystemExit("Document head closing tag was not found.")
    html = html[:head] + STYLE + "\n" + html[head:]
    body = html.lower().rfind("</body>")
    if body < 0:
        raise SystemExit("Document body closing tag was not found.")
    html = html[:body] + SCRIPT + "\n" + html[body:]
    path.write_text(html, encoding="utf-8")
    print("ARDYIL 120.0 learning studio injected: 24 offline grammar questions, 8 sentence-building exercises, and account-scoped weekly planner.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
