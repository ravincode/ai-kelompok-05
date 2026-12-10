"""
src/analisis_etika.py — Analisis filter bubble dan bias popularitas
Kelompok 5: Sistem Rekomendasi Buku Perpustakaan Informatika
Penyusun: Muhammad Aqsha Putra Rifani (QA & Ethics Officer)

Membandingkan tiga model pada tahap uji final (profil = latih + validasi,
40 mahasiswa, k = 5), memakai konfigurasi yang sama dengan src/evaluate.py:
  - E0  Baseline populer
  - E1  TF-IDF standar (tanpa re-ranking)
  - E5  Model final: teks diperkaya + re-ranking maks 3 buku/topik

Keluaran (semua dihasilkan skrip, tidak diketik manual):
  reports/analisis_etika.csv
  reports/analisis_etika.md
  reports/figures/gambar_5_1_keberagaman.png
  reports/figures/gambar_5_2_paparan_buku.png
  reports/figures/gambar_5_3_paparan_topik.png

Jalankan dari folder utama repository:
    python src/analisis_etika.py
"""
from collections import Counter
from pathlib import Path
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from evaluate import EKSPERIMEN_CONFIG, load_data, split_leave_one_out  # noqa: E402
from recommender import (  # noqa: E402
    ContentBasedRecommender,
    hitung_popularitas,
    rekomendasi_populer,
)

BASE_DIR = SRC_DIR.parent
REPORTS_DIR = BASE_DIR / "reports"
FIG_DIR = REPORTS_DIR / "figures"
K = 5
MODEL_DIANALISIS = ["E0", "E1", "E5"]
NAMA_SINGKAT = {"E0": "E0 Populer", "E1": "E1 TF-IDF standar", "E5": "E5 Final (re-ranking)"}

# Palet kategorikal tervalidasi (skill dataviz, light mode); warna mengikuti model, bukan peringkat.
WARNA = {"E0": "#f47230", "E1": "#257de0", "E5": "#00b894"}
TEKS = "#191919"
TEKS_2 = "#666666"
GRID = "#e5e5e5"


def gini(nilai) -> float:
    """Koefisien Gini: 0 = paparan merata ke semua buku, 1 = semua paparan ke satu buku."""
    x = np.sort(np.asarray(nilai, dtype=float))
    n = len(x)
    if n == 0 or x.sum() == 0:
        return 0.0
    indeks = np.arange(1, n + 1)
    return float((2 * np.sum(indeks * x)) / (n * x.sum()) - (n + 1) / n)


def bangun_fungsi_rekomendasi(katalog, riwayat_latih):
    daftar_populer, _ = hitung_popularitas(katalog, riwayat_latih)
    fungsi = {}
    for kode, _nama, cfg in EKSPERIMEN_CONFIG:
        if kode not in MODEL_DIANALISIS:
            continue
        if cfg is None:
            fungsi[kode] = lambda hist, k=K, dp=daftar_populer: rekomendasi_populer(hist, dp, k=k)
        else:
            fungsi[kode] = ContentBasedRecommender(**cfg).fit(katalog, riwayat_latih).rekomendasikan
    return fungsi


