# ARDYIL — Catatan Pembaruan Siswa & Akademi

**Cabang kerja:** `update/ardyil-student-recovery-and-learning-50`  
**Status:** sumber Tahap 1–4 tersimpan; validasi browser lulus; APK QA video-free Tahap 4 berhasil dibuat dan ditandatangani pada 1 Desember 2026. Uji perangkat fisik masih menunggu.

## Perubahan yang sudah diterapkan

### Akun siswa dan pemulihan
- Setiap siswa tetap memiliki akun, profil, dan progres terpisah.
- Pendaftaran membuat kode pemulihan sekali tampil dengan format `ARDYIL-XXXX-XXXX-XXXX`.
- Yang disimpan pada data lokal hanyalah salt dan hash kode pemulihan; kode asli tidak disimpan sebagai teks biasa.
- Lupa password dapat diatasi dengan username, kode pemulihan, dan password baru.
- Kode pemulihan diganti setelah dipakai.
- Akun lama yang belum punya kode dapat membuatnya setelah login melalui **Profil → Keamanan Akun**.

### Akademi dan evaluasi
- Jumlah materi diperluas menjadi 50.
- Bank soal inti berisi 50 pertanyaan buatan tangan, satu per materi.
- Sistem latihan membentuk 50 pertanyaan untuk setiap materi dari contoh bilingual, dengan jenis terjemahan Inggris–Indonesia, Indonesia–Inggris, melengkapi kata, dan menyusun kalimat.
- Total bank lintas materi: 2.500 pertanyaan yang dibentuk saat aplikasi berjalan.
- Kuis umum dapat memilih 10, 20, 30, atau 50 pertanyaan.
- Latihan per materi menyimpan hasil checkpoint; kuis umum menyimpan hingga 20 percobaan terakhir.

### Profil, prestasi, dan sertifikat
- Profil menampilkan riwayat kuis dan portofolio delapan lencana.
- Sertifikat internal terbuka setelah 50 materi selesai.
- Nama sertifikat dikonfirmasi dari profil siswa sebelum ekspor.
- Sertifikat adalah catatan penyelesaian internal ARDYIL, bukan sertifikasi lembaga eksternal.

### Studio, suara, dan film
- Lima cerita interaktif offline tersedia dengan checkpoint dan adegan yang berbeda.
- Empat film MP4 berdurasi lima menit tetap dibuat otomatis oleh `scripts/generate-cinema-mp4.py` saat proses pengemasan aplikasi.
- Generator diperbarui dengan framing kamera wide/medium/close-up, pan/zoom halus, gerak karakter, kedipan mata, transisi shot, dan subtitle bilingual yang lebih bervariasi.
- Pemutar film MP4 dan poster dipulihkan di halaman Studio.
- Bantuan Text-to-Speech English ditambahkan. Fitur suara tetap bergantung pada engine dan paket suara English di perangkat.
- Jembatan perekaman mikrofon dan Text-to-Speech native dipertahankan.

### Cadangan dan penyimpanan
- Ekspor cadangan progres dan sertifikat memakai Android Storage Access Framework agar siswa dapat memilih lokasi file.
- Impor cadangan mewajibkan versi format yang dikenal, username pemilik yang persis cocok dengan akun aktif, profil dan kumpulan data wajib yang valid, serta batas ukuran file. Data ID materi/wilayah/cerita dan riwayat kuis disaring sebelum dipulihkan.
- File cadangan berisi profil dan progres, bukan password atau kode pemulihan dalam bentuk teks biasa.
- Pemeriksaan sebelum build mencakup audio, mikrofon, Text-to-Speech, jembatan ekspor file native, 50 ID materi unik, 50 soal inti satu per materi, contoh bilingual, alur pemulihan akun, validasi cadangan, sertifikat, dan pemeriksaan sintaks JavaScript.

## Batasan yang harus diingat

