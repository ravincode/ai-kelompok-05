# Paket Data — Kelompok 5 (Data Engineer)

## Isi folder
- `siapkan_data.py` — satu skrip untuk membangkitkan data, mengayakan deskripsi, pseudonimisasi, membangun database, dan validasi.
- `data_mentah/` — `katalog_buku.csv`, `riwayat_pinjam.csv` (persis keluaran kode awal dosen).
- `data_bersih/` — `katalog_buku_diperkaya.csv`, `riwayat_pinjam_pseudonim.csv`, `mahasiswa.csv`.
- `database/perpustakaan.db` (SQLite, dipakai Flask) dan `perpustakaan_mysql.sql` (untuk Laragon/MySQL).
- `kamus_data.md` — kamus data.
- `rahasia/` — salt dan kunci pseudonim. **Jangan di-commit / jangan dibagikan ke grup.** (`.gitignore` sudah mengecualikan.)

## Menjalankan ulang
```
pip install numpy pandas scikit-learn
python siapkan_data.py
```

## Yang dibagikan ke anggota lain
Cukup folder `data_bersih/` dan `database/` + `kamus_data.md`. Model Engineer memakai CSV, App Engineer memakai `perpustakaan.db`.

## Membuka SQLite
Pakai **DB Browser for SQLite** (gratis): File > Open Database > pilih `perpustakaan.db`. Atau lewat Python:
```python
import sqlite3
con = sqlite3.connect("database/perpustakaan.db")
print(con.execute("SELECT * FROM v_popularitas LIMIT 5").fetchall())
```

## Opsi: memakai Laragon (MySQL)
1. Unduh Laragon Full dari laragon.org, pasang (biarkan folder default, misalnya C:\laragon).
2. Buka Laragon, klik **Start All**. Tunggu sampai MySQL berstatus berjalan.
3. Klik tombol **Database** di Laragon, HeidiSQL terbuka. Login bawaan: user `root`, password kosong.
4. Di HeidiSQL: **File > Run SQL file...** > pilih `database/perpustakaan_mysql.sql` > Open. Database `perpustakaan_k5` akan terbentuk otomatis.
5. Klik kanan sesi > Refresh, lalu buka `perpustakaan_k5` untuk melihat tabelnya.
Jika port 3306 bentrok (misal XAMPP masih menyala), tutup XAMPP dulu atau ganti port MySQL di Laragon (Menu > MySQL > my.ini).