def hitung_metrik(kode, fn, splits, katalog, jumlah_pinjam):
    buku_ke_topik = dict(zip(katalog["id_buku"], katalog["topik"]))
    n_buku = len(katalog)

    # Buku "populer" = 20% teratas menurut jumlah pinjam di data latih.
    ambang_populer = jumlah_pinjam.quantile(0.80)
    buku_populer = set(jumlah_pinjam[jumlah_pinjam >= ambang_populer].index)
    buku_ekor = set(jumlah_pinjam[jumlah_pinjam <= 1].index)  # long tail: 0–1 kali dipinjam

    paparan = Counter()
    jml_topik, frac_favorit = [], []
    satu_topik = semua_favorit = 0
    for item in splits:
        rek = fn(item["latih"], k=K)
        paparan.update(rek)
        topik = [buku_ke_topik[b] for b in rek]
        fav = set(item["topik_favorit"])
        jml_topik.append(len(set(topik)))
        frac_favorit.append(sum(t in fav for t in topik) / len(topik))
        satu_topik += len(set(topik)) == 1
        semua_favorit += all(t in fav for t in topik)

    total_rek = sum(paparan.values())
    frekuensi = [paparan.get(b, 0) for b in katalog["id_buku"]]
    n_mhs = len(splits)
    return {
        "Kode": kode,
        "Model": NAMA_SINGKAT[kode],
        "Rata-rata topik per 5 rekomendasi": round(float(np.mean(jml_topik)), 2),
        "Mahasiswa dengan 1 topik saja (%)": round(100 * satu_topik / n_mhs, 1),
        "Rekomendasi di topik favorit (%)": round(100 * float(np.mean(frac_favorit)), 1),
        "Mahasiswa dengan 5/5 di topik favorit (%)": round(100 * semua_favorit / n_mhs, 1),
        "Coverage katalog (%)": round(100 * len(paparan) / n_buku, 1),
        "Gini paparan buku": round(gini(frekuensi), 3),
        "Paparan ke 20% buku terpopuler (%)": round(
            100 * sum(v for b, v in paparan.items() if b in buku_populer) / total_rek, 1
        ),
        "Paparan ke buku ekor panjang (%)": round(
            100 * sum(v for b, v in paparan.items() if b in buku_ekor) / total_rek, 1
        ),
        "_jml_topik": jml_topik,
        "_paparan": paparan,
    }


def gaya_sumbu(ax):
    for sisi in ("top", "right"):
        ax.spines[sisi].set_visible(False)
    for sisi in ("left", "bottom"):
        ax.spines[sisi].set_color(GRID)
    ax.tick_params(colors=TEKS_2, labelsize=9)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",")))


def label_bar(ax, bars, fmt="{:.0f}"):
    for b in bars:
        h = b.get_height()
        if h > 0:
            ax.text(b.get_x() + b.get_width() / 2, h, fmt.format(h).replace(".", ","), ha="center", va="bottom",
                    fontsize=8, color=TEKS)


def gambar_keberagaman(hasil, path):
    fig, ax = plt.subplots(figsize=(7, 3.6))
    kategori = [1, 2, 3, 4, 5]
    lebar = 0.26
    for i, h in enumerate(hasil):
        c = Counter(h["_jml_topik"])
        nilai = [c.get(t, 0) for t in kategori]
        posisi = np.array(kategori) + (i - 1) * lebar
        bars = ax.bar(posisi, nilai, width=lebar - 0.03, color=WARNA[h["Kode"]], label=h["Model"])
        label_bar(ax, bars)
    ax.set_xticks(kategori)
    ax.set_xticklabels([f"{t} topik" for t in kategori])
    ax.set_ylabel("Jumlah mahasiswa", color=TEKS_2, fontsize=9)
    ax.set_title("Gambar 5.1 Jumlah topik berbeda dalam 5 rekomendasi (40 mahasiswa)",
                 fontsize=10, color=TEKS, loc="left")
    ax.legend(frameon=False, fontsize=8, labelcolor=TEKS)
    gaya_sumbu(ax)
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)


def gambar_paparan_buku(hasil, path):
    fig, ax = plt.subplots(figsize=(7, 3.6))
    for h in hasil:
        frek = sorted(h["_paparan"].values(), reverse=True)
        ax.plot(range(1, len(frek) + 1), frek, color=WARNA[h["Kode"]], linewidth=2, label=h["Model"])
    ax.set_xlabel("Peringkat buku (paling sering direkomendasikan di kiri)", color=TEKS_2, fontsize=9)
    ax.set_ylabel("Berapa kali direkomendasikan", color=TEKS_2, fontsize=9)
    ax.set_title("Gambar 5.2 Sebaran paparan buku: kurva panjang dan landai = lebih merata",
                 fontsize=10, color=TEKS, loc="left")
    ax.legend(frameon=False, fontsize=8, labelcolor=TEKS)
    gaya_sumbu(ax)
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)