- Akun dan pemulihan password masih bersifat **lokal pada perangkat**. Kode pemulihan tidak dapat mengembalikan data aplikasi yang sudah terhapus.
- Untuk memulihkan cadangan progres, siswa harus lebih dahulu memiliki akun dengan username yang sama pada perangkat tujuan, lalu login ke akun tersebut.
- Tidak ada sinkronisasi cloud ant perangkat pada pembaruan ini.
- Suara, mikrofon, ekspor file, dan pemutaran MP4 belum diuji langsung pada Infinix Smart 8.
- Pemeriksaan JavaScript dan simulasi bank soal bukan pengganti kompilasi Android atau uji perangkat.

## Status sumber dan daftar pengujian sebelum APK berikutnya

- Sumber akademi sekarang berisi 50 materi unik (l1–l50), masing-masing dengan sedikitnya tiga contoh bilingual.
- Bank soal inti berisi 50 soal yang masing-masing dipetakan tepat ke satu materi; latihan tiap materi membentuk hingga 50 soal dari contoh materi.
- Impor cadangan sudah diperketat agar menolak file dengan versi/identitas pemilik tidak cocok dan menyaring data yang tidak valid.
- Skrip `scripts/check-v50-features.sh` ditambahkan untuk memeriksa invariant sumber dan menjalankan `node --check`; workflow pemeriksaan sumber terpisah tidak membuat APK.
- Hasil pemeriksaan sumber GitHub Actions: **lulus** pada run `46633457628` (1 Desember 2026). Run ini hanya menjalankan validasi sumber dan pemeriksaan sintaks; tidak mengompilasi atau menandatangani APK.
- Audit enam menu memeriksa keenam halaman, keunikan ID elemen, dan semua selector JavaScript yang dirujuk; tidak ada elemen statis yang hilang.
- Riwayat Profil sekarang menggabungkan percobaan kuis umum dan checkpoint latihan per materi, mengurutkan berdasarkan waktu, serta menghitung persentase dari jumlah jawaban benar.
- Pemeriksaan sumber terbaru setelah perbaikan riwayat dan audit menu: **lulus** pada run `46635568911` (1 Desember 2026).
- Status tetap: belum ada APK baru yang dibuat dari cabang ini; pengujian fisik pada Infinix Smart 8 belum dilakukan.

1. Jalankan pemeriksaan sumber dan workflow pra-build.
2. Setelah ada persetujuan membuat APK, kompilasi release tanpa membagikan secret.
3. Uji buat akun, login ulang, kode pemulihan, dan rotasi kode.
4. Uji 50 soal pada beberapa materi dan kuis umum 10/20/30/50.
5. Uji pemisahan progres antar akun.
6. Ekspor lalu impor cadangan ke akun dengan username yang sama.
7. Uji rekaman mikrofon, suara English, empat film, dan lima cerita di Infinix Smart 8.
8. Uji sertifikat setelah seluruh 50 materi ditandai selesai.

**Penting:** jangan jalankan build atau sign workflow sampai pemilik proyek menyetujuinya.


## Audit lanjutan — 1 Desember 2026

- Pemeriksaan sumber terbaru yang sudah terkonfirmasi sebelum audit lanjutan: run **46635568911** lulus; run tersebut memeriksa sumber dan sintaks, bukan build APK.
- Audit langsung terhadap sumber branch memastikan enam target navigasi utama, 50 materi, bank soal inti, lima cerita interaktif, dan empat film offline tersedia dalam kode.
- Pemeriksaan otomatis diperluas pada commit `d5f1d01d26c3628974a6d48e54f6bdec47e665f9`: kini memvalidasi bahwa enam tombol navigasi mengarah ke halaman unik, empat tombol film cocok dengan ID film, dan lima tombol cerita cocok dengan ID cerita.
- Perubahan pemeriksaan ini sudah disimpan di branch kerja. **Hasil workflow untuk commit pemeriksaan terbaru belum dikonfirmasi**, jadi tidak dicatat sebagai lulus sampai status GitHub Actions diperiksa.
- APK tetap belum dibuat/ditandatangani. Uji perangkat nyata pada Infinix Smart 8 masih menjadi tahap yang harus dilakukan setelah persetujuan build.


