# Dokumen Desain dan Rencana Eksperimen

**Sistem Rekomendasi Buku Perpustakaan Informatika · Kelompok 5**
Disusun oleh: Apriliano Akhmad (Ketua / PM) · Versi 1.0 · 3 Desember 2026
Acuan: Panduan Proyek Kelompok 5, Modul 5 (TF-IDF & cosine similarity), Modul 6, 7, 9, 10

---

## 1. Ringkasan

Sistem menerima `id_mhs` dan mengembalikan 5 buku yang belum pernah dipinjam mahasiswa tersebut, masing-masing dengan alasan singkat ("Karena Anda meminjam …"). Rekomendasi dihitung dengan **content-based filtering**: setiap buku direpresentasikan sebagai vektor TF-IDF dari judul dan deskripsinya. Profil mahasiswa adalah rata-rata berbobot vektor buku dalam riwayatnya. Buku diurutkan berdasarkan cosine similarity terhadap profil, lalu di-*re-rank* agar maksimal 3 buku berasal dari topik yang sama.

## 2. Arsitektur Sistem

```mermaid
flowchart LR
    A[kode_awal_k5.py<br/>data sintetis seed 5] --> B[scripts/siapkan_data.py]
    B -->|pengayaan deskripsi| C[(katalog_buku_diperkaya.csv)]
    B -->|HMAC-SHA256 + salt| D[(riwayat_pinjam_pseudonim.csv)]
    B --> E[(database/perpustakaan.db)]
    C --> F[TF-IDF vectorizer<br/>2x judul + deskripsi, ngram 1-2]
    F --> G[Matriks buku 120 x V]
    D --> H[Profil mahasiswa<br/>rata-rata vektor riwayat]
    G --> H
    H --> I[Cosine similarity<br/>terhadap semua buku]
    I --> J[Re-ranking<br/>maks 3 buku / topik]
    J --> K[Top-5 + alasan]
    D -. riwayat kosong / personalisasi off .-> L[Cold start:<br/>populer, 1 buku / topik]
    L --> K
    K --> M[Flask API]
    M --> N[(log_rekomendasi<br/>SQLite)]
    M --> O[Antarmuka pencarian]
```

| Komponen | Berkas | PIC | Status 3 Des |
|---|---|---|---|
| Penyiapan dan validasi data | `scripts/siapkan_data.py` | Data Engineer | Selesai |
| Kamus data | `docs/kamus_data.md`, `database/Kamus_Data_Kelompok5.docx` | Data Engineer | Selesai |
| Model dan layanan rekomendasi | `src/recommender.py` → `models/recommender_model.joblib` | Model Engineer | Selesai |
| Evaluasi leave-one-out | `src/evaluate.py` → `results/hasil_evaluasi.*` | Model Engineer | Selesai, perlu split validasi |
| Analisis kesalahan | `src/error_analysis.py` → `results/analisis_kesalahan.md` | Model Engineer | Selesai |
| Flask API dan antarmuka | `src/app.py`, `templates/` | App Engineer | Belum dimulai (jadwal 9 Des) |
| Skenario uji aplikasi | `tests/` | QA & Ethics | Belum dimulai (jadwal 10–11 Des) |
| Model card | `docs/model_card.md` | QA & Ethics | Belum dimulai (jadwal 10 Des) |

Model dilatih sekali dan disimpan sebagai artefak `.joblib`. Aplikasi Flask hanya memuat artefak tersebut (`load_recommender()`), tidak melatih ulang saat menerima permintaan. Pola ini mengikuti pemisahan pelatihan dan penyajian pada Modul 6.

## 3. Data

| Berkas | Isi | Catatan |
|---|---|---|
| `data/clean/katalog_buku_diperkaya.csv` | 120 buku, 8 topik × 15 | Kolom `deskripsi_asli` dan `deskripsi_diperkaya` |
| `data/clean/riwayat_pinjam_pseudonim.csv` | 295 transaksi, 40 mahasiswa | `id_mhs` berformat `MHS-XXXXXXXX` |
| `data/clean/mahasiswa.csv` | 40 mahasiswa + 2 topik favorit | Topik favorit **hanya** untuk evaluasi, bukan input model |

Rincian kolom ada di `docs/kamus_data.md`.

## 4. Metode

### 4.1 Representasi teks
Teks buku = judul (diulang 2× sebagai pembobotan) + deskripsi diperkaya. Vektorisasi memakai `TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)`.

### 4.2 Profil mahasiswa
Profil adalah rata-rata berbobot vektor TF-IDF buku dalam riwayat latih. Bobot buku ke-i adalah `base^i` yang dinormalisasi; `base = 1,0` berarti semua buku berbobot sama, sedangkan `base > 1` memberi bobot lebih pada peminjaman terbaru.

