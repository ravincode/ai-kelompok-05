"""
src/test_model.py — Validasi Skenario Model dari Artefak `.joblib` (Step 4)
Kelompok 5: Sistem Rekomendasi Buku Perpustakaan Informatika

Memastikan artefak `models/recommender_model.joblib` yang dimuat melalui
`load_recommender()` lulus seluruh skenario uji model & kontrak API:
  - Skenario 1 : Mahasiswa aktif (7 riwayat) -> 5 buku belum dipinjam + alasan
  - Skenario 2 : Mahasiswa baru (cold start) & mode non-personal -> 5 buku populer beragam
  - Skenario 3 : ID tidak dikenal (`X999`) -> status `not_found` (siap HTTP 404)
  - Skenario 4 : Buku serupa (`B001`) -> 5 buku terkait, tanpa `B001` (serta `not_found` utk ID invalid)
  - Skenario 5 : Keberagaman (riwayat 1 topik saja) -> setelah re-ranking, >= 2 topik unik
  - Pencarian  : `search_books("basis data")` -> mengembalikan buku terkait
"""

from recommender import DEFAULT_MODEL_PATH, load_recommender


def jalankan_pengujian():
    assert (
        DEFAULT_MODEL_PATH.exists()
    ), f"Artefak belum ada: {DEFAULT_MODEL_PATH}. Jalankan `python src/recommender.py` dulu."

    svc = load_recommender()
    katalog = svc.model.katalog

    print(f"=== Uji Validasi Artefak Model ({DEFAULT_MODEL_PATH.name}) ===\n")

    # ------------------------------------------------------------------
    # Skenario 1: Mahasiswa aktif (7 riwayat)
    # ------------------------------------------------------------------
    id_mhs_aktif = next(
        m for m, h in svc.riwayat_per_mhs.items() if len(h) == 7
    )
    histori_aktif = set(svc.riwayat_per_mhs[id_mhs_aktif])
    res_aktif = svc.get_recommendations(id_mhs_aktif, k=5, personalized=True)

    assert res_aktif["status"] == "ok" and res_aktif["mode"] == "personal"
    assert res_aktif["jumlah_hasil"] == 5
    assert all(
        r["id_buku"] not in histori_aktif for r in res_aktif["rekomendasi"]
    ), "Tidak boleh merekomendasikan buku yang sudah dipinjam"
    assert all(
        r["alasan"].startswith("Karena Anda meminjam ")
        for r in res_aktif["rekomendasi"]
    ), "Setiap rekomendasi harus menyertakan alasan singkat"

    print(
        f"[LULUS] Skenario 1 — Mahasiswa Aktif ({id_mhs_aktif}, {len(histori_aktif)} riwayat)"
    )
    for r in res_aktif["rekomendasi"]:
        print(f"        {r['id_buku']} | {r['judul']} ({r['topik']}) -> {r['alasan']}")

    # ------------------------------------------------------------------
    # Skenario 2: Mahasiswa baru (Cold Start) & Mode Non-Personal
    # ------------------------------------------------------------------
    res_cold = svc.get_recommendations(
        "MHS-BARU0001", k=5, personalized=True, histori_override=[]
    )
    topik_cold = {r["topik"] for r in res_cold["rekomendasi"]}
    assert res_cold["status"] == "ok" and res_cold["mode"] == "cold_start"
    assert res_cold["jumlah_hasil"] == 5 and len(topik_cold) >= 2

    res_non_pers = svc.get_recommendations(id_mhs_aktif, k=5, personalized=False)
    topik_np = {r["topik"] for r in res_non_pers["rekomendasi"]}
    assert res_non_pers["status"] == "ok" and res_non_pers["mode"] == "non_personal"
    assert res_non_pers["jumlah_hasil"] == 5 and len(topik_np) >= 2

    print(
        f"\n[LULUS] Skenario 2 — Cold Start ({len(topik_cold)} topik unik) & "
        f"Non-Personal ({len(topik_np)} topik unik)"
    )
    for r in res_cold["rekomendasi"]:
        print(f"        {r['id_buku']} | {r['judul']} ({r['topik']}) -> {r['alasan']}")

    # ------------------------------------------------------------------
    # Skenario 3: ID tidak dikenal (siap HTTP 404 di Flask)
    # ------------------------------------------------------------------
    res_404 = svc.get_recommendations("X999", k=5)
    assert res_404["status"] == "not_found" and res_404["rekomendasi"] == []
    print(f"\n[LULUS] Skenario 3 — ID Tidak Dikenal ('X999') -> status='{res_404['status']}'")

    # ------------------------------------------------------------------
    # Skenario 4: Buku serupa (/buku/B001/mirip) & ID buku tidak dikenal
    # ------------------------------------------------------------------
    res_mirip = svc.get_similar_books("B001", k=5)
    assert res_mirip["status"] == "ok" and res_mirip["jumlah_hasil"] == 5
    assert all(b["id_buku"] != "B001" for b in res_mirip["buku_serupa"])
    assert any(b["topik"] == res_mirip["topik"] for b in res_mirip["buku_serupa"])

    res_buku_404 = svc.get_similar_books("B999", k=5)
    assert res_buku_404["status"] == "not_found"

    print(
        f"\n[LULUS] Skenario 4 — Buku Serupa (B001: {res_mirip['judul']}) "
        f"& 404 utk 'B999'"
    )
    for b in res_mirip["buku_serupa"]:
        print(f"        {b['id_buku']} | {b['judul']} ({b['topik']}, skor={b['skor']:.3f})")

    # ------------------------------------------------------------------
    # Skenario 5: Keberagaman (simulasi riwayat 1 topik saja)
    # ------------------------------------------------------------------
    hist_satu_topik = list(
        katalog[katalog["topik"] == "kecerdasan buatan"]["id_buku"].head(5)
    )
    res_div = svc.get_recommendations(
        "MHS-SIMULASI", k=5, personalized=True, histori_override=hist_satu_topik
    )
    topik_div = {r["topik"] for r in res_div["rekomendasi"]}
    assert res_div["status"] == "ok" and res_div["jumlah_hasil"] == 5
    assert len(topik_div) >= 2, "Setelah re-ranking harus muncul >= 2 topik berbeda"

    print(
        f"\n[LULUS] Skenario 5 — Keberagaman (riwayat 1 topik -> "
        f"{len(topik_div)} topik unik: {sorted(topik_div)})"
    )
    for r in res_div["rekomendasi"]:
        print(f"        {r['id_buku']} | {r['judul']} ({r['topik']})")

    # ------------------------------------------------------------------
    # Pencarian katalog sederhana
    # ------------------------------------------------------------------
    res_cari = svc.search_books("basis data", k=5)
    assert res_cari["status"] == "ok" and res_cari["jumlah_hasil"] > 0
    print(
        f"\n[LULUS] Pencarian Katalog ('basis data') -> {res_cari['jumlah_hasil']} hasil "
        f"(contoh: {res_cari['hasil'][0]['id_buku']} - {res_cari['hasil'][0]['judul']})"
    )

    print("\nHASIL AKHIR: SEMUA SKENARIO ARTEFAK MODEL LULUS.")


if __name__ == "__main__":
    jalankan_pengujian()
