# Hasil Uji Coba Pengguna BookRec

_Disusun oleh Muhammad Aqsha Putra Rifani (QA & Ethics Officer), Kelompok 5, 12 Desember 2026._

## Ringkasan

Lima pengguna menyelesaikan kelima tugas; 23 dari 25 percobaan (92%) berhasil tanpa bantuan. Rata-rata penilaian seluruh pernyataan adalah 4,46 dari 5. Skor tertinggi ada pada keberagaman rekomendasi (5,0) dan kemudahan penggunaan (4,8). Skor terendah ada pada rasa privasi terjaga (4,0) dan tampilan (4,0).

## Pelaksanaan

| Butir | Keterangan |
|---|---|
| Tanggal | 12 Desember 2026, pukul 17.04–17.52 WIB |
| Peserta | 5 mahasiswa di luar Kelompok 5: 2 dari Informatika, 3 dari program studi lain |
| Frekuensi meminjam buku | 3 tidak pernah, 1 kadang-kadang, 1 sering |
| Pelaksana sesi | Apriliano Akhmad (Ketua/PM) dan Ishawal Zulkaedah Putri (Data Engineer). Laporan disusun oleh QA & Ethics Officer dari jawaban Google Form |
| Versi aplikasi | Tampilan baru (commit `1aecfd1`, 10 Desember 2026), terlihat pada dokumentasi foto sesi uji |
| Cara | Pelaksana sesi membacakan 5 tugas dan mencatat hasilnya; peserta mengisi penilaian dan pertanyaan terbuka di Google Form |
| Privasi peserta | Formulir tidak meminta nama, NIM, kontak, maupun alamat email |

Panduan sesi dan daftar pertanyaan: `docs/formulir_uji_pengguna.md`.

## Hasil tugas

| No | Tugas | Berhasil sendiri | Berhasil dengan bantuan | Tidak berhasil |
|---|---|---|---|---|
| 1 | Mencari buku tentang jaringan komputer | 5 | 0 | 0 |
| 2 | Memilih kategori Basis Data dan membuka detail buku | 5 | 0 | 0 |
| 3 | Meminta rekomendasi untuk `MHS-06379389` dan menjelaskan alasannya | 4 | 1 | 0 |
| 4 | Mencari buku yang mirip dengan salah satu rekomendasi | 4 | 1 | 0 |
| 5 | Meminta rekomendasi tanpa memakai riwayat peminjaman | 5 | 0 | 0 |

## Hasil penilaian

Skala 1 (sangat tidak setuju) sampai 5 (sangat setuju), n = 5.

| No | Pernyataan | Rata-rata | Terendah | Peserta yang memberi 4–5 |
|---|---|---|---|---|
| 11 | Rekomendasi tidak hanya berasal dari satu topik saja | 5,0 | 5 | 5 dari 5 |
| 8 | Aplikasi ini mudah digunakan | 4,8 | 4 | 5 dari 5 |
| 10 | Buku yang direkomendasikan relevan dengan riwayat | 4,6 | 4 | 5 dari 5 |
| 14 | Mau memakai aplikasi seperti ini di perpustakaan kampus | 4,6 | 3 | 4 dari 5 |
| 9 | Alasan "Karena Anda meminjam …" membantu memahami rekomendasi | 4,2 | 3 | 3 dari 5 |
| 12 | Merasa privasi riwayat peminjaman terjaga | 4,0 | 2 | 3 dari 5 |
| 13 | Tampilan menarik dan rapi | 4,0 | 2 | 4 dari 5 |

Skor yang lebih rendah (2 dan 3) pada pernyataan 9, 12, dan 13 seluruhnya berasal dari dua peserta Informatika.

## Jawaban terbuka

**Bagian yang membingungkan:** dua peserta menyebut fitur rekomendasi ("rekomendasi personal", "fitur rekomendasi"); tiga peserta menjawab tidak ada.

**Saran:**
- Tampilan perlu diperbaiki atau diberi lebih banyak detail (3 peserta), termasuk komentar bahwa tampilannya "polos" dan terlihat seperti buatan AI.
- Tambahkan isi atau detail dari buku (2 peserta).

## Temuan dan tindak lanjut

| No | Temuan | Bukti | Tindak lanjut | PIC |
|---|---|---|---|---|
| U1 | Fitur rekomendasi personal membingungkan sebagian peserta; satu peserta perlu bantuan pada tugas 3 | Jawaban terbuka 2 peserta; tugas 3 | Jelaskan singkat di halaman bahwa rekomendasi disusun dari riwayat peminjaman, dan apa arti ID mahasiswa (pseudonim). Usulan pilihan "mahasiswa contoh" juga membantu | App Engineer |
| U2 | Rasa privasi terjaga paling rendah (rata-rata 4,0, terendah 2) | Pernyataan 12 | Tampilkan keterangan yang jelas: data apa yang disimpan (log tanpa judul buku), dan bahwa personalisasi bisa dimatikan | App Engineer, QA |
| U3 | Tampilan dinilai kurang menarik oleh sebagian peserta | Pernyataan 13 (terendah 2); 3 saran | Lanjutkan perbaikan tampilan yang sudah tercatat (font cadangan, kontras warna) dan perjelas detail kartu buku | App Engineer |
| U4 | Peserta ingin melihat isi buku | 2 saran | Deskripsi sudah tersedia di dialog **Detail buku**, tetapi belum menonjol. Data katalog bersifat sintetis, sehingga isi buku sungguhan tidak tersedia; dicatat sebagai keterbatasan | App Engineer, QA |
| U5 | Alasan rekomendasi belum membantu semua peserta (rata-rata 4,2) | Pernyataan 9 | Perjelas teks alasan, misalnya menyebut topik yang sama dengan buku yang pernah dipinjam | Model Engineer, App Engineer |

## Keterbatasan

- Jumlah peserta kecil (5 orang), sehingga hasil ini bersifat gambaran awal dan tidak dapat digeneralisasi.
- Peserta adalah kenalan anggota kelompok dan tiga di antaranya bukan mahasiswa Informatika, padahal pengguna sasaran adalah mahasiswa Informatika.
- Peserta mencoba aplikasi sebagai mahasiswa contoh (`MHS-06379389`), bukan dengan riwayat peminjaman mereka sendiri, sehingga penilaian relevansi bersifat tidak langsung.
