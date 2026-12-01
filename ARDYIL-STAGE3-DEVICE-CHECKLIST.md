# ARDYIL — Checklist Uji Perangkat Tahap 3

**Perangkat target:** Infinix Smart 8 · Android 13  
**Status:** checklist perangkat fisik; uji browser otomatis terbaru telah lulus pada run 46656879242, tetapi checklist di bawah belum dijalankan pada ponsel.  
**Penting:** kode Tahap 1–3 masih berada di cabang kerja. APK kandidat dari pembaruan ini belum dibuat. APK lama yang mungkin terpasang belum berisi seluruh pembaruan tersebut.

## Hasil yang sudah dibuktikan di browser (bukan uji perangkat)
- [x] Enam menu utama dan status aktif.
- [x] Kamus offline: pencarian bahasa Indonesia “kangen”.
- [x] 50 materi, checkpoint, Flashcard, pola kalimat, dan tutor offline.
- [x] Kuis dan riwayat profil.
- [x] Jelajah serta lima cerita dengan perpindahan adegan.
- [x] Studio sudah diperiksa tidak memiliki elemen video, kartu film, atau referensi MP4.
- [x] Learning Campus browser: lima jalur dan delapan unit di setiap jalur; mini quiz memperbarui progres.
- [x] Comic Universe browser: delapan seri, delapan slot episode per seri, empat panel bilingual per episode; status selesai tersimpan.
- [x] Tombol berbagi memanggil native bridge simulasi untuk unit, komik, progres, dan undangan aplikasi.
- [x] Preferensi ukuran teks, reduced motion, efek visual, dan jalur belajar bekerja dalam browser.- [x] Ekspor backup tidak berisi hash rahasia; impor menolak username lain dan menerima backup dari username yang sama.
- [x] Portrait 360/412 px dan landscape 915×412 px tanpa overflow; navigasi tidak terpotong dan target sentuh minimal 40×40 px.
- [x] Tidak ada JavaScript exception pada skenario browser.

## Sebelum mulai
- [ ] Pastikan file APK yang diuji adalah rilis ARDYIL terbaru yang sudah disetujui.
- [ ] Jangan menghapus aplikasi, membersihkan data aplikasi, atau memasang ulang sebelum cadangan data penting dipastikan aman.
- [ ] Untuk pengujian akun, gunakan akun uji dan data percobaan; jangan gunakan password utama atau informasi pribadi.
- [ ] Pastikan ruang penyimpanan cukup dan baterai memadai.

## Navigasi dan tampilan
- [ ] Beranda terbuka dan menampilkan ringkasan progres.
- [ ] Keenam menu dapat dibuka: Beranda, Kamus, Belajar, Jelajah, Studio, Profil.
- [ ] Tombol menu yang aktif sesuai dengan halaman yang sedang dibuka.
- [ ] Uji tampilan dalam posisi portrait dan landscape.
- [ ] Tidak ada teks, tombol, atau kartu penting yang terpotong atau tertutup navigasi bawah.
- [ ] Gulir halaman panjang dan modal tetap dapat digunakan.

## Kamus offline
- [ ] Buka Kamus untuk pertama kali dan pastikan konten selesai dimuat.
- [ ] Cari kata kangen dan pastikan hasil yang relevan untuk miss/rindu muncul.
- [ ] Cari satu kata bahasa Inggris, lalu cari padanan bahasa Indonesia.
- [ ] Coba pindah tab, favorit, pola kalimat, dan kuis kamus.
- [ ] Tutup lalu buka kembali menu Kamus untuk memastikan tetap berfungsi tanpa internet.

## Akademi dan latihan
- [ ] Daftar 50 materi tampil.
- [ ] Buka satu materi, baca isi dan contoh bilingual.
- [ ] Mulai checkpoint materi, jawab satu soal, lalu lanjut ke soal berikutnya.
- [ ] Uji tab Flashcard: balik kartu dan lanjut ke kartu berikutnya.
- [ ] Uji Pola Kalimat: ubah bagian akhir dan pastikan kalimat hasil ikut berubah.
- [ ] Uji Tutor Offline dengan pertanyaan contoh seperti Jelaskan simple present.
- [ ] Mulai kuis 10, 20, 30, dan 50 soal; pastikan penghitung soal sesuai pilihan.
- [ ] Selesaikan satu kuis uji dan pastikan hasil tercatat di Profil.