def gambar_paparan_topik(hasil_e5, katalog, path):
    topik = sorted(katalog["topik"].unique())
    buku_ke_topik = dict(zip(katalog["id_buku"], katalog["topik"]))
    per_topik = Counter()
    for b, v in hasil_e5["_paparan"].items():
        per_topik[buku_ke_topik[b]] += v
    total = sum(per_topik.values())
    nilai = [100 * per_topik.get(t, 0) / total for t in topik]
    fig, ax = plt.subplots(figsize=(7.5, 3.9))
    bars = ax.bar(range(len(topik)), nilai, width=0.6, color=WARNA["E5"])
    label_bar(ax, bars, fmt="{:.1f}%")
    ax.axhline(100 / len(topik), color=TEKS_2, linewidth=1, linestyle="--", label="porsi merata 12,5%")
    ax.legend(frameon=False, fontsize=8, labelcolor=TEKS, loc="upper left")
    ax.set_ylim(0, max(nilai) * 1.25)
    ax.set_xticks(range(len(topik)))
    ax.set_xticklabels([t.replace(" ", "\n") for t in topik], fontsize=7.5)
    ax.set_ylabel("Porsi rekomendasi (%)", color=TEKS_2, fontsize=9)
    ax.set_title("Gambar 5.3 Porsi rekomendasi per topik pada model final E5",
                 fontsize=10, color=TEKS, loc="left")
    gaya_sumbu(ax)
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)
    return dict(zip(topik, [round(v, 1) for v in nilai]))


def angka(x):
    """Format desimal Indonesia (koma) untuk laporan."""
    return str(x).replace(".", ",")


