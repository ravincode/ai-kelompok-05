# Laporan Pengujian Aplikasi — Kelompok 5

**Sistem Rekomendasi Buku Perpustakaan Informatika**
Penguji: Muhammad Aqsha Putra Rifani (QA & Ethics Officer) · Tanggal uji: Rabu, 9 Desember 2026
Versi yang diuji: aplikasi Flask `src/app.py` (commit `c802506`, Aziz) dengan model `models/recommender_model.joblib`

---

## 1. Lingkungan dan cara menjalankan

| Komponen | Versi |
|---|---|
| Sistem operasi | Windows 11 |
| Python | 3.12.10 |
| Pytest | 9.2.0 |

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install pytest
python -m pytest tests -v
```

Uji otomatis di `tests/test_skenario.py` memakai **salinan database sementara**, sehingga log uji tidak mengubah `database/perpustakaan.db` milik repository.

## 2. Hasil enam skenario uji

| No | Skenario | Masukan | Hasil yang diharapkan | Hasil | Status |
|---|---|---|---|---|---|
| 1 | Mahasiswa aktif | `id_mhs` dengan riwayat | 5 buku belum pernah dipinjam + alasan | 5 buku, tidak ada yang sudah dipinjam, setiap buku punya alasan "Karena Anda meminjam …" | ✅ Lulus |
| 2 | Mahasiswa baru (cold start) | `id_mhs` terdaftar tanpa riwayat | Rekomendasi populer beragam, tidak error | Aplikasi menjawab **404 "tidak ditemukan"**. Logika cold start di model sudah benar (diuji langsung: 5 buku dari 5 topik), tetapi belum tersambung ke Flask | ❌ **Gagal** (T1) |
| 3 | id tidak dikenal | `/rekomendasi/X999` | HTTP 404 dengan pesan jelas | 404, pesan "Mahasiswa dengan ID X999 tidak ditemukan." | ✅ Lulus |
| 4 | Buku serupa | `/buku/B001/mirip` | 5 buku dengan topik/deskripsi terkait | 5 buku, minimal 3 dari topik yang sama; buku tak dikenal (`B999`) menghasilkan 404 | ✅ Lulus |
| 5 | Keberagaman | Seluruh 40 mahasiswa | Setelah re-ranking minimal 2 topik | Seluruh 40 mahasiswa mendapat ≥ 2 topik; `?personal=0` memberi mode non-personal | ✅ Lulus |
| 6 | Log tersimpan | 5 permintaan | 5 baris log tanpa judul buku | 5 baris tercatat (waktu, endpoint, id pseudonim/id buku, jumlah hasil, status HTTP); tidak ada kolom maupun isi judul buku | ✅ Lulus |

**Ringkasan otomatis (pytest):** 13 lulus, 1 gagal yang sudah diketahui (ditandai `xfail`, yaitu skenario 2). Termasuk 5 uji dari `tests/test_app.py` buatan App Engineer.

## 3. Uji manual antarmuka

Dicoba di browser (`http://127.0.0.1:5000`) dengan id `MHS-06379389`: muncul 5 rekomendasi dari 2 topik (pemrograman web dan grafika multimedia) beserta alasan dan tombol "Cari yang mirip". id `X999` menampilkan pesan tidak ditemukan.

## 4. Daftar temuan

| Kode | Temuan | Dampak | Tingkat | PIC | Status |
|---|---|---|---|---|---|
| T1 | Mahasiswa baru yang terdaftar di tabel `mahasiswa` tetapi belum ada di artefak model mendapat 404, bukan rekomendasi cold start | Skenario 2 panduan tidak terpenuhi lewat aplikasi | **Tinggi** | Aziz (dibantu Rachel) | Terbuka |
| T2 | `tests/test_app.py` menulis log ke `database/perpustakaan.db` asli setiap kali dijalankan | Database repository berubah setiap uji dan bisa ikut ter-commit | Sedang | Aziz | Terbuka |
| T3 | Hasil rekomendasi tampil di bawah bagian "Pencarian buku", sehingga setelah klik "Cari rekomendasi" pengguna tidak melihat perubahan tanpa scroll | Pengguna mengira aplikasi tidak bekerja | Sedang | Aziz | Terbuka |
| T4 | Skor di antarmuka memakai titik desimal (0.489) | Tidak konsisten dengan laporan yang memakai koma (Modul 10) | Rendah | Aziz | Terbuka |
| T5 | `requirements.txt` tanpa nomor versi dan tanpa `pytest` | Hasil bisa berbeda di laptop lain; uji tidak bisa langsung dijalankan | Sedang | Aziz (kartu K39) | Terbuka |

**Saran perbaikan T1:** di `src/app.py` fungsi `rekomendasi()`, bila mahasiswa ada di database tetapi tidak dikenal model, panggil `get_recommendations(id_mhs, k=5, histori_override=[])`. Setelah diperbaiki, tanda `xfail` pada `test_s2_...` dihapus.

**Saran perbaikan T2:** gunakan salinan database sementara di `test_app.py`, seperti di `tests/test_skenario.py` (fixture `db_uji`).

## 5. Kesimpulan

Lima dari enam skenario lulus. Fungsi inti (rekomendasi personal dengan alasan, buku serupa, penanganan id tidak dikenal, keberagaman minimal 2 topik, dan log tanpa judul buku) sudah berjalan. Satu skenario (cold start) gagal dan menjadi prioritas perbaikan sebelum demo CP3 (10 Desember). Uji ulang dilakukan setelah perbaikan T1–T5.
