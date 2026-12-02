# ARDYIL 56.1 — Premium Navigation, Comic Storytelling & Word Quest

Tanggal: 2 Desember 2026  
Base: ARDYIL 56.0  
Android: versionName 56.1 · versionCode 5602

## Perubahan utama

- **Word Quest / W.O.W:** lima dunia memiliki kartu pilihan bergambar SVG yang dapat disentuh langsung. Status aktif, progres kata, dunia selesai, dan dunia terkunci terlihat sebelum permainan dibuka. Pemilih dropdown tetap tersedia sebagai alternatif akses.
- **Navigasi permainan:** pintasan langsung menuju papan silang, daftar petunjuk, dan area penyusunan huruf. Memilih petunjuk atau tantangan harian mengarahkan layar ke area jawaban secara otomatis. Area game dan studio diberi ruang bawah tambahan agar kontrol tidak tertutup dock navigasi.
- **Visual game:** warna hero dan komponen huruf dibuat lebih tenang dengan kontras teks dipertahankan. Tema dibatasi pada halaman game/studio, tidak menimpa warna global atau komponen halaman akademi lain.
- **Comic Universe:** seluruh 20 seri memiliki 10 judul episode. Alur episode memiliki pembuka, perubahan situasi, dan penyelesaian yang disesuaikan dengan genre; satu karakter pendukung hadir dalam adegan kerja sama. Ilustrasi SVG memiliki delapan jenis latar, variasi pose, label adegan, dan susunan dua/tiga karakter.
- **Kompatibilitas:** kunci penyimpanan akun, XP/koin, kata Word Quest yang ditemukan, progres baca komik, nilai kuis, dan identitas akun tidak diubah. Data progres 56.0 tetap menjadi sumber untuk build 56.1.

## Cakupan dan batasan

- Aset komik masih dibuat dari komposisi SVG offline, bukan panel raster yang dilukis tangan. Pembaruan ini menambah variasi karakter, adegan, dan kesinambungan cerita; bukan mengganti mesin render dengan video atau animasi film.
- Ilustrasi dunia Word Quest adalah SVG offline orisinal. Mekanik inti teka silang dan roda huruf tetap digunakan; tidak menyalin aset visual atau identitas merek Words of Wonders.
- Fitur perangkat asli seperti TTS, mikrofon, performa WebView, dan migrasi progres harus tetap diuji pada ponsel Android fisik.
- Target Android: versionCode 5602, versionName 56.1. Build rilis, tanda tangan, ukuran APK, dan hasil CI dicatat setelah workflow selesai; dokumen ini sendiri bukan bukti APK telah terbangun.

## Gerbang verifikasi

1. Pemeriksaan sumber, versi Android, dan integritas penyimpanan.
2. Browser regression untuk Word Quest, navigasi, 20 seri/10 episode/30 panel, variasi adegan, dan dialog karakter pendukung.
3. Android release build, penandatanganan APK, verifikasi sertifikat dan hash.
4. Instalasi/update fisik ARDYIL 56.0 ke 56.1 pada perangkat Android target.
