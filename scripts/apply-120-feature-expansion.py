#!/usr/bin/env python3
"""Inject five functional offline learning tools into the ARDYIL 120 Learning Studio."""
from pathlib import Path
import sys

LAUNCH = r"""
      <button class="a120-launch" type="button" id="ardyil120OpenGrammarClinic">
        <span class="a120-launch-icon">📘</span><b>Grammar Clinic</b><small>Pelajari pola grammar, contoh bilingual, dan checkpoint tiap topik.</small>
      </button>
      <button class="a120-launch" type="button" id="ardyil120OpenVocabulary">
        <span class="a120-launch-icon">🗂️</span><b>Vocabulary Master</b><small>Flashcard tematik dengan jadwal pengulangan 1, 3, 7, dan 14 hari.</small>
      </button>
      <button class="a120-launch" type="button" id="ardyil120OpenListening">
        <span class="a120-launch-icon">🎧</span><b>Listening Dictation</b><small>Dengarkan suara bahasa Inggris, tulis yang terdengar, lalu periksa hasilnya.</small>
      </button>
      <button class="a120-launch" type="button" id="ardyil120OpenReading">
        <span class="a120-launch-icon">📖</span><b>Reading Comprehension</b><small>Baca bacaan kontekstual dan jawab pertanyaan pemahaman.</small>
      </button>
      <button class="a120-launch" type="button" id="ardyil120OpenWriting">
        <span class="a120-launch-icon">✍️</span><b>Writing Studio</b><small>Tulis paragraf, simpan draf, dan cek struktur dasar tulisan.</small>
      </button>
      <button class="a120-launch" type="button" id="ardyil120OpenSpeaking">
        <span class="a120-launch-icon">🎙️</span><b>Speaking Practice Studio</b><small>Dengarkan prompt, rekam jawaban dengan mikrofon Android, dan putar hasilnya.</small>
      </button>
"""

PANELS = r"""
    <section class="a120-panel a120x-panel" id="ardyil120GrammarClinicPanel" hidden>
      <div class="a120-panel-top"><div><span class="a120-kicker">GRAMMAR LIBRARY · A1–B2</span><h3>Grammar Clinic</h3><p>Pelajari rumus, fungsi, contoh bahasa Inggris, dan terjemahannya. Selesaikan checkpoint untuk menyimpan penguasaan topik.</p></div><button class="a120-back" type="button" data-a120x-back>← Ringkasan</button></div>
      <div class="a120x-topic-grid" id="a120xGrammarTopics"></div>
      <article class="a120x-lesson" id="a120xGrammarLesson" hidden></article>
      <p class="a120-note">Materi ini adalah panduan belajar praktis. Pilih topik yang sesuai dan lanjutkan ke latihan utama untuk memperkuat pemahaman.</p>
    </section>

    <section class="a120-panel a120x-panel" id="ardyil120VocabularyPanel" hidden>
      <div class="a120-panel-top"><div><span class="a120-kicker">SPACED REPETITION · OFFLINE</span><h3>Vocabulary Master</h3><p>Latih kosakata berdasarkan tema dan jadwal pengulangan. Tandai kata yang sudah dikuasai atau perlu diulang.</p></div><button class="a120-back" type="button" data-a120x-back>← Ringkasan</button></div>
      <div class="a120x-vocab-stats" id="a120xVocabStats"></div>
      <label class="a120x-label" for="a120xVocabCategory">Tema kosakata</label>
      <select class="a120-select" id="a120xVocabCategory"><option value="all">Semua tema</option><option value="daily">Daily life</option><option value="work">Work & study</option><option value="travel">Travel</option><option value="feelings">Feelings</option></select>
      <label class="a120x-label" for="a120xVocabFilter">Prioritas pengulangan</label>
      <select class="a120-select" id="a120xVocabFilter"><option value="all">Semua kosakata</option><option value="due">Perlu diulang sekarang</option><option value="known">Sudah dikuasai</option></select>
      <div class="a120x-vocab-card" id="a120xVocabCard"></div>
      <div class="a120-actions">
        <button class="btn soft" type="button" id="a120xVocabAgain">Perlu diulang</button>
        <button class="btn primary" type="button" id="a120xVocabKnown">Saya hafal ✓</button>
      </div>
      <p class="a120-note">Jadwal bertambah bertahap 1 → 3 → 7 → 14 hari saat kata ditandai hafal. Jawaban tetap tersimpan pada akun siswa di perangkat ini.</p>
    </section>

    <section class="a120-panel a120x-panel" id="ardyil120ListeningPanel" hidden>
      <div class="a120-panel-top"><div><span class="a120-kicker">LISTEN · TYPE · CHECK</span><h3>Listening Dictation</h3><p>Dengarkan kalimat menggunakan suara perangkat, lalu ketik apa yang kamu dengar. Putar ulang boleh dilakukan.</p></div><button class="a120-back" type="button" data-a120x-back>← Ringkasan</button></div>
      <div class="a120-meta"><span id="a120xListeningCounter">LATIHAN 1/10</span><span id="a120xListeningLevel">A1</span></div>
      <div class="a120-progress"><i id="a120xListeningProgress"></i></div>
      <div class="a120x-listen-box">
        <div class="a120x-listen-icon">🔊</div>
        <h3>Siap mendengarkan?</h3>
        <p id="a120xListeningPrompt">Tekan tombol putar untuk mendengarkan kalimat.</p>
        <div class="a120-actions"><button class="btn primary" type="button" id="a120xPlayListening">▶ Putar normal</button><button class="btn soft" type="button" id="a120xPlayListeningSlow">▶ Putar pelan</button></div>
      </div>
      <label class="a120x-label" for="a120xListeningInput">Ketik kalimat yang kamu dengar</label>
      <textarea class="a120x-textarea" id="a120xListeningInput" rows="3" placeholder="Write the sentence you hear..."></textarea>
      <div class="a120-actions"><button class="btn primary" type="button" id="a120xCheckListening">Periksa jawaban</button><button class="btn soft" type="button" id="a120xShowListeningHint">Lihat petunjuk arti</button><button class="btn soft" type="button" id="a120xNextListening" hidden>Latihan berikutnya →</button></div>
      <div class="a120x-feedback" id="a120xListeningFeedback" aria-live="polite" hidden></div>
      <p class="a120-note">Kualitas suara mengikuti mesin Text-to-Speech dan paket bahasa yang tersedia di Android. Untuk suara offline, pastikan data suara English sudah terpasang di pengaturan perangkat.</p>
    </section>

    <section class="a120-panel a120x-panel" id="ardyil120ReadingPanel" hidden>
      <div class="a120-panel-top"><div><span class="a120-kicker">READING · UNDERSTANDING</span><h3>Reading Comprehension</h3><p>Baca teks pendek dari situasi sehari-hari, pahami detailnya, dan jawab pertanyaan satu per satu.</p></div><button class="a120-back" type="button" data-a120x-back>← Ringkasan</button></div>
      <label class="a120x-label" for="a120xReadingPassage">Pilih bacaan</label>
      <select class="a120-select" id="a120xReadingPassage"></select>
      <article class="a120x-reading" id="a120xReadingText"></article>
      <div class="a120-meta"><span id="a120xReadingQuestionCount">PERTANYAAN 1/3</span><span id="a120xReadingScore">SKOR 0</span></div>
      <div class="a120-progress"><i id="a120xReadingProgress"></i></div>
      <div class="a120-question"><div class="a120-question-text" id="a120xReadingQuestion"></div></div>
      <div class="a120-choices" id="a120xReadingChoices"></div>
      <div class="a120x-feedback" id="a120xReadingFeedback" aria-live="polite" hidden></div>
      <div class="a120-actions"><button class="btn primary" type="button" id="a120xNextReading" hidden>Pertanyaan berikutnya →</button></div>
    </section>

    <section class="a120-panel a120x-panel" id="ardyil120WritingPanel" hidden>
      <div class="a120-panel-top"><div><span class="a120-kicker">WRITING PRACTICE · PERSONAL DRAFTS</span><h3>Writing Studio</h3><p>Tulis teks sesuai prompt, simpan draf, dan gunakan checklist untuk memperbaiki dasar penulisan.</p></div><button class="a120-back" type="button" data-a120x-back>← Ringkasan</button></div>
      <label class="a120x-label" for="a120xWritingPrompt">Topik tulisan</label>
      <select class="a120-select" id="a120xWritingPrompt"><option value="intro">Introduce yourself</option><option value="routine">My daily routine</option><option value="memory">A memorable day</option><option value="goal">My learning goals</option><option value="opinion">An opinion I want to share</option></select>
      <div class="a120x-prompt" id="a120xWritingPromptText"></div>
      <label class="a120x-label" for="a120xWritingDraft">Draft tulisan bahasa Inggris</label>
      <textarea class="a120x-textarea a120x-writing" id="a120xWritingDraft" rows="8" placeholder="Start writing in English..."></textarea>
      <div class="a120x-writing-meta"><span id="a120xWritingWordCount">0 kata</span><span id="a120xWritingSaveState">Belum disimpan</span></div>
      <div class="a120-actions"><button class="btn primary" type="button" id="a120xAnalyzeWriting">Periksa tulisan</button><button class="btn soft" type="button" id="a120xSaveWriting">Simpan draf</button><button class="btn soft" type="button" id="a120xShowWritingExample">Contoh jawaban</button></div>
      <div class="a120x-feedback" id="a120xWritingFeedback" aria-live="polite" hidden></div>
      <div class="a120x-prompt" id="a120xWritingExample" hidden></div>
      <p class="a120-note">Pemeriksaan di sini bersifat checklist dasar di perangkat, bukan penilaian AI atau koreksi grammar menyeluruh. Draf tersimpan secara lokal per akun.</p>
    </section>

    <section class="a120-panel a120x-panel" id="ardyil120SpeakingPanel" hidden>
      <div class="a120-panel-top"><div><span class="a120-kicker">SPEAK · RECORD · REVIEW</span><h3>Speaking Practice Studio</h3><p>Jawab prompt bahasa Inggris dengan suara sendiri. Dengarkan pertanyaannya, rekam jawaban, lalu putar ulang rekaman untuk mengevaluasi kelancaran dan kejelasan.</p></div><button class="a120-back" type="button" data-a120x-back>← Ringkasan</button></div>
      <div class="a120-meta"><span id="a120xSpeakingCounter">PROMPT 1/10</span><span id="a120xSpeakingLevel">A1</span></div>
      <div class="a120-progress"><i id="a120xSpeakingProgress"></i></div>
      <article class="a120x-speaking-card">
        <div class="a120-kicker">SPEAKING PROMPT</div>
        <h3 id="a120xSpeakingQuestion"></h3>
        <p id="a120xSpeakingGuide"></p>
        <button type="button" class="a120-back" id="a120xPlaySpeakingPrompt">🔊 Dengarkan pertanyaan</button>
      </article>
      <div class="a120x-speaking-status" id="a120xSpeakingStatus" role="status" aria-live="polite">Tekan Mulai rekam ketika kamu siap berbicara.</div>
      <div class="a120-actions">
        <button class="btn primary" type="button" id="a120xStartSpeakingRecord">● Mulai rekam</button>
        <button class="btn soft" type="button" id="a120xStopSpeakingRecord" disabled>■ Selesai rekam</button>
      </div>
      <audio id="a120xSpeakingPlayer" controls preload="none" hidden></audio>
      <div class="a120x-actions">
        <button type="button" class="a120-back" id="a120xShowSpeakingExample">Lihat contoh jawaban</button>
      </div>
      <article class="a120x-prompt" id="a120xSpeakingExample" hidden></article>
      <div class="a120-actions">
        <button class="btn soft" type="button" id="a120xPreviousSpeaking">← Sebelumnya</button>
        <button class="btn primary" type="button" id="a120xNextSpeaking">Prompt berikutnya →</button>
      </div>
      <p class="a120-note">Rekaman disimpan secara privat di perangkat. Untuk menjaga penyimpanan, hanya rekaman terbaru yang tersedia untuk diputar; rekaman baru menggantikan file rekaman sebelumnya. Fitur ini tidak memakai pengenalan suara otomatis atau memberi skor pelafalan AI.</p>
    </section>
"""

