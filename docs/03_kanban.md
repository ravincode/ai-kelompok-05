# Papan Kanban — Kelompok 5

Papan aktif: **GitHub Projects** repository `ai-kelompok-05` (tab *Projects* → *Kanban Kelompok 5*).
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

**Label:** `data`, `model`, `app`, `qa-etika`, `dokumen`, `luaran` (luaran resmi L1–L7), `bug`.

## Daftar kartu

| ID | Kartu | PIC | Tenggat | Label | Status per 3 Des |
|---|---|---|---|---|---|
| K01 | Simulasi wawancara pustakawan dan mahasiswa; daftar kebutuhan K1–K9 | Apriliano | 30 Nov | dokumen | Done |
| K02 | Project Charter (L1) — `docs/01_project_charter.md` | Apriliano | 1 Des | luaran | Done |
| K03 | Membuat repository `ai-kelompok-05` dan struktur folder | Rachel | 2 Des | dokumen | Done |
| K04 | Dokumen desain dan rencana eksperimen (L2) — `docs/02_dokumen_desain.md` | Apriliano | 3 Des | luaran | Review |
| K05 | Papan Kanban dan logbook (L3) | Apriliano | 3 Des | luaran | Review |
| K06 | Panduan kontribusi Git — `CONTRIBUTING.md` | Apriliano | 3 Des | dokumen | Review |
| K07 | Menjalankan kode awal dan eksplorasi data | Ishawal | 4 Des | data | Done |
| K08 | Pengayaan deskripsi buku | Ishawal | 5 Des | data | Done |
| K09 | Pseudonimisasi `id_mhs` (HMAC-SHA256 + salt) | Ishawal | 5 Des | data | Done |
| K10 | Kamus data dan database SQLite | Ishawal | 5 Des | data | Done |
| K11 | Keluarkan `data/raw/` ber-id asli dari repository; dibangkitkan ulang lewat skrip | Ishawal | 5 Des | data, qa-etika | To Do |
| K12 | Baseline populer dan TF-IDF standar | Rachel | 6 Des | model | Done |
| K13 | Varian representasi teks (2× judul, ngram 1-2, deskripsi diperkaya) | Rachel | 7 Des | model | Done |
| K14 | Varian recency dan hybrid popularitas | Rachel | 7 Des | model | Done |
| K15 | Re-ranking keberagaman dan cold start | Rachel | 8 Des | model | Done |
| K16 | Tambah split validasi; pilih model di validasi, uji sekali di akhir | Rachel | 6 Des | model | To Do |
| K17 | Analisis mahasiswa tanpa hit dan buku tak pernah direkomendasikan | Rachel | 8 Des | model | Done |
| K18 | Progres 1 (L4): tabel populer vs TF-IDF + 4 metrik | Rachel | 6 Des | luaran | To Do |
| K19 | Slide presentasi progres CP2 (5 menit) | Apriliano | 7 Des | dokumen | To Do |
| K20 | Flask `GET /rekomendasi/<id_mhs>` dengan alasan dan opsi `?personal=0` | Aziz | 9 Des | app | To Do |
| K21 | Flask `GET /buku/<id_buku>/mirip` dan `GET /cari` | Aziz | 9 Des | app | To Do |
| K22 | Log SQLite `log_rekomendasi` tanpa judul buku yang dipinjam | Aziz | 9 Des | app | To Do |
| K23 | Antarmuka pencarian sederhana (HTML) | Aziz | 9 Des | app | To Do |
| K24 | Penanganan error: 404 untuk id tak dikenal, pesan jelas | Aziz | 9 Des | app | To Do |
| K25 | Otomasi 6 skenario uji (`pytest`) | Aqsha | 10 Des | qa-etika | To Do |
| K26 | Analisis filter bubble dan bias popularitas | Aqsha | 10 Des | qa-etika | To Do |
| K27 | Draft model card — `docs/model_card.md` | Aqsha | 10 Des | qa-etika | To Do |
| K28 | Progres 2 (L5) dan demo internal CP3 | Aqsha | 10 Des | luaran | To Do |
| K29 | Uji coba oleh 5 pengguna + formulir umpan balik | Aqsha | 11 Des | qa-etika | To Do |
| K30 | Laporan teknis Bab 1–2 (pendahuluan, landasan teori) | Apriliano | 11 Des | dokumen | To Do |
| K31 | Laporan teknis Bab 3 (data dan metode) | Ishawal, Rachel | 11 Des | dokumen | To Do |
| K32 | Laporan teknis Bab 4–5 (hasil, pembahasan, kesimpulan) | Rachel, Aqsha | 11 Des | dokumen | To Do |
| K33 | Slide presentasi akhir | Apriliano | 12 Des | luaran | To Do |
| K34 | Video demo aplikasi | Aziz | 12 Des | luaran | To Do |
| K35 | README final (cara instalasi, menjalankan, hasil) + tag `v1.0` | Apriliano | 12 Des | luaran | To Do |
| K36 | Gladi presentasi dengan stopwatch; bank jawaban pertanyaan checkpoint | Semua | 13 Des | dokumen | To Do |
| K37 | Refleksi individu dan peer assessment (L7) | Semua | 14 Des | luaran | To Do |

## Ringkasan beban kerja

| Anggota | Jumlah kartu |
|---|---|
| Apriliano Akhmad (PM) | 9 + K36, K37 |
| Ishawal Zulkaedah Putri (Data) | 5 + K31, K36, K37 |
| Rachel Vindelito Ramadhan (Model) | 8 + K31, K32, K36, K37 |
| Aziz Febrian Chairy (App) | 6 + K36, K37 |
| Muhammad Aqsha Putra Rifani (QA & Ethics) | 5 + K32, K36, K37 |
