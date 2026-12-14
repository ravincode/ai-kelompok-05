# Logbook — Rachel Vindelito Ramadhan (Model Engineer)

### Senin, 30 November 2026
- **Dikerjakan:** Mengikuti kick-off kelompok dan pembagian peran; mendapat peran Model Engineer (baseline populer, TF-IDF, varian representasi teks, evaluasi leave-one-out, re-ranking keberagaman, dan cold start).
- **Hasil / bukti:** Foto diskusi pembagian peran ![Kick-off 30 Nov](kickoff_30nov.jpg); pembagian peran di `README.md` dan `docs/01_project_charter.md`.
- **Kendala:** Tidak ada.
- **Rencana besok:** Mempelajari Panduan Proyek Kelompok 5, Modul 6, dan Modul 7 sambil menunggu paket data dari Data Engineer.
- **Durasi:** 1 jam

### Selasa, 1 Desember 2026
- **Dikerjakan:** Mempelajari spesifikasi teknis Kelompok 5 (metrik HitRate@5, Precision@5 topik, keberagaman, coverage), pola serialisasi model `joblib` pada Modul 6, serta prinsip evaluasi bebas data leakage pada Modul 7.
- **Hasil / bukti:** Catatan rencana eksperimen lokal untuk baseline dan varian TF-IDF.
- **Kendala:** Belum bisa menjalankan eksperimen karena paket data bersih masih disiapkan Data Engineer.
- **Rencana besok:** Mengikuti CP1 daring dan membuat repository GitHub `ai-kelompok-05`.
- **Durasi:** 1 jam

### Rabu, 2 Desember 2026
- **Dikerjakan:**
  - Mengikuti CP1 daring bersama kelompok untuk penyelarasan arsitektur katalog → TF-IDF → profil → ranking → API.
  - Membuat repository `ai-kelompok-05` di GitHub dan menyiapkan akses kolaborator untuk anggota tim.
- **Hasil / bukti:** Kartu K03; repository https://github.com/ravincode/ai-kelompok-05.
- **Kendala:** Paket data final baru selesai keesokan harinya sehingga struktur awal repo baru di-push pada 3 Desember.
- **Rencana besok:** Mengaudit data dari Data Engineer, merapikan struktur repository, dan membangun baseline serta varian model rekomendasi.
- **Durasi:** 1,5 jam

### Kamis, 3 Desember 2026
- **Dikerjakan:**
  - Mengaudit paket data dari Ishawal (memverifikasi 120 buku, 40 mahasiswa pseudonim `MHS-XXXXXXXX`, 295 transaksi, delimiter `|` pada `topik_favorit`, dan integritas relasi) lalu menata struktur folder proyek, `.gitignore`, `requirements.txt`, dan `README.md`.
  - Membangun modul `src/recommender.py` (baseline populer, TF-IDF standar, varian teks diperkaya 2× judul + n-gram `(1,2)` + `sublinear_tf`, recency weighting, hybrid ringan, re-ranking maks. 3 buku/topik, cold start, buku serupa, pencarian katalog, serta serialisasi `joblib`).
  - Menjalankan evaluasi leave-one-out (`src/evaluate.py`), analisis kesalahan (`src/error_analysis.py`), dan validasi skenario model (`src/test_model.py`) dari artefak `models/recommender_model.joblib`.
- **Hasil / bukti:** Kartu K03, K12, K13, K14, K15, K17; commit `837d6b4` (*catatan: berkas data, skrip, database, dan kamus data di commit ini adalah hasil kerja Ishawal yang diunggah melalui akun saya*), commit `53e25d8`, dan Pull Request #1 (`6d3db4e`); berkas `src/recommender.py`, `src/evaluate.py`, `src/error_analysis.py`, `src/test_model.py`, `models/recommender_model.joblib`, `results/hasil_evaluasi.csv`, `results/hasil_evaluasi.md`, `results/analisis_kesalahan.md`.
- **Kendala:** Pemilihan model terbaik pada evaluasi awal masih langsung melihat skor data uji (belum memakai split validasi terpisah); dicatat sebagai perbaikan pada kartu K16.
- **Rencana besok:** Meninjau dokumen desain, Kanban, dan panduan kontribusi dari PM setelah `git pull`.
- **Durasi:** 5 jam