## Audit koreksi daftar materi — 1 Desember 2026

- Audit dinamis lanjutan menemukan bahwa daftar materi sebelumnya berisi 80 record: materi l1–l20, lalu dua versi materi l21–l50. Pemeriksaan lama hanya menghitung satu format penulisan properti ID, sehingga pemeriksaan workflow yang sebelumnya lulus belum menangkap duplikasi tersebut.
- Blok duplikat versi lama untuk l21–l50 telah dihapus. Versi materi yang lebih baru dipertahankan, sehingga daftar akademi berisi tepat 50 materi dengan ID l1–l50 yang unik.
- Skrip pemeriksaan diperbaiki agar mengenali nama properti id baik dengan maupun tanpa tanda kutip, dan menolak ID atau record materi yang duplikat.
- Audit dinamis lokal pada sumber yang telah dikoreksi: 50 materi unik; 50 soal inti; 50 soal pada tiap materi; total 2.500 soal; semua soal memiliki empat opsi unik dan indeks jawaban benar yang valid; tidak ditemukan opsi placeholder.
- Audit dinamis ini memeriksa pembentukan bank soal di JavaScript, tetapi bukan penilaian editorial manual atas setiap terjemahan atau distraktor.
- Perubahan masih berada pada cabang kerja. Workflow validasi sumber tanpa APK perlu selesai kembali pada commit koreksi ini. APK tidak dibuat atau ditandatangani. Pengujian Android fisik untuk akun, ekspor-impor, mikrofon, TTS, video, cerita, dan sertifikat tetap belum dilakukan.


## Tahap 1 — Finalisasi desain premium (1 Desember 2026)

- Sistem desain utama diseragamkan dengan palet obsidian/plum, champagne-gold, dan ivory; mencakup tipografi, header/logo, kartu, panel, kontrol formulir, tombol utama/sekunder, status, dan navigasi enam menu.
- Halaman Kamus di dalam WebView diselaraskan melalui `scripts/patch-kamus-native.py`, termasuk tab Kamus/Latihan/Favorit/Kuis/Pola Kalimat, pencarian, pilihan huruf, kartu hasil, tombol audio, dan opsi kuis.
- Enam menu utama mempertahankan ID dan target navigasi yang ada. Tombol navigasi aktif, mode responsif layar kecil, indikator fokus, dan preferensi reduced-motion ikut ditata.
- Typo pada penghitung adegan Story Quest diperbaiki agar halaman Studio dan Profil tidak lagi memunculkan `ReferenceError` saat tampilan cerita dirender.
- Uji tampilan lokal pada viewport ponsel 412×915: keenam menu membuka halaman yang sesuai dan menandai menu aktif dengan benar; tab Flashcard berpindah ke panel yang tepat; penghitung adegan menunjukkan Scene 1/3; dark mode aktif; tidak ada page-level JavaScript error pada skenario uji tersebut.
- GitHub Actions **Validate ARDYIL v50 Source (No APK)** lulus pada run **46647024337**, commit `be0cb8b9a9c303692f4d6bf5d88b52336108db9b`. Pemeriksaan sumber mencakup struktur materi, navigasi, selector DOM, pemulihan akun, backup, cerita/film, jembatan audio/native, serta pemeriksaan desain Tahap 1.
- Build workflow pada cabang kerja dikembalikan ke pemicu otomatis branch `main` saja. Perubahan tahapan berikutnya dapat divalidasi tanpa membuat APK baru; build final dilakukan ketika seluruh tahapan selesai dan disetujui.
- Batas validasi: pengujian ini bukan pengujian fisik di Infinix Smart 8. Sentuhan, ukuran font, animasi, aksesibilitas, TTS, dan tampilan akhir tetap perlu diverifikasi pada perangkat nyata di tahap pengujian perangkat.