## Jelajah dan Studio
- [ ] Buka setiap wilayah Jelajah dan pastikan detail misi dapat dibuka.
- [ ] Buka kelima cerita; perpindahan adegan dan checkpoint berjalan.
- [ ] Pastikan Studio tidak menampilkan tombol film atau pemutar video.
- [ ] Buka kelima cerita; perpindahan adegan, checkpoint, terjemahan, dan narasi berjalan.
- [ ] Buka Comic Universe; periksa delapan seri dan delapan episode pada satu seri.
- [ ] Buka episode dan pastikan empat panel dialog English–Indonesia ditampilkan.
- [ ] Tandai sebuah episode selesai, tutup dan buka kembali, lalu pastikan status selesai tetap ada.
- [ ] Uji tombol berbagi cerita dan episode; pastikan Android menampilkan chooser berbagi yang nyata.

## Learning Campus dan Comic Universe
- [ ] Pilih masing-masing jalur Campus: SD, SMP, SMA, Universitas, Dunia Kerja.
- [ ] Buka unit, baca frasa/contoh bilingual, jawab kuis mini, dan pastikan progres tersimpan.
- [ ] Ubah preferensi jalur belajar pada Profil; pastikan pilihan awal Campus ikut berubah.
- [ ] Uji ukuran teks kecil, normal, besar, ekstra besar; pastikan tidak ada bagian penting terpotong.
- [ ] Aktifkan reduced motion dan matikan efek visual; pastikan preferensi tetap tersimpan setelah aplikasi dibuka ulang.
- [ ] Uji tombol berbagi unit, episode komik, ringkasan progres, dan undangan ARDYIL.
- [ ] Pastikan pemanggilan Android Share chooser nyata berhasil; browser mock bukan bukti uji perangkat.

## Suara dan mikrofon
- [ ] Tekan Dengarkan untuk narasi atau kalimat bahasa Inggris.
- [ ] Jika tidak ada suara, periksa layanan Text-to-Speech Android dan ketersediaan data suara English.
- [ ] Tekan Tes Mikrofon; berikan izin hanya bila memang ingin menjalankan tes.
- [ ] Rekam kalimat uji beberapa detik, hentikan, lalu putar hasil rekaman.
- [ ] Pastikan status berubah dengan benar ketika izin ditolak atau tidak tersedia.

## Profil dan cadangan
- [ ] Profil siswa dan riwayat kuis dapat dibuka.
- [ ] Ekspor cadangan akun uji ke lokasi yang dipilih melalui pemilih file Android.
- [ ] Pastikan file cadangan tersimpan dan ukurannya tidak nol.
- [ ] Untuk uji pemulihan, gunakan akun uji dengan username yang sama; jangan memulihkan cadangan uji ke akun pribadi.
- [ ] Pastikan aplikasi tetap dapat dibuka kembali setelah ditutup dan dijalankan ulang.

## Catatan hasil pengujian
Isi hanya informasi teknis yang diperlukan; jangan kirim password, kode pemulihan, token, atau isi cadangan pribadi.

- Tanggal pengujian:
- Versi/build APK:
- Menu atau fitur yang diuji:
- Langkah yang dilakukan:
- Hasil yang diharapkan:
- Hasil yang benar-benar terjadi:
- Apakah aplikasi tertutup sendiri: Ya / Tidak
- Pesan error (tanpa data pribadi):



## Catatan Tahap 4
- Pengujian browser terbaru lulus pada run 46666185122. Browser test memeriksa 16 kelompok termasuk video-free Studio, Campus, Comic Universe, pengaturan aksesibilitas, share bridge simulasi, backup, navigasi, dan layout.
- MP4 tidak lagi menjadi bagian dari desain aplikasi atau workflow build. Build workflow juga menggagalkan pengemasan bila aset APK mengandung MP4/M4V.
- APK kandidat video-free Tahap 4 belum dibuat. Ukuran akhir APK baru belum diketahui.
- Tidak ada pengujian Android fisik yang dilakukan oleh workflow browser. Lakukan checklist ini setelah build baru disetujui dan tersedia.