### Jumat, 4 Desember 2026
- **Dikerjakan:** Belum ada kemajuan kode pada hari ini; memantau perkembangan commit K11 dari Data Engineer dan pembaruan dokumen tim di repository.
- **Hasil / bukti:** —
- **Kendala:** Berbagi waktu dengan jadwal perkuliahan dan tugas mata kuliah lain.
- **Rencana besok:** Melakukan `git pull` terbaru, membuat logbook harian di repo, serta mengerjakan split validasi (K16) dan menyiapkan luaran L4 (K18).
- **Durasi:** 0 jam

### Sabtu, 5 Desember 2026
- **Dikerjakan:**
  - Melakukan `git pull` terbaru dan meninjau `docs/01_project_charter.md`, `docs/02_dokumen_desain.md`, `docs/03_kanban.md`, serta `CONTRIBUTING.md`; memastikan penghapusan `data/raw/riwayat_pinjam.csv` (K11) tidak berdampak pada kode di `src/`.
  - Menyelesaikan kartu **K16**: memperbarui `src/evaluate.py` dengan skema evaluasi 3-split (Latih–Validasi–Uji) bebas *data leakage* untuk memilih model terbaik secara objektif pada tahap validasi (`E0–E6`) lalu menguji sekali di akhir.
  - Menyelesaikan kartu **K38**: menyeragamkan perhitungan `Baseline Populer` memakai fungsi deterministik `hitung_popularitas()` (`jumlah_pinjam` menurun, `id_buku` menaik) agar angka coverage konsisten di seluruh tabel hasil.
  - Memverifikasi bahwa model pemenang dari tahap validasi tetap sama (`E5`: `2× judul + deskripsi_diperkaya`, `ngram (1,2)`, `sublinear_tf`, maks. 3/topik) sehingga `models/recommender_model.joblib` tetap utuh tanpa *breaking change*, serta menjalankan ulang `src/evaluate.py`, `src/error_analysis.py`, dan `src/test_model.py` (semuanya lulus, exit code 0).
  - Menambahkan logbook harian pribadi `docs/logbook/logbook_rachel.md`.
- **Hasil / bukti:** Kartu K16, K38; berkas `src/evaluate.py`, `results/hasil_evaluasi.csv`, `results/hasil_evaluasi.md`, dan `docs/logbook/logbook_rachel.md` (siap PR ke `main`).
- **Kendala:** Tidak ada.
- **Rencana besok:** Menyelesaikan luaran **L4 Progres 1 (K18)** di repository sebelum 23.59 WIB, memantau review Pull Request, serta menyiapkan poin presentasi **CP2 (K19)** dan handoff parameter `?personal=0` ke App Engineer.
- **Durasi:** 2,5 jam


### Minggu, 6 Desember 2026
- **Dikerjakan:**
  - Memantau hasil review PM terhadap luaran **L4 Progres 1 (K18)** pada `results/hasil_evaluasi.md` serta pembaruan status kartu **K16, K18, dan K38** menjadi `Done` di `docs/03_kanban.md`.
  - Menerima catatan perbaikan kartu **K42** dari PM mengenai penyeragaman nama model (`"Varian 3a"` → `"E5"`) di `src/error_analysis.py` dan `results/analisis_kesalahan.md`, serta mencatat pembaruan pembagian bab laporan akhir sesuai Modul 10 (**K31** Bab 3 bersama Ishawal dan **K32** Bab 4).