**Status Tahap 1: LULUS validasi sumber dan uji navigasi/tampilan lokal.** Belum dibuat APK baru dari perubahan Tahap 1.


## Tahap 2 — Audit dan penyempurnaan fitur serta konten (1 Desember 2026)

### Akademi dan bank latihan
- Audit isi menemukan lima materi yang sebelumnya hanya memiliki dua contoh bilingual: l10, l15, l18, l19, dan l20. Masing-masing mendapat satu contoh tambahan yang sesuai dengan topik.
- Sekarang semua 50 materi memiliki sedikitnya tiga contoh bilingual. Pemeriksaan data terakhir: 49 materi memiliki tiga contoh dan satu materi memiliki empat contoh, total **151 contoh bilingual**.
- Tiga soal inti yang sebelumnya kurang sesuai dengan topik diperbaiki: l1 kini menguji Subject + Verb + Object, l8 menguji penggunaan *very* dengan adjective, dan l9 menguji ungkapan speaking harian “What do you mean?”.
- Pemeriksaan soal inti sekarang memvalidasi 50 soal yang dipetakan satu per satu ke l1–l50, empat opsi unik, indeks jawaban benar yang valid, alasan jawaban, serta kesesuaian tiga soal yang diperbaiki.
- Bank latihan per materi tetap berisi 50 soal: satu soal inti dan 49 soal yang dibentuk dari contoh bilingual. Total bank lintas 50 materi adalah **2.500 soal** (50 soal inti + 2.450 soal berbasis template). Jenis latihan meliputi terjemahan English–Indonesia, Indonesia–English, melengkapi kata, dan menyusun kalimat. Soal generatif tidak ditulis satu per satu secara manual.

### Kamus offline
- File sumber kamus offline mandiri `ARDYIL_English_Dictionary_Offline.html` sekarang berisi **4.011 entri** setelah ditambah 11 ungkapan yang belum ada pada file tersebut; penghitung jumlah entri mengambil nilai dari panjang data, bukan angka statis.
- Audit aset `kamus.html` yang diekstrak dari rilis sebelumnya menemukan 4.568 entri di basis kamus yang benar-benar digunakan saat pengemasan aplikasi. Karena basis ini sudah memiliki beberapa frasa seperti *miss*, *I miss you*, *I miss home*, *long for*, dan *apparently*, patcher paket hanya menambahkan enam entri yang memang belum ada: *miss someone*, *homesick*, *I am homesick*, *it seems*, *seemingly*, dan *longing*.
- Penambahan enam entri memakai deduplikasi berdasarkan frasa English yang dinormalisasi. Simulasi terhadap struktur aset kamus dari rilis sebelumnya menghasilkan 4.574 entri setelah patch; ini merupakan hasil yang diharapkan pada build berikutnya, **belum isi APK yang saat ini sudah diunduh**.
- Fungsi pencarian kamus yang diaudit mencocokkan teks Inggris, terjemahan Indonesia, kategori, dan variasi frasa. Kamus mandiri dan aset paket adalah dua sumber terpisah dengan jumlah entri yang berbeda.

### Studio, cerita, film, dan suara
- Lima cerita interaktif offline (clock, library, bridge, kindness, music) tetap terhubung ke menu Studio dan data tantangannya.
- Empat film offline dan generator lima menit dipertahankan. Dokumentasi generator dikoreksi: video dirender pada **640×360 (360p), 10 fps**, bukan 720p. Skrip membuat audio English dan musik latar; workflow build memeriksa durasi 300 detik, keberadaan file, dan tingkat audio.
- Jembatan native mikrofon dan Text-to-Speech tetap dilindungi oleh pemeriksaan regresi. Paket suara English pada perangkat tetap diperlukan untuk TTS offline.

