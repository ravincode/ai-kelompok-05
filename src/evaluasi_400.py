"""
src/evaluasi_400.py — Evaluasi 3-Split & Analisis Kesalahan Dataset 400 Mahasiswa
Kelompok 5: Sistem Rekomendasi Buku Perpustakaan Informatika

Menguji dataset skala besar (`data/eksperimen_400/`) dengan memakai ulang secara langsung
kode asli dari `src/recommender.py`, `src/evaluate.py`, dan `src/error_analysis.py`
(anti-logic drift), tanpa mengubah file lama mana pun.

Output otomatis:
  - results/eksperimen_400/hasil_evaluasi_400.csv
  - results/eksperimen_400/hasil_evaluasi_400.md
  - results/eksperimen_400/analisis_kesalahan_400.md
"""

from collections import Counter
import math
from pathlib import Path
import sys
import time

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from error_analysis import bangun_model_terbaik  # noqa: E402
from evaluate import (  # noqa: E402
    EKSPERIMEN_CONFIG,
    pilih_model_terbaik,
    split_train_val_test,
)
from recommender import (  # noqa: E402
    BEST_CONFIG,
    ContentBasedRecommender,
    DEFAULT_MODEL_PATH,
    hitung_popularitas,
    rekomendasi_populer,
)

BASE_DIR = SRC_DIR.parent
KATALOG_400_PATH = BASE_DIR / "data" / "eksperimen_400" / "katalog_buku_400.csv"
RIWAYAT_400_PATH = BASE_DIR / "data" / "eksperimen_400" / "riwayat_peminjaman_400.csv"
OUT_DIR = BASE_DIR / "results" / "eksperimen_400"
K = 5


def wilson_ci_95(hits: int, n: int) -> tuple[float, float, float]:
    """Menghitung 95% Wilson confidence interval (low, high, half_width)."""
    if n == 0:
        return 0.0, 0.0, 0.0
    z = 1.959963984540054
    p = hits / n
    denom = 1.0 + (z**2) / n
    center = (p + (z**2) / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) / n) + (z**2) / (4.0 * n**2))) / denom
    return max(0.0, center - half), min(1.0, center + half), half


def verifikasi_artefak_e5(katalog_400: pd.DataFrame, riwayat_latih: pd.DataFrame) -> dict:
    """
    Memastikan matriks TF-IDF model E5 yang dilatih pada katalog_400
    100% identik (shape, kosakata, nilai matriks) dengan models/recommender_model.joblib.
    """
    artefak = joblib.load(DEFAULT_MODEL_PATH)
    model_e5 = ContentBasedRecommender(**BEST_CONFIG).fit(katalog_400, riwayat_latih)

    assert artefak["config"] == BEST_CONFIG, "Konfigurasi artefak tidak sama dengan BEST_CONFIG!"
    assert model_e5.matriks.shape == artefak["matriks"].shape, (
        f"Dimensi matriks berbeda: {model_e5.matriks.shape} vs {artefak['matriks'].shape}"
    )
    assert len(model_e5.vectorizer.vocabulary_) == len(artefak["vectorizer"].vocabulary_), (
        "Jumlah fitur kosakata berbeda!"
    )
    assert model_e5.vectorizer.vocabulary_ == artefak["vectorizer"].vocabulary_, (
        "Pemetaan fitur kosakata TF-IDF berbeda!"
    )
    assert np.allclose(model_e5.matriks.toarray(), artefak["matriks"].toarray()), (
        "Nilai matriks TF-IDF tidak identik dengan models/recommender_model.joblib!"
    )

    info = {
        "status": "PASS",
        "shape": model_e5.matriks.shape,
        "vocab_size": len(model_e5.vectorizer.vocabulary_),
        "config": artefak["config"],
    }
    print(
        f"[VERIFIKASI ARTEFAK E5] PASS — shape={info['shape']}, "
        f"kosakata={info['vocab_size']} fitur, np.allclose=True "
        f"(100% identik dengan {DEFAULT_MODEL_PATH.name})"
    )
    return info