- **Hasil / bukti:** Kartu K18 (Done di `docs/03_kanban.md`); catatan tindak lanjut K42.
- **Kendala:** Belum sempat mengerjakan perbaikan K42 hari ini.
- **Rencana besok:** Mengikuti pertemuan progres CP2 dan mengerjakan perbaikan K42.
- **Durasi:** 0,5 jam

### Senin, 7 Desember 2026
- **Dikerjakan:** Tidak ada kemajuan pengerjaan proyek pada hari ini; tidak masuk kelas dan tidak mengikuti pertemuan CP2.
- **Hasil / bukti:** —
- **Kendala:** Izin tidak masuk kelas karena sakit.
- **Rencana besok:** Istirahat pemulihan dan meninjau notulen hasil CP2 bila kondisi sudah membaik.
- **Durasi:** 0 jam

### Selasa, 8 Desember 2026
- **Dikerjakan:** Tidak ada aktivitas kode atau commit pada hari ini; masih dalam masa pemulihan dan berbagi waktu dengan jadwal perkuliahan lain sambil memantau notulen CP2 (`docs/logbook/notulen.md`) serta pembaruan papan Trello di grup kelompok.
- **Hasil / bukti:** —
- **Kendala:** Masih pemulihan pasca-sakit dan jadwal perkuliahan lain sehingga pengerjaan K42 tertunda ke hari berikutnya.
- **Rencana besok:** Menyelesaikan kartu K42, mengecek integrasi model dengan aplikasi Flask dari App Engineer, serta melengkapi logbook harian.
- **Durasi:** 0 jam

### Rabu, 9 Desember 2026
- **Dikerjakan:**
  - Menyelesaikan kartu **K42**: menyeragamkan istilah `"Varian 3a"` → `"E5"` dan `"leave-one-out"` → `"uji final (profil latih + validasi, buku terakhir sebagai uji)"` pada `src/error_analysis.py`, membangkitkan ulang `results/analisis_kesalahan.md` secara otomatis, serta memverifikasi `src/test_model.py` lulus (`exit code 0`).
  - Melakukan pemindaian menyeluruh dan pembersihan lanjutan K42 pada sisa istilah lama di docstring `src/recommender.py` dan `src/evaluate.py`, membangkitkan ulang `models/recommender_model.joblib`, memverifikasi angka `results/` tetap identik, serta melampirkan bukti kedua commit K42 (`1d3049b` dan `295159b`) ke kartu Trello.
  - Melakukan pemeriksaan progres proyek menyeluruh dan mengecek integrasi aplikasi Flask milik App Engineer (`src/app.py`, `templates/index.html`, `static/script.js`) terhadap artefak `models/recommender_model.joblib` (`load_recommender()`, `?personal=0`, *cold start*, dan log SQLite) — seluruhnya aman dan konsisten.
  - Melengkapi entri logbook harian pribadi (`docs/logbook/logbook_rachel.md`) untuk tanggal 6–9 Desember 2026.
- **Hasil / bukti:** Kartu K42; commit `1d3049b`, `f041014`, dan `295159b`; berkas `src/error_analysis.py`, `src/recommender.py`, `src/evaluate.py`, `models/recommender_model.joblib`, `results/analisis_kesalahan.md`, dan `docs/logbook/logbook_rachel.md`; lampiran bukti commit di kartu Trello.
- **Kendala:** Tidak ada.
- **Rencana besok:** Mengikuti koordinasi demo internal CP3 (10 Des) sambil *standby* dukungan teknis integrasi Flask & QA, serta menyiapkan bahan laporan akhir **Bab 3 Metodologi (K31, bersama Ishawal)** dan **Bab 4 Hasil dan Pembahasan (K32)**.
- **Durasi:** 2,5 jam

