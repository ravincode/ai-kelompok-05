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


### Kamis, 10 Desember 2026
- **Dikerjakan:**
  - Menjalankan analisis filter bubble dan bias popularitas (`src/analisis_etika.py`) pada tahap uji final untuk model E0, E1, dan E5: keberagaman topik, porsi topik favorit, coverage katalog, Gini paparan buku, paparan ke buku populer dan ekor panjang, serta 3 gambar.
  - Hasil utama: tanpa re-ranking (E1), 87,5% mahasiswa hanya menerima satu topik; pada E5 menjadi 0,0% dengan 81,0% rekomendasi tetap di topik favorit. Baseline populer hanya memakai 5,8% katalog (Gini 0,953), sedangkan E5 memakai 75,0% (Gini 0,488).
  - Menyusun draft model card model final E5 (`reports/model_card.md`): detail model, penggunaan, data, metrik, analisis etika, privasi, pengujian, dan keterbatasan.
  - Menemukan risiko privasi baru saat memeriksa log aplikasi: id yang tidak terdaftar (misalnya NIM asli) ikut tersimpan di `log_rekomendasi`; dilaporkan ke App Engineer.
 **Hasil / bukti:** Commit `e8a6586` (skrip analisis), `06d03ba` (hasil analisis dan gambar), `4cccbe3` (model card); kartu Trello "Analisis filter bubble dan bias popularitas; draft model card (L5)".
- **Kendala:** Tidak ada.
- **Rencana besok:** Uji coba aplikasi oleh 5 pengguna; memperbarui laporan uji (T1–T12); menulis Bab 5 Etika dan Privasi.
- **Durasi:** 3 jam



### Jumat, 11 Desember 2026
- **Dikerjakan:**
  - Menyusun panduan dan formulir uji coba pengguna (`docs/formulir_uji_pengguna.md`): tujuan, pernyataan persetujuan, 5 tugas untuk pengguna, dan 16 pertanyaan formulir.
  - Membuat Google Form "Uji Coba Pengguna BookRec – Kelompok 5" tanpa mengumpulkan nama, NIM, kontak, maupun alamat email peserta.
- **Hasil / bukti:** Commit `3eabd91` (formulir dan panduan uji coba pengguna); kartu Trello "Uji coba oleh 5 pengguna + formulir umpan balik".
- **Kendala:** Perlu mencari 5 peserta di luar Kelompok 5.
- **Rencana besok:** Menjalankan uji coba dengan 5 pengguna dan merangkum hasilnya.
- **Durasi:** 2 jam

### Sabtu, 12 Desember 2026
- **Dikerjakan:**
  - Mengumpulkan 5 peserta uji coba; sesi dijalankan oleh Ketua/PM dengan aplikasi di laptopnya, peserta mengisi Google Form.
  - Merangkum jawaban Google Form menjadi laporan hasil uji coba pengguna (`docs/hasil_uji_pengguna.md`): 23 dari 25 percobaan tugas (92%) berhasil tanpa bantuan, rata-rata penilaian 4,46 dari 5, skor tertinggi pada keberagaman rekomendasi (5,0) dan terendah pada rasa privasi terjaga serta tampilan (4,0).
  - Menyusun 5 temuan dan tindak lanjut (U1–U5), lalu melaporkannya ke App Engineer.
- **Hasil / bukti:** Commit `1df2272` (hasil uji coba 5 pengguna); kartu Trello "Uji coba oleh 5 pengguna + formulir umpan balik".
- **Kendala:** Versi aplikasi yang dipakai saat sesi uji belum dikonfirmasi dari laptop PM.
- **Rencana besok:** Menyelesaikan Bab 5 Etika dan Privasi untuk laporan teknis.
- **Durasi:** 3 jam

  ### Sabtu, 12 Desember 2026
- **Dikerjakan:**
  - Mengumpulkan 5 peserta uji coba; sesi dijalankan oleh Ketua/PM, peserta mengisi Google Form.
  - Merangkum jawaban Google Form menjadi laporan hasil uji coba pengguna (`docs/hasil_uji_pengguna.md`): 23 dari 25 percobaan tugas (92%) berhasil tanpa bantuan, rata-rata penilaian 4,46 dari 5, skor tertinggi pada keberagaman rekomendasi (5,0) dan terendah pada rasa privasi terjaga serta tampilan (4,0).
  - Menyusun 5 temuan dan tindak lanjut (U1–U5), lalu melaporkannya ke App Engineer.
  - Menyusun Bab 5 Etika dan Privasi (`docs/Bab 5 Etika dan Privasi.pdf`): identifikasi risiko, filter bubble, bias popularitas, privasi dan pelindungan data, hasil pengujian sistem, uji coba pengguna dengan dokumentasi foto (wajah disamarkan), ringkasan model card, dan kesimpulan.
- **Hasil / bukti:** Commit `1df2272` (hasil uji coba 5 pengguna) dan `2f9b2a1` (Bab 5 Etika dan Privasi); kartu Trello "Uji coba oleh 5 pengguna + formulir umpan balik" dan "Laporan Bab 5 Etika dan Privasi".
- **Kendala:** Waktu penyusunan Bab 5 mepet dengan tenggat pengumpulan.
- **Rencana besok:** Gladi presentasi dan menyiapkan jawaban pertanyaan tentang etika dan privasi untuk presentasi akhir.
- **Durasi:** 5 jam

### Minggu, 13 Desember 2026
- **Dikerjakan:**
  - Memperbarui Bab 5 Etika dan Privasi: temuan ID tidak terdaftar yang tercatat di log dinyatakan sudah diperbaiki App Engineer (subbab 5.4 dan 5.8), sehingga konsisten dengan Bab 6 dan laporan teknis gabungan.
  - Memperbaiki laporan hasil uji coba pengguna: pelaksana sesi (Ketua/PM dan Data Engineer) dan versi aplikasi yang diuji (tampilan baru, commit `1aecfd1`).
  - Mengikuti gladi presentasi akhir dan menyiapkan penjelasan slide 7 (pengujian) dan slide 8 (etika dan privasi).
- **Hasil / bukti:** Commit `78c6b16` (pembaruan Bab 5 dan hasil uji coba pengguna); kartu Trello "Laporan Bab 5 Etika dan Privasi" dan "Uji coba oleh 5 pengguna + formulir umpan balik".
- **Kendala:** Tidak ada.
- **Rencana besok:** Presentasi akhir; menjelaskan pengujian, etika, dan privasi.
- **Durasi:** 2 jam
