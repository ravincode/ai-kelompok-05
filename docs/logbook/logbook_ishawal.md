# Logbook — Ishawal Zulkaedah Putri (Data Engineer)

### Senin, 30 November 2026
- **Dikerjakan:** Mengikuti kick-off kelompok dan pembagian peran; mendapat peran Data Engineer (katalog dan riwayat, pengayaan deskripsi, pseudonimisasi `id_mhs`, kamus data).
- **Hasil / bukti:** Foto diskusi pembagian peran ![Kick-off 30 Nov](kickoff_30nov.jpg)
- **Kendala:** Tidak ada.
- **Rencana besok:** Mempelajari kode awal dosen dan struktur data katalog serta riwayat peminjaman.
- **Durasi:** 1 jam

### Selasa, 1 Desember 2026
- **Dikerjakan:** Menjalankan kode awal (`kode_awal_k5.py`, seed 5) dan mengeksplorasi data: 120 buku dalam 8 topik, 295 transaksi dari 40 mahasiswa setelah duplikat mahasiswa–buku dibuang.
- **Hasil / bukti:** Kartu K07; `data/raw/katalog_buku.csv`, `data/raw/riwayat_pinjam.csv`.
- **Kendala:** Deskripsi buku sintetis sangat pendek (3 kata kunci per buku) dan selalu memuat nama topik.
- **Rencana besok:** Memperkaya deskripsi buku dan menyiapkan pseudonimisasi `id_mhs`.
- **Durasi:** 2 jam

### Rabu, 2 Desember 2026
- **Dikerjakan:**
  - Mengikuti CP1 daring bersama kelompok.
  - Menyusun skrip `scripts/siapkan_data.py`: pengayaan deskripsi buku (keterangan level, kata cakupan tambahan, kaitan ke topik tetangga) dengan seed terpisah agar data mentah tidak berubah.
  - Pseudonimisasi `id_mhs` memakai HMAC-SHA256 dengan salt rahasia di folder `rahasia/` (dikecualikan lewat `.gitignore`).
- **Hasil / bukti:** Kartu K08, K09; `data/clean/katalog_buku_diperkaya.csv`, `data/clean/riwayat_pinjam_pseudonim.csv`, `data/clean/mahasiswa.csv`.
- **Kendala:** Menjaga agar data mentah tetap identik dengan kode awal dosen saat menambahkan langkah pengayaan.
- **Rencana besok:** Membangun database dan menyusun kamus data.
- **Durasi:** 3 jam

### Kamis, 3 Desember 2026
- **Dikerjakan:**
  - Membangun database SQLite `database/perpustakaan.db` (tabel `topik`, `buku`, `mahasiswa`, `peminjaman`, `log_rekomendasi`) dan dump MySQL `database/perpustakaan_mysql.sql`.
  - Menyusun kamus data `docs/kamus_data.md`, `docs/README_DATA.md`, dan versi Word `database/Kamus_Data_Kelompok5.docx`.
  - Validasi kualitas data (jumlah baris, kunci unik, relasi antartabel).
  - Menyerahkan seluruh paket data kepada Rachel untuk di-commit ke repository.
- **Hasil / bukti:** Kartu K10.
  - Berkas data, skrip, database, dan kamus data **dikerjakan oleh saya lalu di-commit melalui akun Rachel**: commit `837d6b4` "chore: inisialisasi struktur proyek, data bersih, dan README" (3 Des, 11.56 WIB).
  - Commit dari akun saya: `0efaaf2` (unggah `Kamus_Data_Kelompok5.docx`, 3 Des, 17.09 WIB).
- **Kendala:** Berkas data di-commit melalui akun Rachel sehingga belum tercatat atas nama saya di GitHub; mulai sekarang semua pekerjaan saya commit dari akun sendiri.
- **Rencana besok:** Mengerjakan kartu K11 (tenggat 5 Des): mengeluarkan data raw ber-id asli dari repository karena 30 dari 40 pseudonim dapat dicocokkan ulang dengan data raw, lalu memastikan data raw dapat dibangkitkan ulang lewat skrip.
- **Durasi:** 4 jam

