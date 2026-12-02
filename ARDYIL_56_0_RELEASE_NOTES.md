# ARDYIL 56.0 — Offline Academy Expansion

Tanggal: 2 Desember 2026  
Base: ARDYIL 55.0  
Android: versionName 56.0 · versionCode 5601

## Fokus pembaruan

- Comic Universe: pembaca satu kolom dengan gulir vertikal, ilustrasi adegan memenuhi lebar layar, balon dialog English di atas ilustrasi, terjemahan Indonesia di bawah adegan, nomor halaman, audio kalimat per panel, serta progres dan kuis episode yang tetap tersimpan per akun.
- Beranda: lima akses cepat menuju kamus, kurikulum, tutor offline, komik, dan dashboard.
- Menu tiga titik: sepuluh akses tindakan tambahan, tanpa menghapus sepuluh halaman utama dan lima alat personal yang telah ada.
- Dashboard: tren nilai latihan, penguasaan per kategori, aktivitas terbaru, laporan CSV, serta rekomendasi review. Grafik bersumber dari rekaman belajar lokal; tidak membuat data sintetis.
- Audio antarmuka: variasi bunyi sintetis untuk navigasi, panel, pelajaran, XP, koin, level, hasil kuis, dan apresiasi. Volume dan sakelar efek yang sudah ada tetap mengendalikan suara.
- Learning Campus: setiap unit memperlihatkan empat tahap—tujuan, frasa dan makna, contoh bilingual, lalu latihan/checkpoint. Audio contoh disediakan melalui TTS perangkat.
- Sentence Pattern Library: 10.000 contoh kombinatorial yang bisa dicari dan difilter, ditampilkan 25 per halaman.
- Kamus offline: target 10.000 entri bilingual unik A–Z, berisi entri sumber, bentuk kata yang dibentuk dari aturan morfologi, dan frasa komposisional yang diberi label kategori.
- Tutor offline: indeks pengetahuan diperluas untuk mencari materi inti, panduan CEFR, Learning Campus, pola dan kosakata. Tutor tidak mengklaim AI generatif tanpa batas dan menyatakan bila sumber offline belum cukup untuk menjawab.
- Versi aplikasi dinaikkan ke versionCode 5601 agar pembaruan bisa dipasang di atas 55.0. Kunci penyimpanan akun/progres lama tidak diganti.

## Cakupan konten dan cara membaca angka

- Kamus 10.000 adalah jumlah entri unik yang melewati validasi; sebagian entri merupakan infleksi dan frasa yang diturunkan secara transparan dari entri dasar. Angka ini bukan 10.000 lema dasar yang semuanya ditulis satu per satu.
- Perpustakaan pola berisi 10.000 contoh kalimat yang dibentuk dari pola SVO, modal, dan negatif. Ini bukan 10.000 formula tata bahasa berbeda.
- Learning Campus tetap menyediakan lima jenjang awal (SD, SMP, SMA, universitas, lanjutan/profesional), masing-masing delapan unit fondasi. Itu dilengkapi 50 materi inti dan 34 panduan topik CEFR mendalam. Pengembangan kurikulum penuh masih bertahap; jangan menyebut seluruh materi nasional per kelas sudah selesai.
- Komik memakai ilustrasi SVG vektor yang dikomposisikan secara offline dari karakter, properti, latar, dan variasi adegan. Ini bukan 6.000 gambar raster yang dilukis tangan secara terpisah.
- Audio English memakai TTS lokal perangkat, bukan rekaman suara instruktur manusia profesional.
- Tutor bekerja offline berdasarkan korpus materi dan indeks lokal. Ia tidak setara model bahasa generatif yang dapat menjawab seluruh topik tanpa batas.
- Batas APK adalah maksimum 100 MB; tidak ada padding atau aset kosong untuk mengejar ukuran. Ukuran aktual dicatat di artefak build.

## Gate rilis

- Validasi statis sumber, pemeriksaan struktur JavaScript, validasi kamus 10.000 unik A–Z, dan pemeriksaan integritas penyimpanan akun.
- Browser interaction regression untuk onboarding, navigasi, dashboard, quick launch, pola kalimat, tutor, dan pembaca komik 30 panel/episode.
- Build Android release dan verifikasi tanda tangan APK.
- Pemeriksaan batas ukuran signed APK maksimum 100 MB.
- Uji fisik pada ponsel Android target tetap diperlukan sebelum menyatakan instalasi, izin mikrofon, TTS perangkat, perekaman, performa, dan pembaruan akun lama 100% lolos.

## Batas verifikasi

CI browser tidak membuktikan perilaku hardware mikrofon, izin runtime, output TTS di perangkat, stabilitas pada semua tipe ponsel, atau pengalaman instalasi/update fisik. Pengujian langsung pada perangkat tetap merupakan gerbang akhir.