### Kamis, 10 Desember 2026
- **Dikerjakan:**
  - Melakukan koordinasi dukungan teknis Model Engineer menjelang demo internal (**CP3**).
  - Memverifikasi kesiapan integrasi artefak `models/recommender_model.joblib` dengan aplikasi Flask (`src/app.py`) milik App Engineer serta mendukung validasi skenario QA & Ethics Officer (*cold start*, mode non-personal `?personal=0`, serta konsistensi angka metrik model `E5` untuk analisis *filter bubble* dan *model card*).
- **Hasil / bukti:** Integrasi model `E5` pada aplikasi Flask dan skenario uji QA/Ethics berjalan konsisten tanpa perubahan pada artefak `models/recommender_model.joblib`.
- **Kendala:** Tidak ada.
- **Rencana besok:** Menyusun draf laporan akhir **Bab 3 Metodologi (bagian Model)** (K31) dan **Bab 4 Hasil dan Pembahasan** (K32).
- **Durasi:** 1,5 jam

### Jumat, 11 Desember 2026
- **Dikerjakan:**
  - Menyusun draf **Laporan Bab 3 (Metodologi bagian Model)** dan **Bab 4 (Hasil dan Pembahasan)** dalam format standar monokrom hitam-putih pada berkas lokal `docs/laporan_bab3_model_bab4_rachel.docx`.
  - Memastikan seluruh tabel evaluasi 3-split (Latih–Validasi–Uji), perbandingan `E0–E6`, hasil uji final model `E5`, dan analisis kesalahan disusun langsung dari sumber tunggal `results/hasil_evaluasi.md` dan `results/analisis_kesalahan.md`.
- **Hasil / bukti:** Kartu K31, K32 (draf lokal `docs/laporan_bab3_model_bab4_rachel.docx`, belum di-commit ke repository).
- **Kendala:** Menunggu penomoran akhir subbab dan tabel dari Bab 3 bagian Data milik Ishawal agar nomor subbab dan tabel menyambung rapi.
- **Rencana besok:** Menyelaraskan penomoran subbab dan tabel Bab 3 bagian Model dengan bagian Data Engineer serta mengecek ulang konsistensi angka laporan akhir (L6).
- **Durasi:** 3 jam

### Sabtu, 12 Desember 2026
- **Dikerjakan:**
  - Menyelaraskan struktur dan penomoran draf laporan Bab 3 bagian Model (`3.2`–`3.5`) serta penomoran tabel (dimulai dari `Tabel 3.4` dan seterusnya) agar menyambung langsung dari Bab 3 bagian `3.1 Data` (`Tabel 3.3 Statistik data`) milik Data Engineer (Ishawal).
  - Memverifikasi ulang konsistensi istilah (`E5`, skema 3-split Latih–Validasi–Uji, uji final) dan seluruh angka metrik pada draf laporan sebelum diekspor ke PDF untuk luaran **L6**.
- **Hasil / bukti:** Kartu K31, K32 (revisi final draf lokal siap ekspor PDF untuk penggabungan laporan akhir L6).
- **Kendala:** Pengunggahan PDF akhir ke repository dijadwalkan bersama kompilasi laporan tim keesokan harinya.
- **Rencana besok:** Mengunggah `docs/laporan_bab3_model_bab4_rachel.pdf` ke repository, memperdalam pemahaman teknis model `E5`, serta melakukan persiapan gladi presentasi akhir dan bank jawaban checkpoint (K36).
- **Durasi:** 2 jam

### Minggu, 13 Desember 2026
- **Dikerjakan:**
  - Mengekspor dan mengunggah laporan final Bab 3 bagian Model dan Bab 4 (`docs/laporan_bab3_model_bab4_rachel.pdf`) ke repository untuk dikompilasi ke `docs/Laporan Teknis Kelompok 5.pdf` (L6).
  - Mendalami kembali alur teknis model `E5` (TF-IDF `2× judul + deskripsi_diperkaya`, `n-gram (1,2)`, `sublinear_tf`, Cosine Similarity, *re-ranking* maks. 3 buku/topik, skema evaluasi 3-split Latih–Validasi–Uji, metrik `HitRate@5 = 0,225`, keberagaman `2,33`, *coverage* `75,0%`, analisis kesalahan, dan *cold start*).
  - Mempersiapkan **gladi presentasi** bagian Model Engineer (~2 menit) serta melatih jawaban untuk 4 pertanyaan wajib *checkpoint* dan tanya jawab dosen menjelang presentasi akhir Senin, 14 Desember 2026.
  - Memperbarui logbook harian pribadi (`docs/logbook/logbook_rachel.md`) sampai 13 Desember 2026.