### 4.3 Skor dan ranking
Skor buku = cosine similarity antara profil dan vektor buku. Buku yang sudah dipinjam diberi skor −1 agar tidak direkomendasikan ulang. Varian hybrid menambahkan popularitas: `skor = (1 − α) · cosine + α · popularitas_ternormalisasi`.

### 4.4 Re-ranking keberagaman
Kandidat diambil berurutan dari skor tertinggi; kandidat dilewati bila topiknya sudah mengisi `max_per_topik` slot. Ini menjamin minimal 2 topik dalam 5 rekomendasi bila `max_per_topik = 3`.

### 4.5 Cold start dan mode non-personal
Bila riwayat kosong atau personalisasi dimatikan, sistem mengembalikan buku terpopuler dengan batas 1 buku per topik, sehingga 5 rekomendasi berasal dari 5 topik berbeda.

### 4.6 Alasan rekomendasi
Untuk setiap buku rekomendasi, sistem mencari buku dalam riwayat yang paling mirip dengannya, lalu menampilkan "Karena Anda meminjam *<judul buku tersebut>*". Alasan ini hanya ditampilkan kepada pemilik akun.

## 5. Skema Evaluasi

### 5.1 Pembagian data
Riwayat setiap mahasiswa diurutkan berdasarkan `urutan`.

| Bagian | Isi | Kegunaan |
|---|---|---|
| Latih | Semua buku kecuali dua terakhir | Membangun profil saat memilih varian |
| **Validasi** | Buku kedua terakhir | Memilih varian dan parameter (bobot judul, n-gram, recency, α, `max_per_topik`) |
| **Uji** | Buku terakhir | Dijalankan **satu kali** setelah konfigurasi dikunci; profil dibangun dari latih + validasi |

Popularitas dihitung hanya dari data latih agar tidak ada kebocoran (data leakage) dari buku uji.

> **Catatan perbaikan.** Hasil di `results/hasil_evaluasi.md` per 3 Desember memilih model terbaik langsung dari skor data uji. Sesuai panduan bagian 10 ("target diukur pada data uji yang dipakai satu kali di akhir"), Model Engineer akan menambahkan split validasi di atas sebelum L4 (6 Des). Tabel lama tetap disimpan sebagai riwayat eksperimen.

### 5.2 Metrik

| Metrik | Definisi | Target minimal / baik / sangat baik |
|---|---|---|
| HitRate@5 | Proporsi mahasiswa yang buku ujinya muncul di 5 rekomendasi | 0,20 / 0,30 / 0,40 |
| Precision@5 (topik) | Rata-rata proporsi rekomendasi yang topiknya termasuk topik favorit | Dipantau, bukan target |
| Keberagaman | Rata-rata jumlah topik berbeda dalam 5 rekomendasi | 1,5 / 2,0 / 2,5 |
| Coverage | Persentase buku katalog yang pernah direkomendasikan ke minimal satu mahasiswa | 30% / 45% / 60% |

Precision@5 topik bernilai 1,000 pada TF-IDF standar karena deskripsi sintetis memuat nama topik. Angka ini justru menandakan filter bubble, bukan sistem yang sempurna. Karena itu Precision@5 dibaca bersama keberagaman.

## 6. Rencana Eksperimen

| Kode | Konfigurasi | Pertanyaan yang dijawab | Rumusan masalah |
|---|---|---|---|
| E0 | Baseline populer | Seberapa jauh rekomendasi non-personal tertinggal? | RM1 |
| E1 | TF-IDF standar: judul + deskripsi asli (kode awal) | Pembanding content-based | RM1 |
| E2 | 2× judul + deskripsi diperkaya, ngram (1,2), sublinear_tf | Apakah representasi teks yang lebih kaya membantu? | RM2 |
| E3 | E2 + recency (base 1,15) | Apakah peminjaman terbaru lebih informatif? | RM2 |
| E4 | E2 + hybrid popularitas (α = 0,05) | Apakah sedikit popularitas menaikkan hit? | RM1, RM3 |
| E5 | E2 + re-ranking maks 3/topik | Berapa harga relevansi untuk keberagaman? | RM3 |
| E6 | E2 + re-ranking maks 2/topik | Titik di mana relevansi turun terlalu jauh | RM3 |

Semua eksperimen memakai seed tetap dan dijalankan oleh satu skrip (`src/evaluate.py`). Tabel hasil dibangkitkan otomatis ke `results/`, tidak diketik manual.

**Kriteria memilih model final** (dinilai pada data validasi): HitRate@5 tertinggi di antara varian yang keberagamannya ≥ 2,0 dan coverage-nya ≥ 45%.

## 7. Desain Aplikasi

### 7.1 Endpoint

