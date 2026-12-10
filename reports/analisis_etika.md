# Analisis Filter Bubble dan Bias Popularitas — Kelompok 5

_Dihasilkan otomatis oleh `src/analisis_etika.py`. Tahap uji final: profil = latih + validasi, 40 mahasiswa, 5 rekomendasi per mahasiswa._

**Tabel 5.1** Indikator filter bubble dan bias popularitas

| Model | Rata-rata topik per 5 rekomendasi | Mahasiswa dengan 1 topik saja (%) | Rekomendasi di topik favorit (%) | Mahasiswa dengan 5/5 di topik favorit (%) | Coverage katalog (%) | Gini paparan buku | Paparan ke 20% buku terpopuler (%) | Paparan ke buku ekor panjang (%) |
|---|---|---|---|---|---|---|---|---|
| E0 Populer | 4,92 | 0,0 | 16,5 | 0,0 | 5,8 | 0,953 | 100,0 | 0,0 |
| E1 TF-IDF standar | 1,12 | 87,5 | 100,0 | 100,0 | 72,5 | 0,494 | 24,5 | 40,0 |
| E5 Final (re-ranking) | 2,33 | 0,0 | 81,0 | 40,0 | 75,0 | 0,488 | 30,0 | 36,0 |

## Filter bubble

- Tanpa re-ranking (E1), rata-rata hanya **1,12 topik** per 5 rekomendasi, **87,5%** mahasiswa hanya menerima satu topik, dan **100,0%** rekomendasi jatuh di topik favorit. Ini tanda filter bubble: mahasiswa hanya disodori topik yang sudah ia baca.
- Model final E5 (re-ranking maks 3 buku/topik) menaikkan keberagaman menjadi **2,33 topik**, dan mahasiswa dengan satu topik saja turun menjadi **0,0%**. Porsi rekomendasi di topik favorit tetap **81,0%**, jadi relevansi masih terjaga.

## Bias popularitas

- Baseline populer (E0) hanya memakai **5,8%** katalog, dengan Gini paparan **0,953** dan **100,0%** paparan jatuh ke 20% buku terpopuler: segelintir buku terus disodorkan, buku lain tidak pernah terlihat.
- E5 memakai **75,0%** katalog dengan Gini **0,488**; paparan ke 20% buku terpopuler **30,0%** dan ke buku ekor panjang (dipinjam 0–1 kali) **36,0%**.
- Dibanding E1, paparan E5 ke buku terpopuler naik (24,5% → 30,0%). Penyebabnya belum dianalisis lebih lanjut; efek ini perlu dipantau, tetapi coverage dan Gini E5 tetap jauh lebih baik daripada baseline populer.
- Topik dengan porsi terkecil pada E5 adalah **kecerdasan buatan** (8,0%) dan terbesar **pemrograman web** (17,0%). Model tidak memakai aturan per topik, sehingga ketimpangan ini berasal dari isi teks dan riwayat peminjaman; penyebab pastinya perlu diperiksa (misalnya dengan membandingkan jumlah peminat tiap topik).

**Tabel 5.2** Porsi rekomendasi per topik pada E5 (porsi merata = 12,5%)

| Topik | Porsi (%) |
|---|---|
| basis data | 12,0 |
| grafika multimedia | 10,0 |
| jaringan komputer | 10,5 |
| keamanan siber | 12,0 |
| kecerdasan buatan | 8,0 |
| matematika komputasi | 15,5 |
| pemrograman web | 17,0 |
| rekayasa perangkat lunak | 15,0 |

## Gambar

- `reports/figures/gambar_5_1_keberagaman.png`
- `reports/figures/gambar_5_2_paparan_buku.png`
- `reports/figures/gambar_5_3_paparan_topik.png`

## Batasan

- Data sintetis (seed 5); deskripsi buku memuat nama topik sehingga TF-IDF sangat mudah mengelompokkan per topik. Pada data nyata, besarnya filter bubble dan bias popularitas bisa berbeda.
- Hanya 40 mahasiswa dan 120 buku; selisih kecil antarmodel bisa disebabkan oleh variasi acak.
