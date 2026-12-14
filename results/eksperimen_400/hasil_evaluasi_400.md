# Hasil Evaluasi 3-Split Skala 400 Mahasiswa — Kelompok 5

Dataset: `120 buku` (8 topik × 15) · `400 mahasiswa` · `2967 transaksi`.  
- **Verifikasi Artefak `models/recommender_model.joblib`:** `PASS` (shape `(120, 1173)`, `1173` fitur, `np.allclose = True`).
- **Tahap Validasi:** `2167` transaksi latih, `400` transaksi validasi (buku ke-2 terakhir).
- **Tahap Uji Final (1× di akhir):** `2567` transaksi latih+validasi, `400` transaksi uji (buku terakhir).
- **Total waktu evaluasi penuh:** `4.10 detik`.

---

## 1. Tabel Evaluasi Tahap Validasi (`E0–E6`, 400 Mahasiswa)

| Kode | Model | Hit | HitRate@5 | 95% CI (Wilson) | Precision@5 | Keberagaman | Mhs 1 Topik | Coverage | Paparan Populer | Latensi/Mhs |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| E0 | Baseline Populer | 15/400 | 0.037 (±0.019) | [0.023, 0.061] | 0.214 | 3.88 | 0.0% | 6.7% (8/120) | 100.0% | 0.01 ms |
| E1 | TF-IDF Standar (judul + deskripsi_asli) | 56/400 | 0.140 (±0.034) | [0.109, 0.177] | 0.982 | 1.16 | 84.5% | 99.2% (119/120) | 25.7% | 0.75 ms |
| E2 | Teks Diperkaya (2x judul, ngram 1-2, sublinear_tf) | 63/400 | 0.158 (±0.036) | [0.125, 0.196] | 0.930 | 1.58 | 51.5% | 100.0% (120/120) | 25.1% | 0.78 ms |
| E3 | E2 + Recency Weighting (base=1.15) | 66/400 | 0.165 (±0.036) | [0.132, 0.205] | 0.922 | 1.55 | 53.2% | 100.0% (120/120) | 24.3% | 0.59 ms |
| E4 | E2 + Hybrid Popularitas (alpha=0.05) | 66/400 | 0.165 (±0.036) | [0.132, 0.205] | 0.930 | 1.57 | 52.0% | 100.0% (120/120) | 28.9% | 0.91 ms |
| E5 | E2 + Re-ranking Keberagaman (maks 3/topik) | 55/400 | 0.138 (±0.034) | [0.107, 0.175] | 0.822 | 2.32 | 0.0% | 100.0% (120/120) | 23.1% | 0.82 ms |
| E6 | E2 + Re-ranking Keberagaman (maks 2/topik) | 43/400 | 0.107 (±0.030) | [0.081, 0.142] | 0.683 | 3.06 | 0.0% | 100.0% (120/120) | 22.1% | 0.59 ms |

**Model terpilih di Validasi** (syarat `Keberagaman >= 2,0` & `Coverage >= 45%`): **`E5` — E2 + Re-ranking Keberagaman (maks 3/topik)** (`HitRate@5 = 0.138`, `Keberagaman = 2.32`, `Coverage = 100.0%`).

---

## 2. Tabel Evaluasi Tahap Uji Final (`E0`, `E1`, `E5`, 400 Mahasiswa)

| Kode | Model | Hit | HitRate@5 | 95% CI (Wilson) | Precision@5 | Keberagaman | Mhs 1 Topik | Coverage | Paparan Populer | Latensi/Mhs |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| E0 | Baseline Populer | 17/400 | 0.043 (±0.020) | [0.027, 0.067] | 0.204 | 4.08 | 0.0% | 7.5% (9/120) | 100.0% | 0.01 ms |
| E1 | TF-IDF Standar (judul + deskripsi_asli) | 57/400 | 0.142 (±0.034) | [0.112, 0.180] | 0.990 | 1.17 | 84.2% | 100.0% (120/120) | 24.2% | 0.65 ms |
| E5 | E2 + Re-ranking Keberagaman (maks 3/topik) | 54/400 | 0.135 (±0.034) | [0.105, 0.172] | 0.854 | 2.28 | 0.0% | 100.0% (120/120) | 21.9% | 0.67 ms |

### Ringkasan Utama Skala 400 Mahasiswa
- **HitRate@5 `E5`:** `0.135 ± 0.034` (`54/400` hit, 95% CI `[0.105, 0.172]`) — jauh lebih stabil secara statistik dibanding 40 mahasiswa (`±0,12` → `±0.034`), dan unggul jauh atas Baseline Populer `E0` (`0.043`).
- **Keberagaman & Anti *Filter Bubble*:** `E5` mencatat `2.28` topik/5 buku dengan **`0.0%` mahasiswa yang hanya mendapat 1 topik** (turun drastis dari `E1` yang `84.2%`).
- **Coverage & Bias Popularitas:** `E5` mencapai `100.0%` (`120/120` buku) dengan paparan buku populer `21.9%` (vs `E0`: coverage `7.5%`, paparan populer `100.0%`).
- **Efisiensi Inferensi:** rata-rata latensi `E5` hanya `0.67 ms/mahasiswa`.
