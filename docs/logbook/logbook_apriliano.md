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

### Jumat, 4 Desember 2026
- **Dikerjakan:**
  - Menuntaskan L1 (Project Charter), L2 (dokumen desain + repository), dan L3 (Kanban + logbook) di repository dan papan Kanban; memindahkan kartu K04, K05, K06 ke Done.
  - Mengirim stand-up dan daftar tugas mingguan ke grup berdasarkan hasil review repository (K11, K16, K38, K20–K24, K25–K27).
  - Membagikan panduan logbook dan Kanban (PDF) kepada anggota; memantau pembuatan logbook anggota.
  - Memantau pengerjaan K11 oleh Ishawal (hapus data mentah ber-id asli, `.gitignore`, README).
- **Hasil / bukti:** Kartu K04, K05, K06 (Done); K11 (In review); issue #2 untuk kartu K18; logbook Ishawal dan Aziz masuk ke repository.
- **Kendala:** Logbook Rachel dan Aqsha belum ada; aplikasi Flask belum dimulai.
- **Rencana besok:** Review hasil K11, K16, dan K38; mengingatkan anggota yang belum membuat logbook; mulai menyusun slide CP2.
- **Durasi:** 2 jam

### Sabtu, 5 Desember 2026
- **Dikerjakan:**
  - Review K11 (Ishawal): `data/raw/riwayat_pinjam.csv` sudah terhapus, `.gitignore` dan README sudah diperbarui.
  - Review K16 dan K38 (Rachel): pemilihan model kini memakai data validasi (buku kedua terakhir), uji final dijalankan sekali pada buku terakhir; model terpilih E5 (re-ranking maks 3/topik) dengan HitRate@5 = 0,225, keberagaman dan coverage memenuhi target; angka coverage baseline sudah konsisten.
  - Memindahkan kartu K11, K16, K38 ke Done.
  - Mengecek status logbook dan commit semua anggota; mengingatkan Aqsha (belum ada commit) dan Aziz (logbook baru sampai 30 Nov, Flask belum dimulai).
  - Mulai menyusun slide presentasi progres CP2 (K19).
- **Hasil / bukti:** Kartu K11, K16, K38 (Done); K19 (In progress); commit Rachel `be6136a` (split validasi) dan `6c22cd2` (logbook Rachel).
- **Kendala:** Aqsha belum memiliki commit sama sekali; Flask (tenggat 9 Des) belum dimulai sehingga berisiko terlambat.
- **Rencana besok:** Memeriksa hasil L4 (Progres 1) dari Rachel di repository; menyelesaikan slide CP2.
- **Durasi:** 2 jam

### Minggu, 6 Desember 2026
- **Dikerjakan:**
  - Memeriksa hasil L4 Progres 1 (K18) dari Rachel di `results/hasil_evaluasi.md`: tabel baseline populer vs TF-IDF dengan 4 metrik pada skema latih–validasi–uji sudah lengkap; memindahkan K11, K16, K18, K38 ke Done.
  - Menyesuaikan pembagian bab laporan dengan Modul 10 (Abstrak, Bab 1 Pendahuluan, Bab 2 Tinjauan Pustaka, Bab 3 Metodologi, Bab 4 Hasil dan Pembahasan, Bab 5 Etika dan Privasi, Bab 6 Kesimpulan dan Saran): mengganti judul K30–K32, menambah kartu K40 (Bab 5) dan K41 (Bab 6 + Abstrak).
  - Menemukan nama model tidak konsisten ("Varian 3a" di `analisis_kesalahan.md` vs "E5" di `hasil_evaluasi.md`); membuat kartu K42 dan meminta Rachel menyeragamkannya.
  - Memperbarui `docs/03_kanban.md` (status per 6 Des) dan menghapus keterangan LMS di logbook PM.
  - Mengecek logbook anggota: kelima anggota sudah memiliki commit; logbook Aziz dan Aqsha baru berisi entri 30 November.
