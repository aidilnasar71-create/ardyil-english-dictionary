# ARDYIL 55.0 — Offline Academy Feature Expansion

Tanggal: 2 Desember 2026  
Base: ARDYIL 52.1 / transition build 55.0 revision 5500  
Android identity: versionName 55.0 · versionCode 5501

## Pembaruan yang diimplementasikan dalam revisi ini

- Daily Motivation Bank berisi 365 kutipan bilingual unik. Kutipan harian dipilih berdasarkan hari dalam tahun, dapat dijelajahi maju/mundur, dibacakan dengan Text-to-Speech lokal perangkat, dan disimpan sebagai favorit per akun.
- Comic Universe tetap berisi 20 seri × 10 episode × 30 halaman SVG bilingual. Setiap halaman kini memiliki tombol dengar untuk kalimat bahasa Inggris; halaman kosakata juga memiliki tombol dengar kata.
- Setiap episode membuka kuis pemahaman lima soal setelah halaman ke-30. Pertanyaan berasal dari kosakata dan contoh kalimat episode tersebut. Nilai minimal 4/5 diperlukan untuk menuntaskan episode. Percobaan, skor terbaik, dan status selesai disimpan per akun. Hadiah 10 XP dan 3 koin diberikan satu kali ketika episode pertama kali lulus.
- Phrase Library berkembang dari 24 menjadi 72 ungkapan bilingual dengan pencarian, kategori, audio, dan favorit per akun.
- State baru memiliki default agar akun lama tetap dapat dibuka; progres lama tidak sengaja dihapus.
- versionName tetap 55.0, sedangkan versionCode naik menjadi 5501 agar APK revisi dapat dipasang sebagai pembaruan di atas build transisi 5500.
- Tidak ada batas ukuran APK. Ukuran hanya bertambah karena aset/konten/fungsi nyata, bukan padding atau data kosong.

## Gate verifikasi

- Validasi statis memeriksa 365 kutipan, fungsi kuis komik, 72 frasa, dan versionCode 5501.
- Playwright memeriksa perenderan kutipan, TTS English, favorit dan navigasi kutipan, audio panel komik, kuis lima soal, hadiah sekali, serta penyimpanan per akun.
- Build Android release dan signing harus selesai sukses.
- Uji instalasi fisik Android 13, izin mikrofon, dan keluaran TTS native tetap perlu dilakukan pada ponsel; CI browser tidak membuktikan perilaku perangkat.

## Batas konten yang dinyatakan secara jujur

- Comic Universe memakai ilustrasi SVG offline yang dikomposisikan dari karakter, latar, properti, dan variasi adegan; ini bukan 6.000 ilustrasi raster yang digambar tangan secara terpisah.
- Audio menggunakan Text-to-Speech lokal yang disediakan perangkat; aplikasi tidak mengklaim membawa rekaman suara manusia profesional.
- AI generatif daring dan sinkronisasi cloud belum diaktifkan karena keduanya memerlukan backend yang aman.
