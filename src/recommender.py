"""
src/recommender.py — Model & Layanan Rekomendasi Buku Content-Based
Kelompok 5: Sistem Rekomendasi Buku Perpustakaan Informatika

Mengikuti pola decoupling Modul 6:
  1. train_and_save_model() -> melatih TF-IDF terbaik (Varian 3a) dan menyimpan
     artefak ke `models/recommender_model.joblib`.
  2. load_recommender()     -> memuat artefak `.joblib` (tanpa melatih ulang) dan
     menyediakan 3 method siap-JSON untuk Flask:
       - get_recommendations(id_mhs, k=5, personalized=True)
       - get_similar_books(id_buku, k=5)
       - search_books(query, k=10)
"""

from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent.parent
KATALOG_PATH = BASE_DIR / "data" / "clean" / "katalog_buku_diperkaya.csv"
RIWAYAT_PATH = BASE_DIR / "data" / "clean" / "riwayat_pinjam_pseudonim.csv"
MAHASISWA_PATH = BASE_DIR / "data" / "clean" / "mahasiswa.csv"
DEFAULT_MODEL_PATH = BASE_DIR / "models" / "recommender_model.joblib"

BEST_CONFIG = {
    "kolom_deskripsi": "deskripsi_diperkaya",
    "bobot_judul": 2,
    "ngram_range": (1, 2),
    "sublinear_tf": True,
    "recency_base": 1.0,
    "alpha_pop": 0.0,
    "max_per_topik": 3,
}


def hitung_popularitas(katalog: pd.DataFrame, riwayat_latih: pd.DataFrame):
    """
    Menghitung urutan buku terpopuler dan skor popularitas ternormalisasi [0, 1]
    murni dari data latih (mencegah data leakage).
    """
    counts = riwayat_latih["id_buku"].value_counts()
    pop_df = katalog[["id_buku", "topik"]].copy()
    pop_df["jumlah_pinjam"] = pop_df["id_buku"].map(counts).fillna(0).astype(int)
    pop_df = pop_df.sort_values(["jumlah_pinjam", "id_buku"], ascending=[False, True])

    daftar_populer = list(pop_df["id_buku"])
    pop_vec = np.array([counts.get(b, 0) for b in katalog["id_buku"]], dtype=float)
    max_val = pop_vec.max()
    pop_norm = pop_vec / max_val if max_val > 0 else pop_vec
    return daftar_populer, pop_norm


def rekomendasi_populer(histori: list, daftar_populer: list, k: int = 5) -> list:
    """Baseline: k buku paling sering dipinjam di luar riwayat mahasiswa."""
    sudah_pinjam = set(histori)
    return [b for b in daftar_populer if b not in sudah_pinjam][:k]


def rekomendasi_cold_start(
    daftar_populer: list,
    buku_ke_topik: dict,
    k: int = 5,
    max_per_topik: int = 1,
    kecualikan: set | None = None,
) -> list:
    """
    Fallback untuk mahasiswa baru (tanpa riwayat) atau mode personalisasi nonaktif.
    Mengembalikan k buku populer yang beragam topiknya (default maks. 1 buku per topik).
    """
    kecualikan = kecualikan or set()
    terpilih = []
    hitung_topik = {}

    for id_buku in daftar_populer:
        if id_buku in kecualikan:
            continue
        topik = buku_ke_topik[id_buku]
        if hitung_topik.get(topik, 0) < max_per_topik:
            terpilih.append(id_buku)
            hitung_topik[topik] = hitung_topik.get(topik, 0) + 1
            if len(terpilih) == k:
                break

    if len(terpilih) < k:
        sudah = set(terpilih) | kecualikan
        for id_buku in daftar_populer:
            if id_buku not in sudah:
                terpilih.append(id_buku)
                if len(terpilih) == k:
                    break
    return terpilih