STYLE = r"""
<style id="ardyil-120-feature-expansion-style">
#ardyil120LearningStudio .a120x-panel[hidden]{display:none!important}
#ardyil120LearningStudio .a120x-topic-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:12px 0}
#ardyil120LearningStudio .a120x-topic{display:flex;align-items:center;gap:8px;min-height:50px;padding:10px;border:1px solid var(--line);border-radius:13px;background:var(--paper);color:var(--ink);text-align:left;font:inherit;cursor:pointer}
#ardyil120LearningStudio .a120x-topic[aria-pressed=true]{border-color:var(--accent);background:color-mix(in srgb,var(--accent) 10%,var(--paper))}
#ardyil120LearningStudio .a120x-topic b{font-size:11px;line-height:1.3}
#ardyil120LearningStudio .a120x-topic small{display:block;color:var(--muted);font-size:9px}
#ardyil120LearningStudio .a120x-topic-mark{margin-left:auto;color:#278b70;font-weight:950}
#ardyil120LearningStudio .a120x-lesson,#ardyil120LearningStudio .a120x-reading,#ardyil120LearningStudio .a120x-prompt{padding:14px;border:1px solid var(--line);border-radius:16px;background:var(--bg);line-height:1.65;font-size:12px}
#ardyil120LearningStudio .a120x-lesson h4{margin:0 0 6px;font-size:17px}
#ardyil120LearningStudio .a120x-lesson h5{margin:14px 0 5px;font-size:11px}
#ardyil120LearningStudio .a120x-lesson p{margin:7px 0}
#ardyil120LearningStudio .a120x-formula{padding:10px;border-left:3px solid var(--accent);border-radius:8px;background:var(--paper);font-weight:850}
#ardyil120LearningStudio .a120x-example{padding:8px 0;border-bottom:1px solid var(--line)}
#ardyil120LearningStudio .a120x-example:last-child{border-bottom:0}
#ardyil120LearningStudio .a120x-example b{display:block}
#ardyil120LearningStudio .a120x-example small{color:var(--muted)}
#ardyil120LearningStudio .a120x-label{display:block;margin:12px 0 5px;font-size:11px;font-weight:900}
#ardyil120LearningStudio .a120x-vocab-stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px;margin:12px 0}
#ardyil120LearningStudio .a120x-vocab-stats div{padding:10px;border:1px solid var(--line);border-radius:12px;background:var(--bg)}
#ardyil120LearningStudio .a120x-vocab-stats strong{display:block;font-size:19px}
#ardyil120LearningStudio .a120x-vocab-stats small{font-size:9px;color:var(--muted)}
#ardyil120LearningStudio .a120x-vocab-card{min-height:210px;margin:12px 0;padding:20px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:1px solid var(--line);border-radius:20px;background:linear-gradient(145deg,var(--paper),var(--bg))}
#ardyil120LearningStudio .a120x-vocab-word{font-size:clamp(25px,7vw,34px);font-weight:950;letter-spacing:-.04em}
#ardyil120LearningStudio .a120x-vocab-meaning{margin-top:10px;font-size:16px;font-weight:850}
#ardyil120LearningStudio .a120x-vocab-example{margin:8px 0 0;color:var(--muted);font-size:11px;line-height:1.6}
#ardyil120LearningStudio .a120x-vocab-flip{margin-top:14px;padding:9px 13px;border:1px solid var(--line);border-radius:99px;background:var(--paper);color:var(--ink);font-weight:850;cursor:pointer}
#ardyil120LearningStudio .a120x-listen-box{margin:12px 0;padding:18px;text-align:center;border:1px solid var(--line);border-radius:18px;background:var(--bg)}
#ardyil120LearningStudio .a120x-listen-icon{font-size:28px}
#ardyil120LearningStudio .a120x-listen-box h3{margin:5px 0;font-size:15px}
#ardyil120LearningStudio .a120x-listen-box p{margin:5px 0 12px;color:var(--muted);font-size:11px}
#ardyil120LearningStudio .a120x-textarea{box-sizing:border-box;width:100%;min-height:88px;padding:12px;border:1px solid var(--line);border-radius:13px;background:var(--paper);color:var(--ink);font:inherit;font-size:12px;line-height:1.6;resize:vertical}
#ardyil120LearningStudio .a120x-writing{min-height:180px}
#ardyil120LearningStudio .a120x-feedback{margin:12px 0;padding:12px;border:1px solid var(--line);border-radius:13px;background:var(--bg);font-size:11px;line-height:1.65}
#ardyil120LearningStudio .a120x-feedback[hidden]{display:none!important}
#ardyil120LearningStudio .a120x-feedback ul{margin:6px 0 0;padding-left:18px}
#ardyil120LearningStudio .a120x-writing-meta{display:flex;justify-content:space-between;gap:8px;margin-top:6px;color:var(--muted);font-size:9px;font-weight:800}
#ardyil120LearningStudio .a120x-reading{margin:10px 0 14px;white-space:pre-line}
#ardyil120LearningStudio .a120x-reading h4{margin:0 0 7px;font-size:16px}
#ardyil120LearningStudio .a120x-reading small{display:block;margin:0 0 10px;color:var(--muted)}
#ardyil120LearningStudio .a120x-panel :is(button,select,textarea):focus-visible{outline:3px solid var(--ardyil100-focus,var(--accent));outline-offset:3px}
#ardyil120LearningStudio .a120x-speaking-card{margin:12px 0;padding:16px;border:1px solid var(--line);border-radius:18px;background:var(--bg)}
#ardyil120LearningStudio .a120x-speaking-card h3{margin:8px 0;font-size:19px;line-height:1.35}
#ardyil120LearningStudio .a120x-speaking-card p{margin:6px 0;color:var(--muted);font-size:11px;line-height:1.6}
#ardyil120LearningStudio .a120x-speaking-status{margin:10px 0;padding:11px;border:1px solid var(--line);border-radius:12px;background:var(--paper);font-size:11px;line-height:1.55}
#ardyil120LearningStudio #a120xSpeakingPlayer{width:100%;margin:10px 0}
#ardyil120LearningStudio #a120xSpeakingPlayer[hidden]{display:none!important}
#ardyil120LearningStudio .a120x-actions{display:flex;justify-content:center;margin:8px 0}
@media(max-width:560px){#ardyil120LearningStudio .a120x-topic-grid{grid-template-columns:1fr}}
</style>
"""

