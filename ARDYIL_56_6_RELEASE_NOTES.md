# ARDYIL 56.6 — Offline Tutor & Learner Profile Media

## Pembaruan

### 1. Tutor interaktif per materi
- Buku materi dan seluruh tahap Guided Learning menyediakan panel **Tanya ARDYIL**, sehingga siswa dapat meminta bantuan tanpa keluar dari pelajaran.
- Siswa dapat mengetik pertanyaan atau memilih bantuan cepat: penjelasan lebih sederhana, contoh tambahan, alasan aturan, perbedaan istilah, dan latihan.
- Jawaban diambil dari tujuan, istilah, pola, langkah, contoh, kesalahan umum, serta praktik pada materi yang sedang dibuka.
- Tutor ini bekerja offline dan berbasis panduan materi lokal; bukan chatbot generatif online.

### 2. Foto profil siswa
- Profil dapat memilih foto dari galeri/pemilih foto Android atau mengambil foto dengan kamera.
- Foto diperkecil ke maksimum 512 px dan dikompres sebagai JPEG agar penyimpanan profil tidak membengkak.
- Foto disimpan pada profil akun lokal siswa yang sedang aktif dan dapat dihapus.

### 3. Lokasi profil opsional
- Tombol **Isi dari lokasi** meminta izin lokasi hanya ketika siswa menekannya.
- ARDYIL mencoba mengisi nama wilayah dan negara melalui geocoder Android.
- Koordinat GPS tidak disimpan; nama wilayah dapat diperiksa dan diubah sebelum profil disimpan.
- Tidak ada akses lokasi latar belakang.

### 4. Pengaturan izin Android
- Profil menyediakan pintasan ke halaman pengaturan aplikasi Android.
- Kamera dan lokasi dideklarasikan sebagai fitur opsional.
- Galeri menggunakan pemilih foto sistem; izin akses seluruh media tidak diminta.

### 5. Perbaikan tampilan buku
- Kontras teks utama pada tema Amethyst/Midnight menggunakan warna teks tema, sehingga paragraf tidak tenggelam pada latar gelap.

## Build

- Version name: **56.6**
- Version code: **5607**
- Target: Android 13+ kompatibel, offline-first
- Build APK release dan signing dijalankan melalui GitHub Actions.

## Pemeriksaan yang diperlukan

- Source validator dan browser interaction tests.
- Android Release build dan signature verification.
- Uji perangkat: galeri, kamera, izin lokasi, geocoder, foto profil, serta update di atas versi 56.5 tanpa menghapus data.

Izin kamera/lokasi tidak otomatis diberikan. Android akan meminta izin pada penggunaan pertama dan siswa dapat menolak atau mengubahnya melalui Setelan.
