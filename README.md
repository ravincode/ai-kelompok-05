# Sistem Rekomendasi Buku Perpustakaan Informatika — Kelompok 5

Proyek akhir mata kuliah **Kecerdasan Buatan**, S1 Informatika, Universitas Negeri Padang.

BookRec merekomendasikan 5 buku per mahasiswa dari riwayat peminjamannya dengan *content-based filtering* (TF-IDF + *cosine similarity*), lalu menjaga keberagaman topik dengan *re-ranking* maksimal 3 buku per topik. Identitas mahasiswa disamarkan (pseudonimisasi HMAC-SHA256), dan aplikasi web Flask menampilkan alasan setiap rekomendasi.

**Video demo:** [Tonton di Google Drive](https://drive.google.com/file/d/1DhShrMw6vACnFbVPS6Owj1_SbxHcHwy7/view?usp=drive_link)

## Hasil utama (uji final, 40 mahasiswa)

| Model | HitRate@5 | Precision@5 topik | Topik per 5 rekomendasi | Coverage katalog |
|---|---|---|---|---|
| E0 Baseline populer | 0,025 | 0,165 | 4,92 | 5,8% |
| E1 TF-IDF standar | 0,225 | 1,000 | 1,12 | 72,5% |
| **E5 Model final** | **0,225** | **0,810** | **2,33** | **75,0%** |

Kelima target proyek tercapai: HitRate@5 ≥ 0,20, keberagaman ≥ 2,0 topik, coverage ≥ 45%, aplikasi lulus 6 dari 6 skenario uji, dan privasi riwayat terjaga. Uji coba oleh 5 pengguna memberi rata-rata penilaian 4,46 dari 5. Rincian: [`results/hasil_evaluasi.md`](results/hasil_evaluasi.md).

## Menjalankan aplikasi

Membutuhkan **Python 3.10+** (diuji dengan Python 3.12).

```bash
git clone https://github.com/ravincode/ai-kelompok-05.git
cd ai-kelompok-05

python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows PowerShell
# source .venv/bin/activate       # Linux / macOS

pip install -r requirements.txt
python src/app.py
```

Buka `http://127.0.0.1:5000`. Di Windows, aplikasi juga bisa dijalankan dengan klik dua kali `run.bat`.

Contoh ID mahasiswa (pseudonim) untuk mencoba: `MHS-06379389`.

## API

| Endpoint | Fungsi |
|---|---|
| `GET /rekomendasi/<id_mhs>` | 5 rekomendasi beserta alasan. Tambahkan `?personal=0` untuk mode non-personal. ID tidak terdaftar → 404 |
| `GET /buku/<id_buku>/mirip` | 5 buku dengan isi paling mirip |
| `GET /cari?q=<kata kunci>` | Pencarian buku berdasarkan judul, topik, atau deskripsi |
| `GET /health` | Pemeriksaan status aplikasi |

Setiap permintaan dicatat di tabel `log_rekomendasi` (SQLite) **tanpa judul buku**, dan ID yang tidak terdaftar tidak disimpan.

## Menjalankan pengujian dan evaluasi

```bash
python -m pytest tests -v          # 6 skenario uji + uji integrasi (13 lulus, 1 xpass)
python src/test_model.py           # uji fungsi model
python src/evaluate.py             # tabel E0–E6, validasi, dan uji final
python src/error_analysis.py       # analisis kesalahan model final
python src/analisis_etika.py       # analisis filter bubble dan bias popularitas + gambar
```

Skrip evaluasi menulis ulang berkas di `results/` dan `reports/`; angkanya sama dengan versi di repository. Setelah mencoba aplikasi atau tes, jalankan `git restore database/perpustakaan.db` agar log percobaan tidak ikut ter-commit.

> **Jangan jalankan `scripts/siapkan_data.py`** tanpa folder `rahasia/` milik Data Engineer. Tanpa kunci rahasia yang sama, skrip akan membuat pseudonim baru dan hasil evaluasi tidak lagi cocok.

### Eksperimen Skalabilitas 400 Mahasiswa

Untuk menindaklanjuti pengujian skala besar (400 mahasiswa, 2.967 transaksi bersih, katalog tetap 120 buku) tanpa mengubah dataset lama 40 mahasiswa maupun artefak `models/recommender_model.joblib`, jalankan 3 skrip berikut secara berurutan dari root proyek:

```bash
python src/siapkan_data_400.py
python src/evaluasi_400.py
python src/bandingkan_40_vs_400.py
```

Laporan perbandingan lengkap dan grafik monokrom 40 vs 400 mahasiswa tersedia di [`results/eksperimen_400/perbandingan_40_vs_400.md`](results/eksperimen_400/perbandingan_40_vs_400.md) serta [`results/eksperimen_400/grafik_perbandingan_40_vs_400.png`](results/eksperimen_400/grafik_perbandingan_40_vs_400.png).

## Struktur folder

```text
.
├── data/
│   ├── raw/katalog_buku.csv              # katalog mentah (sintetis, seed 5)
│   └── clean/                            # katalog diperkaya, riwayat pseudonim, mahasiswa
├── database/
│   ├── perpustakaan.db                   # SQLite: buku, mahasiswa, peminjaman, log
│   └── perpustakaan_mysql.sql            # versi MySQL/MariaDB (opsional)
├── scripts/siapkan_data.py               # penyiapan data, pseudonimisasi, validasi
├── src/
│   ├── recommender.py                    # model TF-IDF, re-ranking, cold start
│   ├── evaluate.py                       # eksperimen E0–E6, skema latih–validasi–uji
│   ├── error_analysis.py                 # analisis kesalahan
│   ├── analisis_etika.py                 # analisis filter bubble dan bias popularitas
│   ├── app.py                            # aplikasi Flask
│   └── test_model.py                     # uji fungsi model
├── templates/, static/                   # antarmuka web
├── tests/                                # 6 skenario uji (pytest) dan uji integrasi
├── models/recommender_model.joblib       # artefak model final E5
├── results/                              # hasil evaluasi dan analisis kesalahan
├── reports/                              # analisis etika, gambar, model card
├── docs/                                 # laporan teknis, slide, charter, desain, Kanban, logbook
├── requirements.txt
└── run.bat
```

## Dokumen

| Dokumen | Lokasi |
|---|---|
| Laporan teknis lengkap (Bab 1–6) | [`docs/Laporan Teknis Kelompok 5.pdf`](docs/) |
| Slide presentasi akhir | [`docs/Presentasi Akhir Kelompok 5.pdf`](docs/) |
| Project charter, dokumen desain, Kanban | [`docs/01_project_charter.md`](docs/01_project_charter.md), [`docs/02_dokumen_desain.md`](docs/02_dokumen_desain.md), [`docs/03_kanban.md`](docs/03_kanban.md) |
| Kamus data | [`docs/kamus_data.md`](docs/kamus_data.md) |
| Laporan uji dan uji pengguna | [`docs/laporan_uji.md`](docs/laporan_uji.md), [`docs/hasil_uji_pengguna.md`](docs/hasil_uji_pengguna.md) |
| Model card dan analisis etika | [`reports/model_card.md`](reports/model_card.md), [`reports/analisis_etika.md`](reports/analisis_etika.md) |
| Logbook harian | [`docs/logbook/`](docs/logbook/) |

Papan Kanban utama ada di Trello (sejak 7 Desember 2026); setiap kartu ditautkan ke commit di repository ini.

## Tim

| Anggota | Peran | Tanggung jawab utama |
|---|---|---|
| Apriliano Akhmad | Ketua / Project Manager | Charter, desain, Kanban, laporan Bab 1, 2, 6, slide, rilis `v1.0` |
| Ishawal Zulkaedah Putri | Data Engineer | Penyiapan data, pengayaan deskripsi, pseudonimisasi, database, kamus data, Bab 3 bagian data |
| Rachel Vindelito Ramadhan | Model Engineer | Baseline, TF-IDF, eksperimen E0–E6, skema latih–validasi–uji, analisis kesalahan, Bab 3–4 |
| Aziz Febrian Chairy | App / Integration Engineer | Aplikasi Flask, antarmuka web, log SQLite, video demo |
| Muhammad Aqsha Putra Rifani | QA & Ethics Officer | 6 skenario uji, uji coba pengguna, analisis etika, model card, Bab 5 |

## Batasan

Data bersifat sintetis (120 buku, 295 peminjaman, 40 mahasiswa), aplikasi belum memiliki login, dan hasil belum diuji dengan data perpustakaan sungguhan.
