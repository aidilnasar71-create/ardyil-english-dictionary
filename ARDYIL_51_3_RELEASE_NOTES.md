# ARDYIL 51.3 — Intelligent Personal Teaching System

## Pembaruan utama
- Pertanyaan pengalaman belajar sebelumnya dipisahkan dari kemampuan bahasa Inggris saat ini.
- Pilihan target belajar Pre-A1, A1, A2, B1, B2, C1, C2, atau rekomendasi penempatan otomatis disimpan pada profil siswa.
- Siswa yang benar-benar mulai dari nol dapat langsung masuk ke pelajaran fondasi terpandu; siswa lain dapat menjalani tes penempatan.
- Intro enam adegan berganti urutan pada setiap pembukaan.
- Ruang materi terpandu menjadi layar penuh pada ponsel dan lebih lebar pada layar besar.
- Suara pengajar otomatis membacakan sapaan, konsep, instruksi, praktik, checkpoint, dan hasil belajar.
- Android TTS memilih suara lokal perempuan bila metadata engine mengidentifikasinya; bila tidak tersedia, sistem menggunakan suara TTS perangkat sebagai fallback.
- Mastery Gate 80% tetap wajib sebelum membuka materi berikutnya; siswa yang belum lulus diarahkan mengulang materi dengan bimbingan dan soal baru.

## Kompatibilitas
- versionName: 51.3
- versionCode: 5103
- Application ID dan sertifikat rilis dipertahankan untuk pembaruan yang kompatibel.
- Audio, mikrofon, akun lokal, pemulihan, dan penyimpanan progres dipertahankan.

## Batas verifikasi
- Build Android release dan penandatanganan dilakukan melalui GitHub Actions.
- Pengujian sumber dan interaksi browser tidak menggantikan pengujian perangkat Android fisik.
- Pemilihan suara perempuan tergantung pada informasi suara yang disediakan engine Text-to-Speech; suara perempuan offline tidak dapat dijamin bila paket suara tersebut tidak terpasang.
- Izin mikrofon, rekaman, pemutaran suara, dan update di atas versi lama tetap perlu diuji langsung pada Infinix Smart 8.
