# Analisis Kesalahan Model Terbaik (E5) — Skala 400 Mahasiswa

Model yang dianalisis: **E5** (`2× judul + deskripsi_diperkaya`, `ngram_range=(1, 2)`, `sublinear_tf=True`, *re-ranking* maks. 3 buku/topik) pada skema uji final (profil latih + validasi, buku terakhir sebagai uji) untuk **400 mahasiswa** dan **120 buku**.

- **Mahasiswa mendapat hit:** 54 dari 400 (`HitRate@5 = 0.1350`)
- **Mahasiswa tanpa hit (*miss*):** 346 dari 400 (`86.5%`)
- **Buku pernah direkomendasikan:** 120 dari 120 (`Coverage = 100.0%`)
- **Buku tidak pernah direkomendasikan:** 0 dari 120 (`0.0%`)

---

## 1. Ringkasan 5 Kategori Penyebab *Miss*

| Pola Penyebab | Jumlah Mahasiswa | Persentase dari Miss |
|---|---:|---:|
| Kalah skor kemiripan teks dari buku lain di topik sama | 201 | 58.1% |
| Buku uji di luar topik favorit (eksplorasi acak 20%) | 64 | 18.5% |
| Riwayat menyebar (>=4 topik) sehingga profil encer | 56 | 16.2% |
| Tergeser oleh re-ranking keberagaman (maks 3/topik) | 17 | 4.9% |
| Topik buku uji belum pernah muncul di riwayat latih | 8 | 2.3% |

### Sampel Mahasiswa Tanpa Hit (15 dari 346 Mahasiswa)

| `id_mhs` | Jml Latih | Topik Unik Latih | Buku Uji (`topik`) | Di Favorit? | Rank Pra-Rerank | Pola Utama |
|---|---:|---:|---|---:|---:|---|
| `MHS-00A400F5` | 6 | 2 | `B083` (keamanan siber) | Ya | #19 | Kalah skor kemiripan teks dari buku lain di topik sama |
| `MHS-00AB043C` | 6 | 4 | `B069` (rekayasa perangkat lunak) | Ya | #14 | Riwayat menyebar (>=4 topik) sehingga profil encer |
| `MHS-0203D687` | 7 | 2 | `B023` (basis data) | Ya | #7 | Kalah skor kemiripan teks dari buku lain di topik sama |
| `MHS-0211B2D3` | 6 | 3 | `B101` (grafika multimedia) | Ya | #12 | Kalah skor kemiripan teks dari buku lain di topik sama |
| `MHS-056C016D` | 6 | 2 | `B012` (kecerdasan buatan) | Tidak | #23 | Buku uji di luar topik favorit (eksplorasi acak 20%) |
| `MHS-05E5B991` | 7 | 2 | `B048` (pemrograman web) | Ya | #11 | Kalah skor kemiripan teks dari buku lain di topik sama |
| `MHS-0601E89E` | 7 | 5 | `B030` (basis data) | Ya | #70 | Riwayat menyebar (>=4 topik) sehingga profil encer |
| `MHS-067683C3` | 6 | 4 | `B106` (matematika komputasi) | Tidak | #56 | Buku uji di luar topik favorit (eksplorasi acak 20%) |
| `MHS-08A6DD1B` | 7 | 3 | `B060` (pemrograman web) | Ya | #40 | Kalah skor kemiripan teks dari buku lain di topik sama |
| `MHS-0A1B6489` | 7 | 4 | `B010` (kecerdasan buatan) | Ya | #91 | Riwayat menyebar (>=4 topik) sehingga profil encer |
| `MHS-0AA9F309` | 7 | 2 | `B109` (matematika komputasi) | Ya | #7 | Kalah skor kemiripan teks dari buku lain di topik sama |
| `MHS-0B2F4C6E` | 6 | 3 | `B037` (jaringan komputer) | Ya | #24 | Kalah skor kemiripan teks dari buku lain di topik sama |
| `MHS-0C895031` | 7 | 4 | `B061` (rekayasa perangkat lunak) | Ya | #13 | Riwayat menyebar (>=4 topik) sehingga profil encer |
| `MHS-0CF79E29` | 6 | 3 | `B066` (rekayasa perangkat lunak) | Ya | #19 | Kalah skor kemiripan teks dari buku lain di topik sama |
| `MHS-0D43AE21` | 6 | 3 | `B059` (pemrograman web) | Ya | #32 | Kalah skor kemiripan teks dari buku lain di topik sama |

---

## 2. Analisis Buku Tidak Pernah Direkomendasikan

Pada skala **400 mahasiswa**, seluruh **120 dari 120 buku (`Coverage = 100,0%`)** pernah direkomendasikan kepada minimal satu mahasiswa (0 buku yang tidak pernah direkomendasikan).