### Validasi dan batasan
- GitHub Actions **Validate ARDYIL v50 Source (No APK)** lulus pada run **46650674660**, commit `a99af2961f9c66c1b7699a8a38a11846420bc9c3`.
- Validasi mencakup 50 materi, minimal tiga contoh bilingual per materi, 50 soal inti, opsi jawaban, enam menu, selector halaman, pemulihan akun, backup, sertifikat, lima cerita, empat film, patcher kamus, sintaks JavaScript/Python, dan pemeriksaan audio/native bridge.
- Tidak ada APK yang dibuat pada Tahap 2. Pemicu build di cabang kerja tetap dibatasi ke `main`.
- Pengujian perangkat nyata di Infinix Smart 8 belum dilakukan. Perekaman mikrofon, suara English offline, ekspor-impor di penyimpanan Android, kualitas tampilan video di perangkat, dan instalasi pembaruan masih memerlukan Tahap 3.
- Audit otomatis bukan pemeriksaan editorial manusia untuk setiap pilihan terjemahan/distraktor. Bank 2.500 soal tetap mengandung soal generatif berbasis template.

**Status Tahap 2: LULUS validasi sumber.** Tidak ada APK baru yang dibuat; perubahan Tahap 2 menunggu proses build setelah tahap berikutnya selesai dan disetujui.

## Tahap 3 — Uji fungsional, UX, dan performa (1 Desember 2026)

**Status: UJI BROWSER OTOMATIS LULUS; PENGUJIAN APK FISIK BELUM DILAKUKAN.**

### Perubahan dan alat uji
- Ditambahkan `scripts/test-ardyil-ui.py` untuk uji interaksi browser memakai Playwright pada aset WebView yang benar-benar dipakai saat pengemasan APK.
- Workflow `.github/workflows/check-v50-source.yml` diperluas agar mengekstrak `ARDYIL_50_Online_Android_Project_Source.zip`, memasang patcher kamus pada aset `kamus.html`, menyalin halaman akademi serta logo, lalu menjalankan uji browser. Workflow ini tetap **tidak membuat atau menandatangani APK**.
- Pengujian browser mencakup pendaftaran akun uji dan pemeriksaan bahwa password tidak tersimpan sebagai teks biasa; enam menu utama; pencarian kamus bahasa Indonesia “kangen”; 50 kartu materi dan perpindahan checkpoint; Flashcard, pola kalimat, tutor offline; kuis berukuran 10/20/30/50; riwayat kuis; misi Jelajah; lima tombol cerita dan perpindahan adegan; empat tombol film dan jalur MP4 lokal; callback TTS/mikrofon yang disimulasikan; ekspor cadangan tanpa hash password/kode pemulihan; penolakan impor backup dari username lain; dan pemulihan backup untuk username yang sama.
- Uji layout browser memeriksa lebar viewport 360 px dan 412 px serta menangkap JavaScript exception pada skenario yang dijalankan.
- Iframe kamus di halaman utama diubah dari `loading="eager"` menjadi `loading="lazy"` agar basis kamus tidak perlu dimuat saat pengguna baru membuka Beranda. Kamus tetap dimuat saat menu Kamus dibuka.

### Batas hasil uji
- Browser test **bukan** pengujian perangkat Android fisik. Jembatan `ArdyilNative` pada test browser adalah simulasi; izin mikrofon Android, rekaman dari mikrofon fisik, mesin dan paket suara English, pemutaran/decoding MP4, pemilih file Android, serta performa APK pada Infinix Smart 8 belum dapat dinyatakan lulus dari simulasi ini.
- Pengujian MP4 di browser hanya memeriksa bahwa setiap kartu memilih path file lokal dan membuka elemen pemutar; bukan membuktikan file video berhasil didekode atau diputar.
- GitHub Actions **Validate ARDYIL v50 Source (No APK)** beserta browser interaction test lulus pada run **46656879242**, commit `5eba3cd7ff6dcae287846395ecfb3978f5e598ff`. Log runner mengonfirmasi 12 kelompok uji: registrasi akun uji, enam navigasi, pencarian kamus “kangen”, 50 materi dan checkpoint, flashcard/pola kalimat/tutor offline, kuis dan riwayat profil, Jelajah, lima cerita dan checkpoint, empat kartu film, ekspor backup tanpa hash password/pemulihan, impor menolak username berbeda dan menerima backup akun yang sama, layout portrait 360/412 px dan landscape 915×412 px tanpa overflow, target sentuh minimal 40×40 px, serta tidak ada JavaScript exception.
- APK baru belum dibuat. Pengujian fisik di Infinix Smart 8 menunggu build rilis yang disetujui setelah seluruh tahapan selesai.

