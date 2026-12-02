# ARDYIL Project Checkpoint — 52.0

Tanggal: 2 Desember 2026
Repository: https://github.com/aidilnasar71-create/ardyil-english-dictionary
Base version: 51.9
Target version: 52.0 / versionCode 5200
Status saat checkpoint awal: source changes committed; build, signing, and device validation pending.

## Implementasi sumber
- Premium Editorial Design System 52.0 ditambahkan di HTML utama.
- Hirarki tipografi membedakan judul, bab, subjudul, isi, contoh, terjemahan, callout, dan label halaman.
- Layout novel bilingual, Interactive Textbook, comic panel, dan Story Quest dipisah dalam segmen visual yang lebih jelas.
- Tema Midnight Gold, Ivory Classic, dan Amethyst Royal dapat dipilih dari Pengaturan Pengalaman.
- Tema tersimpan pada state akun, dipulihkan dari backup dengan allowlist, dan diterapkan ke kamus offline.
- Ukuran teks, mode gelap, reduced motion, volume, dan efek suara yang sudah ada tetap dipertahankan.
- Tidak menambahkan ketergantungan font eksternal atau kebutuhan internet untuk tema.

## Identitas build
- versionName: 52.0
- versionCode: 5200
- Artifact target: ARDYIL-52.0-Private-APK

## Uji yang harus dilaporkan
- First browser QA exposed the menu trigger shrinking to 38 px on narrow screens; CSS was corrected to guarantee a 44 × 44 px tap target before final rebuild.
- Source validation: pending.
- Browser interaction tests: pending.
- Android release build: pending.
- APK signature verification and SHA-256: pending.
- Physical installation/update test on Infinix Smart 8 Android 13: pending.

## Aturan keselamatan data
- Backup progres sebelum pembaruan perangkat.
- Jangan uninstall APK lama sebelum sertifikat signing pembaruan dipastikan cocok.
- Jangan melabeli rilis bebas crash/lag sebelum pengujian perangkat fisik.