- **Hasil / bukti:** Kartu K31, K32, K36; commit `99941ec` (`docs: tambah laporan Bab 3 bagian model dan Bab 4 (Rachel)`); berkas `docs/laporan_bab3_model_bab4_rachel.pdf` dan `docs/logbook/logbook_rachel.md`.
- **Kendala:** Tidak ada.
- **Rencana besok:** Mengikuti presentasi akhir tatap muka (10 menit + 5 menit tanya jawab) serta menyelesaikan refleksi individu dan *peer assessment* (L7 / K37).
- **Durasi:** 2,5 jam


### Senin, 14 Desember 2026
- **Dikerjakan:**
  - **Presentasi Akhir & Tanya Jawab :** Melaksanakan presentasi akhir Kelompok 5 sebagai Model Engineer dengan memaparkan Slide 4 (cara kerja model *Content-Based Filtering* TF-IDF `E5` dan skema evaluasi 3-split Latih–Validasi–Uji) serta Slide 5 (hasil uji final 40 mahasiswa), dilanjutkan sesi tanya jawab bersama dosen pengampu.
  - **Tindak Lanjut Revisi Dosen (pasca-presentasi):** Menindaklanjuti arahan dosen untuk menguji skalabilitas model pada **400 mahasiswa** (2.967 transaksi bersih ber-pseudonim `HMAC-SHA256`, katalog tetap 120 buku) melalui `src/siapkan_data_400.py`, mengevaluasi ulang model final `E5` dengan skema 3-split yang sama melalui `src/evaluasi_400.py` (memverifikasi matriks TF-IDF 100% identik dengan `models/recommender_model.joblib`), serta menyusun laporan perbandingan dan grafik monokrom 40 vs 400 mahasiswa melalui `src/bandingkan_40_vs_400.py`.
  - Memperbarui dokumentasi reproduksi eksperimen 400 mahasiswa pada `README.md` dan melengkapi entri logbook harian `docs/logbook/logbook_rachel.md`.
- **Hasil / bukti:**
  - Hasil eksperimen 400 mahasiswa (`results/eksperimen_400/perbandingan_40_vs_400.md`): **`E5` tetap menang secara objektif** pada tahap validasi 400 mahasiswa; pada Uji Final menghasilkan `HitRate@5 = 0,1350` (54/400, > 3× baseline `E0` `0,0425`, margin galat 95% CI menyempit ke `±0,034`), `Precision@5 = 0,8540`, `Keberagaman = 2,28` topik (`0,0%` *filter bubble* vs `84,2%` pada `E1`), `Coverage = 100,0%` (120/120 buku), paparan buku populer `21,9%`, dan latensi inferensi `0,667 ms/mhs`.
  - Berkas baru yang ditambahkan: `src/siapkan_data_400.py`, `src/evaluasi_400.py`, `src/bandingkan_40_vs_400.py`, `data/eksperimen_400/`, dan `results/eksperimen_400/`; pembaruan `README.md` dan `docs/logbook/logbook_rachel.md` (siap di-commit ke repository).
- **Kendala:** Tidak ada.
- **Rencana besok:** Menyelesaikan pengisian refleksi individu dan *peer assessment* (L7 / K37) serta memastikan seluruh bukti revisi 400 mahasiswa ter-push rapi ke repository.
- **Durasi:** 3 jam
