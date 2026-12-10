# Model Card: BookRec E5, Rekomendasi Buku Perpustakaan Informatika

_Draf 10 Desember 2026, disusun oleh Muhammad Aqsha Putra Rifani (QA & Ethics Officer) Kelompok 5. Angka diambil dari `results/hasil_evaluasi.md` dan `reports/analisis_etika.md`._

## 1. Detail model

| Butir | Keterangan |
|---|---|
| Nama | E5: TF-IDF + cosine similarity + re-ranking keberagaman (maksimal 3 buku per topik) |
| Jenis | Sistem rekomendasi berbasis konten (*content-based filtering*) |
| Pengembang | Kelompok 5, S1 Informatika UNP |
| Versi | Model final hasil pemilihan pada data validasi, 6 Desember 2026 |
| Berkas | `models/recommender_model.joblib`; kode di `src/recommender.py` |
| Representasi teks | Judul (dibobot 2 kali) + deskripsi yang diperkaya; TF-IDF dengan n-gram (1, 2) dan tf sublinear |
| Profil pengguna | Rata-rata vektor TF-IDF buku yang pernah dipinjam |
| Keluaran | 5 buku yang belum pernah dipinjam, beserta skor dan alasan ("Karena Anda meminjam …") |
| Cold start | Mahasiswa tanpa riwayat, atau personalisasi dimatikan: 5 buku populer dari 5 topik berbeda |

## 2. Penggunaan yang dimaksud

- **Untuk:** membantu mahasiswa Informatika menemukan buku perpustakaan yang relevan dan belum pernah dipinjam, serta mencari buku yang mirip dengan buku tertentu.
- **Pengguna:** mahasiswa (rekomendasi) dan pustakawan (melihat cara kerja dan alasan rekomendasi).

## 3. Di luar cakupan

- Tidak untuk menilai, memeringkat, atau mengambil keputusan tentang mahasiswa (misalnya nilai atau beasiswa).
- Tidak untuk koleksi di luar Informatika, karena kosakata TF-IDF hanya dari 120 buku katalog ini.
- Belum siap untuk perpustakaan sungguhan: belum ada login, dan model hanya diuji pada data sintetis.

## 4. Data

| Butir | Keterangan |
|---|---|
| Katalog | 120 buku dalam 8 topik (15 buku per topik), sintetis |
| Riwayat | 295 transaksi peminjaman dari 40 mahasiswa, sintetis (*seed* 5) |
| Identitas | `id_mhs` dipseudonimkan dengan HMAC-SHA256; kunci rahasia disimpan di luar repository |
| Pembagian | Latih: semua buku kecuali 2 terakhir (215 transaksi). Validasi: buku kedua terakhir (40). Uji: buku terakhir (40), dipakai sekali di akhir |
| Kolom `topik_favorit` | Hanya untuk menghitung Precision@5 topik, tidak dipakai sebagai masukan model |

## 5. Metrik dan hasil

**Tabel 1.** Hasil uji final (5 rekomendasi per mahasiswa, 40 mahasiswa)

| Model | HitRate@5 | Precision@5 topik | Topik per 5 rekomendasi | Coverage katalog |
|---|---|---|---|---|
| E0 Baseline populer | 0,025 | 0,165 | 4,92 | 5,8% |
| E1 TF-IDF standar | 0,225 | 1,000 | 1,12 | 72,5% |
| **E5 Model final** | **0,225** | **0,810** | **2,33** | **75,0%** |

Pada data validasi, E5 mencapai HitRate@5 0,200, keberagaman 2,38 topik, dan coverage 74,2%. E5 dipilih karena memiliki HitRate@5 tertinggi di antara varian yang memenuhi syarat keberagaman minimal 2,0 dan coverage minimal 45%.

## 6. Analisis etika

**Filter bubble.** Tanpa re-ranking (E1), 87,5% mahasiswa hanya menerima satu topik. Pada E5, angka ini turun menjadi 0,0%, sementara 81,0% rekomendasi tetap berada di topik favorit.

**Bias popularitas.** Baseline populer hanya memakai 5,8% katalog, dengan Gini paparan 0,953. E5 memakai 75,0% katalog dengan Gini 0,488. Namun, paparan E5 ke 20% buku terpopuler naik dibanding E1 (24,5% menjadi 30,0%); penyebabnya belum dianalisis.

**Sebaran topik.** Pada E5, topik paling jarang direkomendasikan adalah kecerdasan buatan (8,0%) dan paling sering pemrograman web (17,0%), dari porsi merata 12,5%.

Rincian dan gambar: `reports/analisis_etika.md` dan `reports/figures/`.

## 7. Privasi

- `id_mhs` dipseudonimkan; tanpa kunci rahasia, pseudonim tidak dapat dicocokkan ke identitas asli.
- Data mentah ber-id asli sudah dikeluarkan dari repository (temuan K11).
- Log aplikasi (`log_rekomendasi`) hanya mencatat waktu, endpoint, `id_mhs` pseudonim atau `id_buku`, jumlah hasil, dan status HTTP. Judul buku dan riwayat peminjaman tidak dicatat.
- Mahasiswa dapat mematikan personalisasi; rekomendasi lalu tidak memakai riwayatnya.
- **Catatan:** permintaan dengan id yang tidak terdaftar tetap dicatat apa adanya di log (status 404). Bila seseorang mengetik identitas asli, misalnya NIM, identitas itu ikut tersimpan. Saran: jangan simpan id yang tidak terdaftar, atau samarkan sebelum dicatat.

## 8. Pengujian

Enam skenario uji (`tests/test_skenario.py`) dan uji integrasi (`tests/test_app.py`) lulus: 13 lulus dan 1 xpass, yaitu skenario cold start yang sudah diperbaiki. Hasil dan temuan ada di `docs/laporan_uji.md`.

## 9. Keterbatasan

- Data sintetis dan kecil (40 mahasiswa, 1 buku uji per mahasiswa): satu rekomendasi tepat bernilai 0,025 pada HitRate@5, sehingga selisih kecil antarmodel bisa terjadi karena variasi acak.
- Deskripsi buku sintetis memuat nama topik, sehingga TF-IDF sangat mudah mengelompokkan buku per topik dan Precision@5 topik cenderung tinggi.
- Batas teoretis HitRate@5 pada data ini diperkirakan 0,17–0,23.
- Belum ada login: siapa pun yang mengetahui `id_mhs` pseudonim dapat melihat rekomendasi mahasiswa tersebut.

## 10. Saran penggunaan

- Uji ulang dengan data peminjaman sungguhan yang sudah dipseudonimkan sebelum dipakai di perpustakaan.
- Tambahkan login agar rekomendasi hanya dapat dilihat pemilik akun.
- Pantau coverage dan Gini paparan secara berkala untuk mendeteksi bias popularitas.
