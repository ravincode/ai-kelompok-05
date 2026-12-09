# Logbook — Muhammad Aqsha Putra Rifani (QA & Ethics Officer)

### Senin, 30 November 2026
* **Dikerjakan:** Mengikuti kick-off kelompok dan pembagian peran; mendapat peran APP Integration (Flask `/rekomendasi` dan `/buku/<id>/mirip`, antarmuka, penjelasan *"karena anda meminjam"*, log SQLite).
* **Hasil / bukti:** Foto diskusi pembagian peran:

![Foto diskusi kick-off 30 November 2026](kickoff_30nov.jpg)

* **Kendala:** Tidak ada.
* **Durasi:** 1 jam

###  2 - 6 Desember 2026
- *Dikerjakan:* Tidak ada pekerjaan proyek; menunggu model dan aplikasi Flask selesai sebelum menyusun skenario uji dan analisis etika.
- *Durasi:* 0 jam

 ### Senin, 7 Desember 2026
- *Dikerjakan:* Mengikuti pertemuan CP2 di kelas; menerima arahan dosen tentang papan Trello per peran dan penjelasan intisari tiap peran.
- *Hasil / bukti:* docs/logbook/notulen.md
- *Kendala:* Tidak ada.
- *Rencana besok:* Mulai menyusun 6 skenario uji dan membaca results/ untuk analisis filter bubble.
- *Durasi:* 2 jam

 ### Selasa, 8 Desember 2026
- **Dikerjakan:** Tidak ada pekerjaan proyek; aplikasi Flask belum tersedia di repository.
- **Durasi:** 0 jam

- 
### Rabu, 9 Desember 2026
- **Dikerjakan:**
  - Menyiapkan lingkungan kerja di laptop: memasang Python 3.12, membuat virtual environment, memasang library proyek dan pytest.
  - Mencoba aplikasi Flask sebagai pengguna di browser (rekomendasi personal, id tidak dikenal, pencarian buku).
  - Menyusun dan menjalankan 6 skenario uji otomatis (`tests/test_skenario.py`) dengan salinan database sementara: hasil 13 lulus, 1 gagal (skenario 2 cold start).
  - Menyusun laporan pengujian (`docs/laporan_uji.md`) berisi hasil 6 skenario dan 5 temuan (T1–T5), lalu melaporkan temuan T1 (mahasiswa baru mendapat 404) ke
    App Engineer.
  **Hasil / bukti:** Commit `8f7ced3` (6 skenario uji) dan `56b41ac` (laporan pengujian); kartu Trello "6 skenario uji aplikasi dengan pytest".
- **Kendala:** Python belum terpasang di laptop; login `git push` sempat gagal sehingga berkas diunggah lewat website GitHub.
- **Rencana besok:** Uji ulang setelah perbaikan App Engineer; analisis filter bubble dan bias popularitas; draft model card untuk CP3.
- **Durasi:** 3 jam