class ContentBasedRecommender:
    """Model rekomendasi buku berbasis TF-IDF + cosine similarity yang modular."""

    def __init__(
        self,
        kolom_deskripsi: str = "deskripsi_diperkaya",
        bobot_judul: int = 2,
        ngram_range: tuple = (1, 2),
        sublinear_tf: bool = True,
        recency_base: float = 1.0,
        alpha_pop: float = 0.0,
        max_per_topik: int | None = 3,
    ):
        self.kolom_deskripsi = kolom_deskripsi
        self.bobot_judul = bobot_judul
        self.ngram_range = ngram_range
        self.sublinear_tf = sublinear_tf
        self.recency_base = recency_base
        self.alpha_pop = alpha_pop
        self.max_per_topik = max_per_topik

        self.vectorizer = None
        self.matriks = None
        self.katalog = None
        self.id_ke_idx = {}
        self.id_buku_arr = None
        self.topik_arr = None
        self.buku_ke_topik = {}
        self.buku_ke_judul = {}
        self.daftar_populer = []
        self.pop_norm = None

    def _bangun_teks(self, katalog: pd.DataFrame) -> pd.Series:
        judul = katalog["judul"].fillna("")
        deskripsi = katalog[self.kolom_deskripsi].fillna("")
        bagian_judul = (" " + judul) * self.bobot_judul
        return (bagian_judul.str.strip() + " " + deskripsi).str.strip()

    def _set_indeks_katalog(self, katalog: pd.DataFrame):
        self.katalog = katalog.reset_index(drop=True).copy()
        self.id_buku_arr = self.katalog["id_buku"].to_numpy()
        self.topik_arr = self.katalog["topik"].to_numpy()
        self.id_ke_idx = {str(b): i for i, b in enumerate(self.id_buku_arr)}
        self.buku_ke_topik = dict(zip(self.katalog["id_buku"], self.katalog["topik"]))
        self.buku_ke_judul = dict(zip(self.katalog["id_buku"], self.katalog["judul"]))

    def fit(self, katalog: pd.DataFrame, riwayat_latih: pd.DataFrame):
        """Melatih TF-IDF vectorizer pada katalog dan menghitung popularitas latih."""
        self._set_indeks_katalog(katalog)
        teks = self._bangun_teks(self.katalog)

        self.vectorizer = TfidfVectorizer(
            ngram_range=self.ngram_range,
            sublinear_tf=self.sublinear_tf,
        )
        self.matriks = self.vectorizer.fit_transform(teks)
        self.daftar_populer, self.pop_norm = hitung_popularitas(
            self.katalog, riwayat_latih
        )
        return self

    def _hitung_skor(self, idx_histori: list) -> np.ndarray:
        n = len(idx_histori)
        bobot = np.array([self.recency_base**i for i in range(n)], dtype=float)
        bobot /= bobot.sum()

        profil = np.asarray(self.matriks[idx_histori].T.dot(bobot)).reshape(1, -1)
        skor = cosine_similarity(profil, self.matriks)[0]

        if self.alpha_pop > 0.0:
            skor = (1.0 - self.alpha_pop) * skor + self.alpha_pop * self.pop_norm

        skor[idx_histori] = -1.0
        return skor

    def _pilih_dengan_reranking(self, skor: np.ndarray, k: int) -> list:
        urutan = np.argsort(-skor)
        if self.max_per_topik is None:
            return [int(i) for i in urutan[:k]]

        terpilih = []
        hitung_topik = {}
        for idx in urutan:
            if skor[idx] < 0:
                continue
            topik = self.topik_arr[idx]
            if hitung_topik.get(topik, 0) < self.max_per_topik:
                terpilih.append(int(idx))
                hitung_topik[topik] = hitung_topik.get(topik, 0) + 1
                if len(terpilih) == k:
                    break
        return terpilih

    def rekomendasikan(
        self, histori: list, k: int = 5, personalized: bool = True
    ) -> list:
        """Mengembalikan daftar k id_buku rekomendasi (mendukung cold start & non-personal)."""
        idx_histori = [self.id_ke_idx[b] for b in histori if b in self.id_ke_idx]

        if (not personalized) or len(idx_histori) == 0:
            return rekomendasi_cold_start(
                self.daftar_populer,
                self.buku_ke_topik,
                k=k,
                max_per_topik=1,
                kecualikan=set(histori) if personalized else set(),
            )

        skor = self._hitung_skor(idx_histori)
        top_idx = self._pilih_dengan_reranking(skor, k=k)
        return [str(self.id_buku_arr[i]) for i in top_idx]

    def rekomendasikan_dengan_alasan(
        self, histori: list, k: int = 5, personalized: bool = True
    ) -> list:
        """Mengembalikan daftar dict rekomendasi lengkap dengan alasan singkat."""
        idx_histori = [self.id_ke_idx[b] for b in histori if b in self.id_ke_idx]

        if (not personalized) or len(idx_histori) == 0:
            ids = self.rekomendasikan(histori, k=k, personalized=personalized)
            alasan = (
                "Rekomendasi populer dan beragam (mode non-personal / pengguna baru)"
            )
            return [
                {
                    "id_buku": b,
                    "judul": self.buku_ke_judul[b],
                    "topik": self.buku_ke_topik[b],
                    "skor": round(float(self.pop_norm[self.id_ke_idx[b]]), 4),
                    "alasan": alasan,
                }
                for b in ids
            ]

        skor = self._hitung_skor(idx_histori)
        top_idx = self._pilih_dengan_reranking(skor, k=k)

        sim_ke_histori = cosine_similarity(
            self.matriks[top_idx], self.matriks[idx_histori]
        )
        hasil = []
        for pos, idx_kandidat in enumerate(top_idx):
            id_b = str(self.id_buku_arr[idx_kandidat])
            idx_pemicu = idx_histori[int(np.argmax(sim_ke_histori[pos]))]
            judul_pemicu = self.buku_ke_judul[str(self.id_buku_arr[idx_pemicu])]
            hasil.append(
                {
                    "id_buku": id_b,
                    "judul": self.buku_ke_judul[id_b],
                    "topik": self.buku_ke_topik[id_b],
                    "skor": round(float(skor[idx_kandidat]), 4),
                    "alasan": f"Karena Anda meminjam {judul_pemicu}",
                }
            )
        return hasil

    def buku_serupa(self, id_buku: str, k: int = 5) -> list:
        """Mengembalikan k buku paling mirip berdasarkan cosine similarity konten."""
        if id_buku not in self.id_ke_idx:
            return []
        idx = self.id_ke_idx[id_buku]
        skor = cosine_similarity(self.matriks[idx], self.matriks)[0]
        skor[idx] = -1.0
        top_idx = np.argsort(-skor)[:k]
        return [
            {
                "id_buku": str(self.id_buku_arr[i]),
                "judul": self.buku_ke_judul[str(self.id_buku_arr[i])],
                "topik": self.buku_ke_topik[str(self.id_buku_arr[i])],
                "skor": round(float(skor[i]), 4),
            }
            for i in top_idx
        ]


