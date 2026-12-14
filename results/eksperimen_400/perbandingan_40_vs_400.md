# Laporan Perbandingan Pengujian Skala 40 vs 400 Mahasiswa — Kelompok 5

Seluruh angka pada laporan ini dibaca secara programatik (*Single Source of Truth*) dari `results/hasil_evaluasi.csv`, `results/analisis_kesalahan.md`, `reports/analisis_etika.csv`, serta `results/eksperimen_400/hasil_evaluasi_400.csv` dan `analisis_kesalahan_400.md` menggunakan model final **`E5`** (`2× judul + deskripsi_diperkaya`, `ngram_range=(1, 2)`, `sublinear_tf=True`, *re-ranking* maks. 3 buku/topik) yang matriks TF-IDF-nya terverifikasi **100% identik** dengan `models/recommender_model.joblib`.

![Perbandingan 40 vs 400 Mahasiswa](grafik_perbandingan_40_vs_400.png)

---

## Tabel 1 — Perbandingan Karakteristik Dataset (40 vs 400 Mahasiswa)

| Karakteristik | Dataset Lama (40 Mahasiswa) | Dataset Baru (400 Mahasiswa) | Perubahan |
|---|---:|---:|---:|
| Jumlah buku katalog (8 topik × 15) | 120 | 120 | Tetap (100% identik) |
| Jumlah mahasiswa unik (`MHS-XXXXXXXX`) | 40 | 400 | 10× lipat |
| Total transaksi bersih | 295 | 2967 | 10.06× lipat |
| Min / Rata-rata / Maks pinjam per mahasiswa | 6 / 7,38 / 8 | 5 / 7,42 / 8 | +0,04 buku/mhs |
| Jumlah buku 0-pinjam | 7 | 0 | -7 buku |

---

## Tabel 2 — Perbandingan Performa Model Final `E5` (Uji Final: 40 vs 400 Mahasiswa)

| Metrik / Indikator | 40 Mahasiswa (Lama) | 400 Mahasiswa (Baru) | Selisih (`Δ`) | Status Target Project Charter |
|---|---:|---:|---:|---|
| **HitRate@5** | 0,225 (9/40) | 0,1350 (54/400) | -0,0900 | 40 mhs: Lulus Minimal (≥ 0,20); 400 mhs: Di bawah 0,20 *(konvergen ke batas teoretis seragam ~0,15–0,17; > 3× Baseline `E0`)* |
| **Sensitivitas 1 Hit** | 0,0250 (2,50%) | 0,0025 (0,25%) | -0,0225 | 10× lebih stabil terhadap fluktuasi acak |
| **Margin Galat 95% CI (Wilson)** | ±0,126 `[0.123, 0.375]` | ±0,034 `[0.105, 0.172]` | -0,092 | Rentang ketidakpastian menyempit > 3,5× |
| **Precision@5 (Topik Favorit)** | 0,810 | 0,8540 | +0,0440 | Tinggi & sehat (bebas *filter bubble*) |
| **Keberagaman** (topik / 5 buku) | 2,33 | 2,28 | -0,05 | **Lulus Baik (≥ 2,0)** di kedua skala |
| **Mahasiswa 1 Topik Saja (%)** | 0,0% | 0,0% | 0,0% | **0% *filter bubble*** di kedua skala |
| **Coverage Katalog** | 75,0% (90/120) | 100,0% (120/120) | +25,0% | **Lulus Sangat Baik (≥ 60%)** di kedua skala |
| **Paparan 20% Buku Terpopuler (%)** | 30,0% | 21,9% | -8,1% | Makin mendekati proporsi ideal 20% |
| **Latensi Inferensi / Mahasiswa** | 0,481 ms | 0,667 ms | +0,186 ms | Tetap sub-milidetik (< 1 ms/mhs) |

---

## Tabel 3 — Perbandingan Lintas Model (`E0`, `E1`, `E5`) di Kedua Skala Data

| Model | HitRate@5 (40 vs 400) | Precision@5 (40 vs 400) | Keberagaman (40 vs 400) | Mhs 1 Topik (40 vs 400) | Coverage (40 vs 400) | Paparan Populer (40 vs 400) |
|---|---|---|---|---|---|---|
| **`E0` Populer** | 0,025 vs 0,0425 | 0,165 vs 0,2045 | 4,92 vs 4,08 | 0,0% vs 0,0% | 5,8% vs 7,5% | 100,0% vs 100,0% |
| **`E1` TF-IDF Std** | 0,225 vs 0,1425 | 1,000 vs 0,9895 | 1,12 vs 1,17 | 87,5% vs 84,2% | 72,5% vs 100,0% | 24,5% vs 24,2% |
| **`E5` Final** | 0,225 vs 0,1350 | 0,810 vs 0,8540 | 2,33 vs 2,28 | 0,0% vs 0,0% | 75,0% vs 100,0% | 30,0% vs 21,9% |

> **Konsistensi Pemilihan Model di Validasi:** Pada tahap Validasi 400 mahasiswa (`E0`–`E6`), **`E5`** tetap terpilih sebagai pemenang objektif (`HitRate@5 = 0,1375`, `Keberagaman = 2,32`, `Coverage = 100,0%`), membuktikan keputusan desain pada 40 mahasiswa tetap valid pada skala 10× lebih besar.

---

## Tabel 4 — Perbandingan Pola Kesalahan (*Miss*) Model `E5` (40 vs 400 Mahasiswa)

