# ARDYIL 51.1 — Release Notes

## Fokus rilis
ARDYIL 51.1 memperjelas navigasi dan mengurangi kebutuhan siswa mencari langkah belajar sendiri. Pembaruan dibangun di atas fondasi 51.0 dan mempertahankan identitas aplikasi, penyimpanan akun lokal, progres siswa, serta jembatan audio native.

## Pembaruan yang terlihat
- Drawer tiga titik disusun ulang menjadi empat kelompok: Mulai & Belajar, Dashboard & Profil, Ruang Eksplorasi, dan Alat Belajar Personal.
- Beranda, Belajar, Peta Perjalanan, dan Kamus berada dalam satu kelompok yang berorientasi pada kegiatan belajar.
- Dashboard tetap menjadi halaman khusus yang terpisah dari Beranda.
- Kartu "Langkah berikutnya" ditambahkan ke drawer. Kartu menunjukkan tes penempatan, pelajaran yang direkomendasikan, materi yang perlu diperkuat, atau pengayaan sesuai progres akun.
- Tombol pada kartu membuka tindakan berikutnya secara langsung: tes penempatan jika belum ada hasil, atau sesi belajar terpandu jika hasil sudah tersedia.
- Panduan siswa versi 2 muncul satu kali setelah pembaruan bagi akun yang belum menyelesaikannya. Panduan menjelaskan menu, alur Beranda, tes awal, praktik terbimbing, checkpoint, dan Dashboard.

## Kompatibilitas
- versionName: 51.1
- versionCode: 5101
- Application ID dan sertifikat rilis dipertahankan untuk jalur pembaruan dari 51.0/50.12.
- Minimum SDK tetap dipertahankan sesuai proyek Android yang ada.

## Batas verifikasi
- GitHub Actions memeriksa sumber, interaksi browser, build APK release, dan tanda tangan.
- Pengujian ini tidak menggantikan pemasangan dan pengujian perangkat fisik pada Infinix Smart 8.
- Izin mikrofon, rekaman, Text-to-Speech, dan pemulihan data setelah update tetap perlu diperiksa langsung pada perangkat.
- APK tetap tidak menyertakan pemutar MP4/video; animasi dan cerita vektor yang ada tetap terpisah dari video.
- Analisis belajar adaptif 51.0 tetap berjalan lokal pada data akun, bukan AI cloud.
