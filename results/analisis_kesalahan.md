# Analisis Kesalahan Model Terbaik (E5) — Kelompok 5

Model yang dianalisis: **E5** (`2× judul + deskripsi_diperkaya`, `ngram_range=(1, 2)`, `sublinear_tf=True`, *re-ranking* maks. 3 buku/topik) pada skema uji final (profil latih + validasi, buku terakhir sebagai uji) untuk 40 mahasiswa dan 120 buku.

- **Mahasiswa mendapat hit:** 9 dari 40 (`HitRate@5 = 0.225`)
- **Mahasiswa tanpa hit:** 31 dari 40
- **Buku pernah direkomendasikan:** 90 dari 120 (`Coverage = 75.0%`)
- **Buku tidak pernah direkomendasikan:** 30 dari 120 (`25.0%`)

---

## 1. Analisis Mahasiswa Tanpa Hit

### Ringkasan Pola Penyebab Miss

| Pola Penyebab | Jumlah Mahasiswa | Persentase dari Miss |
|---|---:|---:|
| Kalah skor kemiripan teks dari buku lain di topik sama | 17 | 54.8% |
| Riwayat menyebar (>=4 topik) sehingga profil encer | 5 | 16.1% |
| Buku uji di luar topik favorit (eksplorasi acak 20%) | 5 | 16.1% |
| Topik buku uji belum pernah muncul di riwayat latih | 2 | 6.5% |
| Tergeser oleh re-ranking keberagaman (maks 3/topik) | 2 | 6.5% |

### Daftar Mahasiswa Tanpa Hit (Sampel 12 dari 31 Mahasiswa)

| `id_mhs` | Jml Latih | Topik Unik Latih | Buku Uji (`topik`) | Di Favorit? | Rank Pra-Rerank | Pola Utama |
|---|---:|---:|---|---:|---:|---|
| `MHS-06379389` | 7 | 4 | `B050` (pemrograman web) | Ya | #41 | Riwayat menyebar (>=4 topik) sehingga profil encer |
| `MHS-097DA6BF` | 6 | 4 | `B069` (rekayasa perangkat lunak) | Ya | #30 | Riwayat menyebar (>=4 topik) sehingga profil encer |
| `MHS-0D340709` | 7 | 3 | `B011` (kecerdasan buatan) | Ya | #59 | Kalah skor kemiripan teks dari buku lain di topik sama |
| `MHS-20542D2B` | 6 | 1 | `B086` (keamanan siber) | Tidak | #74 | Buku uji di luar topik favorit (eksplorasi acak 20%) |
| `MHS-2445CE8C` | 5 | 1 | `B110` (matematika komputasi) | Ya | #53 | Topik buku uji belum pernah muncul di riwayat latih |
| `MHS-25ABD272` | 6 | 3 | `B008` (kecerdasan buatan) | Ya | #38 | Kalah skor kemiripan teks dari buku lain di topik sama |
| `MHS-25D63F3B` | 7 | 2 | `B101` (grafika multimedia) | Ya | #5 | Tergeser oleh re-ranking keberagaman (maks 3/topik) |
| `MHS-2CDD8F5B` | 6 | 4 | `B038` (jaringan komputer) | Ya | #45 | Riwayat menyebar (>=4 topik) sehingga profil encer |
| `MHS-3419DA9B` | 6 | 3 | `B042` (jaringan komputer) | Ya | #35 | Kalah skor kemiripan teks dari buku lain di topik sama |
| `MHS-46F8E01C` | 7 | 3 | `B116` (matematika komputasi) | Ya | #13 | Kalah skor kemiripan teks dari buku lain di topik sama |
| `MHS-4FDAFBC2` | 7 | 2 | `B014` (kecerdasan buatan) | Ya | #35 | Topik buku uji belum pernah muncul di riwayat latih |
| `MHS-5104D78C` | 7 | 3 | `B102` (grafika multimedia) | Ya | #42 | Kalah skor kemiripan teks dari buku lain di topik sama |

**Temuan kunci:**
- Sebanyak **5 mahasiswa** gagal mendapat hit karena buku terakhir yang disembunyikan memang berada **di luar 2 topik favoritnya** (eksplorasi acak 20% pada pembangkitan data).
- Sebanyak **2 mahasiswa** sebenarnya memiliki buku uji di Top-5 awal, tetapi tergeser oleh aturan *re-ranking* maks. 3 buku/topik (*trade-off* wajar untuk meningkatkan keberagaman dari `1,12` → `2,33`).
- Sisanya kalah tipis pada skor kemiripan teks karena di dalam satu topik terdapat 15 buku dengan tema serupa (rata-rata 11–12 buku belum dipinjam per topik favorit).