| Pola Penyebab *Miss* | 40 Mahasiswa (Jml / %) | 400 Mahasiswa (Jml / %) | Selisih Proporsi (`Δ%`) |
|---|---:|---:|---:|
| Kalah skor kemiripan teks dari buku lain di topik sama | 17 (54,8%) | 201 (58,1%) | +3,3% |
| Buku uji di luar topik favorit (eksplorasi acak 20%) | 5 (16,1%) | 64 (18,5%) | +2,4% |
| Riwayat menyebar (>=4 topik) sehingga profil encer | 5 (16,1%) | 56 (16,2%) | +0,1% |
| Tergeser oleh re-ranking keberagaman (maks 3/topik) | 2 (6,5%) | 17 (4,9%) | -1,6% |
| Topik buku uji belum pernah muncul di riwayat latih | 2 (6,5%) | 8 (2,3%) | -4,2% |

---

## Analisis Teknis

1. **Kestabilan `HitRate@5`, `Precision@5`, dan `Keberagaman`:** Pada 40 mahasiswa, satu hit menggeser `HitRate@5` sebesar `0,025` sehingga rentang 95% CI sangat lebar (`±0,126`, `[0.123, 0.375]`). Ketika skala diperbesar 10× menjadi 400 mahasiswa, satu hit hanya menggeser `0,0025` dan margin galat menyempit tajam menjadi `±0,034` (`[0.105, 0.172]`). Nilai `HitRate@5` `E5` (`0,1350`) memang lebih rendah dibanding sampel kecil 40 mahasiswa (`0,225`) karena regresi menuju ekspektasi teoretis sampling acak seragam (~24 buku belum dibaca pada 2 topik favorit), namun tetap **> 3× lebih tinggi** daripada Baseline Populer `E0` (`0,0425`) dan sangat konsisten dengan `E1` (`0,1425`). Sementara itu, `Precision@5` justru sedikit meningkat (`0,810` → `0,8540`) dan `Keberagaman` bertahan stabil di kategori **Baik** (`2,33` → `2,28`).
2. **Lonjakan `Coverage Katalog` dan Mitigasi *Filter Bubble*:** Dengan 400 mahasiswa (2.000 slot rekomendasi total untuk 120 buku), `Coverage` model `E5` naik dari `75,0%` (90/120 buku) menjadi **`100,0%` (120/120 buku — 0 buku tak pernah direkomendasikan)**, sedangkan Baseline Populer `E0` tetap terjebak pada **`7,5%`** dengan `100,0%` paparan menumpuk di 20% buku terpopuler. Keunggulan *re-ranking* `E5` atas `E1` juga terlihat makin jelas: pada `E1`, **`84,2%`** dari 400 mahasiswa masih terjebak rekomendasi 1 topik (*filter bubble*), sementara pada `E5` angkanya tetap **`0,0%`** dengan paparan buku populer turun ke **`21,9%`** (hampir tepat di proporsi ideal 20%). Distribusi 5 pola *miss* juga konsisten antar-skala, tetap didominasi persaingan skor antar-buku se-topik (`54,8%` → `58,1%`).
3. **Efisiensi Komputasi, Arsitektur, dan Peluang *Hybrid*:** Karena *Content-Based Filtering* menghitung kemiripan profil pengguna terhadap matriks TF-IDF katalog yang ukurannya tetap (`120 × 1.173`), waktu inferensi per mahasiswa tetap **konstan di bawah 1 ms** (`0,481 ms` pada 40 mhs vs `0,667 ms` pada 400 mhs; total evaluasi 10× skala hanya ~4,10 detik). Artinya, sisi model tidak menjadi *bottleneck* jika 400 mahasiswa mengakses serentak; titik yang perlu diperhatikan pada aplikasi produksi adalah *concurrency* penulisan log SQLite (dapat diatasi dengan mode WAL atau migrasi ke MySQL/PostgreSQL) dan server WSGI produksi (Gunicorn/Waitress) menggantikan development server Flask. Selain itu, dengan ~2.967 transaksi dari 400 mahasiswa, sinyal interaksi kini cukup padat untuk dieksplorasi lebih lanjut menggunakan pendekatan *Collaborative Filtering* atau *Hybrid* yang lebih kuat pada pengembangan berikutnya.

---

## Ringkasan Siap Jawab Dosen (3 Poin Singkat)

1. **Model `E5` tetap menang secara objektif di skala 400 mahasiswa:** Pada validasi 3-split 400 mahasiswa, `E5` kembali menjadi satu-satunya pilihan terbaik yang menjaga keberagaman di kategori Baik (`2,28` topik, `0%` mahasiswa terjebak 1 topik vs `84,2%` pada `E1`) sekaligus mencapai `Coverage 100%` (120/120 buku) dibanding Baseline Populer `E0` yang tetap terjebak di `7,5%`.
2. **Angka `HitRate@5` menjadi jauh lebih stabil secara statistik:** Margin galat 95% CI menyempit lebih dari 3,5× (dari `±0,126` menjadi `±0,034`), dan `HitRate@5 = 0,1350` (54/400) konsisten mengungguli Baseline Populer `E0` (`0,0425`) lebih dari 3× lipat serta mencerminkan batas wajar pemilihan acak seragam pada data sintetis.
3. **Skalabilitas model sangat ringan (< 1 ms/mahasiswa):** Latensi inferensi per mahasiswa tetap konstan di `0,667 ms` karena matriks TF-IDF hanya bergantung pada jumlah katalog (120 buku), sehingga untuk skala ratusan pengguna fokus peningkatan berikutnya cukup pada server produksi/database log dan peluang penambahan fitur *hybrid* memanfaatkan ~3.000 transaksi.
