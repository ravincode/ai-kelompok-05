# Sistem Rekomendasi Buku Perpustakaan Informatika — Kelompok 5

Proyek Akhir Mata Kuliah **Artificial Intelligence** (S1 Informatika, Fakultas Teknik, Universitas Negeri Padang).  
Sistem ini mengimplementasikan rekomendasi buku perpustakaan berbasis konten (*Content-Based Filtering* menggunakan TF-IDF dan *cosine similarity*) dengan perhatian khusus pada keberagaman topik (*anti-filter bubble*), penanganan mahasiswa baru (*cold start*), dan privasi riwayat peminjaman (pseudonimisasi `id_mhs`).

## Struktur Folder Proyek

```text
.
├── .gitignore
├── README.md
├── requirements.txt
├── data/
│   ├── raw/
│   │   ├── katalog_buku.csv               # Katalog buku mentah (sintetis, seed 5)
│   │   └── riwayat_pinjam.csv             # TIDAK di-commit (berisi id asli); dibuat lokal oleh scripts/siapkan_data.py
│   └── clean/
│       ├── katalog_buku_diperkaya.csv     # Katalog buku dengan deskripsi diperkaya
│       ├── riwayat_pinjam_pseudonim.csv   # Riwayat peminjaman dengan id_mhs pseudonim
│       └── mahasiswa.csv                  # Daftar mahasiswa & topik favorit (khusus evaluasi)
├── database/
│   ├── perpustakaan.db                    # Basis data SQLite (katalog, riwayat, & log API)
│   └── perpustakaan_mysql.sql             # Dump SQL opsional untuk MySQL/MariaDB
├── docs/
│   ├── kamus_data.md                      # Kamus data tabel, kolom, dan batasan integritas
│   └── README_DATA.md                     # Dokumentasi paket data
├── scripts/
│   └── siapkan_data.py                    # Skrip penyiapan & validasi data
├── src/                                   # Kode model, evaluasi, Flask REST API, dan pengujian
├── models/                                # Artefak model/vectorizer terlatih (.joblib)
└── results/                               # Tabel hasil evaluasi model dan analisis kesalahan
```

## Instalasi Environment

Pastikan **Python 3.10+** sudah terpasang (diuji dengan Python 3.12), lalu jalankan perintah berikut dari root proyek:
```bash
# Opsional: buat dan aktifkan virtual environment
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux / macOS
# source .venv/bin/activate

# Pasang library inti
pip install -r requirements.txt
```

## Pembagian Peran Tim (5 Anggota)

| Peran | Tanggung Jawab Utama |
|---|---|
| **Ketua / PM** | Merumuskan kebutuhan bersama pustakawan (simulasi), menyusun Project Charter, mengelola papan Kanban & logbook, serta finalisasi laporan teknis, slide, video demo, dan rilis `v1.0`. |
| **Data Engineer** | Menyiapkan katalog & riwayat peminjaman, pengayaan deskripsi buku, pseudonimisasi `id_mhs`, penyusunan kamus data, dan database SQLite/MySQL. |
| **Model Engineer** | Membangun baseline terpopuler & TF-IDF, mengembangkan varian representasi teks, evaluasi *leave-one-out* (HitRate@5, Precision@5, keberagaman, *coverage*), *re-ranking* keberagaman, dan *cold start*. |
| **App / Integration Engineer** | Membangun REST API Flask (`GET /rekomendasi/<id_mhs>` dan `GET /buku/<id_buku>/mirip`), antarmuka pencarian sederhana, penjelasan alasan rekomendasi, dan pencatatan log SQLite. |
| **QA & Ethics Officer** | Menjalankan 6 skenario uji aplikasi (termasuk *cold start* dan privasi log), uji coba pengguna, analisis *filter bubble* & bias popularitas, serta penyusunan Model Card. |
