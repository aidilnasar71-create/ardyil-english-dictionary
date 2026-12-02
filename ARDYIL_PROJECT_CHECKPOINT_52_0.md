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

## Hasil akhir release CI dan pemeriksaan artefak (2 Desember 2026)
- Source commit final: `9405b3e13efa2598ec11575164e14a09dc41332c`.
- GitHub Actions release run: `46883795041` — build job `success`, signing job `success`.
- GitHub Actions validation run: `46883795052` — static source validation `success`, Playwright browser interaction tests `success`.
- Persiapan Gradle melaporkan AGP >= 8.9.1, compileSdk 36, targetSdk 36, versionCode 5200, versionName 52.0.
- Browser QA lulus untuk perpindahan tema Midnight Gold, Ivory Classic, Amethyst Royal pada aplikasi dan kamus offline; ukuran teks; reduced motion; efek visual; navigasi; akun; backup/restore; novel bilingual; komik; Story Quest; dan drawer.
- Browser layout checks lulus pada portrait 360x800 dan 412x915 serta landscape 915x412. Tombol menu dipatok 44x44 px. Pengujian tidak melaporkan JavaScript exception.
- Native bridge, izin perangkat, mesin TTS, mikrofon fisik, decoding MP4, dan instalasi langsung di perangkat tidak disimulasikan oleh browser QA.
- Signed artifact: `ARDYIL-52.0-Private-APK`, artifact ID `15602989028`, workflow run `46883795041`.
- Artifact ZIP size: 2,072,323 bytes; GitHub artifact SHA-256: `d225f89e49342e261f8110d13675b167cb187fb166f203f4815d2f5be266e614`.
- Downloaded APK filename: `ARDYIL-52.0-Private.apk`; size: 2,131,279 bytes.
- APK SHA-256 (also matches SHA256SUMS inside downloaded artifact): `a146e1d1ead731dd3ab07bf1ea01ac8e8c24114bac29cde34bbffb26bbcfdaba`.
- `apksigner verify --verbose --print-certs`: v1, v2, and v3 = true; 1 signer. v3.1/v4 were not enabled by this signing configuration.
- Signer certificate SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`. This is the same certificate fingerprint as the ARDYIL 51.9 release.
- Downloaded APK archive integrity test: passed; local APK checksum matches CI SHA256SUMS.
- Status: **APK 52.0 release built, signed, verified, downloaded, and ready for the user to download.**
- Physical installation/update test on Infinix Smart 8 Android 13 remains outstanding. Back up student data before updating. Do not uninstall 51.9 first; install 52.0 as an update and retain 51.9 as rollback until account/progress/audio/microphone/offline tests pass on the device.

## Uji yang harus dilaporkan
- Source validation: PASS (run `46883795052`).
- Browser interaction tests: PASS (Playwright; no JavaScript exceptions in tested scenarios).
- Android release build: PASS (run `46883795041`).
- APK signature verification: PASS for v1/v2/v3; SHA-256 recorded above.
- Physical installation/update test on Infinix Smart 8 Android 13: NOT YET TESTED.

## Aturan keselamatan data
- Backup progres sebelum pembaruan perangkat.
- Jangan menghapus APK 51.9 sampai uji update, pemulihan akun, progres, suara, dan mikrofon pada perangkat berhasil.
- Jangan menyebut aplikasi bebas crash/lag pada semua perangkat berdasarkan CI/browser saja.