- **Hasil / bukti:** Kartu K11, K16, K18, K38 (Done); K19 (In progress); K40, K41, K42 (baru); commit "docs: perbarui status kanban per 6 Des sesuai Modul 10".
- **Kendala:** Aplikasi Flask (tenggat 9 Des) belum dimulai; logbook Aziz dan Aqsha belum dilengkapi.
- **Rencana besok:** Presentasi progres CP2; memantau K42 dan dimulainya Flask oleh Aziz.
- **Durasi:** 2 jam

### Senin, 7 Desember 2026
- **Dikerjakan:**
  - Mengikuti pertemuan CP2 di kelas; slide progres 7 halaman sudah disiapkan (dosen hanya meminta satu kelompok untuk presentasi).
  - Membuat papan Kanban di Trello sesuai arahan dosen: 7 kolom per peran, kartu tugas dari 30 Nov sampai 14 Des; mengundang semua anggota dan dosen.
  - Menyusun penjelasan intisari tiap peran (PM, DE, ME, IE, QA) dengan bahasa sederhana sesuai permintaan dosen.
  - Menandai K19 (slide CP2) selesai di `docs/03_kanban.md`.
- **Hasil / bukti:** Papan Trello "Kelompok 5 Artificial Intelligence"; commit "docs: tandai K19 slide CP2 selesai di kanban".
- **Kendala:** Aplikasi Flask (tenggat 9 Des) belum dimulai; K42 belum diperbaiki.
- **Rencana besok:** Melengkapi tanggal kartu Trello, mengintegrasikan GitHub dengan Trello, menulis notulen CP2.
- **Durasi:** 3 jam

