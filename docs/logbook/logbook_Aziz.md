# Logbook — Aziz Febrian Chairy (APP Integration)

### Senin, 30 November 2026
- **Dikerjakan:** Mengikuti kick-off kelompok dan pembagian peran; mendapat peran APP Integration (Flask /rekomendasi dan /buku/<id>/mirip, antarmuka, penjelasan "karena anda meminjam", log SQlite).
- **Hasil / bukti:** Foto diskusi pembagian peran ![Kick-off 30 Nov](kickoff_30nov.jpg)
- **Kendala:** Tidak ada.
- **Durasi:** 1 jam

### 1 - 8 Desember 2026
- **Dikerjakan** Tidak ada pekerjaan proyek; menunggu data dan model selesai sebelum mulai flask
- **Durasi** 0 jam

### Rabu, 9 Desember 2026
- **Dikerjakan:**
  - Membangun aplikasi Flask: endpoint `/rekomendasi/<id_mhs>` (dengan alasan "Karena Anda meminjam …" dan opsi `?personal=0`), `/buku/<id_buku>/mirip`, `/cari`, `/health`, penanganan error 404, serta pencatatan log ke SQLite tanpa judul buku.
  - Membuat antarmuka web (HTML, CSS, JavaScript) dan uji integrasi awal `tests/test_app.py`.
  - Membuat `run.bat` agar aplikasi dapat dijalankan otomatis (membuat virtual environment, memasang library, menjalankan Flask, membuka browser).
  - Memperbaiki temuan hasil uji QA (`docs/laporan_uji.md`):
    - T1: mahasiswa baru yang belum punya riwayat kini mendapat rekomendasi cold start, bukan 404.
    - T2: uji memakai salinan database sementara; baris log uji di database dibersihkan.
    - T3: halaman otomatis bergulir ke hasil rekomendasi.
    - T4: skor ditampilkan dengan desimal koma.
    - T5: versi library dikunci di `requirements.txt` (termasuk pytest dan matplotlib).
    - T6: error pembersihan folder sementara saat uji di Windows.
- **Hasil / bukti:** Commit `c802506` (Flask dan antarmuka), `77acd5e` (run.bat), `b27e9ce` (T1–T4), `834d39b` (T6), `40e1b2d` (T5). Seluruh uji lulus.
- **Kendala:** Aktivasi virtual environment diblokir kebijakan eksekusi PowerShell (diatasi dengan mengubah Execution Policy); `git push` sempat ditolak karena ada commit baru dari anggota lain (diatasi dengan `git pull --rebase`).
- **Rencana besok:** Demo aplikasi pada CP3 (kasus normal, personalisasi dimatikan, id tidak valid); mulai menyiapkan video demo.
- **Durasi:** 4 jam
