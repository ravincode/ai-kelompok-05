# siapkan_data.py — Kelompok 5: Sistem Rekomendasi Buku Perpustakaan Informatika
# Peran: Data Engineer
#
# CATATAN PENTING:
#   File di data/clean/ dan database/ saat ini sudah menggunakan versi revisi terbaru
#   (3 Des 2026) dengan pengayaan frasa utuh. JANGAN jalankan ulang skrip ini tanpa
#   kebutuhan khusus karena akan menimpa dataset & membuat salt pseudonim baru jika
#   folder rahasia/ tidak tersedia.
#
# Jalankan dari root proyek:  python scripts/siapkan_data.py
#
# Tahapan:
#   1. Bangkitkan data mentah (kode awal dosen, seed 5)  -> data/raw/
#   2. Pengayaan deskripsi buku                           -> data/clean/katalog_buku_diperkaya.csv
#   3. Pseudonimisasi id_mhs (HMAC-SHA256 + salt rahasia) -> data/clean/riwayat_pinjam_pseudonim.csv
#   4. Bangun database SQLite + dump MySQL                -> database/
#   5. Validasi kualitas data                             -> cetak ke layar
import hashlib
import hmac
import secrets
import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
MENTAH = BASE / "data" / "raw"
BERSIH = BASE / "data" / "clean"
DB_DIR = BASE / "database"
RAHASIA = BASE / "rahasia"          # JANGAN di-commit (lihat .gitignore)
for d in (MENTAH, BERSIH, DB_DIR, RAHASIA):
    d.mkdir(parents=True, exist_ok=True)

# ----------------------------------------------------------------------------
# 1. DATA MENTAH — salinan persis kode awal dosen (seed 5)
# ----------------------------------------------------------------------------
rng = np.random.default_rng(5)
TOPIK = {
    'kecerdasan buatan': 'machine learning jaringan syaraf klasifikasi prediksi',
    'basis data': 'sql relasional query normalisasi indeks transaksi',
    'jaringan komputer': 'protokol tcp ip routing switching keamanan jaringan',
    'pemrograman web': 'html css javascript framework backend api',
    'rekayasa perangkat lunak': 'kebutuhan desain uml pengujian agile proyek',
    'keamanan siber': 'kriptografi serangan malware enkripsi audit keamanan',
    'grafika multimedia': 'citra animasi rendering video desain visual',
    'matematika komputasi': 'statistika aljabar linear probabilitas kalkulus numerik',
}
LEVEL = ['pengantar', 'dasar', 'praktis', 'lanjut', 'terapan']

buku = []
for t, kata in TOPIK.items():
    for i in range(15):
        k = rng.choice(kata.split(), 3, replace=False)
        buku.append({'id_buku': f'B{len(buku) + 1:03d}', 'topik': t,
                     'judul': f'{t.title()} {rng.choice(LEVEL).title()} Jilid {i+1}',
                     'deskripsi': f'buku {t} membahas {" ".join(k)} untuk mahasiswa'})
katalog = pd.DataFrame(buku)

riwayat = []
for u in range(40):
    favorit = rng.choice(list(TOPIK), 2, replace=False)
    for urutan in range(8):
        t = rng.choice(favorit) if rng.random() < 0.8 else rng.choice(list(TOPIK))
        b = katalog[katalog.topik == t].sample(1, random_state=int(rng.integers(1e9)))
        riwayat.append({'id_mhs': f'M{u + 1:02d}', 'urutan': urutan,
                        'id_buku': b.id_buku.iloc[0],
                        'topik_favorit': '|'.join(favorit)})
riwayat = pd.DataFrame(riwayat).drop_duplicates(['id_mhs', 'id_buku'])

katalog.to_csv(MENTAH / 'katalog_buku.csv', index=False)
riwayat.to_csv(MENTAH / 'riwayat_pinjam.csv', index=False)
print('[1] Data mentah  -> Buku:', len(katalog), '| transaksi:', len(riwayat))

