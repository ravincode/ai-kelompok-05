# Logbook — Apriliano Akhmad (Ketua / PM)

### Senin, 30 November 2026
- **Dikerjakan:** Memimpin kick-off kelompok; diskusi dan pembagian peran lima anggota (Ketua/PM, Data Engineer, Model Engineer, App Engineer, QA & Ethics), lalu mengumumkan susunan peran ke grup.
- **Hasil / bukti:** Foto diskusi pembagian peran ![Kick-off 30 Nov](kickoff_30nov.jpg); tabel peran di `README.md` dan `docs/01_project_charter.md` bagian 9.
- **Kendala:** Simulasi wawancara pustakawan belum didokumentasikan pada hari ini.
- **Rencana besok:** Menyusun Project Charter (L1).
- **Durasi:** 1 jam

### Selasa, 1 Desember 2026
- **Dikerjakan:** Belum ada kemajuan pada luaran PM.
- **Hasil / bukti:** —
- **Kendala:** Bertabrakan dengan tenggat tugas mata kuliah lain, sehingga Project Charter (L1) belum selesai sesuai jadwal.
- **Rencana besok:** Mengejar Project Charter dan menyiapkan CP1.
- **Durasi:** 0 jam

### Rabu, 2 Desember 2026
- **Dikerjakan:** Koordinasi CP1 bersama kelompok; Rachel membuat repository `ai-kelompok-05`.
- **Hasil / bukti:** Repository `ai-kelompok-05` (kartu K03).
- **Kendala:** Dokumen PM masih tertunda karena tugas mata kuliah lain.
- **Rencana besok:** Menyelesaikan L1, L2, dan L3 sekaligus.
- **Durasi:** 1 jam

### Kamis, 3 Desember 2026
- **Dikerjakan:**
  - Meninjau seluruh isi repository dan menjalankan ulang `src/evaluate.py` serta `src/test_model.py` untuk memastikan hasil Data dan Model Engineer dapat direproduksi.
  - Menyusun Project Charter (L1): kebutuhan K1–K9, tujuan, ruang lingkup, RACI, risiko.
  - Menyusun dokumen desain dan rencana eksperimen (L2), lalu merevisi bagian log SQLite agar sesuai skema database dari Data Engineer; mengekspor dokumen desain ke PDF.
  - Membuat papan Kanban "Kanban Kelompok 5" di GitHub Projects (39 kartu dalam 5 kolom) dan memastikan papan dapat dilihat publik.
  - Membuat template logbook harian dan panduan kontribusi Git (`CONTRIBUTING.md`).
- **Hasil / bukti:** Kartu K02, K04, K05, K06; commit `docs: project charter (L1)`, `docs: dokumen desain dan rencana eksperimen (L2)`, `docs: daftar kartu kanban (L3)`, `docs: template dan logbook harian PM (L3)`, `docs: panduan kontribusi git`, `docs: samakan skema log dengan database`; papan https://github.com/users/ravincode/projects/2/views/1
- **Kendala:**
  - Mulai terlambat karena tugas mata kuliah lain; L1 dikerjakan melewati tenggat 1 Desember.
  - Temuan review repository: (1) model terbaik dipilih dari data uji, perlu split validasi (K16); (2) data raw ber-id asli ikut di repo sehingga 30 dari 40 pseudonim dapat dicocokkan ulang (K11); (3) angka coverage baseline tidak konsisten, 5,8% vs 6,7% (K38); (4) aplikasi Flask belum dimulai (K20–K24); (5) Aziz dan Aqsha belum memiliki commit.
  - Pekerjaan data Ishawal di-commit lewat akun Rachel, sehingga perlu dicatat di kartu dan logbook.
- **Rencana besok:** Mengunggah temuan review ke grup sebagai bahan stand-up; memastikan semua anggota membuat logbook dari akun sendiri; memantau kartu K11, K16, K38; meminta Aziz mulai kerangka Flask.
- **Durasi:** 6 jam
