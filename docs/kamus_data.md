# Kamus Data — Sistem Rekomendasi Buku Perpustakaan Informatika
Kelompok 5 · Artificial Intelligence · S1 Informatika UNP · Disusun oleh Data Engineer

> Seluruh data bersifat **sintetis** (dibangkitkan `kode_awal_k5.py`, seed 5). Tidak ada data mahasiswa sungguhan.

## Ringkasan tabel
| Tabel | Baris | Isi |
|---|---|---|
| `topik` | 8 | Daftar topik buku |
| `buku` | 120 | Katalog (8 topik x 15 buku) |
| `mahasiswa` | 40 | Mahasiswa (id dipseudonimkan) + 2 topik favorit (khusus evaluasi) |
| `peminjaman` | 295 | Riwayat pinjam (setelah duplikat mahasiswa-buku dibuang) |
| `log_rekomendasi` | 0 (diisi Flask) | Log permintaan API, tanpa judul buku |

## topik
| Kolom | Tipe | Keterangan |
|---|---|---|
| id_topik | INTEGER, PK | 1-8 |
| nama_topik | TEXT, unik | mis. `kecerdasan buatan` |
| kata_kunci_inti | TEXT | Kata kunci bawaan kode awal untuk topik tsb |

## buku
| Kolom | Tipe | Keterangan |
|---|---|---|
| id_buku | TEXT, PK | Format `B001`-`B120` |
| judul | TEXT | `<Topik> <Level> Jilid <n>`, unik |
| id_topik | INTEGER, FK -> topik | Topik buku |
| level | TEXT | pengantar / dasar / praktis / lanjut / terapan |
| deskripsi_asli | TEXT | Deskripsi dari kode awal (tidak diubah) |
| deskripsi_diperkaya | TEXT | Deskripsi asli + keterangan level + kata cakupan tambahan + kaitan ke topik tetangga. **Input TF-IDF versi diperkaya** |
| kata_kunci | TEXT | Kata kunci hasil gabungan deskripsi asli dan tambahan |

## mahasiswa
| Kolom | Tipe | Keterangan |
|---|---|---|
| id_mhs | TEXT, PK | Pseudonim `MHS-XXXXXXXX` (HMAC-SHA256 + salt rahasia) |
| topik_favorit_1, topik_favorit_2 | INTEGER, FK -> topik | **Hanya untuk evaluasi (Precision@5 topik), BUKAN input model** |
| personalisasi_aktif | INTEGER 0/1, default 1 | Opsi menonaktifkan personalisasi (syarat etika). Bila 0 -> beri rekomendasi non-personal |

## peminjaman
| Kolom | Tipe | Keterangan |
|---|---|---|
| id_pinjam | INTEGER, PK | Nomor urut baris |
| id_mhs | TEXT, FK -> mahasiswa | Pseudonim |
| id_buku | TEXT, FK -> buku | Buku yang dipinjam |
| urutan | INTEGER >= 0 | Urutan peminjaman; **urutan terbesar = buku uji, urutan kedua terbesar = buku validasi, sisanya data latih**. Bisa ada loncatan angka karena duplikat dibuang |
Batasan: unik (id_mhs, id_buku) dan unik (id_mhs, urutan).

## log_rekomendasi (diisi aplikasi Flask)
| Kolom | Tipe | Keterangan |
|---|---|---|
| id_log | INTEGER, PK auto | |
| waktu | TEXT | Waktu permintaan (otomatis) |
| endpoint | TEXT | mis. `/rekomendasi/MHS-...` atau `/buku/B001/mirip` |
| id_mhs, id_buku | TEXT, boleh kosong | Pseudonim / id buku yang diminta |
| jumlah_hasil | INTEGER | Banyak buku yang dikembalikan |
| status_http | INTEGER | 200 / 404 |
**Tidak boleh menyimpan judul buku yang dipinjam** (skenario uji no. 6).

## View
- `v_riwayat`: riwayat pinjam + judul + nama topik (memudahkan analisis).
- `v_popularitas`: jumlah pinjam tiap buku (untuk baseline terpopuler dan analisis bias popularitas/coverage).

## Catatan kualitas data
- Duplikat (mahasiswa, buku) dibuang oleh kode awal: 320 -> 295 transaksi.
- Riwayat per mahasiswa 6-8 buku (rata-rata 7,38).
- 7 dari 120 buku tidak pernah dipinjam (bahan analisis "buku yang tidak pernah direkomendasikan").
- Pemetaan id asli -> pseudonim ada di `rahasia/kunci_pseudonim.csv`, **tidak boleh di-commit**.
