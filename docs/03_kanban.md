# Papan Kanban — Kelompok 5

> **Per 7 Desember 2026, papan Kanban utama pindah ke Trello** sesuai arahan dosen, dan kartu Trello ditautkan ke commit/pull request repository ini. Berkas ini dan papan GitHub Projects (https://github.com/users/ravincode/projects/2/views/1) disimpan sebagai arsip status sampai 7 Desember.
Kolom papan memakai nama bawaan template GitHub: Backlog, Ready (= To Do), In progress, In review, Done.
Berkas ini adalah salinan daftar kartu untuk L3 dan dokumentasi; status terkini selalu mengacu ke papan.

## Kolom dan aturan

| Kolom | Arti | Batas kartu |
|---|---|---|
| Backlog | Pekerjaan yang sudah teridentifikasi, belum dijadwalkan | — |
| To Do | Dijadwalkan minggu ini, belum dikerjakan | — |
| In Progress | Sedang dikerjakan | Maks. 2 kartu per orang |
| Review | Menunggu review Pull Request oleh anggota lain | — |
| Done | Memenuhi *Definition of Done* | — |

**Definition of Done (berlaku untuk semua kartu)**
1. Hasil kerja ada di repository melalui Pull Request dari akun pemilik kartu.
2. Pull Request sudah direview minimal satu anggota lain dan di-merge ke `main`.
3. Bila menghasilkan angka atau tabel, tabel dibangkitkan oleh skrip dan tersimpan di `results/`.
4. Logbook harian pemilik kartu mencatat pekerjaan tersebut.

**Struktur laporan teknis mengikuti Modul 10:** Abstrak, Bab 1 Pendahuluan, Bab 2 Tinjauan Pustaka, Bab 3 Metodologi, Bab 4 Hasil dan Pembahasan, Bab 5 Etika dan Privasi, Bab 6 Kesimpulan dan Saran.

**Label:** `data`, `model`, `app`, `qa-etika`, `dokumen`, `luaran` (luaran resmi L1–L7), `bug`.

## Daftar kartu

| ID | Kartu | PIC | Tenggat | Label | Status per 6 Des |
|---|---|---|---|---|---|
| K01 | Simulasi wawancara pustakawan dan mahasiswa; daftar kebutuhan K1–K9 | Apriliano | 30 Nov | dokumen | Done |
| K02 | Project Charter (L1) — `docs/01_project_charter.md` | Apriliano | 1 Des | luaran | Done |
| K03 | Membuat repository `ai-kelompok-05` dan struktur folder | Rachel | 2 Des | dokumen | Done |
| K04 | Dokumen desain dan rencana eksperimen (L2) — `docs/02_dokumen_desain.md` | Apriliano | 3 Des | luaran | Done |
| K05 | Papan Kanban dan logbook (L3) | Apriliano | 3 Des | luaran | Done |
| K06 | Panduan kontribusi Git — `CONTRIBUTING.md` | Apriliano | 3 Des | dokumen | Done |
| K07 | Menjalankan kode awal dan eksplorasi data | Ishawal | 4 Des | data | Done |
| K08 | Pengayaan deskripsi buku | Ishawal | 5 Des | data | Done |
| K09 | Pseudonimisasi `id_mhs` (HMAC-SHA256 + salt) | Ishawal | 5 Des | data | Done |
| K10 | Kamus data dan database SQLite | Ishawal | 5 Des | data | Done |
| K11 | Keluarkan `data/raw/` ber-id asli dari repository; dibangkitkan ulang lewat skrip | Ishawal | 5 Des | data, qa-etika | Done |
| K12 | Baseline populer dan TF-IDF standar | Rachel | 6 Des | model | Done |
| K13 | Varian representasi teks (2× judul, ngram 1-2, deskripsi diperkaya) | Rachel | 7 Des | model | Done |
| K14 | Varian recency dan hybrid popularitas | Rachel | 7 Des | model | Done |
| K15 | Re-ranking keberagaman dan cold start | Rachel | 8 Des | model | Done |
| K16 | Tambah split validasi; pilih model di validasi, uji sekali di akhir | Rachel | 6 Des | model | Done |
| K17 | Analisis mahasiswa tanpa hit dan buku tak pernah direkomendasikan | Rachel | 8 Des | model | Done |
| K18 | Progres 1 (L4): tabel populer vs TF-IDF + 4 metrik | Rachel | 6 Des | luaran | Done |
| K19 | Slide presentasi progres CP2 (5 menit) | Apriliano | 7 Des | dokumen | Done |
| K20 | Flask `GET /rekomendasi/<id_mhs>` dengan alasan dan opsi `?personal=0` | Aziz | 9 Des | app | Ready |
| K21 | Flask `GET /buku/<id_buku>/mirip` dan `GET /cari` | Aziz | 9 Des | app | Ready |
| K22 | Log SQLite `log_rekomendasi` tanpa judul buku yang dipinjam | Aziz | 9 Des | app | Ready |
| K23 | Antarmuka pencarian sederhana (HTML) | Aziz | 9 Des | app | Ready |
| K24 | Penanganan error: 404 untuk id tak dikenal, pesan jelas | Aziz | 9 Des | app | Ready |
| K25 | Otomasi 6 skenario uji (`pytest`) | Aqsha | 10 Des | qa-etika | Backlog |
| K26 | Analisis filter bubble dan bias popularitas | Aqsha | 10 Des | qa-etika | Backlog |
| K27 | Draft model card — `docs/model_card.md` | Aqsha | 10 Des | qa-etika | Backlog |
| K28 | Progres 2 (L5) dan demo internal CP3 | Aqsha | 10 Des | luaran | Backlog |
| K29 | Uji coba oleh 5 pengguna + formulir umpan balik | Aqsha | 11 Des | qa-etika | Backlog |
| K30 | Laporan teknis Bab 1 Pendahuluan dan Bab 2 Tinjauan Pustaka (3–5 penelitian terkait 5 tahun terakhir, APA 7th) | Apriliano | 11 Des | dokumen | Backlog |
| K31 | Laporan teknis Bab 3 Metodologi (data, praproses, arsitektur, model, skema validasi, metrik) | Ishawal, Rachel | 11 Des | dokumen | Backlog |
| K32 | Laporan teknis Bab 4 Hasil dan Pembahasan (tabel hasil, perbandingan baseline, perbaikan, analisis kesalahan) | Rachel | 11 Des | dokumen | Backlog |
| K33 | Slide presentasi akhir | Apriliano | 12 Des | luaran | Backlog |
| K34 | Video demo aplikasi | Aziz | 12 Des | luaran | Backlog |
| K35 | README final (cara instalasi, menjalankan, hasil) + tag `v1.0` | Apriliano | 12 Des | luaran | Backlog |
| K36 | Gladi presentasi dengan stopwatch; bank jawaban pertanyaan checkpoint | Semua | 13 Des | dokumen | Backlog |
| K37 | Refleksi individu dan peer assessment (L7) | Semua | 14 Des | luaran | Backlog |
| K38 | Samakan angka coverage baseline di `results/hasil_evaluasi.md` | Rachel | 6 Des | model | Done |
| K39 | Kunci versi library di `requirements.txt` | Aziz | 9 Des | app | Ready |
| K40 | Laporan teknis Bab 5 Etika dan Privasi (audit bias, pelindungan data, dampak, model card) | Aqsha | 11 Des | dokumen, qa-etika | Backlog |
| K41 | Laporan teknis Bab 6 Kesimpulan dan Saran + Abstrak (ditulis terakhir) | Apriliano | 11 Des | dokumen | Backlog |
| K42 | Seragamkan nama model (Varian 3a → E5) di `src/error_analysis.py` dan `results/analisis_kesalahan.md` | Rachel | 7 Des | model | Ready |

## Ringkasan beban kerja

| Anggota | Kartu |
|---|---|
| Apriliano Akhmad (PM) | K01, K02, K04, K05, K06, K19, K30, K33, K35, K41 + K36, K37 |
| Ishawal Zulkaedah Putri (Data) | K07, K08, K09, K10, K11, K31 + K36, K37 |
| Rachel Vindelito Ramadhan (Model) | K03, K12–K18, K31, K32, K38, K42 + K36, K37 |
| Aziz Febrian Chairy (App) | K20–K24, K34, K39 + K36, K37 |
| Muhammad Aqsha Putra Rifani (QA & Ethics) | K25–K29, K40 + K36, K37 |
