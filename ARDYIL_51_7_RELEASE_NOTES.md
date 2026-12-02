# ARDYIL 51.7 — Natural Offline Tutor Voice

## Fokus pembaruan
Membuat suara pengajar ARDYIL lebih nyaman didengar dan lebih natural tanpa menambahkan ketergantungan jaringan.

## Peningkatan suara
- Android TTS memprioritaskan suara yang sudah terpasang secara lokal untuk bahasa yang diminta.
- Bila mesin Android menyediakan metadata suara perempuan, pilihan perempuan diprioritaskan; jika tidak, suara lokal dengan kualitas tertinggi dipilih sebagai fallback.
- Suara berbasis jaringan dan paket suara yang belum terpasang tidak dipilih secara diam-diam, agar jalur offline tetap konsisten.
- Pemilihan suara memperhitungkan kualitas, kecocokan locale, dan latensi sesuai metadata Android.
- Pitch narasi dikembalikan mendekati register alami (1.0), bukan dinaikkan secara berlebihan.
- Narasi tutor menggunakan tempo lebih percakapan (0.97), sedangkan kontrol latihan pelafalan tetap mempertahankan tempo lambatnya sendiri.
- Narasi panjang dipecah pada batas kalimat dan diberi jeda lokal singkat agar tidak terdengar seperti satu rentetan teks.
- Browser fallback juga memprioritaskan voice lokal pada bahasa yang sesuai.
- Fitur TTS, perekaman mikrofon, pemutaran rekaman, ekspor file, dan seluruh alur akun tetap dipertahankan.

## Batas kemampuan
TTS tetap mensintesis ucapan berdasarkan mesin dan paket suara pada perangkat. Peningkatan ini tidak menjadikan suara sebagai rekaman manusia asli. Hasil paling natural bergantung pada voice model lokal yang tersedia dan terpasang di Android. Untuk karakter suara manusia yang konsisten, diperlukan rekaman narasi manusia berlisensi untuk kalimat-kalimat tetap, atau mesin neural voice yang sesuai dengan persyaratan offline dan ukuran aplikasi.

## Identitas versi
- versionName: 51.7
- versionCode: 5107

## Validasi
- Static checks and browser tests verify local voice selection logic, sentence-pause implementation, preserved native bridge, and narration settings passed to Android.
- Browser QA cannot judge voice timbre or prove device TTS output quality.
- Physical testing on Infinix Smart 8 Android 13 is required to listen to the result and confirm that the installed local voice package is present.
