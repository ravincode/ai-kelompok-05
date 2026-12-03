# Project Charter — Sistem Rekomendasi Buku Perpustakaan Informatika

**Kelompok 5 · Artificial Intelligence · S1 Informatika, Fakultas Teknik, Universitas Negeri Padang**
Dosen: Dr. Yeka Hendriyani, S.Kom., M.Kom · Disusun oleh: Apriliano Akhmad (Ketua / PM)
Versi 1.0 · Periode proyek: Senin, 30 November – Senin, 14 Desember 2026

---

## 1. Latar Belakang

Perpustakaan Informatika memiliki ratusan judul buku, tetapi mahasiswa sering kesulitan menemukan buku yang relevan dengan minat atau mata kuliahnya. Pencarian manual berbasis judul tidak membantu mahasiswa menemukan buku yang *belum* ia ketahui. Daftar "buku terpopuler" juga tidak personal dan cenderung hanya menonjolkan segelintir judul (bias popularitas).

Proyek ini membangun sistem rekomendasi **content-based** yang menyarankan 5 buku per mahasiswa berdasarkan riwayat peminjamannya. Sistem dirancang agar tetap beragam (tidak menjebak mahasiswa pada satu topik / *filter bubble*) dan menjaga kerahasiaan riwayat bacaan.

## 2. Pertanyaan Mendasar

> Bagaimana merekomendasikan buku yang relevan berdasarkan riwayat peminjaman, lebih baik daripada sekadar buku terpopuler, tanpa membuat rekomendasi monoton dan tanpa membuka riwayat bacaan mahasiswa?

## 3. Rumusan Masalah (terukur)

1. Berapa **HitRate@5** dan **Precision@5 (topik favorit)** rekomendasi content-based TF-IDF dibandingkan baseline buku terpopuler pada evaluasi *leave-one-out*?
2. Bagaimana pengaruh representasi teks (judul vs deskripsi, bobot judul, n-gram (1,2), deskripsi diperkaya) terhadap keempat metrik?
3. Bagaimana menyeimbangkan relevansi (HitRate@5, Precision@5) dengan keberagaman (jumlah topik berbeda dalam 5 rekomendasi) dan coverage katalog?

## 4. Tujuan Proyek

| No | Tujuan | Ukuran keberhasilan |
|---|---|---|
| T1 | Rekomendasi lebih relevan dari baseline populer | HitRate@5 model final > baseline dan ≥ 0,20 |
| T2 | Rekomendasi tidak monoton | Rata-rata topik berbeda per 5 rekomendasi ≥ 2,0 |
| T3 | Mengurangi bias popularitas | Coverage katalog ≥ 45% |
| T4 | Sistem dapat dipakai | Aplikasi Flask lulus ≥ 5 dari 6 skenario uji |
| T5 | Privasi terjaga | `id_mhs` dipseudonimkan; log tanpa judul buku; opsi personalisasi dapat dimatikan |

## 5. Ruang Lingkup

**Termasuk (in scope)**
- Data sintetis dari kode awal: 120 buku (8 topik), 295 transaksi dari 40 mahasiswa.
- Pengayaan deskripsi buku dan pseudonimisasi `id_mhs`.
- Baseline terpopuler, content-based TF-IDF + cosine similarity, minimal dua varian dan dua perbaikan (representasi teks, bobot riwayat terbaru, re-ranking keberagaman, cold start).
- Evaluasi *leave-one-out* dengan HitRate@5, Precision@5, keberagaman, dan coverage.
- Aplikasi Flask: `GET /rekomendasi/<id_mhs>`, `GET /buku/<id_buku>/mirip`, antarmuka pencarian sederhana, log SQLite.
- Model card, analisis filter bubble dan bias popularitas, laporan teknis, slide, video demo.

**Tidak termasuk (out of scope)**
- Integrasi dengan sistem perpustakaan UNP yang sebenarnya atau data mahasiswa sungguhan.
- Collaborative filtering dan deep learning (di luar Modul 5).
- Autentikasi/login produksi. Kepemilikan akun disimulasikan dengan `id_mhs`.
- Deployment publik ke server.

## 6. Pemangku Kepentingan

| Pemangku kepentingan | Kebutuhan utama |
|---|---|
| Mahasiswa pengunjung perpustakaan | Menemukan buku relevan dengan cepat; riwayat bacaan tidak terlihat orang lain |
| Pustakawan | Koleksi lebih merata terpakai (tidak hanya buku populer); alasan rekomendasi dapat dijelaskan |
| Dosen pengampu | Luaran L1–L7 tepat waktu; metodologi evaluasi benar; etika dipenuhi |

## 7. Kebutuhan Hasil Simulasi Wawancara (30 November 2026)

