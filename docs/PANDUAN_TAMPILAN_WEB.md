# Panduan Tampilan Web BookRec

Tampilan BookRec telah diperbarui menjadi antarmuka katalog dan rekomendasi buku yang responsif.

## Menjalankan aplikasi

1. Buka terminal pada folder proyek `ai-kelompok-05` (hasil `git clone`).
2. Buat dan aktifkan virtual environment (opsional tetapi disarankan):
   - Windows: `python -m venv .venv` lalu `.venv\Scripts\activate`
   - Linux/macOS: `python3 -m venv .venv` lalu `source .venv/bin/activate`
3. Pasang dependensi: `pip install -r requirements.txt`
4. Jalankan aplikasi: `python src/app.py` (atau klik dua kali `run.bat` di Windows)
5. Buka `http://127.0.0.1:5000` di browser.

## Interaksi antarmuka

- Navigasi Beranda, Jelajahi Buku, dan Rekomendasi Saya menuju bagian halaman terkait.
- Kolom pencarian hero dan katalog mencari judul, ID, topik, atau deskripsi buku melalui endpoint `/cari`.
- Tombol kategori memfilter katalog berdasarkan kata kunci topik.
- Tombol Lihat semua buku menampilkan daftar koleksi.
- Form rekomendasi memanggil `/rekomendasi/<id_mhs>`; checkbox non-personal mengirim parameter `personal=0`.
- Detail buku membuka dialog berisi deskripsi dari hasil pencarian.
- Tombol Buku mirip memanggil `/buku/<id_buku>/mirip`.
- Navigasi menu pada layar kecil dapat dibuka/tutup.
- Dialog detail dapat ditutup dengan tombol X, klik area luar dialog, atau tombol Escape.

## Catatan

Antarmuka menggunakan API dan model rekomendasi Flask yang sudah ada di repository. Data buku, riwayat, model, dan database tidak diganti. ID mahasiswa yang dimasukkan harus merupakan ID yang tersedia di database proyek. Ilustrasi cover buku dibuat secara visual dari data buku; bukan gambar cover resmi.