### Selasa, 8 Desember 2026
- **Dikerjakan:**
  - Melengkapi papan Trello: tanggal tenggat di setiap kartu, status selesai, warna kolom, dan stiker.
  - Mengintegrasikan GitHub dengan Trello sesuai arahan dosen: memasang Power-Up GitHub, menghubungkan repository `ai-kelompok-05`, lalu menautkan commit dan pull request sebagai bukti ke setiap kartu yang sudah selesai (setelah dicek isi tiap commit).
  - Menambahkan komentar penjelasan pada kartu yang perlu konteks (pekerjaan Ishawal yang di-commit lewat akun Rachel, CP2, penamaan varian di PR #1, status K42).
  - Mengunggah slide CP2 versi PDF ke repository dan menulis notulen CP2.
- **Hasil / bukti:** Commit "docs: tambah slide progres CP2" (8c09539) dan "docs: notulen CP2 7 Des"; papan Trello dengan lampiran GitHub di kartu yang sudah selesai.
- **Kendala:** Flask belum ada di repository padahal tenggat besok; K42 belum diperbaiki Rachel; logbook beberapa anggota belum diperbarui.
- **Rencana besok:** Memastikan Flask selesai (bila perlu dibantu Rachel); menyiapkan uji coba endpoint untuk CP3; mulai laporan Bab 1 Pendahuluan.
- **Durasi:** 4 jam

### Rabu, 9 Desember 2026
- **Dikerjakan:**
  - Mengaudit repository terhadap daftar periksa panduan dan Modul 10, lalu membagi temuan perbaikan ke setiap anggota (cold start, requirements, penamaan E5, gambar hasil, logbook).
  - Memantau dan memverifikasi perbaikan: Flask dan perbaikan T1–T6 (Aziz), 6 skenario uji dan laporan uji (Aqsha), penyeragaman istilah E5 (Rachel).
  - Memperbarui papan Trello: lampiran commit dan status kartu App, QA, dan Model Engineer.
  - Memperbaiki dokumen: versi Python minimal di README, catatan perpindahan Kanban ke Trello, catatan skema validasi di dokumen desain.
- **Hasil / bukti:** Commit perbaikan README, `docs/03_kanban.md`, dan `docs/02_dokumen_desain.md`; papan Trello.
- **Kendala:** Analisis filter bubble dan model card (Aqsha) belum masuk menjelang CP3; logbook Ishawal belum diperbarui sejak 4 Des.
- **Rencana besok:** CP3 demo internal: menjadi penguji aplikasi dan mencatat bug; mulai laporan Bab 1 Pendahuluan.
- **Durasi:** 3 jam

### Kamis, 10 Desember 2026
- **Dikerjakan:**
  - Menyusun draf laporan Bab 1 Pendahuluan, Bab 2 Tinjauan Pustaka (5 penelitian terkait 2023–2025, sitasi APA 7th), Bab 6 Kesimpulan dan Saran, serta Abstrak.
  - Menyiapkan CP3 (demo internal): alur demo, pembagian peran saat demo, dan jawaban empat pertanyaan checkpoint.
  - Memantau progres repository: analisis filter bubble dan model card (Aqsha) masuk; tampilan web baru (Aziz) dicek dan temuan perbaikannya diteruskan ke App Engineer.
- **Hasil / bukti:** Draf laporan Bab 1, 2, 6, dan Abstrak; papan Trello.
- **Kendala:** Belum ada pengumuman jadwal CP3 dari dosen; Bab 3–4 belum masuk.
- **Rencana besok:** Menagih Bab 3 dan Bab 4; memantau uji coba pengguna.
- **Durasi:** 4 jam

### Jumat, 11 Desember 2026
- **Dikerjakan:** Menagih bab laporan ke setiap anggota dan memantau persiapan uji coba pengguna.
- **Kendala:** Bab 3 dan Bab 4 belum masuk sampai tenggat 11 Desember.
- **Rencana besok:** Menjalankan sesi uji coba pengguna.
- **Durasi:** 1 jam

### Sabtu, 12 Desember 2026
- **Dikerjakan:** Menjalankan sesi uji coba aplikasi dengan peserta (bersama Data Engineer); peserta mengisi Google Form uji coba pengguna.
- **Hasil / bukti:** Rekap `docs/hasil_uji_pengguna.md` (commit `1df2272`, disusun QA & Ethics Officer).
- **Kendala:** Laporan teknis belum dapat disatukan karena Bab 3 dan Bab 4 belum masuk.
- **Rencana besok:** Slide presentasi akhir, menyatukan laporan, README final, gladi.
- **Durasi:** 2 jam

### Minggu, 13 Desember 2026
- **Dikerjakan:**
  - Menyusun slide presentasi akhir (10 slide utama + 5 slide cadangan) sesuai aturan Modul 10: judul berupa kesimpulan, font minimal 18 pt, sekitar 30 kata per slide, naskah bicara setiap anggota di catatan pembicara.
  - Menagih dan memeriksa bab laporan: Bab 3 bagian data (Ishawal), Bab 3 bagian model dan Bab 4 (Rachel), Bab 5 (Aqsha); memperbaiki ketidakcocokan rujukan antara Bab 3.1 dan Bab 3.5/4.3, serta status temuan privasi log di Bab 5.
  - Membuat rilis v1.0 di GitHub sebagai versi final untuk presentasi akhir.
  - Menyatukan laporan teknis lengkap (sampul, daftar isi, Abstrak, Bab 1–6 dengan subbab 1.6 Sistematika Penulisan, Daftar Pustaka, Lampiran; 40 halaman).
  - Memperbarui README final: cara menjalankan aplikasi dan tes, endpoint API, struktur folder, daftar dokumen, tim, dan link video demo.
  - Memimpin gladi presentasi bersama seluruh anggota dengan stopwatch untuk memastikan durasi 10 menit.
- **Hasil / bukti:** Commit `cea641e` (Abstrak, Bab 1, 2, 6), `a8d1d37` (laporan teknis lengkap dan slide akhir), `ce3813c` (README final); papan Trello.
- **Kendala:** Beberapa bab masuk melewati tenggat, sehingga penyatuan laporan dilakukan di hari terakhir.
- **Rencana besok:** Presentasi akhir 10 menit dan tanya jawab; refleksi individu dan peer assessment.
- **Durasi:** 6 jam
