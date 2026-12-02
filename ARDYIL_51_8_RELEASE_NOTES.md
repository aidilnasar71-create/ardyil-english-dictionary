# ARDYIL 51.8 — Guided Navigation & Exit Experience

## Fokus pembaruan
Menyatukan navigasi cepat, tombol kembali perangkat Android, dan konfirmasi keluar tanpa menghilangkan peningkatan suara lokal dari versi 51.7.

## Navigasi dan respons sentuh
- Dock navigasi menyediakan tombol Kembali dan Beranda di halaman aplikasi.
- Riwayat perpindahan halaman menyimpan konteks agar Kembali mengarah ke halaman sebelumnya.
- Prioritas tombol kembali: tutup dialog/menu terbuka, kembali ke halaman sebelumnya, kembali ke Beranda, lalu tampilkan konfirmasi keluar.
- Android Back diarahkan ke handler navigasi ARDYIL; tombol sistem tidak langsung menutup Activity ketika siswa berada di halaman internal.
- Target ukuran sentuh 46–48 px, dengan umpan balik tekan ringan.
- Dock disembunyikan saat intro, gerbang akun, menu, atau dialog pembelajaran sedang aktif agar tidak menutupi kontrol konteks.

## Konfirmasi dan adegan keluar
- Dialog menampilkan: “Yakin keluar dari APK ARDYIL? 😊”.
- Siswa dapat memilih “Tetap belajar” atau “Ya, keluar”.
- Pilihan keluar menampilkan adegan penutup singkat, lalu meminta native Android menutup Activity.
- Browser biasa menampilkan instruksi manual karena browser tidak mengizinkan halaman menutup tab secara otomatis.

## Intro dan motivasi
- Menambahkan beberapa sapaan dan motivasi yang berganti selama intro.
- Tetap menyediakan tombol Lewati, Kembali, dan Lanjutkan.
- Menghormati preferensi reduced-motion.

## Identitas versi
- versionName: 51.8
- versionCode: 5108

## Validasi
- Source checks memverifikasi handler Back, dialog keluar, bridge native closeApp, dan intro sapaan.
- Browser QA perlu memastikan skenario UI tidak menghasilkan JavaScript exception.
- Tidak ada klaim bebas crash atau bebas lag di semua perangkat sebelum uji fisik Infinix Smart 8 Android 13.
- APK harus dibangun dan ditandatangani melalui workflow release lalu diuji langsung di perangkat sasaran.