def evaluasi_model_lengkap(
    kode: str,
    nama: str,
    tahap: str,
    fungsi_rek,
    splits: list,
    katalog: pd.DataFrame,
    riwayat_latih: pd.DataFrame,
    k: int = K,
) -> dict:
    """Menghitung metrik lengkap (termasuk 95% CI, % 1-topik, paparan populer, latensi)."""
    buku_ke_topik = dict(zip(katalog["id_buku"], katalog["topik"]))
    n_buku = len(katalog)

    # Definisi paparan buku populer identik dengan src/analisis_etika.py (20% teratas di latih)
    pinjam_latih = (
        riwayat_latih["id_buku"]
        .value_counts()
        .reindex(katalog["id_buku"], fill_value=0)
    )
    ambang_populer = pinjam_latih.quantile(0.80)
    buku_populer = set(pinjam_latih[pinjam_latih >= ambang_populer].index)
    buku_nol_pinjam = set(pinjam_latih[pinjam_latih == 0].index)

    hits = 0
    precisions = []
    diversities = []
    satu_topik = 0
    paparan = Counter()
    latensi_ms = []

    for item in splits:
        t0 = time.perf_counter()
        rek = fungsi_rek(item["latih"], k=k)
        latensi_ms.append((time.perf_counter() - t0) * 1000.0)

        paparan.update(rek)
        if item["uji"] in rek:
            hits += 1

        topik_rek = [buku_ke_topik[b] for b in rek]
        favorit = set(item["topik_favorit"])
        precisions.append(sum(t in favorit for t in topik_rek) / len(topik_rek))
        n_topik_unik = len(set(topik_rek))
        diversities.append(n_topik_unik)
        if n_topik_unik == 1:
            satu_topik += 1

    n_mhs = len(splits)
    hit_rate = hits / n_mhs
    ci_lo, ci_hi, ci_margin = wilson_ci_95(hits, n_mhs)
    total_rek = sum(paparan.values())
    paparan_pop_pct = (
        100.0 * sum(v for b, v in paparan.items() if b in buku_populer) / total_rek
    )
    nol_pinjam_direk = len(set(paparan.keys()) & buku_nol_pinjam)

    return {
        "Tahap": tahap,
        "Kode": kode,
        "Model": nama,
        "Hit": f"{hits}/{n_mhs}",
        "HitRate@5": round(hit_rate, 4),
        "CI95_Margin": round(ci_margin, 4),
        "CI95_Rentang": f"[{ci_lo:.3f}, {ci_hi:.3f}]",
        "Precision@5 (Topik)": round(float(np.mean(precisions)), 4),
        "Keberagaman": round(float(np.mean(diversities)), 2),
        "Mhs 1 Topik (%)": round(100.0 * satu_topik / n_mhs, 1),
        "Coverage (%)": round(100.0 * len(paparan) / n_buku, 1),
        "Buku Direk": f"{len(paparan)}/{n_buku}",
        "Buku 0-Pinjam Direk": f"{nol_pinjam_direk}/{len(buku_nol_pinjam)}",
        "Paparan Populer (%)": round(paparan_pop_pct, 1),
        "Latensi/Mhs (ms)": round(float(np.mean(latensi_ms)), 3),
    }


def jalankan_eksperimen_400(
    katalog: pd.DataFrame,
    riwayat_latih: pd.DataFrame,
    splits: list,
    tahap: str,
    daftar_kode: list[str] | None = None,
):
    """Menjalankan sekumpulan konfigurasi EKSPERIMEN_CONFIG pada dataset 400 mahasiswa."""
    daftar_populer, _ = hitung_popularitas(katalog, riwayat_latih)
    hasil = []
    model_map = {}

    for kode, nama, cfg in EKSPERIMEN_CONFIG:
        if daftar_kode is not None and kode not in daftar_kode:
            continue

        if cfg is None:
            fn = lambda hist, k=K, dp=daftar_populer: rekomendasi_populer(
                hist, dp, k=k
            )
        else:
            m = ContentBasedRecommender(**cfg).fit(katalog, riwayat_latih)
            model_map[kode] = m
            fn = m.rekomendasikan

        hasil.append(
            evaluasi_model_lengkap(
                kode, nama, tahap, fn, splits, katalog, riwayat_latih, k=K
            )
        )

    return pd.DataFrame(hasil), model_map


