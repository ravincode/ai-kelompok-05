# Logbook — Aziz Febrian Chairy (APP Integration)

### Senin, 30 November 2026
- **Dikerjakan:** Mengikuti kick-off kelompok dan pembagian peran; mendapat peran APP Integration (Flask /rekomendasi dan /buku/<id>/mirip, antarmuka, penjelasan "karena anda meminjam", log SQlite).
- **Hasil / bukti:** Foto diskusi pembagian peran ![Kick-off 30 Nov](kickoff_30nov.jpg)
- **Kendala:** Tidak ada.
- **Durasi:** 1 jam

### 1 - 8 Desember 2026
- **Dikerjakan** Tidak ada pekerjaan proyek; menunggu data dan model selesai sebelum mulai flask
- **Durasi** 0 jam

### 9 Desember 2026
- **Dikerjakan** Mengimplementasikan bagian APP Integration pada proyek sistem rekomendasi buku, meliputi pembuatan backend menggunakan Flask, API rekomendasi buku berdasarkan ID mahasiswa, API rekomendasi buku serupa, fitur pencarian buku, antarmuka website menggunakan HTML, CSS, dan JavaScript, serta pencatatan aktivitas rekomendasi menggunakan SQLite. Menambahkan endpoint health check, pengujian integrasi, dan memperbarui dokumentasi README. Selanjutnya menjalankan aplikasi Flask dan melakukan pengecekan fungsi program. Menyiapkan perubahan program untuk diunggah ke GitHub menggunakan Git.
Membuat file run.bat untuk mempermudah proses menjalankan aplikasi rekomendasi buku berbasis Flask. File ini dibuat agar proses menjalankan aplikasi dapat dilakukan secara otomatis tanpa harus mengetik perintah satu per satu di PowerShell. Di dalamnya terdapat perintah untuk memeriksa virtual environment, menginstal library dari requirements.txt, menjalankan aplikasi Flask, dan membuka browser secara otomatis.
- **Hasil/Bukti** Backend dan frontend berhasil dijalankan. Fitur rekomendasi, pencarian buku, dan rekomendasi buku serupa telah dibuat. Seluruh perubahan file telah ditambahkan menggunakan perintah git add ..
- **Kendala** Mengalami kendala saat mengaktifkan virtual environment karena kebijakan eksekusi PowerShell memblokir script. Kendala berhasil diatasi dengan mengubah Execution Policy untuk sesi PowerShell yang sedang digunakan.
- **Durasi** 2 jam