# ARDYIL 52.0 — Luxury Editorial Learning

Tanggal sumber: 2 Desember 2026

## Fokus rilis
Peningkatan sistem desain premium yang menjaga fitur akun lokal, kurikulum offline, kamus offline, suara native, latihan, komik, novel bilingual, dan Story Quest yang sudah ada.

## Peningkatan visual
- Sistem tipografi editorial membedakan judul utama, judul bab, subjudul, isi, contoh bahasa Inggris, terjemahan, catatan, dan label halaman melalui hierarki ukuran, bobot, jarak, dan warna.
- Layout novel dan buku pelajaran memakai ruang baca lebih luas, label bab, formula, callout, dan navigasi halaman.
- Comic Universe membedakan panel, dialog, narasi, dan terjemahan.
- Story Quest memisahkan panggung adegan, caption bilingual, dan checkpoint pemahaman.
- Tombol, kartu, navigasi, panel, dialog, dan kontrol formulir diselaraskan dengan sistem desain premium.
- Tiga tema pilihan: Midnight Gold, Ivory Classic, dan Amethyst Royal. Tema disimpan pada state tiap akun dan diterapkan ke kamus offline dalam iframe.
- Tidak ada font eksternal atau kebutuhan internet untuk tema.
- Pengaturan ukuran teks, mode gelap, reduced motion, efek suara, dan volume tetap dipertahankan.

## Identitas Android
- versionName: 52.0
- versionCode: 5200
- Artifact unsigned: ARDYIL-52.0-Private-unsigned
- Artifact signed: ARDYIL-52.0-Private-APK

## Validasi rilis
- Static source validation dan browser interaction test wajib lulus.
- GitHub Actions harus menyelesaikan build release dan signing.
- apksigner wajib memverifikasi sertifikat APK; SHA-256 dicatat dalam checkpoint.
- Uji instalasi/update pada Infinix Smart 8 Android 13 tetap diperlukan. Jangan menghapus aplikasi lama sebelum backup dan kecocokan sertifikat dipastikan.
- Browser test dan CI tidak membuktikan bebas crash/lag pada semua perangkat; tes fisik tetap menjadi release gate tersendiri.
