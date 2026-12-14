"""
src/siapkan_data_400.py — Generator Dataset Uji Sintetis 400 Mahasiswa
Kelompok 5: Sistem Rekomendasi Buku Perpustakaan Informatika

Menghasilkan dataset uji skala besar (400 mahasiswa, katalog tetap 120 buku)
dengan distribusi statistik dan format identik dataset bersih 40 mahasiswa:
  - data/eksperimen_400/katalog_buku_400.csv       (salinan persis katalog bersih)
  - data/eksperimen_400/riwayat_peminjaman_400.csv (400 mahasiswa berpseudonim)

Aturan keamanan:
  - TIDAK menyentuh data/clean/, database/, models/, atau results/ lama.
  - TIDAK pernah menulis file mentah ber-ID asli (M001–M400) ke disk.
  - 100% deterministik (fixed random seed & fixed fallback salt jika salt produksi tidak ada).
"""

import hashlib
import hmac
import os
import re
import shutil
from pathlib import Path

import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
KATALOG_LAMA_PATH = BASE_DIR / "data" / "clean" / "katalog_buku_diperkaya.csv"
RIWAYAT_LAMA_PATH = BASE_DIR / "data" / "clean" / "riwayat_pinjam_pseudonim.csv"
SALT_FILE = BASE_DIR / "rahasia" / "salt.txt"

OUT_DIR = BASE_DIR / "data" / "eksperimen_400"
KATALOG_400_PATH = OUT_DIR / "katalog_buku_400.csv"
RIWAYAT_400_PATH = OUT_DIR / "riwayat_peminjaman_400.csv"

SEED = 400
N_MAHASISWA = 400
N_TARIKAN = 8
PROB_FAVORIT = 0.80
MIN_TRANSAKSI = 4
FALLBACK_SALT = b"eksperimen-400-kelompok-5-fixed-salt-2026"


def ambil_salt() -> bytes:
    """Membaca salt pseudonimisasi dari env / rahasia/salt.txt, atau fallback deterministik."""
    env_salt = os.environ.get("PSEUDO_SALT")
    if env_salt:
        print("[SALT] Menggunakan kunci dari environment variable PSEUDO_SALT.")
        return env_salt.strip().encode("utf-8")

    if SALT_FILE.exists():
        print(f"[SALT] Menggunakan kunci produksi dari {SALT_FILE}.")
        return SALT_FILE.read_text(encoding="utf-8").strip().encode("utf-8")

    print(
        "[SALT] PEMBERITAHUAN: File `rahasia/salt.txt` / env `PSEUDO_SALT` tidak ditemukan. "
        "Menggunakan fallback kunci lokal deterministik khusus eksperimen 400 mahasiswa."
    )
    return FALLBACK_SALT


def pseudonimkan(id_asli: str, salt: bytes) -> str:
    """Menyamarkan ID mahasiswa dengan HMAC-SHA256 menjadi format MHS-XXXXXXXX."""
    digest = hmac.new(salt, id_asli.encode("utf-8"), hashlib.sha256).hexdigest()
    return "MHS-" + digest[:8].upper()


def bangkitkan_riwayat_400(katalog: pd.DataFrame, salt: bytes) -> pd.DataFrame:
    """
    Membangkitkan transaksi sintetis untuk 400 mahasiswa mengikuti distribusi
    dataset 40 mahasiswa (2 topik favorit per mahasiswa, 80% dari topik favorit,
    20% acak dari 8 topik, 8 tarikan awal lalu deduplikasi, minimal 4 transaksi unik).
    """
    rng = np.random.default_rng(SEED)
    topik_list = list(dict.fromkeys(katalog["topik"].tolist()))
    buku_per_topik = {
        t: katalog.loc[katalog["topik"] == t, "id_buku"].tolist()
        for t in topik_list
    }

    baris_riwayat = []
    peta_pseudo = {}

    for u in range(N_MAHASISWA):
        id_asli = f"M{u + 1:03d}"
        id_pseudo = pseudonimkan(id_asli, salt)
        peta_pseudo[id_asli] = id_pseudo

        favorit = list(rng.choice(topik_list, 2, replace=False))
        favorit_str = "|".join(favorit)

        # 8 tarikan awal mengikuti aturan kode awal dosen
        sudah_pinjam = set()
        urutan = 0
        for _ in range(N_TARIKAN):
            t = rng.choice(favorit) if rng.random() < PROB_FAVORIT else rng.choice(topik_list)
            daftar_buku = buku_per_topik[str(t)]
            id_buku = daftar_buku[int(rng.integers(len(daftar_buku)))]
            if id_buku not in sudah_pinjam:
                sudah_pinjam.add(id_buku)
                baris_riwayat.append(
                    {
                        "id_mhs": id_pseudo,
                        "urutan": urutan,
                        "id_buku": id_buku,
                        "topik_favorit": favorit_str,
                    }
                )
            urutan += 1

        # Jaminan minimal 4 transaksi unik agar evaluasi 3-split berjalan tanpa error
        while len(sudah_pinjam) < MIN_TRANSAKSI:
            t = rng.choice(favorit) if rng.random() < PROB_FAVORIT else rng.choice(topik_list)
            daftar_buku = buku_per_topik[str(t)]
            id_buku = daftar_buku[int(rng.integers(len(daftar_buku)))]
            if id_buku not in sudah_pinjam:
                sudah_pinjam.add(id_buku)
                baris_riwayat.append(
                    {
                        "id_mhs": id_pseudo,
                        "urutan": urutan,
                        "id_buku": id_buku,
                        "topik_favorit": favorit_str,
                    }
                )
            urutan += 1

    assert len(set(peta_pseudo.values())) == N_MAHASISWA, (
        "Terjadi tabrakan hash pseudonim pada 400 mahasiswa!"
    )

    df = pd.DataFrame(
        baris_riwayat, columns=["id_mhs", "urutan", "id_buku", "topik_favorit"]
    )
    df = df.sort_values(["id_mhs", "urutan"]).reset_index(drop=True)
    return df


