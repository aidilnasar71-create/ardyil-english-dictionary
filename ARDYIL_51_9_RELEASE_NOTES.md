# ARDYIL 51.9 — Stability & Learning Continuity

## Fokus pembaruan
Memperkuat pemulihan navigasi dan validasi alur aplikasi di atas fondasi 51.8. Fitur akun lokal, kurikulum, kamus offline, audio native, intro, dan dialog keluar dipertahankan.

## Peningkatan yang diterapkan pada sumber
- Halaman terakhir yang dibuka disimpan secara lokal sebagai ID halaman, tanpa menyimpan data pribadi tambahan.
- Saat aplikasi dibuka kembali, halaman terakhir dipulihkan setelah intro selesai dan gerbang akun tidak lagi tampil.
- Tombol Beranda menghapus tujuan resume agar aplikasi kembali ke halaman awal pada sesi berikutnya.
- Tombol Escape dan Backspace (hanya saat fokus bukan pada kolom input) menjalankan alur tombol Kembali.
- Penyimpanan tujuan resume dijalankan ketika halaman berubah, saat halaman disembunyikan, dan pada pagehide.
- Pemeriksaan sumber dan pengujian browser ditambah untuk alur simpan/pulihkan halaman, riwayat, Kembali/Beranda, Escape, dan dialog keluar.

## Identitas Android
- versionName: 51.9
- versionCode: 5109
- Artifact unsigned: ARDYIL-51.9-Private-unsigned
- Artifact signed: ARDYIL-51.9-Private-APK

## Batas validasi
- Pengujian browser tidak membuktikan bahwa aplikasi bebas crash atau bebas lag di semua HP.
- Pengujian fisik tetap diperlukan pada Infinix Smart 8 Android 13, termasuk TTS, izin mikrofon, rekaman, playback, tombol Back perangkat, restore akun, dan pembaruan di atas APK lama.
- APK pembaruan hanya aman dipasang di atas aplikasi lama bila application ID dan sertifikat penandatanganannya cocok.
- Status siap unduh hanya boleh dinyatakan setelah workflow build dan signing berhasil serta file APK bertanda tangan dapat diambil.
