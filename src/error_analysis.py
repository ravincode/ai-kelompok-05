"""
src/error_analysis.py — Analisis Kesalahan Model Terbaik (Step 3 Model Engineer)
Kelompok 5: Sistem Rekomendasi Buku Perpustakaan Informatika

Menganalisis hasil evaluasi uji final (profil latih + validasi, buku terakhir sebagai uji) model terbaik (E5):
  1. Mahasiswa tanpa hit (pola riwayat, posisi buku uji, topik di luar favorit).
  2. Buku yang tidak pernah direkomendasikan (distribusi topik, frekuensi pinjam,
     kemiripan rata-rata, dan penyebabnya).

Output:
  - Ringkasan di terminal
  - Laporan lengkap di results/analisis_kesalahan.md
"""

from collections import Counter
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

from evaluate import load_data, split_leave_one_out
from recommender import ContentBasedRecommender

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"


def bangun_model_terbaik(katalog: pd.DataFrame, riwayat_latih: pd.DataFrame):
    """Membangun model terbaik terpilih (E5)."""
    return ContentBasedRecommender(
        kolom_deskripsi="deskripsi_diperkaya",
        bobot_judul=2,
        ngram_range=(1, 2),
        sublinear_tf=True,
        recency_base=1.0,
        alpha_pop=0.0,
        max_per_topik=3,
    ).fit(katalog, riwayat_latih)