def jalankan_analisis_kesalahan_400(
    katalog: pd.DataFrame,
    riwayat: pd.DataFrame,
    riwayat_latih_uji: pd.DataFrame,
    uji_splits: list,
):
    """
    Analisis kesalahan model E5 pada Uji Final 400 mahasiswa memakai 5 kategori miss
    yang identik dengan src/error_analysis.py.
    """
    model = bangun_model_terbaik(katalog, riwayat_latih_uji)

    buku_ke_topik = dict(zip(katalog["id_buku"], katalog["topik"]))
    buku_ke_judul = dict(zip(katalog["id_buku"], katalog["judul"]))
    buku_ke_level = dict(zip(katalog["id_buku"], katalog["level"]))
    pinjam_counts = riwayat["id_buku"].value_counts().to_dict()

    miss_records = []
    hit_count = 0
    frek_rekomendasi = Counter()

    for item in uji_splits:
        id_mhs = item["id_mhs"]
        latih = item["latih"]
        uji = item["uji"]
        favorit = set(item["topik_favorit"])

        rek = model.rekomendasikan(latih, k=K)
        frek_rekomendasi.update(rek)

        if uji in rek:
            hit_count += 1
            continue

        idx_histori = [model.id_ke_idx[b] for b in latih]
        skor = model._hitung_skor(idx_histori)
        urutan = list(model.id_buku_arr[np.argsort(-skor)])
        rank_sebelum_rerank = urutan.index(uji) + 1

        topik_uji = buku_ke_topik[uji]
        topik_latih_unik = {buku_ke_topik[b] for b in latih}

        if topik_uji not in favorit:
            pola = "Buku uji di luar topik favorit (eksplorasi acak 20%)"
        elif topik_uji not in topik_latih_unik:
            pola = "Topik buku uji belum pernah muncul di riwayat latih"
        elif rank_sebelum_rerank <= 5:
            pola = "Tergeser oleh re-ranking keberagaman (maks 3/topik)"
        elif len(topik_latih_unik) >= 4:
            pola = "Riwayat menyebar (>=4 topik) sehingga profil encer"
        else:
            pola = "Kalah skor kemiripan teks dari buku lain di topik sama"

        miss_records.append(
            {
                "id_mhs": id_mhs,
                "jml_latih": len(latih),
                "topik_unik_latih": len(topik_latih_unik),
                "id_uji": uji,
                "topik_uji": topik_uji,
                "uji_di_favorit": topik_uji in favorit,
                "rank_sebelum_rerank": rank_sebelum_rerank,
                "pola": pola,
            }
        )

    df_miss = pd.DataFrame(miss_records)
    pernah_rek = set(frek_rekomendasi.keys())
    tidak_pernah_rek = sorted(set(katalog["id_buku"]) - pernah_rek)

    sim_matrix = cosine_similarity(model.matriks)
    sim_dalam_topik = {}
    for idx, row in katalog.iterrows():
        sama_topik = katalog.index[
            (katalog["topik"] == row["topik"]) & (katalog.index != idx)
        ]
        sim_dalam_topik[row["id_buku"]] = float(sim_matrix[idx, sama_topik].mean())

    avg_sim_pernah = float(np.mean([sim_dalam_topik[b] for b in pernah_rek]))
    avg_sim_tidak = (
        float(np.mean([sim_dalam_topik[b] for b in tidak_pernah_rek]))
        if tidak_pernah_rek
        else 0.0
    )

    ringkasan_pola = df_miss["pola"].value_counts()
    n_mhs = len(uji_splits)
    md_path = OUT_DIR / "analisis_kesalahan_400.md"

    lines = [
        "# Analisis Kesalahan Model Terbaik (E5) — Skala 400 Mahasiswa",
        "",
        "Model yang dianalisis: **E5** (`2× judul + deskripsi_diperkaya`, `ngram_range=(1, 2)`, `sublinear_tf=True`, *re-ranking* maks. 3 buku/topik) pada skema uji final (profil latih + validasi, buku terakhir sebagai uji) untuk **400 mahasiswa** dan **120 buku**.",
        "",
        f"- **Mahasiswa mendapat hit:** {hit_count} dari {n_mhs} (`HitRate@5 = {hit_count / n_mhs:.4f}`)",
        f"- **Mahasiswa tanpa hit (*miss*):** {len(df_miss)} dari {n_mhs} (`{len(df_miss) / n_mhs * 100:.1f}%`)",
        f"- **Buku pernah direkomendasikan:** {len(pernah_rek)} dari {len(katalog)} (`Coverage = {len(pernah_rek) / len(katalog) * 100:.1f}%`)",
        f"- **Buku tidak pernah direkomendasikan:** {len(tidak_pernah_rek)} dari {len(katalog)} (`{len(tidak_pernah_rek) / len(katalog) * 100:.1f}%`)",
        "",
        "---",
        "",
        "## 1. Ringkasan 5 Kategori Penyebab *Miss*",
        "",
        "| Pola Penyebab | Jumlah Mahasiswa | Persentase dari Miss |",
        "|---|---:|---:|",
    ]
    for pola, cnt in ringkasan_pola.items():
        lines.append(f"| {pola} | {cnt} | {cnt / len(df_miss) * 100:.1f}% |")

    lines.extend(
        [
            "",
            f"### Sampel Mahasiswa Tanpa Hit (15 dari {len(df_miss)} Mahasiswa)",
            "",
            "| `id_mhs` | Jml Latih | Topik Unik Latih | Buku Uji (`topik`) | Di Favorit? | Rank Pra-Rerank | Pola Utama |",
            "|---|---:|---:|---|---:|---:|---|",
        ]
    )
    for _, r in df_miss.head(15).iterrows():
        fav_str = "Ya" if r["uji_di_favorit"] else "Tidak"
        lines.append(
            f"| `{r['id_mhs']}` | {r['jml_latih']} | {r['topik_unik_latih']} | "
            f"`{r['id_uji']}` ({r['topik_uji']}) | {fav_str} | #{r['rank_sebelum_rerank']} | {r['pola']} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 2. Analisis Buku Tidak Pernah Direkomendasikan",
            "",
        ]
    )
    if not tidak_pernah_rek:
        lines.append(
            "Pada skala **400 mahasiswa**, seluruh **120 dari 120 buku (`Coverage = 100,0%`)** pernah direkomendasikan kepada minimal satu mahasiswa (0 buku yang tidak pernah direkomendasikan)."
        )
    else:
        lines.append(
            f"Terdapat **{len(tidak_pernah_rek)} buku** (dari 120 katalog) yang tidak pernah direkomendasikan "
            f"(rata-rata kemiripan internal topik `{avg_sim_tidak:.3f}` vs `{avg_sim_pernah:.3f}` untuk buku yang pernah direkomendasikan):"
        )
        lines.append("")
        lines.append("| `id_buku` | Judul | Topik | Level | Jml Pinjam | Sim. ke Topik |")
        lines.append("|---|---|---|---|---:|---:|")
        for b in tidak_pernah_rek:
            lines.append(
                f"| `{b}` | {buku_ke_judul[b]} | {buku_ke_topik[b]} | "
                f"{buku_ke_level[b]} | {pinjam_counts.get(b, 0)} | {sim_dalam_topik[b]:.3f} |"
            )

    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "hit_count": hit_count,
        "miss_count": len(df_miss),
        "ringkasan_pola": ringkasan_pola,
        "tidak_pernah_rek": tidak_pernah_rek,
        "md_path": md_path,
    }


