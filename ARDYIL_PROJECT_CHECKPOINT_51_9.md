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

Jangan mengklaim APK siap instalasi sebelum artifact bertanda tangan benar-benar tersedia dan lolos pemeriksaan.
