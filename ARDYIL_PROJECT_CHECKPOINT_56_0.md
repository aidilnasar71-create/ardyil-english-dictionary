# ARDYIL 56.0 — Project Checkpoint

Tanggal: 2 Desember 2026  
Repository: https://github.com/aidilnasar71-create/ardyil-english-dictionary  
Base: ARDYIL 55.0  
Target: versionName 56.0 · versionCode 5601

## Implementasi sumber

- Comic Universe reader diubah dari tampilan kartu terpisah menjadi Webtoon-style vertical reader dengan ilustrasi lebar, speech bubbles English, strip terjemahan Indonesia, audio panel, page numbering, scroll progress, dan quiz/persistence lama.
- Home diberi lima quick launches langsung.
- Drawer tiga titik mendapat empat tindakan tambahan: pusat kurikulum, perpustakaan Webtoon, ekspor analitik, dan mode fokus.
- Dashboard mendapatkan tren skor, kategori penguasaan, aktivitas terbaru, CSV export, dan action rekomendasi.
- Audio tombol memperluas palette sintetis; pengaturan suara tetap menghormati effectsEnabled dan effectsVolume.
- Learning Campus menampilkan setiap unit dalam empat tahap belajar.
- Sentence Pattern Library menghasilkan 10.000 contoh unik dari tiga rumpun pola, dengan filter dan pagination.
- Kamus dibangun menjadi 10.000 entri bilingual unik dengan A–Z coverage validator.
- Offline tutor mencari tambahan sumber kursus/CEFR/Campus dan melaporkan keterbatasan bila tidak menemukan sumber yang cocok.

## Perlindungan kompatibilitas

- Kunci penyimpanan akun dan progres tidak diubah.
- Data baru memakai field yang dapat diinisialisasi secara aman.
- Existing comic completion, attempts, reading progress, daily motivation favorites, phrase favorites, learning path, and lesson history remain scoped per learner.

## Target ukuran

Batas maksimum signed APK: 100 MB. Ukuran harus berasal dari konten dan aset nyata, bukan padding. Ukuran aktual ditulis pada `APK-SIZE.txt` di artefak build.

## Release gate

- Static source checks.
- Offline dictionary JSON: 10,000 unique bilingual entries, A–Z coverage.
- Python utilities compile.
- JavaScript syntax checks.
- Browser interaction regression: navigation, dashboard, drawer, Webtoon panel UI, 10K sentence library and tutoring.
- Android release build, APK signer v1/v2/v3 verification, signer certificate continuity, and size budget.
- Physical-device installation/update test on target Android device remains required and has not been certified by browser CI.

## Honest scope

- 10,000 dictionary items include inflected forms and compositional phrases, not 10,000 separately curated headwords.
- 10,000 sentence entries are generated examples, not 10,000 distinct grammar formulas.
- Webtoon scenes are offline SVG compositions, not 6,000 separately hand-drawn raster panels.
- TTS comes from the Android device engine, not recorded human narration.
- Offline tutor is local retrieval, not an unrestricted generative model.
- Full physical hardware and install validation remains pending.
