# ARDYIL Project Checkpoint — 52.1

Tanggal: 2 Desember 2026  
Repository: https://github.com/aidilnasar71-create/ardyil-english-dictionary  
Branch pengembangan: feature/ardyil-52-1-webtoon-comics  
Base version: 52.0  
Target: versionName 52.1 / versionCode 5210

## Implementasi sumber
- Comic Universe diperluas dari 8 ke 20 judul.
- Semua 20 judul mempunyai 10 episode (200 episode).
- Pembaca membuat 30 halaman/panel vertikal untuk setiap episode (6.000 halaman yang dirender offline).
- Tiap panel memuat ilustrasi SVG lokal, identitas adegan, narasi/dialog bilingual atau kotak kosakata, serta contoh English–Indonesia.
- 12 seri baru: Green Guardians; City Helpers; Journey Across Indonesia; Healthy Habits Heroes; Digital Detectives; Money Wise Friends; Young Inventors; Animal Care Club; Time Travelers History Club; World Kitchen Stories; Ocean Keepers; Speak Up! Story Lab.
- Delapan seri lama mendapat dua episode dan dua entri kosakata tambahan.
- Filter genre diperluas. Katalog memakai cover SVG.
- Posisi baca per episode tersimpan pada state akun lokal dan dipulihkan saat login/akun kembali dibuka.
- Episode hanya dapat diselesaikan setelah halaman ke-30 dicapai; hadiah penyelesaian diperbarui.
- Identitas Android disiapkan untuk 52.1 / 5210.

## Catatan representasi visual
Panel dibuat melalui renderer SVG lokal dan komposisi karakter/latar/properti dengan variasi tema dan adegan. Tidak ada 6.000 ilustrasi raster yang digambar tangan secara individual. Sepuluh pola naratif bilingual digunakan sebagai kerangka setiap episode, dengan judul episode dan fokus kosakata yang disesuaikan. Pengembangan naskah unik per episode dan ilustrasi raster yang dibuat khusus dapat dilakukan kemudian.

## Status verifikasi
- Sumber HTML: diubah pada cabang pengembangan.
- Checker dan tes browser: telah diperbarui untuk target 20/10/30; belum dinyatakan lulus sampai workflow CI menyelesaikan seluruh langkah.
- APK 52.1: belum dibangun/ditandatangani pada checkpoint ini.
- Uji instalasi/update fisik pada Infinix Smart 8 Android 13: belum dilakukan.

## Keamanan data dan update
- Pertahankan APK 52.0 sampai instalasi 52.1 diuji.
- Buat backup progres siswa sebelum update.
- Jangan hapus versi lama sebelum memeriksa login, progres komik, suara, mikrofon, kamus offline, dan restore.