def validasi_output(katalog_lama: pd.DataFrame, riwayat_lama: pd.DataFrame):
    """Menjalankan seluruh assertion wajib pada file output eksperimen 400."""
    kat_400 = pd.read_csv(KATALOG_400_PATH)
    riw_400 = pd.read_csv(RIWAYAT_400_PATH)

    # 1. Katalog 120 buku dan 100% identik dengan katalog lama
    assert len(kat_400) == 120, f"Jumlah buku harus 120, ditemukan {len(kat_400)}"
    assert list(kat_400.columns) == list(katalog_lama.columns), "Kolom katalog berbeda"
    assert (kat_400["id_buku"].values == katalog_lama["id_buku"].values).all(), (
        "id_buku tidak identik dengan katalog lama"
    )
    assert (
        kat_400["deskripsi_diperkaya"].values
        == katalog_lama["deskripsi_diperkaya"].values
    ).all(), "deskripsi_diperkaya tidak identik dengan katalog lama"
    assert kat_400.isna().sum().sum() == 0, "Ada NaN di katalog_buku_400.csv"

    # 2. Jumlah mahasiswa unik tepat 400
    assert riw_400["id_mhs"].nunique() == 400, (
        f"Jumlah mahasiswa unik harus 400, ditemukan {riw_400['id_mhs'].nunique()}"
    )

    # 3. Kolom, tidak ada duplikat (id_mhs, id_buku), tidak ada NaN
    assert list(riw_400.columns) == list(riwayat_lama.columns), "Kolom riwayat berbeda"
    assert riw_400.duplicated(["id_mhs", "id_buku"]).sum() == 0, (
        "Ditemukan duplikat (id_mhs, id_buku)"
    )
    assert riw_400.isna().sum().sum() == 0, "Ada NaN di riwayat_peminjaman_400.csv"
    assert set(riw_400["id_buku"]).issubset(set(kat_400["id_buku"])), (
        "Ada id_buku yatim di riwayat_peminjaman_400.csv"
    )

    # 4. Minimal transaksi >= 4 dan rata-rata sejajar dengan dataset 40 mahasiswa
    per_mhs_400 = riw_400.groupby("id_mhs").size()
    per_mhs_40 = riwayat_lama.groupby("id_mhs").size()
    assert per_mhs_400.min() >= MIN_TRANSAKSI, (
        f"Minimal transaksi per mahasiswa {per_mhs_400.min()} < {MIN_TRANSAKSI}"
    )
    assert abs(per_mhs_400.mean() - per_mhs_40.mean()) < 0.5, (
        f"Rata-rata transaksi ({per_mhs_400.mean():.2f}) terlalu jauh dari 40 mhs ({per_mhs_40.mean():.2f})"
    )

    # 5. Tidak ada ID mentah ^M\d+$ tersisa; semua berformat MHS-...
    pola_mentah = re.compile(r"^M\d+$")
    assert not riw_400["id_mhs"].apply(lambda x: bool(pola_mentah.match(str(x)))).any(), (
        "Terdeteksi ID mentah ^M\\d+$ di output!"
    )
    assert riw_400["id_mhs"].str.match(r"^MHS-[0-9A-F]{8}$").all(), (
        "Ada id_mhs yang tidak sesuai format MHS-XXXXXXXX"
    )

    print("[ASSERT] SEMUA VALIDASI LOLOS (PASS).")
    return kat_400, riw_400


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Salin persis katalog 120 buku
    shutil.copyfile(KATALOG_LAMA_PATH, KATALOG_400_PATH)
    katalog_lama = pd.read_csv(KATALOG_LAMA_PATH)
    riwayat_lama = pd.read_csv(RIWAYAT_LAMA_PATH)

    # 2. Bangkitkan riwayat 400 mahasiswa berpseudonim
    salt = ambil_salt()
    riwayat_400 = bangkitkan_riwayat_400(katalog_lama, salt)
    riwayat_400.to_csv(RIWAYAT_400_PATH, index=False)

    # 3. Validasi otomatis
    kat_400, riw_400 = validasi_output(katalog_lama, riwayat_lama)

    # 4. Ringkasan statistik perbandingan 40 vs 400 mahasiswa
    c40 = riwayat_lama.groupby("id_mhs").size()
    c400 = riw_400.groupby("id_mhs").size()
    nol_40 = len(set(katalog_lama["id_buku"]) - set(riwayat_lama["id_buku"]))
    nol_400 = len(set(kat_400["id_buku"]) - set(riw_400["id_buku"]))

    print("\n=== Ringkasan Dataset 40 vs 400 Mahasiswa ===")
    print(
        f"40 mhs  -> buku={len(katalog_lama)} | mhs={riwayat_lama['id_mhs'].nunique()} | "
        f"transaksi={len(riwayat_lama)} | min/mean/maks={c40.min()}/{c40.mean():.2f}/{c40.max()} | "
        f"buku 0-pinjam={nol_40}"
    )
    print(
        f"400 mhs -> buku={len(kat_400)} | mhs={riw_400['id_mhs'].nunique()} | "
        f"transaksi={len(riw_400)} | min/mean/maks={c400.min()}/{c400.mean():.2f}/{c400.max()} | "
        f"buku 0-pinjam={nol_400}"
    )
    print(f"Output:\n  - {KATALOG_400_PATH}\n  - {RIWAYAT_400_PATH}")


if __name__ == "__main__":
    main()