# ----------------------------------------------------------------------------
# 2. PENGAYAAN DESKRIPSI BUKU
#    Tujuan: deskripsi lebih kaya & bervariasi, ada keterkaitan lintas topik
#    (mengurangi filter bubble), tanpa mengubah topik/ judul asli.
#    Deskripsi ASLI tetap disimpan di kolom deskripsi_asli.
# ----------------------------------------------------------------------------
KATA_LUAS = {
    'kecerdasan buatan': 'pembelajaran mesin jaringan syaraf tiruan klasifikasi prediksi regresi clustering '
                         'pelatihan model evaluasi akurasi pengolahan bahasa alami visi komputer',
    'basis data': 'sql basis data relasional query normalisasi indeks transaksi perancangan skema '
                  'entitas relasi join penyimpanan data',
    'jaringan komputer': 'protokol tcp ip routing switching topologi jaringan subnetting lapisan osi '
                         'nirkabel konfigurasi perangkat jaringan',
    'pemrograman web': 'html css javascript framework backend frontend api rest server responsif '
                       'antarmuka pengguna aplikasi web',
    'rekayasa perangkat lunak': 'kebutuhan perangkat lunak desain uml pengujian agile scrum manajemen proyek '
                                'siklus pengembangan dokumentasi kualitas',
    'keamanan siber': 'kriptografi enkripsi serangan siber malware audit keamanan kerentanan autentikasi '
                      'forensik digital privasi',
    'grafika multimedia': 'citra digital animasi rendering video desain visual grafika komputer warna '
                          'pengolahan gambar multimedia interaktif',
    'matematika komputasi': 'statistika aljabar linear probabilitas kalkulus metode numerik optimasi '
                            'matriks distribusi analisis data',
}
LEVEL_KET = {
    'pengantar': 'ditujukan bagi pembaca pemula yang baru mengenal bidang ini',
    'dasar': 'membangun landasan konsep yang kuat sebelum mempelajari topik lanjutan',
    'praktis': 'menekankan latihan langkah demi langkah dan studi kasus yang bisa langsung dicoba',
    'lanjut': 'membahas konsep tingkat lanjut bagi pembaca yang sudah menguasai dasar',
    'terapan': 'menunjukkan penerapan di dunia nyata melalui contoh proyek dan kasus industri',
}
TERKAIT = {   # topik -> topik yang bertetangga secara keilmuan
    'kecerdasan buatan': ['matematika komputasi', 'basis data'],
    'basis data': ['pemrograman web', 'kecerdasan buatan'],
    'jaringan komputer': ['keamanan siber', 'pemrograman web'],
    'pemrograman web': ['basis data', 'rekayasa perangkat lunak'],
    'rekayasa perangkat lunak': ['pemrograman web', 'keamanan siber'],
    'keamanan siber': ['jaringan komputer', 'matematika komputasi'],
    'grafika multimedia': ['pemrograman web', 'matematika komputasi'],
    'matematika komputasi': ['kecerdasan buatan', 'grafika multimedia'],
}
rng2 = np.random.default_rng(55)   # seed terpisah, agar data mentah tidak berubah

def level_dari_judul(judul):
    return next(l for l in LEVEL if f' {l.title()} ' in judul).lower()

def perkaya(row):
    kata_luas = KATA_LUAS[row.topik].split()
    tambahan = list(rng2.choice(kata_luas, 5, replace=False))
    lvl = level_dari_judul(row.judul)
    tetangga = TERKAIT[row.topik]
    t1 = tetangga[int(rng2.integers(len(tetangga)))]
    kata_t1 = list(rng2.choice(KATA_LUAS[t1].split(), 2, replace=False))
    teks = (f"{row.deskripsi}. Buku ini {LEVEL_KET[lvl]}. "
            f"Cakupan tambahan: {' '.join(tambahan)}. "
            f"Berkaitan dengan {t1} melalui {' '.join(kata_t1)}.")
    kunci = sorted(set(row.deskripsi.split()[-5:-2] + tambahan))
    return pd.Series({'level': lvl, 'deskripsi_diperkaya': teks,
                      'kata_kunci': ', '.join(kunci), 'topik_terkait': t1})

tambah = katalog.apply(perkaya, axis=1)
kat_diperkaya = pd.concat([katalog.rename(columns={'deskripsi': 'deskripsi_asli'}), tambah], axis=1)
kat_diperkaya = kat_diperkaya[['id_buku', 'judul', 'topik', 'level', 'deskripsi_asli',
                               'deskripsi_diperkaya', 'kata_kunci', 'topik_terkait']]
kat_diperkaya.to_csv(BERSIH / 'katalog_buku_diperkaya.csv', index=False)
print('[2] Pengayaan    -> rata-rata kata deskripsi:',
      round(kat_diperkaya.deskripsi_asli.str.split().str.len().mean(), 1), '->',
      round(kat_diperkaya.deskripsi_diperkaya.str.split().str.len().mean(), 1))