### Jumat, 4 Desember 2026
- **Dikerjakan:** Mengerjakan kartu K11: menghapus `data/raw/riwayat_pinjam.csv` (berisi id mahasiswa asli M01–M40) dari repository, menambahkannya ke `.gitignore`, dan memperbarui keterangan di `README.md`.
- **Hasil / bukti:** Kartu K11; commit "data: hapus riwayat pinjam mentah ber-id asli (K11)", "data: abaikan data mentah ber-id asli di gitignore (K11)", "docs: catat data mentah tidak di-commit (K11)".
- **Kendala:** Berkas mentah sebelumnya dapat dicocokkan baris per baris dengan berkas pseudonim sehingga 30 dari 40 pseudonim dapat dibuka. Berkas masih ada di riwayat commit lama; karena datanya sintetis, riwayat tidak ditulis ulang, cukup didokumentasikan.
- **Rencana besok:** Membantu QA memeriksa privasi data dan menyiapkan bahan Bab 3 laporan (data dan metode).
- **Durasi:** 1 jam

### Sabtu, 5 Desember 2026
- **Dikerjakan:** Tidak ada pekerjaan proyek; menunggu Model Engineer menyelesaikan skema validasi.
- **Durasi:** 0 jam

### Minggu, 6 Desember 2026
- **Dikerjakan:** Tidak ada pekerjaan proyek.
- **Durasi:** 0 jam

### Senin, 7 Desember 2026
- **Dikerjakan:** Mengikuti pertemuan CP2 di kelas; menerima arahan dosen tentang papan Trello per peran dan penjelasan intisari tiap peran.
- **Hasil / bukti:** `docs/logbook/notulen.md`
- **Kendala:** Tidak ada.
- **Rencana besok:** Memeriksa kartu Data Engineer di Trello.
- **Durasi:** 2 jam

### Selasa, 8 Desember 2026
- **Dikerjakan:** Tidak ada pekerjaan proyek; tugas data sudah selesai, menunggu tahap laporan.
- **Durasi:** 0 jam

### Rabu, 9 Desember 2026
- **Dikerjakan:** Tidak ada pekerjaan proyek.
- **Durasi:** 0 jam

### Kamis, 10 Desember 2026
- **Dikerjakan:** Tidak ada pekerjaan proyek.
- **Durasi:** 0 jam

### Jumat, 11 Desember 2026
- **Dikerjakan:** Tidak ada pekerjaan proyek; Bab 3 bagian data belum dikerjakan.
- **Kendala:** Tenggat Bab 3 bagian data terlewat.
- **Durasi:** 0 jam

### Sabtu, 12 Desember 2026
- **Dikerjakan:** Menjalankan sesi uji coba aplikasi dengan 2 dari 5 peserta: membacakan tugas uji, mendampingi peserta mencoba aplikasi, lalu meminta peserta mengisi Google Form uji coba pengguna.
- **Hasil / bukti:** Jawaban peserta masuk ke rekap `docs/hasil_uji_pengguna.md` (commit `1df2272`, disusun QA & Ethics Officer) dan dokumentasi foto pada Bab 5.
- **Kendala:** Tidak ada.
- **Rencana besok:** Menyusun Bab 3 Metodologi bagian Data.
- **Durasi:** 1 jam

### Minggu, 13 Desember 2026
- **Dikerjakan:**
  - Menyusun Bab 3 Metodologi bagian Data: sumber dan jenis data, struktur lima tabel basis data, praproses (pembuangan duplikat 320 menjadi 295 transaksi, pengayaan deskripsi dari rata-rata 9,1 menjadi 39,2 kata), pseudonimisasi HMAC-SHA256, perbaikan K11, delapan pemeriksaan kualitas data, dan statistik data.
  - Memperbaiki Bab 3 bagian Data berdasarkan masukan Model Engineer: rujukan pembagian data diganti menjadi subbab 3.5.1 dan Tabel 3.3 dilengkapi daftar ID 7 buku yang tidak pernah dipinjam.
  - Menyiapkan penjelasan bagian data untuk presentasi akhir (slide 3).
- **Hasil / bukti:** Commit `817a594` (Bab 3 Metodologi bagian Data) dan `18e3e92` (perbaikan); kartu Trello "Laporan Bab 3 Metodologi bagian data".
- **Kendala:** Bab 3 diselesaikan melewati tenggat 11 Desember.
- **Rencana besok:** Presentasi akhir; menjelaskan data dan pseudonimisasi.
- **Durasi:** 3 jam