- Ditambahkan `ARDYIL-STAGE3-DEVICE-CHECKLIST.md` berisi checklist pengujian langsung untuk Infinix Smart 8 (Android 13), termasuk navigasi, Kamus, 50 materi, kuis, lima cerita, empat film, TTS/mikrofon, cadangan, portrait/landscape, dan format pencatatan error tanpa data rahasia.

### Commit Tahap 3 yang sudah disimpan
- `8684a1771bedffad0d4288a9c513c31638231575` — menghubungkan Playwright browser QA ke workflow sumber tanpa APK.
- `ff66c1cc399e194e6cf02872cb1dbcf4f0879869` — menunda pemuatan iframe kamus sampai dibuka.
- `dcd65dd93c045ba66ab1848d6deda626e9a2a150` — memperluas skenario browser QA dan memperbaiki restart pemilihan jumlah kuis.

- Skenario layout Playwright diperluas untuk portrait 360×800 dan 412×915 serta landscape 915×412. Test kini memeriksa overflow horizontal, posisi navigasi bawah, enam tombol navigasi, dan ukuran area sentuh minimal 40×40 px.
- Perluasan QA disimpan pada commit `c885c1d9696d95c1615969026a47f32355922438`.
- Pemeriksaan layout portrait/landscape dan area sentuh tersebut ikut terverifikasi pada run **46656879242** yang lulus.

**Status Tahap 3: UJI OTOMATIS BROWSER LULUS; UJI PERANGKAT FISIK MASIH MENUNGGU.** Tahap ini belum ditutup sampai APK kandidat yang memuat pembaruan disetujui, dipasang, dan diuji pada Infinix Smart 8. Tidak ada APK yang dibuat oleh workflow browser ini.


## Tahap 4 — Penguatan pengalaman belajar dan penghapusan MP4 (1 Desember 2026)

**Status: SUMBER, UJI BROWSER, DAN APK QA VIDEO-FREE LULUS. UJI PERANGKAT FISIK MASIH MENUNGGU.**

### Keputusan media
- Sesuai keputusan pemilik proyek, seluruh pemutar video dan kartu film MP4 dihapus dari halaman Studio.
- Empat film MP4 dan poster yang sebelumnya dibuat saat proses build tidak lagi dibuat atau dikemas.
- Skrip generator `scripts/generate-cinema-mp4.py` dihapus dari branch.
- Workflow build menghapus langkah FFmpeg/pembuatan film dan kini memiliki pemeriksaan yang menggagalkan build jika direktori aset aplikasi berisi file `.mp4` atau `.m4v`.
- Story Quest lima cerita tetap dipertahankan. Studio diarahkan menjadi ruang cerita, komik, dan latihan speaking tanpa pemutar video.
- APK QA video-free terbaru berukuran 1.975.631 bytes (sekitar 1,9 MB). APK QA lama sebelum Tahap 4 masih memuat MP4 dan tidak boleh digunakan untuk menguji pembaruan ini.

### Learning Campus
- Ditambahkan lima jalur: SD, SMP, SMA, Universitas, dan Dunia Kerja.
- Setiap jalur memiliki delapan unit, sehingga tersedia 40 unit starter.
- Setiap unit menampilkan fokus belajar, frasa Inggris, arti Indonesia, contoh bilingual, dan kuis mini.
- Jawaban benar menyimpan status penyelesaian unit ke progres akun dan memberi XP/koin.
- Jalur belajar pribadi tersimpan pada state akun dan dapat dipilih dari pengaturan Profil.