# ----------------------------------------------------------------------------
# 3. PSEUDONIMISASI id_mhs
#    id_pseudo = "MHS-" + 8 hex pertama HMAC-SHA256(salt, id_asli)
#    Salt disimpan di rahasia/salt.txt (tidak boleh masuk repository).
# ----------------------------------------------------------------------------
salt_file = RAHASIA / 'salt.txt'
if not salt_file.exists():
    salt_file.write_text(secrets.token_hex(32))
SALT = salt_file.read_text().strip().encode()

def pseudo(id_asli):
    h = hmac.new(SALT, id_asli.encode(), hashlib.sha256).hexdigest()
    return 'MHS-' + h[:8].upper()

ids = sorted(riwayat.id_mhs.unique())
peta = {i: pseudo(i) for i in ids}
assert len(set(peta.values())) == len(ids), 'Tabrakan pseudonim!'

riw_p = riwayat.copy()
riw_p['id_mhs'] = riw_p.id_mhs.map(peta)
riw_p = riw_p.sort_values(['id_mhs', 'urutan']).reset_index(drop=True)
riw_p.to_csv(BERSIH / 'riwayat_pinjam_pseudonim.csv', index=False)

pd.DataFrame({'id_asli': list(peta), 'id_pseudo': list(peta.values())}) \
    .to_csv(RAHASIA / 'kunci_pseudonim.csv', index=False)
print('[3] Pseudonim    -> contoh: M01 ->', peta['M01'], '| total:', len(peta))

mhs = (riw_p.groupby('id_mhs').topik_favorit.first().str.split('|', expand=True)
       .rename(columns={0: 'topik_favorit_1', 1: 'topik_favorit_2'}).reset_index())
mhs.to_csv(BERSIH / 'mahasiswa.csv', index=False)

# ----------------------------------------------------------------------------
# 4. DATABASE (SQLite + dump MySQL)
# ----------------------------------------------------------------------------
topik_df = pd.DataFrame({'id_topik': range(1, len(TOPIK) + 1),
                         'nama_topik': list(TOPIK),
                         'kata_kunci_inti': list(TOPIK.values())})
id_topik = dict(zip(topik_df.nama_topik, topik_df.id_topik))

buku_db = kat_diperkaya.copy()
buku_db['id_topik'] = buku_db.topik.map(id_topik)
buku_db = buku_db[['id_buku', 'judul', 'id_topik', 'level', 'deskripsi_asli',
                   'deskripsi_diperkaya', 'kata_kunci']]
mhs_db = mhs.copy()
mhs_db['topik_favorit_1'] = mhs_db.topik_favorit_1.map(id_topik)
mhs_db['topik_favorit_2'] = mhs_db.topik_favorit_2.map(id_topik)
pinjam_db = riw_p[['id_mhs', 'id_buku', 'urutan']].copy()
pinjam_db.insert(0, 'id_pinjam', range(1, len(pinjam_db) + 1))

SKEMA_SQLITE = """
PRAGMA foreign_keys = ON;
CREATE TABLE topik (
    id_topik        INTEGER PRIMARY KEY,
    nama_topik      TEXT NOT NULL UNIQUE,
    kata_kunci_inti TEXT NOT NULL
);
CREATE TABLE buku (
    id_buku             TEXT PRIMARY KEY CHECK (id_buku GLOB 'B[0-9][0-9][0-9]'),
    judul               TEXT NOT NULL,
    id_topik            INTEGER NOT NULL REFERENCES topik(id_topik),
    level               TEXT NOT NULL CHECK (level IN ('pengantar','dasar','praktis','lanjut','terapan')),
    deskripsi_asli      TEXT NOT NULL,
    deskripsi_diperkaya TEXT NOT NULL,
    kata_kunci          TEXT
);
CREATE TABLE mahasiswa (          -- id sudah dipseudonimkan; topik favorit HANYA untuk evaluasi
    id_mhs          TEXT PRIMARY KEY CHECK (id_mhs LIKE 'MHS-%'),
    topik_favorit_1 INTEGER NOT NULL REFERENCES topik(id_topik),
    topik_favorit_2 INTEGER NOT NULL REFERENCES topik(id_topik),
    personalisasi_aktif INTEGER NOT NULL DEFAULT 1 CHECK (personalisasi_aktif IN (0,1))
);
CREATE TABLE peminjaman (
    id_pinjam INTEGER PRIMARY KEY,
    id_mhs    TEXT    NOT NULL REFERENCES mahasiswa(id_mhs),
    id_buku   TEXT    NOT NULL REFERENCES buku(id_buku),
    urutan    INTEGER NOT NULL CHECK (urutan >= 0),
    UNIQUE (id_mhs, id_buku),
    UNIQUE (id_mhs, urutan)
);
CREATE TABLE log_rekomendasi (    -- diisi aplikasi Flask; TIDAK menyimpan judul buku
    id_log       INTEGER PRIMARY KEY AUTOINCREMENT,
    waktu        TEXT    NOT NULL DEFAULT (datetime('now','localtime')),
    endpoint     TEXT    NOT NULL,
    id_mhs       TEXT,
    id_buku      TEXT,
    jumlah_hasil INTEGER,
    status_http  INTEGER NOT NULL
);
CREATE INDEX idx_pinjam_mhs  ON peminjaman(id_mhs, urutan);
CREATE INDEX idx_pinjam_buku ON peminjaman(id_buku);
CREATE INDEX idx_buku_topik  ON buku(id_topik);
CREATE VIEW v_riwayat AS
    SELECT p.id_mhs, p.urutan, b.id_buku, b.judul, t.nama_topik
    FROM peminjaman p JOIN buku b USING(id_buku) JOIN topik t USING(id_topik);
CREATE VIEW v_popularitas AS
    SELECT b.id_buku, b.judul, t.nama_topik, COUNT(p.id_pinjam) AS jumlah_pinjam
    FROM buku b JOIN topik t USING(id_topik) LEFT JOIN peminjaman p USING(id_buku)
    GROUP BY b.id_buku ORDER BY jumlah_pinjam DESC, b.id_buku;
"""