SCRIPT = r"""
<script id="ardyil-120-feature-expansion-script">
(function initArdyil120Expansion(){
  "use strict";
  var root=document.getElementById("ardyil120LearningStudio");
  if(!root||root.dataset.expansionBound==="true")return;
  root.dataset.expansionBound="true";

  var grammarTopics=[
    {id:"be",level:"A1",title:"Verb to be",goal:"Memperkenalkan identitas, keadaan, dan lokasi.",formula:"Subject + am / is / are + complement",explain:"Gunakan am untuk I, is untuk he/she/it dan subjek tunggal, serta are untuk you/we/they dan subjek jamak. Dalam bentuk negatif, tambahkan not. Untuk pertanyaan, pindahkan to be ke depan subjek.",examples:[["I am a barista.","Saya seorang barista."],["She is not at home.","Dia tidak berada di rumah."],["Are they ready?","Apakah mereka siap?"]],q:"Which sentence is correct?",o:["He are tired.","They is students.","I am ready."],a:2,why:"I selalu berpasangan dengan am."},
    {id:"present-simple",level:"A1",title:"Present Simple",goal:"Menyatakan rutinitas dan fakta.",formula:"Subject + base verb (he/she/it: verb-s)",explain:"Gunakan Present Simple untuk kebiasaan, jadwal, dan fakta umum. Untuk he, she, it, kata kerja biasanya mendapat akhiran -s atau -es. Gunakan do/does untuk pertanyaan dan don't/doesn't untuk negatif.",examples:[["I practise English every day.","Saya berlatih bahasa Inggris setiap hari."],["He works in a cafe.","Dia bekerja di kafe."],["Do you like coffee?","Apakah kamu suka kopi?"]],q:"Choose the correct sentence.",o:["She study every night.","She studies every night.","She studying every night."],a:1,why:"She adalah orang ketiga tunggal, sehingga study berubah menjadi studies."},
    {id:"present-continuous",level:"A1",title:"Present Continuous",goal:"Mengungkapkan kegiatan yang sedang berlangsung.",formula:"Subject + am / is / are + verb-ing",explain:"Gunakan bentuk ini untuk kegiatan yang sedang terjadi sekarang atau situasi sementara. Jangan lupakan to be sebelum kata kerja -ing.",examples:[["I am reading now.","Saya sedang membaca sekarang."],["They are not sleeping.","Mereka tidak sedang tidur."],["Is he working?","Apakah dia sedang bekerja?"]],q:"Complete: We ___ English now.",o:["study","are studying","studies"],a:1,why:"Kegiatan yang sedang berlangsung memakai are + studying."},
    {id:"past-simple",level:"A2",title:"Past Simple",goal:"Menceritakan kejadian yang sudah selesai.",formula:"Subject + verb-2 / was / were",explain:"Gunakan Past Simple untuk kejadian yang selesai di masa lampau. Kata kerja beraturan biasanya mendapat -ed; kata kerja tidak beraturan harus dipelajari bentuk keduanya. Gunakan did untuk pertanyaan dan negatif.",examples:[["We visited Bandung last year.","Kami mengunjungi Bandung tahun lalu."],["She did not call me.","Dia tidak menelepon saya."],["Did you see the film?","Apakah kamu melihat film itu?"]],q:"Which is correct?",o:["Did you went there?","Did you go there?","Do you went there?"],a:1,why:"Setelah did, kata kerja kembali ke bentuk dasar go."},
    {id:"present-perfect",level:"A2",title:"Present Perfect",goal:"Menghubungkan pengalaman atau kejadian lampau dengan masa kini.",formula:"Subject + have / has + past participle",explain:"Gunakan Present Perfect untuk pengalaman tanpa waktu spesifik, perubahan, atau kegiatan yang dimulai di masa lalu dan masih relevan. Since menunjukkan titik awal; for menunjukkan durasi.",examples:[["I have finished my homework.","Saya sudah menyelesaikan PR."],["She has lived here for two years.","Dia sudah tinggal di sini selama dua tahun."],["Have you ever tried sushi?","Pernahkah kamu mencoba sushi?"]],q:"Choose the correct form.",o:["He have seen it.","He has saw it.","He has seen it."],a:2,why:"He memakai has dan bentuk ketiga see adalah seen."},
    {id:"future",level:"A2",title:"Future: will & going to",goal:"Membicarakan prediksi, keputusan, dan rencana.",formula:"will + base verb  |  am/is/are going to + base verb",explain:"Will sering dipakai untuk keputusan spontan dan prediksi. Going to dipakai untuk rencana yang sudah dipikirkan atau prediksi berdasarkan bukti saat ini.",examples:[["I will help you.","Saya akan membantumu."],["We are going to travel next month.","Kami berencana bepergian bulan depan."],["It is going to rain.","Sepertinya akan hujan."]],q:"A plan already decided: We ___ visit Bali next month.",o:["are going to","has","did"],a:0,why:"Going to cocok untuk rencana yang sudah diputuskan."},
    {id:"modals",level:"A2",title:"Modal verbs",goal:"Menyatakan kemampuan, saran, izin, dan kewajiban.",formula:"Subject + modal + base verb",explain:"Can menunjukkan kemampuan atau izin; should memberi saran; must menunjukkan kewajiban kuat. Setelah modal, gunakan kata kerja dasar tanpa to dan tanpa akhiran -s.",examples:[["You should practise more.","Kamu sebaiknya lebih banyak berlatih."],["She can speak English.","Dia bisa berbicara bahasa Inggris."],["We must wear a helmet.","Kami harus memakai helm."]],q:"Choose the correct sentence.",o:["He can speaks.","He can speaking.","He can speak."],a:2,why:"Setelah can, gunakan kata kerja dasar speak."},
    {id:"articles",level:"A2",title:"Articles: a, an, the",goal:"Memilih kata sandang yang tepat.",formula:"a + consonant sound | an + vowel sound | the = specific",explain:"A dan an memperkenalkan benda tunggal yang belum spesifik. Pilih berdasarkan bunyi awal, bukan hanya huruf. The digunakan ketika pendengar tahu benda mana yang dimaksud atau benda itu spesifik.",examples:[["I saw a cat.","Saya melihat seekor kucing."],["She ate an apple.","Dia makan sebuah apel."],["Please close the door.","Tolong tutup pintunya."]],q:"Choose the correct phrase.",o:["a orange","an orange","the orange (any orange, first mention)"],a:1,why:"Orange diawali bunyi vokal, sehingga memakai an."},
    {id:"prepositions",level:"B1",title:"Prepositions of time & place",goal:"Menunjukkan waktu dan lokasi dengan tepat.",formula:"at = precise point | on = day/surface | in = period/inside",explain:"Gunakan at untuk jam atau titik spesifik, on untuk hari dan tanggal, serta in untuk bulan, tahun, periode, atau ruang tertutup. Ada pengecualian idiomatis yang perlu dipelajari melalui contoh.",examples:[["The class starts at 8 a.m.","Kelas dimulai pukul 8 pagi."],["My birthday is in July.","Ulang tahun saya pada bulan Juli."],["The keys are on the table.","Kuncinya berada di atas meja."]],q:"Complete: My appointment is ___ Monday.",o:["at","in","on"],a:2,why:"Hari dalam minggu memakai on."},
    {id:"conditionals",level:"B1",title:"First & Second Conditional",goal:"Menyatakan kemungkinan nyata dan situasi hipotetis.",formula:"If + present, will + base verb | If + past, would + base verb",explain:"First Conditional menyatakan kemungkinan masa depan yang realistis. Second Conditional membayangkan situasi yang tidak nyata atau kecil kemungkinannya. Pada ungkapan If I were you, were umum dipakai untuk semua subjek.",examples:[["If it rains, we will stay home.","Jika hujan, kami akan tinggal di rumah."],["If I had more time, I would learn French.","Jika punya lebih banyak waktu, saya akan belajar bahasa Prancis."],["If I were you, I would ask.","Kalau saya jadi kamu, saya akan bertanya."]],q:"If I had a car, I ___ to work.",o:["drive","will drive","would drive"],a:2,why:"Second Conditional menggunakan would + kata kerja dasar pada klausa hasil."},
    {id:"passive",level:"B2",title:"Passive voice",goal:"Menekankan tindakan atau penerima tindakan.",formula:"be + past participle",explain:"Passive Voice digunakan ketika pelaku tidak diketahui, tidak penting, atau fokus kalimat adalah penerima tindakan. Sesuaikan bentuk be dengan waktu kalimat.",examples:[["The room is cleaned every day.","Ruangan dibersihkan setiap hari."],["The email was sent yesterday.","Email itu dikirim kemarin."],["The project will be completed soon.","Proyek itu akan segera diselesaikan."]],q:"The report must ___ today.",o:["finish","be finished","be finish"],a:1,why:"Setelah modal dalam bentuk pasif, gunakan be + past participle."},
    {id:"reported-speech",level:"B2",title:"Reported speech",goal:"Melaporkan ucapan orang lain.",formula:"reporting verb + (that) + reported clause",explain:"Dalam reported speech, kata ganti dan keterangan waktu dapat berubah mengikuti konteks. Setelah reporting verb bentuk lampau, tense sering mundur satu langkah, kecuali fakta yang masih berlaku atau konteks tertentu.",examples:[["She said, “I am tired.” → She said she was tired.","Dia berkata bahwa dia lelah."],["He told me, “I will call.” → He told me he would call.","Dia mengatakan akan menelepon saya."],["They said, “We have finished.” → They said they had finished.","Mereka berkata bahwa mereka sudah selesai."]],q:"Direct: “I am busy.” → She said she ___ busy.",o:["is","was","will be"],a:1,why:"Dalam pola backshift umum setelah said, am berubah menjadi was."}
  ];

  var words=[
    ["daily","arrange","verb","mengatur","I arrange my books every morning."],["daily","borrow","verb","meminjam","Can I borrow your pen?"],["daily","comfortable","adjective","nyaman","This chair is comfortable."],["daily","decide","verb","memutuskan","We need to decide today."],["daily","enough","determiner","cukup","I have enough time."],["daily","improve","verb","meningkatkan","Practice can improve your English."],["daily","instead","adverb","sebagai gantinya","Let's walk instead of driving."],["daily","prepare","verb","mempersiapkan","I prepare breakfast at six."],["daily","usually","adverb","biasanya","She usually takes the bus."],["daily","careful","adjective","berhati-hati","Be careful when crossing the road."],
    ["work","appointment","noun","janji temu","I have a dentist appointment."],["work","deadline","noun","tenggat waktu","The deadline is Friday."],["work","colleague","noun","rekan kerja","My colleague helped me."],["work","customer","noun","pelanggan","The customer asked a question."],["work","experience","noun","pengalaman","This job requires experience."],["work","feedback","noun","masukan","Thank you for your feedback."],["work","schedule","noun/verb","jadwal / menjadwalkan","I checked my work schedule."],["work","skill","noun","keterampilan","Communication is an important skill."],["work","solution","noun","solusi","We found a simple solution."],["work","achieve","verb","mencapai","You can achieve your goals."],
    ["travel","destination","noun","tujuan perjalanan","Bandung is a popular destination."],["travel","journey","noun","perjalanan","The journey takes two hours."],["travel","luggage","noun","bagasi","Your luggage is ready."],["travel","departure","noun","keberangkatan","Our departure is at noon."],["travel","reservation","noun","reservasi","I made a hotel reservation."],["travel","delayed","adjective","tertunda","The train was delayed."],["travel","nearby","adverb/adjective","di dekat","Is there a pharmacy nearby?"],["travel","explore","verb","menjelajahi","We want to explore the city."],
    ["feelings","confident","adjective","percaya diri","I feel confident before the test."],["feelings","disappointed","adjective","kecewa","He was disappointed with the result."],["feelings","grateful","adjective","bersyukur","I am grateful for your help."],["feelings","nervous","adjective","gugup","She feels nervous before speaking."],["feelings","patient","adjective","sabar","Be patient with yourself."],["feelings","proud","adjective","bangga","Your family is proud of you."],["feelings","relieved","adjective","lega","I felt relieved after the exam."],["feelings","curious","adjective","penasaran","Children are curious about the world."]
  ].map(function(row){return {category:row[0],id:row[1],word:row[1],pos:row[2],meaning:row[3],example:row[4]};});

  words.push.apply(words,[
    ["daily","available","adjective","tersedia","This seat is available."],
    ["daily","avoid","verb","menghindari","Try to avoid sugary drinks."],
    ["daily","balance","noun/verb","keseimbangan / menyeimbangkan","Keep a balance between work and rest."],
    ["daily","collect","verb","mengumpulkan","I collect useful English phrases."],
    ["daily","compare","verb","membandingkan","Compare the two answers carefully."],
    ["daily","convenient","adjective","praktis / nyaman","This location is convenient for me."],
    ["daily","discover","verb","menemukan","We discovered a quiet cafe."],
    ["daily","especially","adverb","terutama","I enjoy fruit, especially mangoes."],
    ["daily","fix","verb","memperbaiki","Can you fix this chair?"],
    ["daily","fresh","adjective","segar","I bought fresh vegetables."],
    ["daily","habit","noun","kebiasaan","Reading is a useful habit."],
    ["daily","invite","verb","mengundang","I will invite my friends."],
    ["daily","lend","verb","meminjamkan","Could you lend me a book?"],
    ["daily","notice","verb","memperhatikan / menyadari","I notice small changes every day."],
    ["daily","ordinary","adjective","biasa","It was an ordinary day."],
    ["daily","prefer","verb","lebih suka","I prefer tea in the evening."],
    ["daily","receive","verb","menerima","Did you receive my message?"],
    ["daily","remind","verb","mengingatkan","Please remind me tomorrow."],
    ["daily","return","verb","mengembalikan","Please return the key after use."],
    ["daily","share","verb","berbagi","We share our ideas with each other."],

    ["work","apply","verb","melamar","She will apply for the job."],
    ["work","assignment","noun","tugas","I finished my English assignment."],
    ["work","attend","verb","menghadiri","I attend an English class every week."],
    ["work","communicate","verb","berkomunikasi","We communicate with customers politely."],
    ["work","complete","verb","menyelesaikan","Please complete this form."],
    ["work","deliver","verb","mengirimkan","They deliver the package today."],
    ["work","department","noun","departemen / bagian","He works in the sales department."],
    ["work","develop","verb","mengembangkan","We develop new skills through practice."],
    ["work","efficient","adjective","efisien","This is an efficient way to study."],
    ["work","employee","noun","karyawan","Every employee has an identification card."],
    ["work","instruction","noun","instruksi / petunjuk","Follow the instructions carefully."],
    ["work","interview","noun/verb","wawancara / mewawancarai","I have a job interview tomorrow."],
    ["work","manage","verb","mengelola","She manages a small team."],
    ["work","meeting","noun","rapat / pertemuan","The meeting starts at nine."],
    ["work","participate","verb","berpartisipasi","Everyone can participate in the discussion."],
    ["work","project","noun","proyek","Our new project begins tomorrow."],
    ["work","provide","verb","menyediakan","The school provides learning materials."],
    ["work","require","verb","membutuhkan / mensyaratkan","This task requires patience."],
    ["work","responsible","adjective","bertanggung jawab","He is responsible for staff training."],
    ["work","succeed","verb","berhasil","You can succeed with regular practice."],

    ["travel","accommodation","noun","akomodasi / tempat menginap","Our accommodation is near the beach."],
    ["travel","abroad","adverb","ke luar negeri","She wants to study abroad."],
    ["travel","arrival","noun","kedatangan","Our arrival time is six in the evening."],
    ["travel","border","noun","perbatasan","We crossed the border by bus."],
    ["travel","cancel","verb","membatalkan","I need to cancel my hotel booking."],
    ["travel","direction","noun","arah / petunjuk arah","Could you give me directions to the station?"],
    ["travel","entrance","noun","pintu masuk","The main entrance is on the left."],
    ["travel","exit","noun","pintu keluar","Please use the next exit."],
    ["travel","fare","noun","ongkos / tarif","The bus fare is affordable."],
    ["travel","flight","noun","penerbangan","Our flight was delayed by an hour."],
    ["travel","guide","noun","pemandu","Our guide speaks English clearly."],
    ["travel","map","noun","peta","I checked the city map before leaving."],
    ["travel","passenger","noun","penumpang","Every passenger needs a valid ticket."],
    ["travel","platform","noun","peron","The train leaves from platform three."],
    ["travel","route","noun","rute","This route is faster in the morning."],
    ["travel","sightseeing","noun","wisata keliling","We went sightseeing around the old town."],
    ["travel","tour","noun","tur / perjalanan wisata","We booked a city tour."],
    ["travel","tourist","noun","wisatawan","A tourist asked me for directions."],
    ["travel","traffic","noun","lalu lintas","There is heavy traffic today."],
    ["travel","vehicle","noun","kendaraan","This vehicle uses electricity."],
    ["travel","view","noun","pemandangan","The mountain view is beautiful."],
    ["travel","visa","noun","visa","You may need a visa to enter the country."],

    ["feelings","anxious","adjective","cemas","I feel anxious before an important exam."],
    ["feelings","ashamed","adjective","malu / merasa bersalah","She felt ashamed of her mistake."],
    ["feelings","calm","adjective","tenang","Take a deep breath and stay calm."],
    ["feelings","cheerful","adjective","ceria","He is cheerful in the morning."],
    ["feelings","confused","adjective","bingung","I am confused by this question."],
    ["feelings","delighted","adjective","sangat senang","We were delighted to meet you."],
    ["feelings","embarrassed","adjective","malu / kikuk","I felt embarrassed when I forgot his name."],
    ["feelings","frustrated","adjective","frustrasi","She was frustrated by the long delay."],
    ["feelings","hopeful","adjective","penuh harapan","I am hopeful about the future."],
    ["feelings","lonely","adjective","kesepian","He felt lonely in a new city."],
    ["feelings","motivated","adjective","termotivasi","I feel motivated to improve my English."],
    ["feelings","overwhelmed","adjective","kewalahan","She felt overwhelmed by the workload."],
    ["feelings","optimistic","adjective","optimistis","I am optimistic about our plan."],
    ["feelings","peaceful","adjective","damai / tenteram","The garden is peaceful in the morning."],
    ["feelings","relaxed","adjective","santai / rileks","I feel relaxed after a short walk."],
    ["feelings","satisfied","adjective","puas","I am satisfied with my progress."],
    ["feelings","sensitive","adjective","sensitif / peka","He is sensitive to loud noise."],
    ["feelings","shy","adjective","pemalu","My brother is shy in large groups."],
    ["feelings","stressed","adjective","stres","I feel stressed before a deadline."],
    ["feelings","surprised","adjective","terkejut","They were surprised by the good news."],
    ["feelings","upset","adjective","sedih / kecewa","She was upset about the result."],
    ["feelings","worried","adjective","khawatir","My parents are worried about me."]
  ].map(function(row){return {category:row[0],id:row[1],word:row[1],pos:row[2],meaning:row[3],example:row[4]};}));
  if(words.length!==120)throw new Error("Vocabulary Master must contain exactly 120 reviewed word cards; got "+words.length+".");

  var listening=[
    {id:"l01",level:"A1",text:"I work in a small coffee shop.",meaning:"Saya bekerja di sebuah kedai kopi kecil."},
    {id:"l02",level:"A1",text:"She drinks water after breakfast.",meaning:"Dia minum air setelah sarapan."},
    {id:"l03",level:"A1",text:"The train leaves at seven o'clock.",meaning:"Kereta berangkat pukul tujuh."},
    {id:"l04",level:"A2",text:"We have studied English for three months.",meaning:"Kami sudah belajar bahasa Inggris selama tiga bulan."},
    {id:"l05",level:"A2",text:"Could you tell me where the nearest bank is?",meaning:"Bisakah kamu memberi tahu lokasi bank terdekat?"},
    {id:"l06",level:"A2",text:"I usually prepare my lessons the night before.",meaning:"Saya biasanya menyiapkan pelajaran pada malam sebelumnya."},
    {id:"l07",level:"B1",text:"Although the weather was bad, the event continued.",meaning:"Walaupun cuacanya buruk, acara tersebut tetap berlangsung."},
    {id:"l08",level:"B1",text:"The manager asked everyone to submit the report by Friday.",meaning:"Manajer meminta semua orang menyerahkan laporan paling lambat hari Jumat."},
    {id:"l09",level:"B2",text:"If I had known about the change, I would have arrived earlier.",meaning:"Jika saya tahu tentang perubahan itu, saya pasti datang lebih awal."},
    {id:"l10",level:"B2",text:"The proposal was carefully reviewed before a final decision was made.",meaning:"Proposal tersebut ditinjau dengan cermat sebelum keputusan akhir dibuat."}
  ];

  var readings=[
    {id:"r01",title:"A Busy Morning",level:"A1",text:"Dina works at a small bakery near her house. She wakes up at five every morning and walks to work. She prepares bread and serves customers until noon. After work, she studies English for thirty minutes. She wants to speak with tourists who visit the bakery.",translation:"Dina bekerja di toko roti kecil dekat rumahnya. Setiap pagi ia bangun pukul lima dan berjalan ke tempat kerja. Ia menyiapkan roti dan melayani pelanggan sampai tengah hari. Setelah bekerja, ia belajar bahasa Inggris selama tiga puluh menit. Ia ingin berbicara dengan wisatawan yang mengunjungi toko rotinya.",qs:[{q:"Where does Dina work?",o:["At a bakery","At a hospital","At a school"],a:0,e:"The first sentence says that Dina works at a small bakery."},{q:"How does she go to work?",o:["By train","On foot","By car"],a:1,e:"She walks to work, which means she goes on foot."},{q:"Why does she study English?",o:["To become a doctor","To speak with tourists","To move abroad"],a:1,e:"She wants to communicate with tourists who visit the bakery."}]},
    {id:"r02",title:"The Lost Wallet",level:"A2",text:"On his way home, Arman found a wallet near the bus stop. It contained some cash, an identity card, and a library card. Instead of keeping it, he contacted the library because its address was printed on the card. The librarian called the owner, who returned the next day to collect the wallet. He thanked Arman for being honest.",translation:"Dalam perjalanan pulang, Arman menemukan dompet dekat halte. Dompet itu berisi uang tunai, kartu identitas, dan kartu perpustakaan. Alih-alih menyimpannya, ia menghubungi perpustakaan karena alamatnya tercetak pada kartu. Pustakawan menghubungi pemiliknya, yang kembali keesokan harinya untuk mengambil dompet. Ia berterima kasih kepada Arman atas kejujurannya.",qs:[{q:"Where did Arman find the wallet?",o:["At the library","Near a bus stop","Inside a shop"],a:1,e:"The text says he found it near the bus stop."},{q:"Why did he contact the library?",o:["The address was on the library card","He wanted to borrow a book","He worked there"],a:0,e:"The library address was printed on the card inside the wallet."},{q:"What quality did Arman show?",o:["Impatience","Dishonesty","Honesty"],a:2,e:"He returned the wallet instead of keeping the money."}]},
    {id:"r03",title:"Learning Through Mistakes",level:"B1",text:"When Rani began learning English, she avoided speaking because she was afraid of making mistakes. Her teacher suggested recording short voice notes every evening. At first, Rani disliked hearing her own voice. After several weeks, however, she noticed that her pronunciation had become clearer and her sentences were more natural. She learned that regular practice was more useful than waiting to feel perfectly ready.",translation:"Ketika Rani mulai belajar bahasa Inggris, ia menghindari berbicara karena takut membuat kesalahan. Gurunya menyarankan merekam pesan suara singkat setiap malam. Awalnya, Rani tidak suka mendengar suaranya sendiri. Namun setelah beberapa minggu, ia menyadari pelafalannya semakin jelas dan kalimatnya lebih alami. Ia belajar bahwa latihan rutin lebih bermanfaat daripada menunggu sampai merasa benar-benar siap.",qs:[{q:"Why did Rani avoid speaking at first?",o:["She had no teacher","She feared making mistakes","She disliked English books"],a:1,e:"The passage explains that she was afraid of making mistakes."},{q:"What practice did her teacher suggest?",o:["Writing a long essay","Watching films all day","Recording short voice notes"],a:2,e:"Her teacher suggested recording short voice notes every evening."},{q:"What lesson did Rani learn?",o:["Practice matters more than waiting for perfection","Mistakes should always be hidden","Speaking is not important"],a:0,e:"The final sentence emphasizes regular practice over waiting to be perfect."}]},
    {id:"r04",title:"A More Sustainable Office",level:"B2",text:"A small design company noticed that employees used disposable cups every day and printed documents that were rarely read. The management introduced reusable bottles, shared digital notes, and a simple paper-saving policy. The changes were not expensive, but they required consistent habits. After three months, the office had reduced waste and employees reported that the workspace felt less cluttered. The company decided to review its energy use next.",translation:"Sebuah perusahaan desain kecil menyadari bahwa karyawan menggunakan gelas sekali pakai setiap hari dan mencetak dokumen yang jarang dibaca. Manajemen memperkenalkan botol pakai ulang, catatan digital bersama, dan kebijakan sederhana untuk menghemat kertas. Perubahan itu tidak mahal, tetapi membutuhkan kebiasaan yang konsisten. Setelah tiga bulan, kantor berhasil mengurangi sampah dan karyawan merasa ruang kerja lebih rapi. Perusahaan memutuskan untuk meninjau penggunaan energinya selanjutnya.",qs:[{q:"What problem did the company identify?",o:["Too many meetings","Waste from cups and printing","A lack of employees"],a:1,e:"The company noticed disposable cups and unnecessary printed documents."},{q:"What made the changes successful?",o:["They were supported by consistent habits","They required expensive equipment","They were completed in one day"],a:0,e:"The text says the measures required consistent habits."},{q:"What will the company review next?",o:["Its energy use","Employee salaries","Its office location"],a:0,e:"The final sentence says the company plans to review its energy use."}]}
  ];

  var writingPrompts={
    intro:{title:"Introduce yourself",detail:"Write 5–8 sentences about your name, work or study, interests, and reason for learning English.",example:"My name is Raka. I work as a barista in Bandung. I enjoy playing the guitar and learning new skills. I am studying English because I want to communicate with more people."},
    routine:{title:"My daily routine",detail:"Describe your usual day. Use the Present Simple and time expressions such as usually, often, and every morning.",example:"I usually wake up at six. I prepare breakfast and go to work. In the evening, I practise English for twenty minutes before I go to bed."},
    memory:{title:"A memorable day",detail:"Describe one meaningful event in the past. Try to use Past Simple verbs and sequence words.",example:"Last Sunday, I visited my old school. I met two friends and talked about our memories. We took some photos and promised to meet again."},
    goal:{title:"My learning goals",detail:"Explain what you want to achieve, why it matters, and what steps you will take.",example:"My goal is to speak English with confidence. I will practise listening every day and learn five useful words. I will also speak with a friend twice a week."},
    opinion:{title:"An opinion I want to share",detail:"State your opinion, give two reasons, and finish with a short conclusion.",example:"I believe reading is a useful habit. It introduces new ideas and improves vocabulary. Even ten minutes a day can make a difference."}
  };

  var speakingPrompts=[
    {id:"sp01",level:"A1",question:"Please introduce yourself. What is your name and what do you do?",guide:"Sebutkan nama, pekerjaan atau kegiatan, tempat tinggal, dan satu hobi.",example:"Hello, my name is Raka. I work as a barista. I live in Bandung, and I enjoy playing the guitar.",translation:"Halo, nama saya Raka. Saya bekerja sebagai barista. Saya tinggal di Bandung dan suka bermain gitar."},
    {id:"sp02",level:"A1",question:"What do you usually do in the morning?",guide:"Ceritakan rutinitas pagi menggunakan Present Simple dan penanda waktu.",example:"I usually wake up at six. I take a shower, prepare breakfast, and go to work.",translation:"Saya biasanya bangun pukul enam. Saya mandi, menyiapkan sarapan, lalu pergi bekerja."},
    {id:"sp03",level:"A1",question:"What food or drink do you enjoy, and why?",guide:"Sebutkan makanan atau minuman favorit dan berikan dua alasan sederhana.",example:"I enjoy fried rice because it is delicious and easy to find. I usually eat it for lunch.",translation:"Saya suka nasi goreng karena rasanya enak dan mudah ditemukan. Saya biasanya memakannya saat makan siang."},
    {id:"sp04",level:"A2",question:"Describe a place you like to visit in your city.",guide:"Jelaskan lokasi, suasana, kegiatan yang bisa dilakukan, dan alasan kamu menyukainya.",example:"I like visiting the city park. It is quiet in the morning, and I can walk there with my friends.",translation:"Saya suka mengunjungi taman kota. Tempat itu tenang pada pagi hari, dan saya bisa berjalan-jalan bersama teman."},
    {id:"sp05",level:"A2",question:"Tell me about something useful you learned recently.",guide:"Gunakan Past Simple untuk menjelaskan hal yang dipelajari dan manfaatnya.",example:"Last week, I learned how to organise my study time. It helped me finish my tasks earlier.",translation:"Minggu lalu, saya belajar mengatur waktu belajar. Itu membantu saya menyelesaikan tugas lebih awal."},
    {id:"sp06",level:"B1",question:"Describe a challenge you faced and how you handled it.",guide:"Susun jawaban menjadi situasi, tindakan yang kamu lakukan, dan hasilnya.",example:"I once had to finish an important task in a short time. I made a simple plan, focused on the main work, and asked for help when necessary.",translation:"Saya pernah harus menyelesaikan tugas penting dalam waktu singkat. Saya membuat rencana sederhana, fokus pada pekerjaan utama, dan meminta bantuan saat diperlukan."},
    {id:"sp07",level:"B1",question:"If you had a free month, what would you do and why?",guide:"Gunakan Second Conditional untuk membayangkan rencana hipotetis.",example:"If I had a free month, I would travel around Indonesia. I would visit new places and practise speaking English with other travellers.",translation:"Jika saya punya waktu luang sebulan, saya akan berkeliling Indonesia. Saya akan mengunjungi tempat baru dan berlatih berbicara bahasa Inggris dengan wisatawan lain."},
    {id:"sp08",level:"B1",question:"Do you think technology makes learning easier? Explain your opinion.",guide:"Sampaikan pendapat, dua alasan, dan satu contoh pengalaman.",example:"I think technology makes learning easier because information is more accessible. For example, I can practise English with offline lessons on my phone.",translation:"Menurut saya teknologi membuat belajar lebih mudah karena informasi lebih mudah diakses. Contohnya, saya bisa berlatih bahasa Inggris dengan pelajaran offline di ponsel."},
    {id:"sp09",level:"B2",question:"Talk about a decision that changed the way you work or study.",guide:"Jelaskan kondisi sebelumnya, keputusan yang diambil, dan dampak jangka panjangnya.",example:"I decided to plan my week every Sunday. At first it felt unnecessary, but it gradually helped me prioritise important work and reduce last-minute stress.",translation:"Saya memutuskan merencanakan minggu setiap hari Minggu. Awalnya terasa tidak perlu, tetapi lama-kelamaan membantu saya menentukan prioritas dan mengurangi stres mendadak."},
    {id:"sp10",level:"B2",question:"What personal skill would you like to improve over the next year?",guide:"Jelaskan keterampilan, alasan, rencana latihan, dan cara mengukur kemajuan.",example:"I would like to improve my public speaking. I plan to practise short talks every week, record myself, and review my clarity and confidence over time.",translation:"Saya ingin meningkatkan kemampuan berbicara di depan umum. Saya berencana berlatih berbicara singkat setiap minggu, merekam diri sendiri, lalu meninjau kejelasan dan rasa percaya diri dari waktu ke waktu."}
  ];
  if(speakingPrompts.length!==10)throw new Error("Speaking Practice Studio requires exactly 10 guided prompts.");

  function escapeHTML(value){return String(value).replace(/[&<>"']/g,function(ch){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch];});}
  function getState(){
    if(typeof state==="undefined"||!state||typeof state!=="object")return null;
    if(!state.ardyil120||typeof state.ardyil120!=="object")state.ardyil120={version:2};
    var base=state.ardyil120;
    if(!base.expansion||typeof base.expansion!=="object")base.expansion={};
    var x=base.expansion;
    if(!x.vocabulary||typeof x.vocabulary!=="object")x.vocabulary={progress:{}};
    if(!x.vocabulary.progress||typeof x.vocabulary.progress!=="object")x.vocabulary.progress={};
    if(!x.grammarLessons||typeof x.grammarLessons!=="object")x.grammarLessons={completed:[],attempts:0,correct:0};
    if(!Array.isArray(x.grammarLessons.completed))x.grammarLessons.completed=[];
    if(!x.listening||typeof x.listening!=="object")x.listening={completed:[],attempts:0};
    if(!Array.isArray(x.listening.completed))x.listening.completed=[];
    if(!x.reading||typeof x.reading!=="object")x.reading={completed:[],attempts:0,correct:0};
    if(!Array.isArray(x.reading.completed))x.reading.completed=[];
    if(!x.writing||typeof x.writing!=="object")x.writing={drafts:{}};
    if(!x.writing.drafts||typeof x.writing.drafts!=="object")x.writing.drafts={};
    if(!x.speaking||typeof x.speaking!=="object")x.speaking={completed:[],attempts:0,lastPrompt:"",lastRecordedAt:""};
    if(!Array.isArray(x.speaking.completed))x.speaking.completed=[];
    x.speaking.attempts=Math.max(0,Number(x.speaking.attempts)||0);
    return x;
  }
  function persist(){if(typeof save==="function")save();}
  function localDateKey(date){
    return date.getFullYear()+"-"+String(date.getMonth()+1).padStart(2,"0")+"-"+String(date.getDate()).padStart(2,"0");
  }
  function todayKey(){return localDateKey(new Date());}
  function addDays(days){var d=new Date();d.setHours(12,0,0,0);d.setDate(d.getDate()+days);return localDateKey(d);}
  function norm(s){return String(s||"").toLowerCase().replace(/[’']/g,"'").replace(/[^a-z0-9'\s]/g," ").replace(/\s+/g," ").trim();}
  function byId(id){return document.getElementById(id);}
  function hidePanels(){
    ["ardyil120Overview","ardyil120GrammarPanel","ardyil120BuilderPanel","ardyil120PlannerPanel",
     "ardyil120GrammarClinicPanel","ardyil120VocabularyPanel","ardyil120ListeningPanel","ardyil120ReadingPanel","ardyil120WritingPanel","ardyil120SpeakingPanel"].forEach(function(id){var el=byId(id);if(el)el.hidden=true;});
    root.querySelectorAll("[data-120-panel]").forEach(function(btn){btn.setAttribute("aria-pressed","false");});
  }
  function openPanel(id){hidePanels();var panel=byId(id);if(panel)panel.hidden=false;}
  function openOverview(){hidePanels();var panel=byId("ardyil120Overview");if(panel)panel.hidden=false;}
  function speak(text,rate){
    rate=Math.max(0.55,Math.min(1.15,Number(rate)||0.88));
    try{
      if(window.ArdyilNative&&typeof window.ArdyilNative.speak==="function"){window.ArdyilNative.speak(text,"en-US",rate,1);return true;}
      if(window.speechSynthesis&&window.SpeechSynthesisUtterance){var u=new SpeechSynthesisUtterance(text);u.lang="en-US";u.rate=rate;window.speechSynthesis.cancel();window.speechSynthesis.speak(u);return true;}
    }catch(e){console.warn("ARDYIL TTS unavailable",e);}
    return false;
  }

  // Grammar Clinic
  var currentGrammar=null;
  function renderGrammarTopics(){
    var x=getState();if(!x)return;
    byId("a120xGrammarTopics").innerHTML=grammarTopics.map(function(t){
      var done=x.grammarLessons.completed.indexOf(t.id)!==-1;
      return '<button type="button" class="a120x-topic" data-a120x-topic="'+t.id+'" aria-pressed="'+(currentGrammar===t.id?'true':'false')+'"><span><small>'+t.level+'</small><b>'+escapeHTML(t.title)+'</b></span><span class="a120x-topic-mark">'+(done?'✓':'›')+'</span></button>';
    }).join("");
  }
  function showGrammarTopic(id){
    var topic=grammarTopics.find(function(t){return t.id===id;});if(!topic)return;
    currentGrammar=id;renderGrammarTopics();
    var lesson=byId("a120xGrammarLesson");
    lesson.hidden=false;
    lesson.innerHTML='<span class="a120-kicker">'+topic.level+' · GRAMMAR TOPIC</span><h4>'+escapeHTML(topic.title)+'</h4><p>'+escapeHTML(topic.goal)+'</p><div class="a120x-formula">'+escapeHTML(topic.formula)+'</div><p>'+escapeHTML(topic.explain)+'</p><h5>Contoh bilingual</h5>'+topic.examples.map(function(item){return '<div class="a120x-example"><b>'+escapeHTML(item[0])+'</b><small>'+escapeHTML(item[1])+'</small><button type="button" class="a120-back" data-a120x-speak="'+escapeHTML(item[0])+'">🔊 Dengarkan contoh</button></div>';}).join("")+'<h5>Checkpoint</h5><p><b>'+escapeHTML(topic.q)+'</b></p><div class="a120-choices">'+topic.o.map(function(option,i){return '<button type="button" class="a120-choice" data-a120x-grammar-answer="'+i+'">'+escapeHTML(option)+'</button>';}).join("")+'</div><div class="a120x-feedback" id="a120xGrammarFeedback" hidden aria-live="polite"></div><div class="a120-actions"><button type="button" class="btn primary" id="a120xMarkGrammarDone">Tandai sudah dipelajari ✓</button></div>';
  }

  // Vocabulary Master with a four-step review schedule.
  var vocabIndex=0,vocabRevealed=false,vocabPool=[];
  function vocabCardState(word){
    var x=getState();return x.vocabulary.progress[word.id]||{stage:0,dueAt:todayKey(),reviews:0,known:false};
  }
  function vocabStats(){
    var x=getState(),due=0,known=0;
    words.forEach(function(w){var p=vocabCardState(w);if(p.dueAt<=todayKey())due++;if(p.known)known++;});
    byId("a120xVocabStats").innerHTML='<div><strong>'+due+'</strong><small>Perlu diulang</small></div><div><strong>'+known+'</strong><small>Sudah hafal</small></div><div><strong>'+words.length+'</strong><small>Total kata</small></div>';
  }
  function buildVocabPool(){
    var category=byId("a120xVocabCategory").value,filter=byId("a120xVocabFilter").value;
    vocabPool=words.filter(function(w){
      if(category!=="all"&&w.category!==category)return false;
      var p=vocabCardState(w);
      if(filter==="due")return p.dueAt<=todayKey();
      if(filter==="known")return !!p.known;
      return true;
    });
    vocabIndex=0;vocabRevealed=false;renderVocab();
  }
  function renderVocab(){
    var x=getState();if(!x)return;
    vocabStats();
    var card=byId("a120xVocabCard");
    card.setAttribute("data-pool-size",String(vocabPool.length));
    if(!vocabPool.length){card.textContent="Tidak ada kata pada filter ini. Pilih semua kosakata atau tema lain.";byId("a120xVocabAgain").disabled=true;byId("a120xVocabKnown").disabled=true;return;}
    var word=vocabPool[vocabIndex%vocabPool.length],p=vocabCardState(word);
    card.innerHTML='<div class="a120x-vocab-word">'+escapeHTML(word.word)+'</div><div class="a120x-vocab-example">'+escapeHTML(word.pos)+' · '+escapeHTML(word.category)+'</div>'+(vocabRevealed?'<div class="a120x-vocab-meaning">'+escapeHTML(word.meaning)+'</div><div class="a120x-vocab-example">'+escapeHTML(word.example)+'</div><button type="button" class="a120x-vocab-flip" id="a120xVocabFlip">Sembunyikan arti</button>':'<button type="button" class="a120x-vocab-flip" id="a120xVocabFlip">Lihat arti dan contoh</button>')+'<div class="a120x-vocab-example">Tahap pengulangan: '+p.stage+'/4 · '+(p.dueAt<=todayKey()?'Siap diulang':'Jadwal berikutnya '+p.dueAt)+'</div><div class="a120-actions"><button type="button" class="a120-back" id="a120xVocabSpeak">🔊 Dengarkan kata</button></div>';
    byId("a120xVocabAgain").disabled=!vocabRevealed;
    byId("a120xVocabKnown").disabled=!vocabRevealed;
  }
  function reviewVocab(known){
    if(!vocabPool.length)return;
    var word=vocabPool[vocabIndex%vocabPool.length],x=getState(),p=vocabCardState(word);
    p.reviews=(Number(p.reviews)||0)+1;
    if(known){p.stage=Math.min(4,(Number(p.stage)||0)+1);p.known=p.stage>=3;p.dueAt=addDays([1,3,7,14][Math.max(0,p.stage-1)]);}
    else{p.stage=0;p.known=false;p.dueAt=todayKey();}
    p.lastReviewed=new Date().toISOString();x.vocabulary.progress[word.id]=p;persist();
    if(byId("a120xVocabFilter").value==="due"||byId("a120xVocabFilter").value==="known"){buildVocabPool();return;}
    vocabIndex=(vocabIndex+1)%vocabPool.length;vocabRevealed=false;renderVocab();
  }

  // Listening Dictation.
  var listeningIndex=0,listeningAnswered=false;
  function renderListening(){
    var item=listening[listeningIndex%listening.length];
    byId("a120xListeningCounter").textContent="LATIHAN "+(listeningIndex+1)+"/"+listening.length;
    byId("a120xListeningLevel").textContent=item.level;
    byId("a120xListeningProgress").style.width=Math.round((listeningIndex+1)/listening.length*100)+"%";
    byId("a120xListeningInput").value="";
    byId("a120xListeningFeedback").hidden=true;
    byId("a120xListeningPrompt").textContent="Dengarkan kalimat. Putar ulang bila perlu.";
    byId("a120xNextListening").hidden=true;
    byId("a120xCheckListening").hidden=false;
    byId("a120xListeningInput").disabled=false;
    listeningAnswered=false;
  }
  function checkListening(){
    if(listeningAnswered)return;
    var x=getState(),item=listening[listeningIndex%listening.length],value=norm(byId("a120xListeningInput").value);
    x.listening.attempts++;var correct=value===norm(item.text);
    var box=byId("a120xListeningFeedback");box.hidden=false;
    if(correct){
      if(x.listening.completed.indexOf(item.id)===-1)x.listening.completed.push(item.id);
      box.textContent="Benar! Kamu menangkap kalimat dengan tepat. "+item.text;
    }else{
      box.textContent="Belum tepat. Coba dengarkan lagi. Petunjuk arti: "+item.meaning;
    }
    byId("a120xNextListening").hidden=false;
    byId("a120xCheckListening").hidden=true;
    byId("a120xListeningInput").disabled=true;
    listeningAnswered=true;persist();
  }

  // Reading Comprehension.
  var readingIndex=0,readingQuestionIndex=0,readingScore=0,readingAnswered=false,readingFinished=false;
  function renderReadingSelector(){
    byId("a120xReadingPassage").innerHTML=readings.map(function(r,i){return '<option value="'+i+'">'+escapeHTML(r.title)+' · '+r.level+'</option>';}).join("");
  }
  function renderReadingQuestion(){
    readingFinished=false;
    var r=readings[readingIndex],q=r.qs[readingQuestionIndex];
    byId("a120xReadingText").innerHTML='<h4>'+escapeHTML(r.title)+'</h4><small>'+r.level+' · Bacaan bahasa Inggris</small>'+escapeHTML(r.text)+'<div class="a120-actions"><button type="button" class="a120-back" id="a120xReadAloud">🔊 Dengarkan bacaan</button></div><details style="margin-top:10px"><summary style="font-weight:800;cursor:pointer">Tampilkan terjemahan Indonesia</summary><p>'+escapeHTML(r.translation)+'</p></details>';
    byId("a120xReadingQuestionCount").textContent="PERTANYAAN "+(readingQuestionIndex+1)+"/"+r.qs.length;
    byId("a120xReadingScore").textContent="SKOR "+readingScore;
    byId("a120xReadingProgress").style.width=Math.round((readingQuestionIndex+1)/r.qs.length*100)+"%";
    byId("a120xReadingQuestion").textContent=q.q;
    byId("a120xReadingChoices").innerHTML=q.o.map(function(o,i){return '<button class="a120-choice" type="button" data-a120x-reading-answer="'+i+'">'+escapeHTML(o)+'</button>';}).join("");
    byId("a120xReadingFeedback").hidden=true;byId("a120xNextReading").hidden=true;readingAnswered=false;
  }
  function startReading(){
    readingIndex=Number(byId("a120xReadingPassage").value)||0;readingQuestionIndex=0;readingScore=0;renderReadingQuestion();
  }
  function answerReading(index){
    if(readingAnswered)return;
    var x=getState(),r=readings[readingIndex],q=r.qs[readingQuestionIndex],correct=index===q.a;
    x.reading.attempts++;if(correct){readingScore++;x.reading.correct++;}
    var box=byId("a120xReadingFeedback");box.hidden=false;box.textContent=(correct?"Benar. ":"Belum tepat. Jawaban yang benar: "+q.o[q.a]+". ")+q.e;
    byId("a120xReadingChoices").querySelectorAll("button").forEach(function(b,i){b.disabled=true;if(i===q.a)b.classList.add("is-correct");else if(i===index&&!correct)b.classList.add("is-wrong");});
    byId("a120xNextReading").hidden=false;readingAnswered=true;persist();
  }
  function nextReading(){
    var r=readings[readingIndex];
    if(readingFinished){
      readingFinished=false;
      byId("a120xNextReading").textContent="Pertanyaan berikutnya →";
      startReading();
      return;
    }
    if(readingQuestionIndex<r.qs.length-1){readingQuestionIndex++;renderReadingQuestion();return;}
    var x=getState();if(readingScore>=2&&x.reading.completed.indexOf(r.id)===-1)x.reading.completed.push(r.id);
    persist();
    byId("a120xReadingFeedback").hidden=false;
    byId("a120xReadingFeedback").textContent="Bacaan selesai. Skor kamu "+readingScore+"/"+r.qs.length+". "+(readingScore>=2?"Bacaan ditandai selesai.":"Coba baca kembali dan ulangi agar pemahamanmu semakin kuat.");
    byId("a120xNextReading").textContent="Ulangi bacaan";
    byId("a120xNextReading").hidden=false;
    readingFinished=true;
  }

  // Writing Studio.
  function currentPrompt(){return writingPrompts[byId("a120xWritingPrompt").value]||writingPrompts.intro;}
  function loadWriting(){
    var id=byId("a120xWritingPrompt").value,p=getState().writing.drafts[id]||{};
    byId("a120xWritingPromptText").innerHTML='<b>'+escapeHTML(currentPrompt().title)+'</b><br>'+escapeHTML(currentPrompt().detail);
    byId("a120xWritingDraft").value=p.text||"";
    updateWritingCount();byId("a120xWritingSaveState").textContent=p.savedAt?"Tersimpan "+new Date(p.savedAt).toLocaleString("id-ID"):"Belum disimpan";
    byId("a120xWritingFeedback").hidden=true;byId("a120xWritingExample").hidden=true;
  }
  function updateWritingCount(){
    var text=byId("a120xWritingDraft").value.trim(),count=text?text.split(/\s+/).length:0;
    byId("a120xWritingWordCount").textContent=count+" kata";
  }
  function saveWriting(){
    var x=getState(),id=byId("a120xWritingPrompt").value;
    x.writing.drafts[id]={text:byId("a120xWritingDraft").value,savedAt:new Date().toISOString()};
    persist();byId("a120xWritingSaveState").textContent="Tersimpan "+new Date().toLocaleTimeString("id-ID");
  }
  function analyzeWriting(){
    var text=byId("a120xWritingDraft").value.trim(),wordsCount=text?text.split(/\s+/).length:0,issues=[];
    if(wordsCount<20)issues.push("Tambahkan detail. Target latihan ini minimal 20 kata.");
    if(text&&text[0]!==text[0].toUpperCase())issues.push("Mulai kalimat pertama dengan huruf kapital.");
    if(text&&!/[.!?]$/.test(text))issues.push("Akhiri tulisan dengan tanda baca yang sesuai.");
    if(/\bi\b/.test(text))issues.push("Pastikan kata ganti I selalu memakai huruf kapital.");
    if(/ {2,}/.test(text))issues.push("Periksa spasi ganda di antara kata.");
    if(!text)issues.push("Tuliskan beberapa kalimat sebelum melakukan pemeriksaan.");
    if(wordsCount>=20&&/[.!?]$/.test(text)&&text[0]===text[0].toUpperCase()&&!/\bi\b/.test(text)&&!/ {2,}/.test(text))issues.push("Checklist dasar selesai. Selanjutnya periksa pilihan kata, tenses, dan alur paragraf secara manual.");
    var box=byId("a120xWritingFeedback");box.hidden=false;
    box.innerHTML="<b>Hasil pemeriksaan dasar</b><ul>"+issues.map(function(v){return "<li>"+escapeHTML(v)+"</li>";}).join("")+"</ul>";
    saveWriting();
  }

  // Speaking Practice Studio reuses the protected native recorder bridge.
  var speakingIndex=0,speakingRecording=false;
  function renderSpeaking(){
    var item=speakingPrompts[speakingIndex],x=getState();
    byId("a120xSpeakingCounter").textContent="PROMPT "+(speakingIndex+1)+"/"+speakingPrompts.length;
    byId("a120xSpeakingLevel").textContent=item.level;
    byId("a120xSpeakingProgress").style.width=Math.round((speakingIndex+1)/speakingPrompts.length*100)+"%";
    byId("a120xSpeakingQuestion").textContent=item.question;
    byId("a120xSpeakingGuide").textContent=item.guide;
    byId("a120xSpeakingExample").hidden=true;
    byId("a120xSpeakingExample").innerHTML="<b>Contoh jawaban</b><p>"+escapeHTML(item.example)+"</p><small>"+escapeHTML(item.translation)+"</small>";
    var completed=x.speaking.completed.indexOf(item.id)!==-1;
    byId("a120xSpeakingStatus").textContent=completed?"Prompt ini pernah direkam. Kamu boleh merekam ulang untuk memperbaiki jawaban.":"Siapkan jawabanmu, lalu tekan Mulai rekam.";
    byId("a120xStartSpeakingRecord").disabled=speakingRecording;
    byId("a120xStopSpeakingRecord").disabled=!speakingRecording;
    byId("a120xPreviousSpeaking").disabled=speakingRecording||speakingIndex===0;
    byId("a120xNextSpeaking").disabled=speakingRecording||speakingIndex===speakingPrompts.length-1;
    byId("a120xNextSpeaking").textContent=speakingIndex===speakingPrompts.length-1?"Prompt terakhir":"Prompt berikutnya →";
  }
  function bindNativeRecorderCallbacks(){
    var oldStarted=window.ardyilNativeRecordStarted;
    window.ardyilNativeRecordStarted=function(message){
      if(typeof oldStarted==="function")oldStarted(message);
      speakingRecording=true;
      byId("a120xSpeakingStatus").textContent="Mikrofon aktif. Ucapkan jawabanmu dengan tempo nyaman.";
      byId("a120xStartSpeakingRecord").disabled=true;
      byId("a120xStopSpeakingRecord").disabled=false;
      byId("a120xPreviousSpeaking").disabled=true;
      byId("a120xNextSpeaking").disabled=true;
    };
    var oldComplete=window.ardyilNativeRecordComplete;
    window.ardyilNativeRecordComplete=function(url){
      if(typeof oldComplete==="function")oldComplete(url);
      speakingRecording=false;
      var x=getState(),item=speakingPrompts[speakingIndex];
      x.speaking.attempts++;
      if(x.speaking.completed.indexOf(item.id)===-1)x.speaking.completed.push(item.id);
      x.speaking.lastPrompt=item.id;
      x.speaking.lastRecordedAt=new Date().toISOString();
      persist();
      var player=byId("a120xSpeakingPlayer");
      player.src=url||"https://appassets.androidplatform.net/recordings/latest.m4a";
      player.hidden=false;
      player.style.display="block";
      renderSpeaking();
      byId("a120xSpeakingStatus").textContent="Rekaman tersimpan. Putar ulang dan evaluasi kejelasan, kelancaran, serta pelafalanmu.";
    };
    var oldError=window.ardyilNativeRecordError;
    window.ardyilNativeRecordError=function(message){
      if(typeof oldError==="function")oldError(message);
      speakingRecording=false;
      renderSpeaking();
      byId("a120xSpeakingStatus").textContent=message||"Rekaman gagal. Periksa izin mikrofon dan coba lagi.";
    };
  }
  function startSpeakingRecording(){
    if(!window.ArdyilNative||typeof window.ArdyilNative.startRecording!=="function"){
      byId("a120xSpeakingStatus").textContent="Perekam Android tidak tersedia pada lingkungan ini.";
      return;
    }
    byId("a120xSpeakingStatus").textContent="Meminta izin mikrofon atau menyiapkan perekaman...";
    window.ArdyilNative.startRecording();
  }
  function stopSpeakingRecording(){
    if(!speakingRecording)return;
    if(window.ArdyilNative&&typeof window.ArdyilNative.stopRecording==="function"){
      window.ArdyilNative.stopRecording();
    }else{
      byId("a120xSpeakingStatus").textContent="Kontrol perekaman Android tidak tersedia.";
    }
  }
  bindNativeRecorderCallbacks();

  root.addEventListener("click",function(event){
    var button=event.target.closest("button");if(!button||!root.contains(button))return;
    var id=button.id;
    var opens={
      ardyil120OpenGrammarClinic:"ardyil120GrammarClinicPanel",
      ardyil120OpenVocabulary:"ardyil120VocabularyPanel",
      ardyil120OpenListening:"ardyil120ListeningPanel",
      ardyil120OpenReading:"ardyil120ReadingPanel",
      ardyil120OpenWriting:"ardyil120WritingPanel",
      ardyil120OpenSpeaking:"ardyil120SpeakingPanel"
    };
    if(opens[id]){
      openPanel(opens[id]);
      if(id==="ardyil120OpenGrammarClinic"){renderGrammarTopics();byId("a120xGrammarLesson").hidden=true;}
      if(id==="ardyil120OpenVocabulary")buildVocabPool();
      if(id==="ardyil120OpenListening")renderListening();
      if(id==="ardyil120OpenReading"){renderReadingSelector();startReading();}
      if(id==="ardyil120OpenWriting")loadWriting();
      if(id==="ardyil120OpenSpeaking")renderSpeaking();
      if(speakingRecording)stopSpeakingRecording();
      return;
    }
    if(button.hasAttribute("data-a120x-back")){if(speakingRecording)stopSpeakingRecording();openOverview();return;}
    if(button.hasAttribute("data-a120x-topic")){showGrammarTopic(button.getAttribute("data-a120x-topic"));return;}
    if(button.hasAttribute("data-a120x-speak")){speak(button.getAttribute("data-a120x-speak"));return;}
    if(id==="a120xPlaySpeakingPrompt"){speak(speakingPrompts[speakingIndex].question,0.9);return;}
    if(id==="a120xStartSpeakingRecord"){startSpeakingRecording();return;}
    if(id==="a120xStopSpeakingRecord"){stopSpeakingRecording();return;}
    if(id==="a120xShowSpeakingExample"){byId("a120xSpeakingExample").hidden=!byId("a120xSpeakingExample").hidden;return;}
    if(id==="a120xPreviousSpeaking"){if(speakingIndex>0){speakingIndex--;renderSpeaking();}return;}
    if(id==="a120xNextSpeaking"){if(speakingIndex<speakingPrompts.length-1){speakingIndex++;renderSpeaking();}return;}
    if(button.hasAttribute("data-a120x-grammar-answer")){
      var topic=grammarTopics.find(function(t){return t.id===currentGrammar;});if(!topic)return;
      var selected=Number(button.getAttribute("data-a120x-grammar-answer")),correct=selected===topic.a,x=getState();
      x.grammarLessons.attempts++;if(correct)x.grammarLessons.correct++;persist();
      var box=byId("a120xGrammarFeedback");box.hidden=false;box.textContent=(correct?"Benar. ":"Belum tepat. Jawaban yang benar: "+topic.o[topic.a]+". ")+topic.why;
      byId("a120xGrammarLesson").querySelectorAll("[data-a120x-grammar-answer]").forEach(function(b,i){b.disabled=true;if(i===topic.a)b.classList.add("is-correct");else if(i===selected&&!correct)b.classList.add("is-wrong");});
      return;
    }
    if(id==="a120xMarkGrammarDone"){
      var x=getState();if(currentGrammar&&x.grammarLessons.completed.indexOf(currentGrammar)===-1)x.grammarLessons.completed.push(currentGrammar);
      persist();renderGrammarTopics();button.textContent="Topik tersimpan ✓";return;
    }
    if(id==="a120xVocabFlip"){vocabRevealed=!vocabRevealed;renderVocab();return;}
    if(id==="a120xVocabSpeak"){if(vocabPool.length)speak(vocabPool[vocabIndex%vocabPool.length].word);return;}
    if(id==="a120xVocabAgain"){reviewVocab(false);return;}
    if(id==="a120xVocabKnown"){reviewVocab(true);return;}
    if(id==="a120xPlayListeningSlow"){var item=listening[listeningIndex%listening.length];if(!speak(item.text,0.68)){byId("a120xListeningFeedback").hidden=false;byId("a120xListeningFeedback").textContent="Suara perangkat tidak tersedia. Periksa mesin Text-to-Speech dan data bahasa English di Android.";}return;}
    if(id==="a120xPlayListening"){var item=listening[listeningIndex%listening.length];if(!speak(item.text,0.88)){byId("a120xListeningFeedback").hidden=false;byId("a120xListeningFeedback").textContent="Suara perangkat tidak tersedia. Periksa mesin Text-to-Speech dan data bahasa English di Android.";}return;}
    if(id==="a120xCheckListening"){checkListening();return;}
    if(id==="a120xShowListeningHint"){var item=listening[listeningIndex%listening.length];byId("a120xListeningFeedback").hidden=false;byId("a120xListeningFeedback").textContent="Petunjuk arti: "+item.meaning;return;}
    if(id==="a120xNextListening"){listeningIndex=(listeningIndex+1)%listening.length;renderListening();return;}
    if(button.hasAttribute("data-a120x-reading-answer")){answerReading(Number(button.getAttribute("data-a120x-reading-answer")));return;}
    if(id==="a120xNextReading"){nextReading();return;}
    if(id==="a120xReadAloud"){speak(readings[readingIndex].text,0.86);return;}
    if(id==="a120xAnalyzeWriting"){analyzeWriting();return;}
    if(id==="a120xSaveWriting"){saveWriting();return;}
    if(id==="a120xShowWritingExample"){var p=byId("a120xWritingExample");p.hidden=!p.hidden;p.textContent=currentPrompt().example;return;}
  });
  byId("a120xVocabCategory").addEventListener("change",buildVocabPool);
  byId("a120xVocabFilter").addEventListener("change",buildVocabPool);
  byId("a120xReadingPassage").addEventListener("change",startReading);
  byId("a120xWritingPrompt").addEventListener("change",loadWriting);
  byId("a120xWritingDraft").addEventListener("input",function(){updateWritingCount();byId("a120xWritingSaveState").textContent="Perubahan belum disimpan";});
  window.ardyil120ExpansionSnapshot=function(){
    var x=getState();if(!x)return null;
    var progress=x.vocabulary.progress,due=0,known=0,categoryCounts={daily:0,work:0,travel:0,feelings:0};
    words.forEach(function(w){var p=progress[w.id]||{stage:0,dueAt:todayKey(),known:false};if(p.dueAt<=todayKey())due++;if(p.known)known++;categoryCounts[w.category]=(categoryCounts[w.category]||0)+1;});
    return {
      grammarLessons:{total:grammarTopics.length,completed:x.grammarLessons.completed.length,attempts:x.grammarLessons.attempts,correct:x.grammarLessons.correct},
      vocabulary:{total:words.length,categories:categoryCounts,due:due,known:known,reviewed:Object.keys(progress).length},
      listening:{total:listening.length,completed:x.listening.completed.length,attempts:x.listening.attempts},
      reading:{total:readings.length,completed:x.reading.completed.length,attempts:x.reading.attempts,correct:x.reading.correct},
      writing:{drafts:Object.keys(x.writing.drafts).length},
      speaking:{total:speakingPrompts.length,completed:x.speaking.completed.length,attempts:x.speaking.attempts,lastPrompt:x.speaking.lastPrompt,lastRecordedAt:x.speaking.lastRecordedAt}
    };
  };
  // Keep the legacy overview counters and the original three modules unchanged.
})();
</script>
"""