class RecommenderService:
    """
    Antarmuka siap pakai untuk Flask (App Engineer).
    Dimuat dari artefak `.joblib` melalui `load_recommender()`.
    """

    def __init__(self, artifact: dict):
        cfg = artifact["config"]
        self.model = ContentBasedRecommender(**cfg)
        self.model.vectorizer = artifact["vectorizer"]
        self.model.matriks = artifact["matriks"]
        self.model._set_indeks_katalog(artifact["katalog"])
        self.model.daftar_populer = artifact["daftar_populer"]
        self.model.pop_norm = artifact["pop_norm"]

        self.riwayat_per_mhs: dict = artifact["riwayat_per_mhs"]
        self.daftar_mahasiswa: set = artifact["daftar_mahasiswa"]

    def get_recommendations(
        self,
        id_mhs: str,
        k: int = 5,
        personalized: bool = True,
        histori_override: list | None = None,
    ) -> dict:
        """
        Menghasilkan 5 rekomendasi buku untuk `id_mhs` (format siap JSON).
        - Jika `id_mhs` tidak terdaftar (dan tidak ada `histori_override`) -> status `not_found`.
        - Jika belum punya riwayat (cold start) atau `personalized=False` -> populer beragam.
        - Jika aktif & `personalized=True` -> 5 buku belum dipinjam + alasan.
        """
        if histori_override is None and id_mhs not in self.daftar_mahasiswa:
            return {
                "status": "not_found",
                "error": f"Mahasiswa '{id_mhs}' tidak ditemukan.",
                "id_mhs": id_mhs,
                "rekomendasi": [],
            }

        histori = (
            list(histori_override)
            if histori_override is not None
            else self.riwayat_per_mhs.get(id_mhs, [])
        )

        if not personalized:
            mode = "non_personal"
        elif len(histori) == 0:
            mode = "cold_start"
        else:
            mode = "personal"

        recs = self.model.rekomendasikan_dengan_alasan(
            histori=histori, k=k, personalized=personalized
        )
        return {
            "status": "ok",
            "id_mhs": id_mhs,
            "mode": mode,
            "jumlah_hasil": len(recs),
            "rekomendasi": recs,
        }

    def get_similar_books(self, id_buku: str, k: int = 5) -> dict:
        """Mengembalikan k buku paling mirip dengan `id_buku`, atau status `not_found`."""
        if id_buku not in self.model.id_ke_idx:
            return {
                "status": "not_found",
                "error": f"Buku '{id_buku}' tidak ditemukan.",
                "id_buku": id_buku,
                "buku_serupa": [],
            }

        serupa = self.model.buku_serupa(id_buku, k=k)
        return {
            "status": "ok",
            "id_buku": id_buku,
            "judul": self.model.buku_ke_judul[id_buku],
            "topik": self.model.buku_ke_topik[id_buku],
            "jumlah_hasil": len(serupa),
            "buku_serupa": serupa,
        }

    def search_books(self, query: str, k: int = 10) -> dict:
        """Pencarian buku sederhana berdasarkan judul, topik, atau deskripsi."""
        q = (query or "").strip().lower()
        katalog = self.model.katalog

        if not q:
            subset = katalog.head(k)
        else:
            in_id = katalog["id_buku"].str.lower().str.contains(q, regex=False)
            in_judul = katalog["judul"].str.lower().str.contains(q, regex=False)
            in_topik = katalog["topik"].str.lower().str.contains(q, regex=False)
            in_desk = (
                katalog["deskripsi_diperkaya"]
                .fillna("")
                .str.lower()
                .str.contains(q, regex=False)
            )
            skor_cari = in_id.astype(int) * 4 + in_judul.astype(int) * 3 + in_topik.astype(int) * 2 + in_desk.astype(int)
            subset = (
                katalog.assign(_skor_cari=skor_cari)
                .query("_skor_cari > 0")
                .sort_values(["_skor_cari", "id_buku"], ascending=[False, True])
                .head(k)
            )

        hasil = [
            {
                "id_buku": str(row["id_buku"]),
                "judul": str(row["judul"]),
                "topik": str(row["topik"]),
                "level": str(row["level"]),
                "deskripsi": str(row["deskripsi_diperkaya"]),
            }
            for _, row in subset.iterrows()
        ]
        return {
            "status": "ok",
            "query": query,
            "jumlah_hasil": len(hasil),
            "hasil": hasil,
        }