### Comic Universe
- Ditambahkan delapan seri: sekolah dasar, klub penasaran, masa depan, kehidupan kampus, dunia kerja, misteri, persahabatan, dan sains/masa depan.
- Setiap seri memiliki delapan slot episode: total 64 episode.
- Setiap episode menampilkan empat panel dialog English–Indonesia yang dibentuk dari template kosakata seri.
- Progres episode selesai disimpan per akun, dan pembaca dapat membagikan teks episode.
- **Batas konten:** panel komik saat ini adalah prototipe teks bilingual berbasis template; ilustrasi Webtoon penuh dan dialog editorial final belum tersedia.

### Berbagi dan aksesibilitas
- Tombol berbagi dihubungkan ke Android native Share chooser untuk unit Campus, episode komik, cerita, ringkasan progres, dan undangan aplikasi.
- Browser fallback memakai Web Share atau salin teks jika tersedia. Aplikasi tidak berpura-pura sudah mengonfigurasi login Google.
- Preferensi lokal per akun mencakup ukuran teks, reduced motion, efek visual, dan jalur belajar.
- Preferensi baru dan data penyelesaian Campus/Comic dimasukkan ke validasi sanitasi impor cadangan. ID yang tidak dikenal dibuang dan daftar penyelesaian dibatasi pada 40 unit Campus serta 64 episode komik.

### Validasi Tahap 4
### Hasil build QA video-free
- GitHub Actions build signed release lulus pada run **46667564915**, commit build `9da53d0914d0cea4693d9d637ea9e23c264270e7`.
- APK berhasil dikompilasi, ditandatangani, dan diverifikasi dengan APK Signature Scheme v1/v2/v3.
- Ukuran APK: **1.975.631 bytes (sekitar 1,9 MB)**.
- SHA-256 APK: `88d75762488280d3d569ca6666e8d7cab4c80f1a3caf3735e07044aefcaab5e3`.
- Pemeriksaan isi APK menunjukkan **0 file MP4/M4V**.
- APK ini adalah kandidat QA untuk pengujian fisik; bukan rilis final dan belum diuji instalasi/perangkat secara langsung.
- Pemicu build push telah dikembalikan ke branch `main` saja setelah workflow QA dimulai.

- Pemeriksaan sumber dan browser interaction test lulus pada GitHub Actions run **46667023449**, commit `0f57a6734c3748d9b007170699a158cf0722a398`.
- Runner melaporkan 17 kelompok uji berhasil: registrasi/pemulihan akun, enam navigasi, pencarian kamus, 50 materi/checkpoint, flashcard/pola/tutor, kuis dan riwayat, Jelajah, lima cerita dan checkpoint, Studio tanpa video/MP4, Campus (lima jalur dan delapan unit), Comic Universe (delapan seri/delapan episode/empat panel), pengaturan aksesibilitas, native share bridge simulasi, ekspor-impor backup pemilik, layout portrait/landscape, dan tanpa JavaScript exception.
- Uji Share di browser memeriksa pemanggilan jembatan JavaScript. Itu **belum** membuktikan dialog berbagi Android benar-benar muncul pada perangkat.
- Workflow ini hanya memvalidasi source dan browser. Tidak membuat APK, tidak menguji native permission, mesin TTS, mikrofon fisik, pemilih file Android, maupun performa perangkat.

**Status Tahap 4: SOURCE, UJI BROWSER, DAN APK QA VIDEO-FREE LULUS.** Tahap berikutnya adalah pengujian fisik di Infinix Smart 8: instalasi/pembaruan, suara, mikrofon, Share chooser Android, penyimpanan backup, dan performa. Jangan menghapus aplikasi lama atau data lokal saat menguji pembaruan.


