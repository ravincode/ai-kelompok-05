"""
Enam skenario uji aplikasi (panduan proyek Kelompok 5, bagian skenario uji).
Penyusun: Muhammad Aqsha Putra Rifani (QA & Ethics Officer)

Jalankan dari folder utama repository:
    python -m pytest tests -v

Uji memakai SALINAN database di folder sementara, sehingga log uji
tidak ikut tersimpan ke database/perpustakaan.db milik repository.
"""
import shutil
import sqlite3

import pandas as pd
import pytest

import src.app as aplikasi

ID_TIDAK_DIKENAL = "X999"
ID_MHS_BARU = "MHS-QABARU01"


@pytest.fixture()
def db_uji(tmp_path, monkeypatch):
    """Salin database ke folder sementara dan arahkan aplikasi ke salinan itu."""
    salinan = tmp_path / "perpustakaan_uji.db"
    shutil.copy(aplikasi.DB_PATH, salinan)
    monkeypatch.setattr(aplikasi, "DB_PATH", salinan)
    aplikasi.init_log_table()
    return salinan


@pytest.fixture()
def client(db_uji):
    aplikasi.app.config["TESTING"] = True
    return aplikasi.app.test_client()


@pytest.fixture(scope="module")
def riwayat():
    return pd.read_csv(aplikasi.ROOT_DIR / "data" / "clean" / "riwayat_pinjam_pseudonim.csv")


def ambil_mahasiswa_aktif(db_path):
    with sqlite3.connect(db_path) as conn:
        return conn.execute("SELECT id_mhs FROM mahasiswa ORDER BY id_mhs LIMIT 1").fetchone()[0]


# Skenario 1 — mahasiswa aktif
def test_s1_mahasiswa_aktif_dapat_5_buku_baru_dengan_alasan(client, db_uji, riwayat):
    id_mhs = ambil_mahasiswa_aktif(db_uji)
    resp = client.get(f"/rekomendasi/{id_mhs}")
    data = resp.get_json()

    assert resp.status_code == 200
    assert data["mode"] == "personal"
    assert len(data["rekomendasi"]) == 5
    sudah_dipinjam = set(riwayat.loc[riwayat["id_mhs"] == id_mhs, "id_buku"])
    for buku in data["rekomendasi"]:
        assert buku["id_buku"] not in sudah_dipinjam, "buku yang sudah dipinjam ikut direkomendasikan"
        assert buku["alasan"].startswith("Karena Anda meminjam"), "alasan rekomendasi tidak ada"


# Skenario 2 — mahasiswa baru (cold start)
@pytest.mark.xfail(
    reason="Temuan QA 9 Des: mahasiswa baru yang terdaftar di database tetapi belum ada "
    "di artefak model menghasilkan 404, seharusnya rekomendasi populer (cold start).",
    strict=False,
)
def test_s2_mahasiswa_baru_mendapat_rekomendasi_populer(client, db_uji):
    with sqlite3.connect(db_uji) as conn:
        conn.execute(
            "INSERT INTO mahasiswa (id_mhs, topik_favorit_1, topik_favorit_2, personalisasi_aktif) "
            "VALUES (?, 1, 2, 1)",
            (ID_MHS_BARU,),
        )
    resp = client.get(f"/rekomendasi/{ID_MHS_BARU}")
    data = resp.get_json()

    assert resp.status_code == 200
    assert data["mode"] == "cold_start"
    assert len(data["rekomendasi"]) == 5


def test_s2b_layanan_cold_start_tanpa_riwayat_tidak_error():
    """Logika cold start di model (tanpa lewat Flask) tetap memberi 5 buku beragam."""
    hasil = aplikasi.get_service().get_recommendations(ID_MHS_BARU, k=5, histori_override=[])
    assert hasil["status"] == "ok"
    assert hasil["mode"] == "cold_start"
    assert len(hasil["rekomendasi"]) == 5
    assert len({b["topik"] for b in hasil["rekomendasi"]}) == 5


# Skenario 3 — id tidak dikenal
def test_s3_id_tidak_dikenal_menghasilkan_404(client):
    resp = client.get(f"/rekomendasi/{ID_TIDAK_DIKENAL}")
    data = resp.get_json()

    assert resp.status_code == 404
    assert data["status"] == "not_found"
    assert ID_TIDAK_DIKENAL in data["error"]


# Skenario 4 — buku serupa
def test_s4_buku_serupa_relevan(client):
    resp = client.get("/buku/B001/mirip")
    data = resp.get_json()

    assert resp.status_code == 200
    assert len(data["buku_serupa"]) == 5
    assert all(b["id_buku"] != "B001" for b in data["buku_serupa"])
    sama_topik = sum(b["topik"] == data["topik"] for b in data["buku_serupa"])
    assert sama_topik >= 3, "kurang dari 3 dari 5 buku serupa berasal dari topik yang sama"


def test_s4b_buku_tidak_dikenal_menghasilkan_404(client):
    assert client.get("/buku/B999/mirip").status_code == 404


# Skenario 5 — keberagaman (anti filter bubble)
def test_s5_setiap_mahasiswa_minimal_2_topik(client, db_uji):
    with sqlite3.connect(db_uji) as conn:
        semua_id = [r[0] for r in conn.execute("SELECT id_mhs FROM mahasiswa")]

    for id_mhs in semua_id:
        rekomendasi = client.get(f"/rekomendasi/{id_mhs}").get_json()["rekomendasi"]
        topik = {b["topik"] for b in rekomendasi}
        assert len(topik) >= 2, f"{id_mhs} hanya mendapat {len(topik)} topik"


def test_s5b_personalisasi_dapat_dimatikan(client, db_uji):
    id_mhs = ambil_mahasiswa_aktif(db_uji)
    data = client.get(f"/rekomendasi/{id_mhs}?personal=0").get_json()
    assert data["mode"] == "non_personal"
    assert len(data["rekomendasi"]) == 5


# Skenario 6 — log tersimpan tanpa judul buku
def test_s6_log_tersimpan_tanpa_judul_buku(client, db_uji):
    with sqlite3.connect(db_uji) as conn:
        jumlah_awal = conn.execute("SELECT COUNT(*) FROM log_rekomendasi").fetchone()[0]

    id_mhs = ambil_mahasiswa_aktif(db_uji)
    judul_terekomendasi = set()
    for url in [f"/rekomendasi/{id_mhs}", f"/rekomendasi/{ID_TIDAK_DIKENAL}", "/buku/B001/mirip",
                f"/rekomendasi/{id_mhs}?personal=0", "/buku/B002/mirip"]:
        data = client.get(url).get_json()
        for buku in data.get("rekomendasi", []) + data.get("buku_serupa", []):
            judul_terekomendasi.add(buku["judul"])

    with sqlite3.connect(db_uji) as conn:
        kolom = [r[1] for r in conn.execute("PRAGMA table_info(log_rekomendasi)")]
        baris = conn.execute("SELECT * FROM log_rekomendasi").fetchall()

    assert len(baris) - jumlah_awal == 5, "tidak semua permintaan tercatat di log"
    assert "judul" not in kolom
    isi_log = " ".join(str(nilai) for b in baris for nilai in b)
    for judul in judul_terekomendasi:
        assert judul not in isi_log, f"judul buku '{judul}' tersimpan di log"