def train_and_save_model(model_path: Path | str = DEFAULT_MODEL_PATH) -> Path:
    """
    Melatih model terbaik (Varian 3a) pada data bersih dan menyimpan artefak
    (vectorizer, matriks TF-IDF, metadata katalog, riwayat, konfigurasi) ke `.joblib`.
    """
    katalog = pd.read_csv(KATALOG_PATH)
    riwayat = pd.read_csv(RIWAYAT_PATH)
    mahasiswa = pd.read_csv(MAHASISWA_PATH)

    model = ContentBasedRecommender(**BEST_CONFIG).fit(katalog, riwayat)

    riwayat_sorted = riwayat.sort_values(["id_mhs", "urutan"])
    riwayat_per_mhs = {
        str(mhs): list(grup["id_buku"])
        for mhs, grup in riwayat_sorted.groupby("id_mhs")
    }
    daftar_mahasiswa = set(mahasiswa["id_mhs"].astype(str)) | set(
        riwayat_per_mhs.keys()
    )

    katalog_ringkas = katalog[
        ["id_buku", "judul", "topik", "level", "deskripsi_diperkaya"]
    ].copy()

    artifact = {
        "config": BEST_CONFIG,
        "vectorizer": model.vectorizer,
        "matriks": model.matriks,
        "katalog": katalog_ringkas,
        "daftar_populer": model.daftar_populer,
        "pop_norm": model.pop_norm,
        "riwayat_per_mhs": riwayat_per_mhs,
        "daftar_mahasiswa": daftar_mahasiswa,
    }

    target = Path(model_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(artifact, target)
    print(
        f"Model berhasil dilatih dan disimpan ke: {target} "
        f"({len(katalog_ringkas)} buku, {len(daftar_mahasiswa)} mahasiswa)"
    )
    return target


def load_recommender(
    model_path: Path | str = DEFAULT_MODEL_PATH,
) -> RecommenderService:
    """Memuat artefak `.joblib` dan mengembalikan objek `RecommenderService`."""
    artifact = joblib.load(model_path)
    return RecommenderService(artifact)


if __name__ == "__main__":
    train_and_save_model()