---

## 2. Analisis Buku Tidak Pernah Direkomendasikan

Terdapat **30 buku** (dari 120 katalog) yang tidak pernah masuk Top-5 siapa pun.

### Distribusi per Topik & Permintaan di Data Latih

| Topik | Buku Tak Pernah Direkomendasikan | Total Transaksi Latih Topik Ini |
|---|---:|---:|
| kecerdasan buatan | 7 | 25 |
| basis data | 5 | 31 |
| jaringan komputer | 4 | 32 |
| matematika komputasi | 4 | 35 |
| keamanan siber | 3 | 29 |
| grafika multimedia | 3 | 34 |
| pemrograman web | 2 | 36 |
| rekayasa perangkat lunak | 2 | 33 |

### Contoh Buku yang Tidak Pernah Direkomendasikan (10 dari 30 Buku)

| `id_buku` | Judul | Topik | Level | Jml Pinjam | Sim. ke Topik | Penyebab Utama |
|---|---|---|---|---:|---:|---|
| `B003` | Kecerdasan Buatan Pengantar Jilid 3 | kecerdasan buatan | pengantar | 3 | 0.327 | Kemiripan kosakata ke pusat topik relatif rendah |
| `B007` | Kecerdasan Buatan Praktis Jilid 7 | kecerdasan buatan | praktis | 1 | 0.319 | Kemiripan kosakata ke pusat topik relatif rendah |
| `B009` | Kecerdasan Buatan Dasar Jilid 9 | kecerdasan buatan | dasar | 2 | 0.341 | Kemiripan kosakata ke pusat topik relatif rendah |
| `B010` | Kecerdasan Buatan Pengantar Jilid 10 | kecerdasan buatan | pengantar | 2 | 0.292 | Kemiripan kosakata ke pusat topik relatif rendah |
| `B011` | Kecerdasan Buatan Praktis Jilid 11 | kecerdasan buatan | praktis | 2 | 0.320 | Kemiripan kosakata ke pusat topik relatif rendah |
| `B013` | Kecerdasan Buatan Pengantar Jilid 13 | kecerdasan buatan | pengantar | 3 | 0.265 | Kemiripan kosakata ke pusat topik relatif rendah |
| `B015` | Kecerdasan Buatan Lanjut Jilid 15 | kecerdasan buatan | lanjut | 5 | 0.275 | Kemiripan kosakata ke pusat topik relatif rendah |
| `B017` | Basis Data Pengantar Jilid 2 | basis data | pengantar | 4 | 0.292 | Kemiripan kosakata ke pusat topik relatif rendah |
| `B025` | Basis Data Lanjut Jilid 10 | basis data | lanjut | 2 | 0.347 | Kalah skor/slot dari buku se-topik lain di Top-5 |
| `B028` | Basis Data Praktis Jilid 13 | basis data | praktis | 2 | 0.296 | Kemiripan kosakata ke pusat topik relatif rendah |

**Temuan kunci penyebab:**
- **Kemiripan kosakata internal topik lebih rendah:** Rata-rata kemiripan kosinus ke sesama buku se-topik untuk buku yang tidak pernah direkomendasikan adalah **0.311**, lebih rendah dibanding buku yang pernah direkomendasikan (**0.346**). Buku dengan kombinasi kata kunci atau topik tetangga yang kurang umum cenderung kalah skor dari buku se-topik lain.
- **Bukan semata karena tidak populer:** Dari 7 buku yang belum pernah dipinjam sama sekali (`B004, B037, B040, B044, B051, B097, B109`), hanya **2 buku** (`B044, B109`) yang tidak pernah direkomendasikan. Artinya, model *content-based* mampu merekomendasikan mayoritas buku baru/belum pernah dipinjam (mengatasi bias popularitas).
- **Batasan kapasitas Top-5 & jumlah pengguna:** Dengan 40 mahasiswa × 5 slot rekomendasi (200 slot total untuk 120 buku), buku dengan skor di peringkat 6–15 pada topiknya secara alami lebih jarang muncul.
