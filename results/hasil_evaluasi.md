# Hasil Evaluasi 3-Split (Latih–Validasi–Uji) — Kelompok 5

Dataset: `120 buku` (8 topik × 15 buku) · `40 mahasiswa` · `295 transaksi`.  
Skema (sesuai `docs/02_dokumen_desain.md` Bagian 5.1 & Kartu K16):
- **Tahap Validasi:** Latih = semua buku kecuali 2 terakhir (`215 transaksi`), Validasi = buku kedua terakhir (`40 transaksi`). Dipakai untuk membandingkan `E0–E6` dan mengunci model final.
- **Tahap Uji Final (1× di akhir):** Profil = Latih + Validasi (`255 transaksi`), Uji = buku terakhir (`40 transaksi`).
- Kolom `topik_favorit` **hanya** digunakan untuk menghitung `Precision@5 (Topik)`, bukan input fitur model.

---

## 1. Tabel Evaluasi Tahap Validasi (`E0–E6`, Top-5)

| Kode | Model | HitRate@5 | Precision@5 (Topik) | Keberagaman | Coverage (%) |
|---|---|---:|---:|---:|---:|
| E0 | Baseline Populer | 0.000 | 0.210 | 4.12 | 6.7% |
| E1 | TF-IDF Standar (judul + deskripsi_asli) | 0.125 | 1.000 | 1.18 | 73.3% |
| E2 | Teks Diperkaya (2x judul, ngram 1-2, sublinear_tf) | 0.225 | 0.930 | 1.60 | 75.8% |
| E3 | E2 + Recency Weighting (base=1.15) | 0.250 | 0.915 | 1.55 | 74.2% |
| E4 | E2 + Hybrid Popularitas (alpha=0.05) | 0.175 | 0.930 | 1.65 | 75.0% |
| E5 | E2 + Re-ranking Keberagaman (maks 3/topik) | 0.200 | 0.790 | 2.38 | 74.2% |
| E6 | E2 + Re-ranking Keberagaman (maks 2/topik) | 0.075 | 0.660 | 3.05 | 75.0% |

### Pemilihan Model Final pada Data Validasi
Kriteria desain (`docs/02_dokumen_desain.md` Bagian 6): **HitRate@5 tertinggi di antara varian dengan Keberagaman ≥ 2,0 dan Coverage ≥ 45%**.

- **Model terpilih:** **`E5` — E2 + Re-ranking Keberagaman (maks 3/topik)**
- Skor validasi `E5`: `HitRate@5 = 0.200`, `Precision@5 (Topik) = 0.790`, `Keberagaman = 2.38`, `Coverage = 74.2%`.
- Varian `E0` gugur karena `Coverage < 45%` (bias popularitas ekstrem); varian `E1–E4` gugur karena `Keberagaman < 2,0` (*filter bubble*); di antara `E5` dan `E6` yang memenuhi syarat keberagaman & coverage, `E5` unggul jelas pada `HitRate@5` dan `Precision@5`.

---

## 2. Tabel Evaluasi Tahap Uji Final (1× di Akhir, Top-5)

Model final `E5` dikunci dari tahap validasi, lalu dievaluasi **satu kali** pada buku terakhir (dengan profil Latih + Validasi) bersama baseline pembanding (`E0` dan `E1`):

| Kode | Model | HitRate@5 | Precision@5 (Topik) | Keberagaman | Coverage (%) |
|---|---|---:|---:|---:|---:|
| E0 | Baseline Populer | 0.025 | 0.165 | 4.92 | 5.8% |
| E1 | TF-IDF Standar (judul + deskripsi_asli) | 0.225 | 1.000 | 1.12 | 72.5% |
| E5 | E2 + Re-ranking Keberagaman (maks 3/topik) | 0.225 | 0.810 | 2.33 | 75.0% |

### Evaluasi Model Final terhadap Target Panduan Kelompok 5
- **HitRate@5 = 0.225** (vs `E0 = 0.025`, `E1 = 0.225`) → Memenuhi target **Minimal (≥ 0,20)** tanpa penurunan dari TF-IDF Standar. *(Catatan jujur: pada data sintetis 40 mahasiswa di mana buku uji dipilih acak seragam dari ~24 buku belum dibaca pada 2 topik favorit dengan peluang 80%, batas ekspektasi teoretis oracle berkisar 0,17–0,23.)*
- **Precision@5 (Topik) = 0.810** → Relevansi topik tetap tinggi sekaligus keluar dari *filter bubble* (`1,000` pada `E1`).
- **Keberagaman = 2.33 topik / 5 rekomendasi** → Memenuhi target **Baik (≥ 2,0)**, naik > 2× lipat dibanding `E1` (`1.12`).
- **Coverage Katalog = 75.0%** → Memenuhi target **Sangat Baik (≥ 60%)**, jauh mengatasi bias popularitas `E0` (`5.8%`).

---

## 3. Catatan Konsistensi Angka Baseline Populer (K38)

Pada evaluasi awal Step 1, `Baseline Populer` sempat mencatat `Coverage = 6,7%` karena `value_counts()` tidak memakai *tie-breaker* tetap untuk buku dengan jumlah pinjam yang sama. Mulai revisi ini, seluruh perhitungan popularitas pada tahap validasi maupun uji final memakai satu fungsi deterministik `hitung_popularitas()` (`jumlah_pinjam` menurun, lalu `id_buku` menaik), sehingga angka `Coverage` baseline konsisten dan 100% dapat direproduksi pada setiap eksekusi skrip.

---

## 4. Verifikasi Fallback Cold Start (Mahasiswa Baru / Non-Personal)

Mengembalikan **5 buku** dengan **5 topik unik** (tanpa error, tidak monoton):

- `B090` — **Keamanan Siber Praktis Jilid 15** (*keamanan siber*) · Rekomendasi populer dan beragam (mode non-personal / pengguna baru)
- `B113` — **Matematika Komputasi Praktis Jilid 8** (*matematika komputasi*) · Rekomendasi populer dan beragam (mode non-personal / pengguna baru)
- `B015` — **Kecerdasan Buatan Lanjut Jilid 15** (*kecerdasan buatan*) · Rekomendasi populer dan beragam (mode non-personal / pengguna baru)
- `B017` — **Basis Data Pengantar Jilid 2** (*basis data*) · Rekomendasi populer dan beragam (mode non-personal / pengguna baru)
- `B033` — **Jaringan Komputer Praktis Jilid 3** (*jaringan komputer*) · Rekomendasi populer dan beragam (mode non-personal / pengguna baru)
