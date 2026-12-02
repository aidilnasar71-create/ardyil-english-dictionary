# ARDYIL 52.1 — Comic Universe: Vertical Webtoon Reader

Tanggal: 2 Desember 2026  
Base: ARDYIL 52.0  
Android: versionName 52.1 · versionCode 5210

## Arah rilis
Pembaruan utama mengubah Comic Universe menjadi perpustakaan komik bilingual dengan pembaca satu kolom bergulir vertikal, terinspirasi dari pola baca Webtoon.

## Katalog
- 20 judul orisinal dengan tema sekolah, misteri, persahabatan, sains, lingkungan, literasi digital, budaya Indonesia, kebiasaan sehat, literasi keuangan, komunitas, sejarah, dan komunikasi.
- 10 episode untuk setiap judul (200 episode total).
- 30 halaman/panel per episode (6.000 panel yang dirender saat dibaca).
- Dialog bahasa Inggris dan terjemahan Indonesia, fokus kosakata, contoh kalimat, serta narasi edukatif.

## Pembaca
- Panel disusun satu kolom untuk dibaca dengan scroll vertikal.
- Panel gambar dibuat dari ilustrasi SVG offline: karakter, latar, properti, palet warna, dan variasi adegan dibuat di dalam aplikasi; tidak memerlukan koneksi internet atau paket gambar eksternal.
- Posisi baca tersimpan pada state akun lokal. Pembaca dapat melanjutkan episode dari halaman terakhir.
- Status episode baru dapat ditandai selesai setelah halaman ke-30 dicapai; XP/koin diberikan saat episode selesai.
- Katalog mempunyai filter genre dan pencarian judul.

## Catatan akurasi konten dan ilustrasi
Enam ribu panel adalah halaman SVG yang digenerasikan secara lokal dari komposisi karakter/latar dan sepuluh pola adegan naratif bilingual. Ini bukan 6.000 gambar raster yang digambar tangan secara terpisah. Setiap episode memakai alur edukatif bertahap yang sama, dengan judul episode dan kosakata seri/episode yang berubah; penulisan narasi khusus yang benar-benar unik untuk seluruh 200 episode dan ilustrasi komik raster yang dikurasi satu per satu masih dapat dikembangkan pada rilis berikutnya.

## Hasil rilis CI — 2 Desember 2026
- PR #11 merged ke main, merge commit `f7fc700e98f1ef4fee222bc029783798d787662c`.
- Static source validation dan browser interaction tests: PASS, run `46890507826`.
- Playwright memverifikasi 20 judul, 10 episode per judul, tepat 30 panel SVG bilingual per episode, scroll progress, dan penyelesaian episode; tidak ada JavaScript exception pada skenario yang diuji.
- Android release build: PASS, run `46890507726`.
- APK signing dan signature verification: PASS untuk v1/v2/v3.
- Signed artifact: `ARDYIL-52.1-Private-APK`, artifact ID `15608184215`.
- APK size: 2,139,471 bytes (sekitar 2,14 MB).
- APK SHA-256: `221a533f8eff78627c5db8a0c1f80b9bf35e6f387665ed04f4e96107c5a33743`.
- Signer certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`; cocok dengan sertifikat signing ARDYIL 51.9.
- ZIP artifact SHA-256: `dad737f294206fd757522ba23741dbbd8f6cfe07a78ec49888dba225d4f9bbbc`.

## Batas pengujian perangkat
Instalasi/update fisik pada ponsel Android belum dilakukan. CI browser tidak membuktikan izin mikrofon, capture fisik, keluaran TTS perangkat, atau bebas crash pada semua perangkat. Pertahankan 52.0 sebagai rollback sampai 52.1 diuji pada ponsel.