db_path = DB_DIR / 'perpustakaan.db'
if db_path.exists():
    db_path.unlink()
con = sqlite3.connect(db_path)
con.executescript(SKEMA_SQLITE)
for nama, df in [('topik', topik_df), ('buku', buku_db), ('mahasiswa', mhs_db),
                 ('peminjaman', pinjam_db)]:
    cols = list(df.columns)
    con.executemany(f"INSERT INTO {nama} ({','.join(cols)}) VALUES ({','.join('?'*len(cols))})",
                    df.astype(object).where(df.notna(), None).values.tolist())
con.commit()

# ---- dump MySQL/MariaDB (untuk Laragon) ----
def q(v):
    if v is None:
        return 'NULL'
    if isinstance(v, (int, np.integer)):
        return str(int(v))
    return "'" + str(v).replace("\\", "\\\\").replace("'", "''") + "'"

mysql = ["-- perpustakaan_mysql.sql — impor lewat HeidiSQL (Laragon) / phpMyAdmin",
         "CREATE DATABASE IF NOT EXISTS perpustakaan_k5 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;",
         "USE perpustakaan_k5;", "SET FOREIGN_KEY_CHECKS = 0;",
         "DROP TABLE IF EXISTS log_rekomendasi, peminjaman, mahasiswa, buku, topik;",
         "DROP VIEW IF EXISTS v_riwayat, v_popularitas;", "SET FOREIGN_KEY_CHECKS = 1;", """
CREATE TABLE topik (
    id_topik        INT PRIMARY KEY,
    nama_topik      VARCHAR(50)  NOT NULL UNIQUE,
    kata_kunci_inti VARCHAR(255) NOT NULL
) ENGINE=InnoDB;
CREATE TABLE buku (
    id_buku             CHAR(4) PRIMARY KEY,
    judul               VARCHAR(150) NOT NULL,
    id_topik            INT NOT NULL,
    level               ENUM('pengantar','dasar','praktis','lanjut','terapan') NOT NULL,
    deskripsi_asli      TEXT NOT NULL,
    deskripsi_diperkaya TEXT NOT NULL,
    kata_kunci          VARCHAR(255),
    FOREIGN KEY (id_topik) REFERENCES topik(id_topik),
    INDEX idx_buku_topik (id_topik)
) ENGINE=InnoDB;
CREATE TABLE mahasiswa (
    id_mhs          CHAR(12) PRIMARY KEY,
    topik_favorit_1 INT NOT NULL,
    topik_favorit_2 INT NOT NULL,
    personalisasi_aktif TINYINT(1) NOT NULL DEFAULT 1,
    FOREIGN KEY (topik_favorit_1) REFERENCES topik(id_topik),
    FOREIGN KEY (topik_favorit_2) REFERENCES topik(id_topik)
) ENGINE=InnoDB;
CREATE TABLE peminjaman (
    id_pinjam INT PRIMARY KEY,
    id_mhs    CHAR(12) NOT NULL,
    id_buku   CHAR(4)  NOT NULL,
    urutan    INT NOT NULL,
    UNIQUE KEY uq_mhs_buku (id_mhs, id_buku),
    UNIQUE KEY uq_mhs_urutan (id_mhs, urutan),
    FOREIGN KEY (id_mhs)  REFERENCES mahasiswa(id_mhs),
    FOREIGN KEY (id_buku) REFERENCES buku(id_buku),
    INDEX idx_pinjam_buku (id_buku)
) ENGINE=InnoDB;
CREATE TABLE log_rekomendasi (
    id_log       INT AUTO_INCREMENT PRIMARY KEY,
    waktu        DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    endpoint     VARCHAR(100) NOT NULL,
    id_mhs       CHAR(12),
    id_buku      CHAR(4),
    jumlah_hasil INT,
    status_http  INT NOT NULL
) ENGINE=InnoDB;
"""]
for nama, df in [('topik', topik_df), ('buku', buku_db), ('mahasiswa', mhs_db),
                 ('peminjaman', pinjam_db)]:
    cols = ','.join(df.columns)
    mysql.append(f"INSERT INTO {nama} ({cols}) VALUES")
    mysql.append(',\n'.join('(' + ','.join(q(v) for v in r) + ')'
                            for r in df.astype(object).where(df.notna(), None).values.tolist()) + ';')