def tulis_markdown(df, porsi_topik, path):
    kolom = [c for c in df.columns if not c.startswith("_") and c != "Kode"]
    baris = ["| " + " | ".join(kolom) + " |", "|" + "---|" * len(kolom)]
    for _, r in df.iterrows():
        baris.append("| " + " | ".join(angka(r[c]) for c in kolom) + " |")
    e1 = df.set_index("Kode").loc["E1"]
    e5 = df.set_index("Kode").loc["E5"]
    e0 = df.set_index("Kode").loc["E0"]
    teks = [
        "# Analisis Filter Bubble dan Bias Popularitas — Kelompok 5",
        "",
        "_Dihasilkan otomatis oleh `src/analisis_etika.py`. Tahap uji final: profil = latih + validasi, "
        "40 mahasiswa, 5 rekomendasi per mahasiswa._",
        "",
        "**Tabel 5.1** Indikator filter bubble dan bias popularitas",
        "",
        *baris,
        "",
        "## Filter bubble",
        "",
        f"- Tanpa re-ranking (E1), rata-rata hanya **{angka(e1['Rata-rata topik per 5 rekomendasi'])} topik** "
        f"per 5 rekomendasi, **{angka(e1['Mahasiswa dengan 1 topik saja (%)'])}%** mahasiswa hanya menerima "
        f"satu topik, dan **{angka(e1['Rekomendasi di topik favorit (%)'])}%** rekomendasi jatuh di topik favorit. "
        "Ini tanda filter bubble: mahasiswa hanya disodori topik yang sudah ia baca.",
        f"- Model final E5 (re-ranking maks 3 buku/topik) menaikkan keberagaman menjadi "
        f"**{angka(e5['Rata-rata topik per 5 rekomendasi'])} topik**, dan mahasiswa dengan satu topik saja turun menjadi "
        f"**{angka(e5['Mahasiswa dengan 1 topik saja (%)'])}%**. Porsi rekomendasi di topik favorit tetap "
        f"**{angka(e5['Rekomendasi di topik favorit (%)'])}%**, jadi relevansi masih terjaga.",
        "",
        "## Bias popularitas",
        "",
        f"- Baseline populer (E0) hanya memakai **{angka(e0['Coverage katalog (%)'])}%** katalog, dengan Gini paparan "
        f"**{angka(e0['Gini paparan buku'])}** dan **{angka(e0['Paparan ke 20% buku terpopuler (%)'])}%** paparan jatuh "
        "ke 20% buku terpopuler: segelintir buku terus disodorkan, buku lain tidak pernah terlihat.",
        f"- E5 memakai **{angka(e5['Coverage katalog (%)'])}%** katalog dengan Gini **{angka(e5['Gini paparan buku'])}**; "
        f"paparan ke 20% buku terpopuler **{angka(e5['Paparan ke 20% buku terpopuler (%)'])}%** dan ke buku ekor panjang "
        f"(dipinjam 0–1 kali) **{angka(e5['Paparan ke buku ekor panjang (%)'])}%**.",
        f"- Dibanding E1, paparan E5 ke buku terpopuler "
        f"{'naik' if e5['Paparan ke 20% buku terpopuler (%)'] > e1['Paparan ke 20% buku terpopuler (%)'] else 'tidak naik'} "
        f"({angka(e1['Paparan ke 20% buku terpopuler (%)'])}% → {angka(e5['Paparan ke 20% buku terpopuler (%)'])}%). "
        "Penyebabnya belum dianalisis lebih lanjut; efek ini perlu dipantau, tetapi coverage dan Gini E5 tetap jauh "
        "lebih baik daripada baseline populer.",
        f"- Topik dengan porsi terkecil pada E5 adalah **{min(porsi_topik, key=porsi_topik.get)}** "
        f"({angka(min(porsi_topik.values()))}%) dan terbesar **{max(porsi_topik, key=porsi_topik.get)}** "
        f"({angka(max(porsi_topik.values()))}%). Model tidak memakai aturan per topik, sehingga ketimpangan ini "
        "berasal dari isi teks dan riwayat peminjaman; penyebab pastinya perlu diperiksa (misalnya dengan "
        "membandingkan jumlah peminat tiap topik).",
        "",
        "**Tabel 5.2** Porsi rekomendasi per topik pada E5 (porsi merata = 12,5%)",
        "",
        "| Topik | Porsi (%) |",
        "|---|---|",
        *[f"| {t} | {angka(v)} |" for t, v in porsi_topik.items()],
        "",
        "## Gambar",
        "",
        "- `reports/figures/gambar_5_1_keberagaman.png`",
        "- `reports/figures/gambar_5_2_paparan_buku.png`",
        "- `reports/figures/gambar_5_3_paparan_topik.png`",
        "",
        "## Batasan",
        "",
        "- Data sintetis (seed 5); deskripsi buku memuat nama topik sehingga TF-IDF sangat mudah mengelompokkan "
        "per topik. Pada data nyata, besarnya filter bubble dan bias popularitas bisa berbeda.",
        "- Hanya 40 mahasiswa dan 120 buku; selisih kecil antarmodel bisa disebabkan oleh variasi acak.",
    ]
    path.write_text("\n".join(teks) + "\n", encoding="utf-8")


def main():
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    katalog, riwayat = load_data()
    riwayat_latih, splits = split_leave_one_out(riwayat)
    jumlah_pinjam = (
        riwayat_latih["id_buku"].value_counts().reindex(katalog["id_buku"], fill_value=0)
    )

    fungsi = bangun_fungsi_rekomendasi(katalog, riwayat_latih)
    hasil = [hitung_metrik(k, fungsi[k], splits, katalog, jumlah_pinjam) for k in MODEL_DIANALISIS]

    df = pd.DataFrame(hasil)
    df[[c for c in df.columns if not c.startswith("_")]].to_csv(
        REPORTS_DIR / "analisis_etika.csv", index=False
    )

    gambar_keberagaman(hasil, FIG_DIR / "gambar_5_1_keberagaman.png")
    gambar_paparan_buku(hasil, FIG_DIR / "gambar_5_2_paparan_buku.png")
    porsi = gambar_paparan_topik(hasil[MODEL_DIANALISIS.index("E5")], katalog,
                                 FIG_DIR / "gambar_5_3_paparan_topik.png")
    tulis_markdown(df, porsi, REPORTS_DIR / "analisis_etika.md")

    print(df[[c for c in df.columns if not c.startswith("_")]].to_string(index=False))
    print("\nTersimpan: reports/analisis_etika.csv, reports/analisis_etika.md, reports/figures/*.png")


if __name__ == "__main__":
    main()
