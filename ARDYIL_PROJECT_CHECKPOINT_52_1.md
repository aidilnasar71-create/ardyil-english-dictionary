# ARDYIL Project Checkpoint — 52.1

Tanggal: 2 Desember 2026  
Repository: https://github.com/aidilnasar71-create/ardyil-english-dictionary  
Main release commit: `f7fc700e98f1ef4fee222bc029783798d787662c`  
Pull request: https://github.com/aidilnasar71-create/ardyil-english-dictionary/pull/11 (merged)  
Base version: 52.0  
Released target: versionName 52.1 / versionCode 5210

## Implementasi sumber
- Comic Universe diperluas dari 8 ke 20 judul.
- Semua 20 judul mempunyai 10 episode (200 episode).
- Pembaca membuat tepat 30 halaman/panel vertikal untuk setiap episode (6.000 panel dirender secara offline).
- Tiap panel memuat ilustrasi SVG lokal, identitas adegan, narasi/dialog bilingual atau kotak kosakata, serta contoh English–Indonesia.
- 12 seri baru: Green Guardians; City Helpers; Journey Across Indonesia; Healthy Habits Heroes; Digital Detectives; Money Wise Friends; Young Inventors; Animal Care Club; Time Travelers History Club; World Kitchen Stories; Ocean Keepers; Speak Up! Story Lab.
- Delapan seri lama mendapat dua episode dan dua entri kosakata tambahan.
- Filter genre diperluas. Katalog memakai cover SVG.
- Posisi baca per episode tersimpan pada state akun lokal dan dipulihkan saat akun dibuka kembali.
- Episode hanya dapat diselesaikan setelah halaman ke-30 dicapai; hadiah XP/koin diberikan pada penyelesaian.
- Identitas Android: versionName 52.1 / versionCode 5210.

## Catatan representasi visual dan naskah
Panel dibuat oleh renderer SVG lokal yang menyusun karakter, latar, properti, palet warna, dan variasi adegan. Ini bukan 6.000 ilustrasi raster yang digambar tangan satu per satu. Sepuluh pola naratif bilingual digunakan sebagai kerangka tiap episode, dengan judul episode dan fokus kosakata yang disesuaikan. Naskah unik untuk seluruh 200 episode dan ilustrasi raster khusus yang dikurasi satu per satu masih dapat dikembangkan pada pembaruan mendatang.

## Hasil verifikasi rilis 2 Desember 2026
- PR #11 merged ke main.
- Source validation dan Playwright/browser interaction tests: PASS, workflow run `46890507826`.
- Browser tests membuktikan 20 seri, 10 episode per seri, tepat 30 panel ilustrasi per episode, scroll progress, dan penyelesaian episode; tidak ada JavaScript exception pada skenario yang diuji.
- Android release build: PASS, workflow run `46890507726`.
- APK signing dan apksigner verification: PASS; signature schemes v1, v2, dan v3 terverifikasi; satu signer.
- Signed artifact: `ARDYIL-52.1-Private-APK`, artifact ID `15608184215`, workflow run `46890507726`.
- ZIP artifact size: 2,082,380 bytes. ZIP SHA-256: `dad737f294206fd757522ba23741dbbd8f6cfe07a78ec49888dba225d4f9bbbc`.
- APK filename: `ARDYIL-52.1-Private.apk`. APK size: 2,139,471 bytes.
- APK SHA-256 (also recorded in accompanying SHA256SUMS): `221a533f8eff78627c5db8a0c1f80b9bf35e6f387665ed04f4e96107c5a33743`.
- Signer certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`; matches the ARDYIL 51.9 release signing certificate.
- Downloaded APK archive integrity check passed; APK checksum matches the CI SHA256SUMS file.
- Status: APK 52.1 release built, signed, verified, downloaded, and ready for user download.

## Batas pengujian perangkat
- Instalasi/update fisik pada Infinix Smart 8 Android 13 belum dilakukan.
- Native Android hardware, microphone permission/capture, device TTS output, and actual device runtime are not proven by browser CI.
- v3.1/v4 APK signature schemes are not enabled in the current signing configuration; v1/v2/v3 are verified.

## Keamanan data dan update
- Pertahankan APK 52.0 sebagai cadangan sampai uji instalasi/update 52.1 selesai.
- Buat backup progres siswa sebelum update.
- Instal 52.1 sebagai pembaruan di atas 52.0, jangan uninstall versi lama sebelum memeriksa login, progres komik, suara, mikrofon, kamus offline, dan backup/restore.