def format_tabel_md(df: pd.DataFrame) -> list[str]:
    baris = [
        "| Kode | Model | Hit | HitRate@5 | 95% CI (Wilson) | Precision@5 | Keberagaman | Mhs 1 Topik | Coverage | Paparan Populer | Latensi/Mhs |",
        "|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|",
    ]
    for _, r in df.iterrows():
        baris.append(
            f"| {r['Kode']} | {r['Model']} | {r['Hit']} | {r['HitRate@5']:.3f} (±{r['CI95_Margin']:.3f}) | "
            f"{r['CI95_Rentang']} | {r['Precision@5 (Topik)']:.3f} | {r['Keberagaman']:.2f} | "
            f"{r['Mhs 1 Topik (%)']:.1f}% | {r['Coverage (%)']:.1f}% ({r['Buku Direk']}) | "
            f"{r['Paparan Populer (%)']:.1f}% | {r['Latensi/Mhs (ms)']:.2f} ms |"
        )
    return baris


def simpan_hasil_400(
    df_val: pd.DataFrame,
    df_uji: pd.DataFrame,
    pemenang_val: dict,
    artefak_info: dict,
    total_detik: float,
    n_val_latih: int,
    n_uji_latih: int,
    n_transaksi: int,
):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = OUT_DIR / "hasil_evaluasi_400.csv"
    md_path = OUT_DIR / "hasil_evaluasi_400.md"

    df_gabung = pd.concat([df_val, df_uji], ignore_index=True)
    df_gabung.to_csv(csv_path, index=False)

    kode_win = pemenang_val["Kode"]
    row_e5 = df_uji[df_uji["Kode"] == "E5"].iloc[0]
    row_e0 = df_uji[df_uji["Kode"] == "E0"].iloc[0]
    row_e1 = df_uji[df_uji["Kode"] == "E1"].iloc[0]

    lines = [
        "# Hasil Evaluasi 3-Split Skala 400 Mahasiswa — Kelompok 5",
        "",
        f"Dataset: `120 buku` (8 topik × 15) · `400 mahasiswa` · `{n_transaksi} transaksi`.  ",
        f"- **Verifikasi Artefak `models/recommender_model.joblib`:** `{artefak_info['status']}` "
        f"(shape `{artefak_info['shape']}`, `{artefak_info['vocab_size']}` fitur, `np.allclose = True`).",
        f"- **Tahap Validasi:** `{n_val_latih}` transaksi latih, `400` transaksi validasi (buku ke-2 terakhir).",
        f"- **Tahap Uji Final (1× di akhir):** `{n_uji_latih}` transaksi latih+validasi, `400` transaksi uji (buku terakhir).",
        f"- **Total waktu evaluasi penuh:** `{total_detik:.2f} detik`.",
        "",
        "---",
        "",
        "## 1. Tabel Evaluasi Tahap Validasi (`E0–E6`, 400 Mahasiswa)",
        "",
        *format_tabel_md(df_val),
        "",
        f"**Model terpilih di Validasi** (syarat `Keberagaman >= 2,0` & `Coverage >= 45%`): "
        f"**`{kode_win}` — {pemenang_val['Model']}** (`HitRate@5 = {pemenang_val['HitRate@5']:.3f}`, "
        f"`Keberagaman = {pemenang_val['Keberagaman']:.2f}`, `Coverage = {pemenang_val['Coverage (%)']:.1f}%`).",
        "",
        "---",
        "",
        "## 2. Tabel Evaluasi Tahap Uji Final (`E0`, `E1`, `E5`, 400 Mahasiswa)",
        "",
        *format_tabel_md(df_uji),
        "",
        "### Ringkasan Utama Skala 400 Mahasiswa",
        f"- **HitRate@5 `E5`:** `{row_e5['HitRate@5']:.3f} ± {row_e5['CI95_Margin']:.3f}` (`{row_e5['Hit']}` hit, 95% CI `{row_e5['CI95_Rentang']}`) — jauh lebih stabil secara statistik dibanding 40 mahasiswa (`±0,12` → `±{row_e5['CI95_Margin']:.3f}`), dan unggul jauh atas Baseline Populer `E0` (`{row_e0['HitRate@5']:.3f}`).",
        f"- **Keberagaman & Anti *Filter Bubble*:** `E5` mencatat `{row_e5['Keberagaman']:.2f}` topik/5 buku dengan **`{row_e5['Mhs 1 Topik (%)']:.1f}%` mahasiswa yang hanya mendapat 1 topik** (turun drastis dari `E1` yang `{row_e1['Mhs 1 Topik (%)']:.1f}%`).",
        f"- **Coverage & Bias Popularitas:** `E5` mencapai `{row_e5['Coverage (%)']:.1f}%` (`{row_e5['Buku Direk']}` buku) dengan paparan buku populer `{row_e5['Paparan Populer (%)']:.1f}%` (vs `E0`: coverage `{row_e0['Coverage (%)']:.1f}%`, paparan populer `{row_e0['Paparan Populer (%)']:.1f}%`).",
        f"- **Efisiensi Inferensi:** rata-rata latensi `E5` hanya `{row_e5['Latensi/Mhs (ms)']:.2f} ms/mahasiswa`.",
    ]

    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return csv_path, md_path