def analisis_kesalahan():
    katalog, riwayat = load_data()
    riwayat_latih, splits = split_leave_one_out(riwayat)
    model = bangun_model_terbaik(katalog, riwayat_latih)

    buku_ke_topik = dict(zip(katalog["id_buku"], katalog["topik"]))
    buku_ke_judul = dict(zip(katalog["id_buku"], katalog["judul"]))
    buku_ke_level = dict(zip(katalog["id_buku"], katalog["level"]))
    pinjam_counts = riwayat["id_buku"].value_counts().to_dict()

    # 1. Evaluasi per mahasiswa untuk analisis tanpa hit
    miss_records = []
    hit_count = 0
    frek_rekomendasi = Counter()

    for item in splits:
        id_mhs = item["id_mhs"]
        latih = item["latih"]
        uji = item["uji"]
        favorit = set(item["topik_favorit"])

        rek = model.rekomendasikan(latih, k=5)
        frek_rekomendasi.update(rek)

        if uji in rek:
            hit_count += 1
            continue

        # Hitung peringkat asli buku uji sebelum re-ranking
        idx_histori = [model.id_ke_idx[b] for b in latih]
        skor = model._hitung_skor(idx_histori)
        urutan = list(model.id_buku_arr[np.argsort(-skor)])
        rank_sebelum_rerank = urutan.index(uji) + 1

        topik_uji = buku_ke_topik[uji]
        topik_latih = [buku_ke_topik[b] for b in latih]
        topik_latih_unik = set(topik_latih)

        # Klasifikasikan penyebab utama miss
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

    # 2. Analisis buku yang tidak pernah direkomendasikan
    sim_matrix = cosine_similarity(model.matriks)
    pernah_rek = set(frek_rekomendasi.keys())
    tidak_pernah_rek = sorted(set(katalog["id_buku"]) - pernah_rek)

    # Hitung rata-rata kemiripan setiap buku dengan buku lain di topik yang sama
    sim_dalam_topik = {}
    for idx, row in katalog.iterrows():
        sama_topik = katalog.index[
            (katalog["topik"] == row["topik"]) & (katalog.index != idx)
        ]
        sim_dalam_topik[row["id_buku"]] = float(sim_matrix[idx, sama_topik].mean())

    avg_sim_pernah = float(np.mean([sim_dalam_topik[b] for b in pernah_rek]))
    avg_sim_tidak = float(np.mean([sim_dalam_topik[b] for b in tidak_pernah_rek]))

    # Cek berapa kali topik tsb dipinjam di riwayat latih
    topik_demand = Counter(buku_ke_topik[b] for b in riwayat_latih["id_buku"])

    tidak_rek_rows = []
    for b in tidak_pernah_rek:
        jml_pinjam = pinjam_counts.get(b, 0)
        sim_t = sim_dalam_topik[b]
        t = buku_ke_topik[b]
        if sim_t < avg_sim_pernah:
            alasan = "Kemiripan kosakata ke pusat topik relatif rendah"
        else:
            alasan = "Kalah skor/slot dari buku se-topik lain di Top-5"
        tidak_rek_rows.append(
            {
                "id_buku": b,
                "judul": buku_ke_judul[b],
                "topik": t,
                "level": buku_ke_level[b],
                "jml_pinjam": jml_pinjam,
                "sim_topik": round(sim_t, 3),
                "penyebab": alasan,
            }
        )
    df_tidak_rek = pd.DataFrame(tidak_rek_rows)

    # 3. Simpan laporan ke results/analisis_kesalahan.md
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    md_path = RESULTS_DIR / "analisis_kesalahan.md"

    ringkasan_pola = df_miss["pola"].value_counts()
    dist_topik_tidak = df_tidak_rek["topik"].value_counts()
    tidak_pernah_dipinjam = set(katalog["id_buku"]) - set(riwayat["id_buku"])
    irisan_nol_pinjam = sorted(set(tidak_pernah_rek) & tidak_pernah_dipinjam)

    lines = [
        "# Analisis Kesalahan Model Terbaik (E5) — Kelompok 5",
        "",
        "Model yang dianalisis: **E5** (`2× judul + deskripsi_diperkaya`, `ngram_range=(1, 2)`, `sublinear_tf=True`, *re-ranking* maks. 3 buku/topik) pada skema uji final (profil latih + validasi, buku terakhir sebagai uji) untuk 40 mahasiswa dan 120 buku.",
        "",
        f"- **Mahasiswa mendapat hit:** {hit_count} dari {len(splits)} (`HitRate@5 = {hit_count/len(splits):.3f}`)",
        f"- **Mahasiswa tanpa hit:** {len(df_miss)} dari {len(splits)}",
        f"- **Buku pernah direkomendasikan:** {len(pernah_rek)} dari {len(katalog)} (`Coverage = {len(pernah_rek)/len(katalog)*100:.1f}%`)",
        f"- **Buku tidak pernah direkomendasikan:** {len(df_tidak_rek)} dari {len(katalog)} (`{len(df_tidak_rek)/len(katalog)*100:.1f}%`)",
        "",
        "---",
        "",
        "## 1. Analisis Mahasiswa Tanpa Hit",
        "",
        "### Ringkasan Pola Penyebab Miss",
        "",
        "| Pola Penyebab | Jumlah Mahasiswa | Persentase dari Miss |",
        "|---|---:|---:|",
    ]
    for pola, cnt in ringkasan_pola.items():
        lines.append(f"| {pola} | {cnt} | {cnt / len(df_miss) * 100:.1f}% |")

    lines.extend(
        [
            "",
            "### Daftar Mahasiswa Tanpa Hit (Sampel 12 dari "
            f"{len(df_miss)} Mahasiswa)",
            "",
            "| `id_mhs` | Jml Latih | Topik Unik Latih | Buku Uji (`topik`) | Di Favorit? | Rank Pra-Rerank | Pola Utama |",
            "|---|---:|---:|---|---:|---:|---|",
        ]
    )
    for _, r in df_miss.head(12).iterrows():
        fav_str = "Ya" if r["uji_di_favorit"] else "Tidak"
        lines.append(
            f"| `{r['id_mhs']}` | {r['jml_latih']} | {r['topik_unik_latih']} | "
            f"`{r['id_uji']}` ({r['topik_uji']}) | {fav_str} | #{r['rank_sebelum_rerank']} | {r['pola']} |"
        )

    lines.extend(
        [
            "",
            "**Temuan kunci:**",
            f"- Sebanyak **{(~df_miss['uji_di_favorit']).sum()} mahasiswa** gagal mendapat hit karena buku terakhir yang disembunyikan memang berada **di luar 2 topik favoritnya** (eksplorasi acak 20% pada pembangkitan data).",
            f"- Sebanyak **{(df_miss['pola'] == 'Tergeser oleh re-ranking keberagaman (maks 3/topik)').sum()} mahasiswa** sebenarnya memiliki buku uji di Top-5 awal, tetapi tergeser oleh aturan *re-ranking* maks. 3 buku/topik (*trade-off* wajar untuk meningkatkan keberagaman dari `1,12` → `2,33`).",
            "- Sisanya kalah tipis pada skor kemiripan teks karena di dalam satu topik terdapat 15 buku dengan tema serupa (rata-rata 11–12 buku belum dipinjam per topik favorit).",
            "",
            "---",
            "",
            "## 2. Analisis Buku Tidak Pernah Direkomendasikan",
            "",
            f"Terdapat **{len(df_tidak_rek)} buku** (dari 120 katalog) yang tidak pernah masuk Top-5 siapa pun.",
            "",
            "### Distribusi per Topik & Permintaan di Data Latih",
            "",
            "| Topik | Buku Tak Pernah Direkomendasikan | Total Transaksi Latih Topik Ini |",
            "|---|---:|---:|",
        ]
    )
    for topik, cnt in dist_topik_tidak.items():
        lines.append(f"| {topik} | {cnt} | {topik_demand.get(topik, 0)} |")

    lines.extend(
        [
            "",
            "### Contoh Buku yang Tidak Pernah Direkomendasikan (10 dari "
            f"{len(df_tidak_rek)} Buku)",
            "",
            "| `id_buku` | Judul | Topik | Level | Jml Pinjam | Sim. ke Topik | Penyebab Utama |",
            "|---|---|---|---|---:|---:|---|",
        ]
    )
    for _, r in df_tidak_rek.head(10).iterrows():
        lines.append(
            f"| `{r['id_buku']}` | {r['judul']} | {r['topik']} | {r['level']} | "
            f"{r['jml_pinjam']} | {r['sim_topik']:.3f} | {r['penyebab']} |"
        )

    lines.extend(
        [
            "",
            "**Temuan kunci penyebab:**",
            f"- **Kemiripan kosakata internal topik lebih rendah:** Rata-rata kemiripan kosinus ke sesama buku se-topik untuk buku yang tidak pernah direkomendasikan adalah **{avg_sim_tidak:.3f}**, lebih rendah dibanding buku yang pernah direkomendasikan (**{avg_sim_pernah:.3f}**). Buku dengan kombinasi kata kunci atau topik tetangga yang kurang umum cenderung kalah skor dari buku se-topik lain.",
            f"- **Bukan semata karena tidak populer:** Dari 7 buku yang belum pernah dipinjam sama sekali (`{', '.join(sorted(tidak_pernah_dipinjam))}`), hanya **{len(irisan_nol_pinjam)} buku** (`{', '.join(irisan_nol_pinjam) if irisan_nol_pinjam else '-'}`) yang tidak pernah direkomendasikan. Artinya, model *content-based* mampu merekomendasikan mayoritas buku baru/belum pernah dipinjam (mengatasi bias popularitas).",
            "- **Batasan kapasitas Top-5 & jumlah pengguna:** Dengan 40 mahasiswa × 5 slot rekomendasi (200 slot total untuk 120 buku), buku dengan skor di peringkat 6–15 pada topiknya secara alami lebih jarang muncul.",
        ]
    )

    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Cetak ringkasan ke terminal
    print("=== Ringkasan Analisis Kesalahan (Model Terbaik: E5) ===")
    print(f"Hit: {hit_count}/{len(splits)} | Tanpa hit: {len(df_miss)}/{len(splits)}")
    print("\nPola penyebab mahasiswa tanpa hit:")
    for pola, cnt in ringkasan_pola.items():
        print(f"  - {pola}: {cnt} mahasiswa")

    print(
        f"\nBuku tidak pernah direkomendasikan: {len(df_tidak_rek)}/{len(katalog)} "
        f"({len(df_tidak_rek)/len(katalog)*100:.1f}%)"
    )
    print(
        f"Rata-rata kemiripan ke topik -> pernah direk: {avg_sim_pernah:.3f} | "
        f"tidak pernah direk: {avg_sim_tidak:.3f}"
    )
    print(
        f"Irisan dengan 7 buku belum pernah dipinjam: {len(irisan_nol_pinjam)} buku "
        f"({irisan_nol_pinjam})"
    )
    print(f"\nLaporan lengkap disimpan ke: {md_path}")


if __name__ == "__main__":
    analisis_kesalahan()
