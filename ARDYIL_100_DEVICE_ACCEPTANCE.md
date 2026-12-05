# ARDYIL 100.0 — Panduan Penerimaan Perangkat Android

Dokumen ini digunakan setelah kandidat 100.0 / versionCode 10000 tersedia dan sebelum ARDYIL 100.0 dinyatakan layak rilis.

**Perangkat sasaran:** Infinix Smart 8, Android 13  
**Paket:** `com.ardyil.ultimate`  
**Aturan utama:** jangan uninstall ARDYIL, jangan tekan Clear storage/Clear data, dan jangan reset HP selama uji pembaruan akun.

## A. Catat kondisi sebelum update

- [ ] Catat versi ARDYIL yang sedang terpasang.
- [ ] Pastikan pengguna masih bisa login ke akun lama.
- [ ] Catat nama profil, XP, koin, jumlah pelajaran selesai, riwayat kuis, pencapaian, tema, dan preferensi.
- [ ] Buka Profile → Data & Backup; catat status cadangan browser dan salinan privat Android.
- [ ] Ekspor backup progres ke folder yang dipilih sendiri melalui pemilih dokumen Android.
- [ ] Simpan APK lama sebagai rollback; jangan menghapus aplikasi lama.
- [ ] Pastikan file backup tidak dibagikan kepada orang lain. Backup progres tidak boleh memuat kata sandi atau kode pemulihan dalam bentuk plaintext.

## B. Uji update 100.0

- [ ] Unduh artefak APK bertanda tangan dari GitHub Actions run 100.0 yang berhasil.
- [ ] Cocokkan nama paket, versionName 100.0, versionCode 10000, dan status tanda tangan pada laporan build.
- [ ] Pasang APK langsung di atas aplikasi yang sudah ada.
- [ ] Pastikan Android menawarkan pembaruan, bukan meminta pengguna menghapus aplikasi lama.
- [ ] Buka ARDYIL dan login memakai akun yang sama.
- [ ] Cocokkan profil, XP, koin, penyelesaian pelajaran, riwayat kuis, pencapaian, tema, dan preferensi dengan catatan sebelum update.
- [ ] Buka beberapa materi yang sudah selesai dan yang belum selesai; pastikan statusnya tetap benar.
- [ ] Buka tes penempatan; hasil lama 12 soal harus tetap terbaca. Hasil tes baru memakai format 24 soal A1–C2.
- [ ] Periksa Profile → Data & Backup untuk memastikan status salinan privat Android tampil.

**Hentikan pengujian** apabila Android meminta uninstall, data akun hilang, profil berubah, atau tanda tangan APK tidak cocok. Jangan mencoba memperbaiki keadaan dengan Clear data.

## C. Uji fitur native

Lakukan setelah update akun berhasil.

- [ ] Text-to-Speech: putar contoh English, pastikan suara tersedia; hentikan suara dengan tombol Stop.
- [ ] Mikrofon: berikan izin saat diminta, rekam setidaknya 3 detik, hentikan, lalu putar rekaman.
- [ ] Uji pembatalan/penolakan izin mikrofon; aplikasi harus menampilkan instruksi yang jelas dan fitur lain tetap dapat digunakan.
- [ ] Ekspor backup melalui Android document picker.
- [ ] Impor backup kembali hanya pada akun uji dengan username pemilik yang sama.
- [ ] Pastikan impor backup milik username berbeda ditolak.
- [ ] Uji pengingat belajar: beri izin notifikasi, atur jam, pastikan notifikasi muncul sesuai jadwal, lalu matikan dan pastikan jadwal dibatalkan.

## D. Uji offline, tampilan, dan performa

Aktifkan mode pesawat setelah konten awal terbuka; jangan menghapus cache/data aplikasi.

- [ ] Login ke akun lokal yang sudah ada.
- [ ] Buka Akademi, materi inti, pelajaran, kuis, kamus offline, flashcard, review adaptif, dan Smart Mistake Review.
- [ ] Pastikan jawaban salah masuk ke antrean Smart Mistake Review dan penjelasan jadwal tampil.
- [ ] Pastikan review adaptif mengurutkan soal terlambat terlebih dahulu dan memperlihatkan tanggal review berikutnya.
- [ ] Uji layar kecil, keyboard, teks besar, tiga tema, reduced motion, dan kontras.
- [ ] Navigasi antarhalaman tidak macet; modal dapat dibuka dan ditutup.
- [ ] Catat waktu mulai aplikasi, respons ketika membuka halaman, penggunaan memori jika tersedia, dan ruang penyimpanan.

## E. Uji pemulihan SQLite — akun uji saja

Jangan merusak penyimpanan akun utama untuk membuktikan pemulihan. Gunakan akun uji khusus dan prosedur debug yang terkontrol.

- [ ] Buat akun uji dengan profil/progres yang mudah dikenali.
- [ ] Pastikan snapshot privat Android telah tersimpan.
- [ ] Simulasikan ketidaktersediaan dua penyimpanan browser hanya pada konteks akun uji yang terisolasi.
- [ ] Pastikan ARDYIL memulihkan akun uji dari snapshot privat Android.
- [ ] Pastikan profil, XP, koin, dan progres uji cocok dengan kondisi sebelum simulasi.
- [ ] Pulihkan browser storage dan ulangi buka-tutup aplikasi.
- [ ] Pastikan akun utama tidak berubah.

Jika belum tersedia cara aman untuk mengisolasi uji kerusakan browser storage, tandai pengujian ini **belum dilakukan**. Jangan mengubah atau menghapus data akun sehari-hari secara manual.

## F. Hasil penerimaan

Catat hasil dengan format berikut:

- Model HP dan versi Android:
- Versi ARDYIL sebelum update:
- Versi ARDYIL kandidat:
- Update in-place: LULUS / GAGAL
- Akun dan progres dipertahankan: LULUS / GAGAL
- SQLite snapshot/recovery: LULUS / GAGAL / BELUM DIUJI
- TTS: LULUS / GAGAL
- Mikrofon dan playback: LULUS / GAGAL
- Backup export/import: LULUS / GAGAL
- Notifikasi: LULUS / GAGAL
- Mode offline: LULUS / GAGAL
- Aksesibilitas dan performa: LULUS / GAGAL
- Bukti screenshot/video atau catatan error:
- Persetujuan pemilik proyek:

## Keputusan rilis

ARDYIL 100.0 belum boleh disebut rilis final sampai seluruh gerbang source, build, data, native hardware, offline, konten, privasi/aksesibilitas, dan persetujuan pemilik proyek terdokumentasi. Tes browser Playwright tidak menggantikan pengujian Android fisik.