def main():
    t_mulai = time.perf_counter()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    katalog_400 = pd.read_csv(KATALOG_400_PATH)
    riwayat_400 = pd.read_csv(RIWAYAT_400_PATH)

    (riwayat_latih_val, val_splits), (riwayat_latih_uji, uji_splits) = (
        split_train_val_test(riwayat_400)
    )

    # 1. Verifikasi kecocokan matriks TF-IDF dengan artefak produksi
    artefak_info = verifikasi_artefak_e5(katalog_400, riwayat_latih_uji)

    # 2. Tahap Validasi (E0–E6)
    df_val, _ = jalankan_eksperimen_400(
        katalog_400, riwayat_latih_val, val_splits, tahap="Validasi"
    )
    pemenang_val = pilih_model_terbaik(df_val)

    # 3. Tahap Uji Final (1x di akhir: E0, E1, E5)
    df_uji, _ = jalankan_eksperimen_400(
        katalog_400,
        riwayat_latih_uji,
        uji_splits,
        tahap="Uji Final",
        daftar_kode=["E0", "E1", "E5"],
    )

    # 4. Analisis Kesalahan E5 pada 400 mahasiswa
    err_info = jalankan_analisis_kesalahan_400(
        katalog_400, riwayat_400, riwayat_latih_uji, uji_splits
    )

    total_detik = time.perf_counter() - t_mulai
    csv_path, md_path = simpan_hasil_400(
        df_val=df_val,
        df_uji=df_uji,
        pemenang_val=pemenang_val,
        artefak_info=artefak_info,
        total_detik=total_detik,
        n_val_latih=len(riwayat_latih_val),
        n_uji_latih=len(riwayat_latih_uji),
        n_transaksi=len(riwayat_400),
    )

    cols_tampil = [
        "Kode",
        "Hit",
        "HitRate@5",
        "CI95_Rentang",
        "Precision@5 (Topik)",
        "Keberagaman",
        "Mhs 1 Topik (%)",
        "Coverage (%)",
        "Paparan Populer (%)",
        "Latensi/Mhs (ms)",
    ]
    print("\n=== [1] HASIL VALIDASI (E0–E6, 400 Mahasiswa) ===")
    print(df_val[cols_tampil].to_string(index=False))
    print(
        f"\nPemenang Validasi (Keberagaman >= 2.0 & Coverage >= 45%): "
        f"{pemenang_val['Kode']} — {pemenang_val['Model']}"
    )

    print("\n=== [2] HASIL UJI FINAL (E0, E1, E5, 400 Mahasiswa) ===")
    print(df_uji[cols_tampil].to_string(index=False))

    print("\n=== [3] RINGKASAN ANALISIS KESALAHAN E5 (400 Mahasiswa) ===")
    print(
        f"Hit: {err_info['hit_count']}/400 | Miss: {err_info['miss_count']}/400 | "
        f"Buku tak pernah direkomendasikan: {len(err_info['tidak_pernah_rek'])}/120"
    )
    for pola, cnt in err_info["ringkasan_pola"].items():
        print(f"  - {pola}: {cnt} ({cnt / err_info['miss_count'] * 100:.1f}%)")

    print(
        f"\nTotal waktu evaluasi: {total_detik:.2f} detik\n"
        f"Output tersimpan di:\n  - {csv_path}\n  - {md_path}\n  - {err_info['md_path']}"
    )


if __name__ == "__main__":
    main()