| Kode | Kebutuhan | Sumber | Prioritas |
|---|---|---|---|
| K1 | Menampilkan 5 rekomendasi buku yang belum pernah dipinjam | Mahasiswa | Wajib |
| K2 | Setiap rekomendasi disertai alasan ("karena Anda meminjam …") | Mahasiswa, pustakawan | Wajib |
| K3 | Mencari buku serupa dengan buku tertentu | Mahasiswa | Wajib |
| K4 | Mahasiswa baru tetap mendapat rekomendasi | Pustakawan | Wajib |
| K5 | Rekomendasi tidak semuanya dari satu topik | Pustakawan | Wajib |
| K6 | Riwayat dan rekomendasi hanya dilihat pemilik akun | Mahasiswa | Wajib |
| K7 | Personalisasi dapat dimatikan | Mahasiswa | Wajib |
| K8 | Pustakawan dapat melihat statistik pemakaian tanpa data pribadi | Pustakawan | Opsional |
| K9 | Pencarian buku berdasarkan kata kunci | Mahasiswa | Wajib |

## 8. Luaran dan Jadwal

| Kode | Luaran | Batas waktu (23.59 WIB) | PIC |
|---|---|---|---|
| L1 | Project Charter | Sel, 1 Des 2026 | Ketua / PM |
| CP1 | Persetujuan topik (daring) | Rab, 2 Des 2026 | Semua |
| L2 | Dokumen desain + repository | Kam, 3 Des 2026 | Ketua / PM |
| L3 | Kanban + logbook | Kam, 3 Des 2026 | Ketua / PM |
| L4 | Progres 1: populer vs TF-IDF | Min, 6 Des 2026 | Model Engineer |
| CP2 | Presentasi progres 5 menit | Sen, 7 Des 2026 | Semua |
| L5 | Progres 2 + demo internal (CP3) | Kam, 10 Des 2026 | QA & Ethics |
| L6 | Laporan, slide, video, repo tag `v1.0` | Sab, 12 Des 2026 | Semua (PIC: PM) |
| L7 | Presentasi akhir + refleksi + peer assessment | Sen, 14 Des 2026 | Semua |

## 9. Tim dan Tanggung Jawab

| Peran | Nama | Tanggung jawab utama |
|---|---|---|
| Ketua / PM | Apriliano Akhmad | Kebutuhan, charter, desain, Kanban, logbook, laporan teknis, koordinasi rilis |
| Data Engineer | Ishawal Zulkaedah Putri | Katalog dan riwayat, pengayaan deskripsi, pseudonimisasi, kamus data, database |
| Model Engineer | Rachel Vindelito Ramadhan | Baseline, TF-IDF, varian, evaluasi leave-one-out, re-ranking, cold start |
| App / Integration Engineer | Aziz Febrian Chairy | Flask API, antarmuka pencarian, alasan rekomendasi, log SQLite |
| QA & Ethics Officer | Muhammad Aqsha Putra Rifani | Skenario uji, uji pengguna, analisis filter bubble dan bias popularitas, model card |

**Matriks RACI ringkas** (R = mengerjakan, A = penanggung jawab akhir, C = dimintai masukan, I = diberi tahu)

| Luaran | PM | Data | Model | App | QA |
|---|---|---|---|---|---|
| Charter, desain, Kanban (L1–L3) | A/R | C | C | C | C |
| Data dan kamus data | I | A/R | C | I | C |
| Model dan evaluasi (L4) | C | C | A/R | I | C |
| Aplikasi Flask | C | I | C | A/R | C |
| Uji, etika, model card (L5) | C | I | C | C | A/R |
| Laporan, slide, video (L6) | A/R | R | R | R | R |

## 10. Asumsi dan Batasan

- Data bersifat sintetis (seed 5). Hasil evaluasi menggambarkan perilaku metode, bukan kinerja pada perpustakaan sungguhan.
- Deskripsi sintetis memuat nama topik, sehingga Precision@5 topik cenderung tinggi secara artifisial.
- Setiap mahasiswa hanya memiliki ±7 buku riwayat; hanya satu buku uji per mahasiswa, sehingga HitRate@5 memiliki variansi besar (satu hit = 0,025).
- Pertemuan tatap muka pada hari Senin; koordinasi harian melalui grup WhatsApp dan papan Kanban.

## 11. Risiko Awal

| Risiko | Kemungkinan | Dampak | Mitigasi |
|---|---|---|---|
| Anggota berhalangan / tugas mata kuliah lain bertumpuk | Sedang | Tinggi | Setiap luaran punya PIC dan cadangan; stand-up harian; kartu Kanban dipantau PM |
| Target HitRate@5 sulit dicapai pada data kecil | Tinggi | Sedang | Laporkan batas teoretis dan analisis penyebab secara jujur (diizinkan panduan bagian 10) |
| Data leakage saat menyetel parameter | Sedang | Tinggi | Pemilihan varian memakai split validasi; data uji dipakai sekali di akhir |
| Re-identifikasi pseudonim | Rendah | Tinggi | HMAC-SHA256 + salt rahasia di luar repo; data mentah ber-id asli tidak dipublikasikan |
| Aplikasi gagal berjalan saat demo | Sedang | Tinggi | `requirements.txt` terkunci versi; video demo sebagai cadangan; gladi 13 Des |
| Kontribusi Git tidak merata | Sedang | Sedang | Alur branch + Pull Request per anggota (lihat `CONTRIBUTING.md`) |

## 12. Persetujuan

| Nama | Peran | Tanggal | Tanda tangan |
|---|---|---|---|
| Apriliano Akhmad | Ketua / PM | 1 Desember 2026 | |
| Dr. Yeka Hendriyani, S.Kom., M.Kom | Dosen pengampu | | |
