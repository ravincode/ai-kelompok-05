# Logbook — Aziz Febrian Chairy (APP Integration)

### Senin, 30 November 2026
- **Dikerjakan:** Mengikuti kick-off kelompok dan pembagian peran; mendapat peran APP Integration (Flask /rekomendasi dan /buku/<id>/mirip, antarmuka, penjelasan "karena anda meminjam", log SQlite).
- **Hasil / bukti:** Foto diskusi pembagian peran ![Kick-off 30 Nov](kickoff_30nov.jpg)
- **Kendala:** Tidak ada.
- **Durasi:** 1 jam

### 1 - 8 Desember 2026
- **Dikerjakan** Tidak ada pekerjaan proyek; menunggu data dan model selesai sebelum mulai flask
- **Durasi** 0 jam

### Rabu, 9 Desember 2026
- **Dikerjakan:**
  - Membangun aplikasi Flask: endpoint `/rekomendasi/<id_mhs>` (dengan alasan "Karena Anda meminjam …" dan opsi `?personal=0`), `/buku/<id_buku>/mirip`, `/cari`, `/health`, penanganan error 404, serta pencatatan log ke SQLite tanpa judul buku.
  - Membuat antarmuka web (HTML, CSS, JavaScript) dan uji integrasi awal `tests/test_app.py`.
  - Membuat `run.bat` agar aplikasi dapat dijalankan otomatis (membuat virtual environment, memasang library, menjalankan Flask, membuka browser).
  - Memperbaiki temuan hasil uji QA (`docs/laporan_uji.md`):
    - T1: mahasiswa baru yang belum punya riwayat kini mendapat rekomendasi cold start, bukan 404.
    - T2: uji memakai salinan database sementara; baris log uji di database dibersihkan.
    - T3: halaman otomatis bergulir ke hasil rekomendasi.
    - T4: skor ditampilkan dengan desimal koma.
    - T5: versi library dikunci di `requirements.txt` (termasuk pytest dan matplotlib).
    - T6: error pembersihan folder sementara saat uji di Windows.
- **Hasil / bukti:** Commit `c802506` (Flask dan antarmuka), `77acd5e` (run.bat), `b27e9ce` (T1–T4), `834d39b` (T6), `40e1b2d` (T5). Seluruh uji lulus.
- **Kendala:** Aktivasi virtual environment diblokir kebijakan eksekusi PowerShell (diatasi dengan mengubah Execution Policy); `git push` sempat ditolak karena ada commit baru dari anggota lain (diatasi dengan `git pull --rebase`).
- **Rencana besok:** Demo aplikasi pada CP3 (kasus normal, personalisasi dimatikan, id tidak valid); mulai menyiapkan video demo.
- **Durasi:** 4 jam

### Kamis, 10 Desember 2026

- **Dikerjakan:**
  - Memperbarui tampilan antarmuka website sistem rekomendasi buku perpustakaan dengan konsep desain modern menggunakan nama **BookRec – Informatics Library**.
  - Memperbarui tampilan frontend menggunakan HTML, CSS, dan JavaScript, meliputi:
    - Mendesain ulang halaman beranda dengan hero section, kolom pencarian, navigasi, dan informasi koleksi buku.
    - Membuat tampilan katalog buku dalam bentuk card yang lebih menarik dan terstruktur.
    - Menambahkan tampilan kategori buku berdasarkan topik Informatika.
    - Memperbarui halaman rekomendasi buku personal berdasarkan ID mahasiswa.
    - Membuat tampilan detail buku untuk menampilkan informasi dan deskripsi buku.
    - Menambahkan tampilan rekomendasi buku serupa.
  - Memperbaiki interaksi dan fungsi antarmuka website:
    - Navigasi antarbagian halaman.
    - Pencarian buku berdasarkan judul.
    - Filter buku berdasarkan kategori.
    - Tombol untuk menampilkan seluruh koleksi buku.
    - Tombol untuk menampilkan detail buku.
    - Tombol untuk mencari 5 buku serupa.
    - Form untuk meminta rekomendasi berdasarkan ID mahasiswa.
    - Opsi mengaktifkan dan menonaktifkan personalisasi rekomendasi.
    - Navigasi responsif untuk perangkat mobile.
    - Menambahkan fungsi menutup dialog detail buku melalui tombol tutup, klik di luar dialog, dan tombol Escape.
  - Menyesuaikan JavaScript frontend agar dapat berinteraksi dengan endpoint API Flask yang telah tersedia.
  - Membuat dokumentasi penggunaan tampilan website pada file `PANDUAN_TAMPILAN_WEB.md`.
  - Mempertahankan backend Flask, algoritma TF-IDF dan Cosine Similarity, database SQLite, data buku, serta model rekomendasi yang sudah ada.
  - Membuat ZIP terpisah bernama `BookRec_UI_Updated.zip` agar pembaruan tampilan dapat diterapkan tanpa mengganti repository asli.

- **Hasil / bukti:**
  - Menghasilkan versi terbaru tampilan website BookRec dengan desain yang lebih modern dan responsif.
  - Tiga file frontend diperbarui: `templates/index.html`, `static/style.css`, dan `static/script.js`.
  - Dokumentasi penggunaan website tersedia pada `PANDUAN_TAMPILAN_WEB.md`.
  - ZIP pembaruan UI tersedia secara terpisah dari repository asli.
  - Pemeriksaan sintaks JavaScript dan Python berhasil dilakukan. Pengujian browser menyeluruh belum dilakukan.

- **Kendala:**
  - Perlu memastikan seluruh interaksi frontend berjalan sesuai dengan respons API Flask dan data dari database asli.
  - Pengujian setiap tombol dan alur penggunaan website secara langsung di browser masih perlu dilakukan.

- **Durasi:** 1 jam.

  
### Jumat, 11 Desember 2026
- **Dikerjakan:** Tidak ada pekerjaan proyek.
- **Durasi:** 0 jam

### Sabtu, 12 Desember 2026
- **Dikerjakan:** Tidak ada pekerjaan proyek.
- **Durasi:** 0 jam

### Minggu, 13 Desember 2026
- **Dikerjakan:**
  - Merekam video demo aplikasi (±2 menit): jelajahi katalog dan detail buku, rekomendasi personal beserta alasannya, buku mirip, mode non-personal, dan ID tidak valid.
  - Memperbaiki temuan QA dan audit tampilan: font cadangan agar tampilan tetap rapi tanpa internet, kontras warna teks abu-abu, log 404 tidak lagi menyimpan ID yang tidak terdaftar, katalog "Lihat semua buku" menampilkan 120 buku, label koleksi "120", dan latensi memakai koma desimal.
  - Memindahkan panduan tampilan web ke `docs/PANDUAN_TAMPILAN_WEB.md`, lalu mengembalikan database bersih setelah log percobaan ikut ter-commit.
  - Menguji ulang: seluruh uji lulus (13 lulus, 1 xpass) dan semua fitur dicoba langsung di browser.
- **Hasil / bukti:** Commit `932cb26` (perbaikan kode) dan `15535c4` (database bersih dan panduan dipindah); video demo dikirim ke Ketua/PM.
- **Kendala:** Log percobaan sempat ikut ter-commit di database; sudah dikembalikan ke versi bersih.
- **Rencana besok:** Demo aplikasi pada presentasi akhir (slide 6).
- **Durasi:** 3 jam