mysql.append("""
CREATE VIEW v_riwayat AS
    SELECT p.id_mhs, p.urutan, b.id_buku, b.judul, t.nama_topik
    FROM peminjaman p JOIN buku b USING(id_buku) JOIN topik t USING(id_topik);
CREATE VIEW v_popularitas AS
    SELECT b.id_buku, b.judul, t.nama_topik, COUNT(p.id_pinjam) AS jumlah_pinjam
    FROM buku b JOIN topik t USING(id_topik) LEFT JOIN peminjaman p USING(id_buku)
    GROUP BY b.id_buku, b.judul, t.nama_topik ORDER BY jumlah_pinjam DESC, b.id_buku;
""")
(DB_DIR / 'perpustakaan_mysql.sql').write_text('\n'.join(mysql), encoding='utf-8')
print('[4] Database     -> perpustakaan.db + perpustakaan_mysql.sql')

# ----------------------------------------------------------------------------
# 5. VALIDASI KUALITAS DATA
# ----------------------------------------------------------------------------
def cek(nama, kondisi):
    print(f"    [{'OK' if kondisi else 'GAGAL'}] {nama}")
    return kondisi

print('[5] Validasi')
sem = True
sem &= cek('120 buku, 8 topik x 15 buku',
           con.execute("SELECT COUNT(*) FROM buku").fetchone()[0] == 120 and
           con.execute("SELECT MIN(n),MAX(n) FROM (SELECT COUNT(*) n FROM buku GROUP BY id_topik)").fetchone() == (15, 15))
sem &= cek('40 mahasiswa', con.execute("SELECT COUNT(*) FROM mahasiswa").fetchone()[0] == 40)
n_pinjam = con.execute("SELECT COUNT(*) FROM peminjaman").fetchone()[0]
sem &= cek(f'295 transaksi (hasil: {n_pinjam})', n_pinjam == 295)
sem &= cek('tidak ada id_buku yatim di peminjaman',
           con.execute("SELECT COUNT(*) FROM peminjaman WHERE id_buku NOT IN (SELECT id_buku FROM buku)").fetchone()[0] == 0)
sem &= cek('tidak ada id_mhs asli (M01..) tersisa',
           con.execute("SELECT COUNT(*) FROM mahasiswa WHERE id_mhs NOT LIKE 'MHS-%'").fetchone()[0] == 0)
sem &= cek('tidak ada nilai kosong di buku',
           con.execute("SELECT COUNT(*) FROM buku WHERE judul='' OR deskripsi_diperkaya='' ").fetchone()[0] == 0)
sem &= cek('PRAGMA foreign_key_check bersih', con.execute("PRAGMA foreign_key_check").fetchall() == [])
sem &= cek('judul buku unik', con.execute("SELECT COUNT(DISTINCT judul) FROM buku").fetchone()[0] == 120)

per_mhs = con.execute("SELECT COUNT(*) FROM peminjaman GROUP BY id_mhs").fetchall()
n = [x[0] for x in per_mhs]
print(f"    Riwayat per mahasiswa: min={min(n)}, maks={max(n)}, rata-rata={np.mean(n):.2f}")
pop = con.execute("SELECT COUNT(*) FROM v_popularitas WHERE jumlah_pinjam=0").fetchone()[0]
print(f"    Buku yang tidak pernah dipinjam: {pop} dari 120")
print('    HASIL AKHIR:', 'SEMUA LOLOS' if sem else 'ADA YANG GAGAL')
con.close()