## Tahap 5 — ARDYIL Guided Learning Journey (2 Desember 2026)

**Status implementasi sumber: TERSIMPAN DI CABANG KERJA. Validasi statis lulus; uji interaksi browser run 69 masih berjalan. Belum ada APK baru yang dibuat.**

### Alur sambutan dan personalisasi
- Ditambahkan layar sambutan sinematik layar penuh saat aplikasi dibuka, dengan logo, poster tiga tahap (Discover, Practise, Master), animasi, efek cahaya, dan tombol menuju pembuatan akun atau login.
- Setelah akun siswa baru dibuat dan kode pemulihan disimpan, aplikasi membuka asesmen onboarding. Akun lama tanpa rencana belajar juga diarahkan ke asesmen saat login berikutnya.
- Pilihan kemampuan diri memiliki delapan tingkat dari baru mulai/pemula, amatir, dasar, menengah awal, menengah, menengah atas, mahir hingga Ahli/Expert.
- Siswa memilih beberapa tujuan belajar dari sepuluh pilihan, tantangan dari delapan kategori, satu dari lima metode belajar, dan target waktu harian dari enam pilihan.
- Mini placement check terdiri dari lima soal grammar, preposisi, penggunaan waktu, conditional, dan pilihan bahasa formal. Hasilnya dipakai sebagai perkiraan titik awal A1–C1, bukan ujian resmi atau sertifikasi CEFR.
- Pilihan Ahli/Expert disimpan sebagai target perkembangan C2. Kuis singkat tidak menyatakan siswa telah mencapai C2; evaluasi lanjutan perlu mencakup speaking, listening, reading, dan writing.

### Rute belajar dan penyimpanan profil
- Hasil asesmen disimpan pada profil akun siswa: level awal yang direkomendasikan, target, tujuan, tantangan, metode, waktu harian, nilai mini check, serta materi awal.
- Beranda menampilkan kartu Personal Learning Roadmap. Rekomendasi materi bergerak ke materi berikutnya yang belum selesai pada jalur yang dipilih, dan menunjukkan jumlah materi jalur yang sudah selesai.
- Siswa dapat mengulang asesmen dari Profil. Menunda asesmen tidak mengunci akses ke aplikasi; kartu Beranda tetap menyediakan jalan untuk menyelesaikannya nanti.
- Backup akun tetap memakai format versi 2 dan kini memvalidasi serta memulihkan rencana belajar personal. Impor tetap mensyaratkan username pemilik yang sama; hash password dan recovery code tidak masuk ke backup.

### Validasi dan batas
- Pemeriksaan sumber, struktur akademi, JavaScript, native audio, izin mikrofon, dan validasi backup lulus pada langkah validasi sumber di GitHub Actions run **46719075075**.
- GitHub Actions run **46719075075** pada commit `a1eab027b54889b67dd01346dd00dda4598baf48` selesai dengan **success**. Sebanyak 24 kelompok skenario browser lulus, mencakup splash, delapan tingkat kemampuan, alur asesmen, rute belajar personal, pencarian kamus, 50 materi, latihan, Jelajah, cerita, Studio video-free, Campus, Comic Universe, Novel, Puzzle, Math, Phrase Library, Daily Quest, tema, aksesibilitas, share bridge simulasi, ekspor-impor backup termasuk rencana belajar, layout 360/412/landscape, dan tanpa JavaScript exception.
- Workflow build/sign APK dan AAB pada cabang kerja dibuat manual-only. Pembaruan sumber tidak memulai proses build atau signing otomatis.
- Uji fisik pada Infinix Smart 8, pemeriksaan animasi pada perangkat, instalasi update, TTS, perekaman mikrofon, pemilih file Android, performa, dan validasi rilis tetap belum dilakukan.
- Akun, profil, dan rencana belajar masih bersifat lokal di perangkat; sinkronisasi cloud belum aktif.

