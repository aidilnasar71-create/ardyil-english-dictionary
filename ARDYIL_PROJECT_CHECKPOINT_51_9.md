# ARDYIL Project Checkpoint — 51.9

Tanggal checkpoint: 2 Desember 2026
Repository: https://github.com/aidilnasar71-create/ardyil-english-dictionary
Base version: 51.8
Base commit: f4f10a190c34c4cb64fb15112f119a823021908d
Target version: 51.9
Target Android versionCode: 5109

## Perubahan sumber
- Resume halaman terakhir menggunakan localStorage key `ardyil_last_page_51_9`.
- Pemulihan hanya dilakukan setelah splash intro ditutup, pengguna tidak berada di account gate, dan halaman aktif masih Beranda.
- Tombol Beranda menghapus tujuan resume.
- Escape dan Backspace (saat tidak mengetik) menggunakan handler navigasi ARDYIL.
- Browser interaction test diperluas untuk memeriksa riwayat halaman, penyimpanan dan pemulihan halaman, Beranda, Escape, dan dialog keluar.
- VersionName, versionCode, build workflow, dan source checker diselaraskan ke 51.9 / 5109.

## Fondasi yang wajib dipertahankan
Akun siswa lokal dan isolasi progres per akun, kamus offline, WebView offline, native Android TextToSpeech, MediaRecorder, izin mikrofon, pemutaran rekaman, file export, backup/restore, materi bilingual, dan seluruh fitur belajar yang sudah ada.

## Validasi rilis yang masih wajib
- Source validation workflow harus hijau.
- Release APK workflow harus berhasil membangun dan menandatangani APK.
- Periksa SHA-256, application ID, versionName 51.9, versionCode 5109, dan sertifikat signing.
- Uji update di Infinix Smart 8 Android 13 tanpa menghapus aplikasi lama sebelum backup dan kecocokan signature terkonfirmasi.
- Uji seluruh alur audio, navigasi sistem, akun, backup/restore, dan mode offline.


## Status pelaporan rilis
- PR #10 (Release Build Reporting) berhasil digabung ke `main` pada commit `bc84cd3d4c53f61b22ee14bd2a4a50f9584eee1c`.
- Workflow `.github/workflows/build-v50.yml` kini memiliki izin komentar PR yang diperlukan dan tiga laporan: build gagal, signing gagal, atau artefak APK signed berhasil diunggah.
- Target laporan adalah PR #10. Laporan sukses menyebut artefak `ARDYIL-51.9-Private-APK` dan tautan run Actions; laporan gagal menyebut langkah yang perlu diperiksa.
- Catatan historis: komentar hasil build belum ditemukan saat checkpoint pelaporan pertama dibuat. Hasil run release berikutnya tercatat dan diverifikasi pada bagian hasil build di bawah.

## Status aktual setelah merge
- PR #9 berhasil digabung ke `main` pada commit `1dd24bf1e0762d0daf144ba788f6e9ac15fc572f`.
- Source validation dan browser interaction tests lulus pada GitHub Actions run `46870126513` (job selesai dengan status `success`).
- Browser test melaporkan tidak ada JavaScript exception pada skenario yang diuji; pengujian native Android dan perangkat fisik tidak termasuk di dalamnya.
- Workflow release kini dikonfigurasi sebagai `Build and sign ARDYIL 51.9 Private APK` dan menargetkan artefak `ARDYIL-51.9-Private.apk`.
- Status artefak APK release 51.9 belum terverifikasi dari sesi ini. Jangan menandainya siap unduh sebelum artefak bertanda tangan ditemukan, diunduh, dan diperiksa.

APK hanya boleh disebut siap instalasi setelah pengujian perangkat fisik dan kecocokan sertifikat update juga dikonfirmasi.

## Hasil build, signing, dan verifikasi APK (2 Desember 2026)
- GitHub Actions workflow: Build and sign ARDYIL 51.9 Private APK
- Workflow run ID: 46871809614
- Source commit yang dibangun: bc84cd3d4c53f61b22ee14bd2a4a50f9584eee1c
- Build job: success; release APK berhasil dibuat dan diunggah sebagai artefak unsigned.
- Signing job: success; signed APK berhasil dibuat dan artefak `ARDYIL-51.9-Private-APK` berhasil diunggah (artifact ID 15598013133).
- `apksigner verify --verbose --print-certs`: berhasil; skema v1, v2, dan v3 tervalidasi; jumlah signer 1.
- Sertifikat signer SHA-256: `b2f92639eee821658b1d3852c547a0d05793983d04050a41536f73875a403e64`.
- SHA-256 APK: `788dd0d186080dfe005191c82c810cb378d9ce5592b79b6ac3d2d761516a9c79`.
- Ukuran APK: 2.127.183 byte.
- Artefak ZIP GitHub berhasil diunduh; SHA-256 ZIP cocok dengan digest artefak GitHub: `e45be480341f71e32c482e6a218d559f74ba835ad08f1ec6bf9f2f5db9ab1cce`.
- Pemeriksaan arsip lokal `unzip -t`: lulus; AndroidManifest dan DEX files ditemukan.
- Belum dilakukan uji instalasi/update langsung di Infinix Smart 8 Android 13. Kompatibilitas tanda tangan dengan APK yang saat ini terpasang dan pelestarian data perlu dipastikan melalui uji update pada perangkat.
- Status: **APK 51.9 signed dan verifikasi CI berhasil; tersedia untuk diunduh.** Belum dinyatakan lulus uji perangkat fisik. Pembaruan desain Premium Editorial yang direncanakan untuk 52.0 belum termasuk dalam APK 51.9 ini.