| Metode dan path | Masukan | Keluaran | Kode status |
|---|---|---|---|
| `GET /rekomendasi/<id_mhs>` | `?personal=0` untuk mematikan personalisasi | 5 buku: `id_buku`, `judul`, `topik`, `skor`, `alasan` | 200; 404 bila `id_mhs` tidak dikenal |
| `GET /buku/<id_buku>/mirip` | `?k=5` | 5 buku serupa beserta skor | 200; 404 bila buku tidak ada |
| `GET /cari?q=<kata>` | Kata kunci | Hingga 10 buku | 200 |
| `GET /` | — | Antarmuka pencarian sederhana | 200 |

Contoh respons `GET /rekomendasi/MHS-06379389`:

```json
{
  "id_mhs": "MHS-06379389",
  "mode": "personal",
  "rekomendasi": [
    {"id_buku": "B052", "judul": "Pemrograman Web Pengantar Jilid 7",
     "topik": "pemrograman web", "skor": 0.4123,
     "alasan": "Karena Anda meminjam Pemrograman Web Praktis Jilid 2"}
  ]
}
```

### 7.2 Log SQLite

Tabel `log_rekomendasi` sudah disiapkan Data Engineer di `database/perpustakaan.db` (skema sesuai `docs/kamus_data.md`):

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id_log` | INTEGER PK AUTOINCREMENT | Otomatis |
| `waktu` | TEXT, default `datetime('now','localtime')` | Waktu permintaan |
| `endpoint` | TEXT, wajib | `/rekomendasi` atau `/buku/mirip` |
| `id_mhs` | TEXT | Pseudonim saja (kosong untuk `/buku/mirip`) |
| `id_buku` | TEXT | Hanya diisi untuk `/buku/<id_buku>/mirip` (buku yang dicari, bukan riwayat pinjam) |
| `jumlah_hasil` | INTEGER | Jumlah buku yang dikembalikan |
| `status_http` | INTEGER, wajib | 200 / 404 |

Usulan tambahan untuk App Engineer (opsional, disepakati sebelum 9 Des): kolom `mode` (`personal`, `cold_start`, `non_personal`) dan `latensi_ms`, agar pustakawan dapat melihat statistik pemakaian tanpa data pribadi (kebutuhan K8).

Log **tidak** menyimpan judul atau id buku yang pernah dipinjam pengguna (skenario uji 6).

## 8. Privasi dan Etika

| Risiko | Kontrol |
|---|---|
| Riwayat bacaan mengungkap minat, keyakinan, atau kesehatan | `id_mhs` dipseudonimkan dengan HMAC-SHA256 + salt rahasia di `rahasia/salt.txt` (di-`.gitignore`) |
| Pseudonim dapat dicocokkan ulang | `data/raw/` ber-id asli tidak dipublikasikan bersama data bersih; data raw dibangkitkan ulang dari skrip |
| Orang lain melihat riwayat seseorang | Rekomendasi dan alasan hanya untuk pemilik akun; tidak ada fitur "mahasiswa lain juga meminjam" |
| Filter bubble | Re-ranking maks 3 buku/topik; keberagaman diukur dan dilaporkan |
| Bias popularitas | Coverage katalog diukur; bobot popularitas pada hybrid dibatasi kecil |
| Pengguna tidak ingin dipersonalisasi | Parameter `?personal=0` dan kolom `personalisasi_aktif` di tabel `mahasiswa` |

Analisis lengkap dituangkan QA & Ethics Officer dalam `docs/model_card.md`.

## 9. Rencana Pengujian

| No | Skenario | Masukan | Hasil yang diharapkan |
|---|---|---|---|
| 1 | Mahasiswa aktif | `id_mhs` dengan 7 riwayat | 5 buku belum pernah dipinjam + alasan |
| 2 | Mahasiswa baru (cold start) | `id_mhs` tanpa riwayat | Rekomendasi populer beragam, tidak error |
| 3 | id tidak dikenal | `/rekomendasi/X999` | HTTP 404 dengan pesan jelas |
| 4 | Buku serupa | `/buku/B001/mirip` | 5 buku dengan topik/deskripsi terkait |
| 5 | Keberagaman | Mahasiswa dengan riwayat satu topik | Setelah re-ranking, ≥ 2 topik |
| 6 | Log tersimpan | 5 permintaan | 5 baris log tanpa judul buku yang dipinjam |

Skenario 1–6 diotomasi dengan `pytest` + Flask test client di `tests/`. Uji coba oleh 5 pengguna dilakukan 11 Desember dengan formulir singkat (relevansi, kejelasan alasan, kemudahan pakai; skala 1–5).

## 10. Lingkungan dan Reprodusibilitas

- Python 3.10+, versi pustaka dikunci di `requirements.txt`.
- Seed acak 5 untuk pembangkitan data.
- Urutan menjalankan:
  1. `python scripts/siapkan_data.py`
  2. `python src/evaluate.py`
  3. `python src/recommender.py`
  4. `python src/app.py`
- Rilis akhir ditandai tag Git `v1.0` pada 12 Desember 2026.
