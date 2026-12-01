# ARDYIL — Catatan Pembaruan Siswa & Akademi

**Cabang kerja:** `update/ardyil-student-recovery-and-learning-50`  
**Status:** perubahan sumber tersimpan; APK belum dibuat.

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