def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: apply-120-feature-expansion.py <packaged-index.html>")
    path = Path(sys.argv[1])
    html = path.read_text(encoding="utf-8")
    if 'id="ardyil-120-feature-expansion-script"' in html:
        raise SystemExit("120.0 feature expansion is already present; refusing duplicate injection.")
    launch_anchor = '''      </button>
    </div>

    <section class="a120-panel" id="ardyil120Overview">'''
    if html.count(launch_anchor) != 1:
        raise SystemExit(f"Unique learning studio launcher anchor not found (matches={html.count(launch_anchor)}).")
    html = html.replace(launch_anchor, '''      </button>
''' + LAUNCH + '''    </div>

    <section class="a120-panel" id="ardyil120Overview">''', 1)
    panel_anchor = '''      <p class="a120-note">Rencana mingguan bersifat pribadi dan tersimpan pada akun aktif di perangkat ini. Tidak ada pengingat cloud atau sinkronisasi server.</p>
    </section>
  </section>
"""'''
    panel_html_anchor = '''      <p class="a120-note">Rencana mingguan bersifat pribadi dan tersimpan pada akun aktif di perangkat ini. Tidak ada pengingat cloud atau sinkronisasi server.</p>
    </section>
  </section>'''
    if html.count(panel_html_anchor) != 1:
        raise SystemExit(f"Unique planner panel closing anchor not found (matches={html.count(panel_html_anchor)}).")
    html = html.replace(panel_html_anchor, '''      <p class="a120-note">Rencana mingguan bersifat pribadi dan tersimpan pada akun aktif di perangkat ini. Tidak ada pengingat cloud atau sinkronisasi server.</p>
    </section>

''' + PANELS + '''
  </section>''', 1)
    head = html.lower().find("</head>")
    body = html.lower().rfind("</body>")
    if head < 0 or body < 0:
        raise SystemExit("HTML head/body closing tags were not found.")
    html = html[:head] + STYLE + "\n" + html[head:]
    body = html.lower().rfind("</body>")
    html = html[:body] + SCRIPT + "\n" + html[body:]
    path.write_text(html, encoding="utf-8")
    print("ARDYIL 120.0 feature expansion injected: grammar clinic, 120 spaced-repetition vocabulary cards, 10 listening dictations, 4 reading passages, personal writing drafts, and 10 native-microphone speaking prompts.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
