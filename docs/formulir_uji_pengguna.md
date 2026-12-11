# Formulir dan Panduan Uji Coba Pengguna BookRec

_Disusun oleh Muhammad Aqsha Putra Rifani (QA & Ethics Officer), Kelompok 5, 11 Desember 2026._

## 1. Tujuan

Mengetahui apakah mahasiswa dapat memakai aplikasi BookRec tanpa bantuan, apakah alasan rekomendasi mudah dipahami, dan apakah pengguna merasa privasinya terjaga. Target: 5 pengguna (mahasiswa di luar Kelompok 5).

## 2. Persiapan

- Aplikasi dijalankan di laptop penguji (`python src/app.py`, lalu buka `http://127.0.0.1:5000`).
- Catat versi aplikasi yang diuji, yaitu commit terakhir dari `git log -1 --format=%h`.
- Satu pengguna per sesi, sekitar 10 menit. Penguji hanya membacakan tugas dan tidak membantu, kecuali pengguna benar-benar buntu. Bantuan dicatat.
- Sebelum mulai, bacakan pernyataan persetujuan (bagian 3).

## 3. Pernyataan persetujuan (dibacakan dan dicantumkan di awal formulir)

> Uji coba ini menilai aplikasi, bukan kemampuan Anda. Data yang dipakai aplikasi adalah data simulasi. Formulir tidak meminta nama, NIM, atau kontak. Jawaban hanya dipakai untuk laporan proyek mata kuliah Kecerdasan Buatan dan dapat dihentikan kapan saja.

## 4. Tugas untuk pengguna

| No | Tugas yang dibacakan | Dianggap berhasil bila |
|---|---|---|
| 1 | "Carilah buku tentang jaringan komputer." | Hasil pencarian buku jaringan muncul |
| 2 | "Pilih kategori Basis Data, lalu buka detail salah satu buku." | Dialog detail buku terbuka |
| 3 | "Mintalah rekomendasi untuk mahasiswa dengan ID MHS-06379389, lalu jelaskan kenapa buku pertama direkomendasikan." | Pengguna menyebut alasan "Karena Anda meminjam …" |
| 4 | "Carilah buku yang mirip dengan salah satu buku rekomendasi." | Daftar buku mirip muncul |
| 5 | "Mintalah rekomendasi lagi, tetapi tanpa memakai riwayat peminjaman." | Pengguna mencentang opsi non-personal |

## 5. Pertanyaan formulir (Google Form)

**Bagian A: Latar belakang (tanpa identitas)**

1. Program studi: Informatika / Pendidikan Teknik Informatika / Lainnya
2. Seberapa sering Anda meminjam buku di perpustakaan? Tidak pernah / Kadang-kadang (1–2 kali per semester) / Sering (lebih dari 2 kali per semester)

**Bagian B: Hasil tugas** (diisi penguji, pilihan: Berhasil sendiri / Berhasil dengan bantuan / Tidak berhasil)

3. Tugas 1: mencari buku
4. Tugas 2: membuka detail buku
5. Tugas 3: meminta rekomendasi dan menjelaskan alasannya
6. Tugas 4: mencari buku mirip
7. Tugas 5: rekomendasi tanpa riwayat

**Bagian C: Penilaian** (skala 1 = sangat tidak setuju sampai 5 = sangat setuju)

8. Aplikasi ini mudah digunakan.
9. Alasan "Karena Anda meminjam …" membantu saya memahami mengapa buku direkomendasikan.
10. Buku yang direkomendasikan terlihat relevan dengan riwayat peminjaman mahasiswa tersebut.
11. Rekomendasi tidak hanya berasal dari satu topik saja.
12. Saya merasa privasi riwayat peminjaman terjaga (misalnya ada pilihan mematikan personalisasi).
13. Tampilan aplikasi menarik dan rapi.
14. Saya mau memakai aplikasi seperti ini di perpustakaan kampus.

**Bagian D: Pertanyaan terbuka**

15. Bagian mana yang paling membingungkan?
16. Apa saran Anda untuk aplikasi ini?

## 6. Cara merangkum hasil

Ekspor jawaban Google Form ke CSV (tab **Responses** → ikon **Sheets** → **File → Download → CSV**), lalu rangkum di `docs/hasil_uji_pengguna.md`: tingkat keberhasilan per tugas, rata-rata skor tiap pernyataan, temuan dari jawaban terbuka, dan tindak lanjutnya.
