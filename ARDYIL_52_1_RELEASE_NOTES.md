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

## Verifikasi wajib
- Static source validation.
- Browser interaction tests untuk 20 seri, 10 episode, 30 panel, genre, scroll, progres, dan penyelesaian episode.
- Android release build dan penandatanganan APK.
- Pemeriksaan SHA-256 dan sertifikat penandatangan.
- Instalasi/update fisik pada ponsel Android masih harus diuji terpisah; CI/browser tidak membuktikan semua fungsi native berjalan di setiap perangkat.
