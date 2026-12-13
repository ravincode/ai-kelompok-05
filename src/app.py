"""
Flask API dan antarmuka web untuk Sistem Rekomendasi Buku Kelompok 5.
Jalankan dari root proyek: python src/app.py
"""
from pathlib import Path
import sqlite3
import sys
import time

from flask import Flask, jsonify, render_template, request

ROOT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = ROOT_DIR / "database" / "perpustakaan.db"
MODEL_PATH = ROOT_DIR / "models" / "recommender_model.joblib"

# Pastikan modul src/recommender.py dapat diimpor saat file dijalankan langsung.
SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from recommender import load_recommender, train_and_save_model  # noqa: E402

app = Flask(
    __name__,
    template_folder=str(ROOT_DIR / "templates"),
    static_folder=str(ROOT_DIR / "static"),
)
app.config["JSON_AS_ASCII"] = False

_service = None


def get_service():
    """Muat model satu kali. Jika artefak tidak kompatibel, latih ulang dari data bersih."""
    global _service
    if _service is None:
        try:
            _service = load_recommender(MODEL_PATH)
        except Exception as exc:
            app.logger.warning(
                "Artefak model tidak dapat dimuat (%s). Mencoba membangun ulang model.",
                exc,
            )
            train_and_save_model(MODEL_PATH)
            _service = load_recommender(MODEL_PATH)
    return _service


def get_db():
    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"Database tidak ditemukan: {DB_PATH}. Pastikan repository lengkap."
        )
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_log_table():
    """Menjamin tabel log tersedia tanpa mengubah tabel data milik Data Engineer."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS log_rekomendasi (
                id_log INTEGER PRIMARY KEY AUTOINCREMENT,
                waktu TEXT NOT NULL DEFAULT (datetime('now','localtime')),
                endpoint TEXT NOT NULL,
                id_mhs TEXT,
                id_buku TEXT,
                jumlah_hasil INTEGER,
                status_http INTEGER NOT NULL
            )
            """
        )


def write_log(endpoint, status_http, jumlah_hasil=0, id_mhs=None, id_buku=None):
    """Catat metadata permintaan; tidak pernah menyimpan judul/riwayat buku pinjaman."""
    try:
        with get_db() as conn:
            conn.execute(
                """
                INSERT INTO log_rekomendasi
                    (endpoint, id_mhs, id_buku, jumlah_hasil, status_http)
                VALUES (?, ?, ?, ?, ?)
                """,
                (endpoint, id_mhs, id_buku, jumlah_hasil, status_http),
            )
    except Exception:
        # Kegagalan log tidak boleh membocorkan detail database ke pengguna.
        app.logger.exception("Gagal menyimpan log permintaan.")


def mahasiswa_terdaftar(id_mhs):
    with get_db() as conn:
        row = conn.execute(
            "SELECT id_mhs, personalisasi_aktif FROM mahasiswa WHERE id_mhs = ?",
            (id_mhs,),
        ).fetchone()
    return row


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/rekomendasi/<id_mhs>")
def rekomendasi(id_mhs):
    mulai = time.perf_counter()
    try:
        mahasiswa = mahasiswa_terdaftar(id_mhs)
    except Exception:
        app.logger.exception("Tidak dapat membaca data mahasiswa.")
        return jsonify({"status": "error", "error": "Database tidak dapat diakses."}), 500

    if mahasiswa is None:
        write_log("/rekomendasi", 404, 0, id_mhs=None)  # id tak terdaftar tidak disimpan (privasi)
        return jsonify({
            "status": "not_found",
            "error": f"Mahasiswa dengan ID {id_mhs} tidak ditemukan.",
            "id_mhs": id_mhs,
            "rekomendasi": [],
        }), 404

    personal_param = request.args.get("personal")
    personalisasi_aktif = bool(mahasiswa["personalisasi_aktif"])
    if personal_param == "0":
        personalisasi_aktif = False

    try:
        service = get_service()
        if id_mhs in service.daftar_mahasiswa:
            hasil = service.get_recommendations(
                id_mhs, k=5, personalized=personalisasi_aktif
            )
        else:
            # Mahasiswa baru: terdaftar di database tetapi belum punya riwayat
            # di artefak model -> rekomendasi cold start (populer dan beragam).
            hasil = service.get_recommendations(
                id_mhs, k=5, personalized=personalisasi_aktif, histori_override=[]
            )
        status = 200 if hasil.get("status") == "ok" else 404
        write_log(
            "/rekomendasi",
            status,
            hasil.get("jumlah_hasil", 0),
            id_mhs=id_mhs,
        )
        hasil["latensi_ms"] = round((time.perf_counter() - mulai) * 1000, 2)
        return jsonify(hasil), status
    except Exception:
        app.logger.exception("Gagal menghasilkan rekomendasi.")
        write_log("/rekomendasi", 500, 0, id_mhs=id_mhs)
        return jsonify({
            "status": "error",
            "error": "Terjadi kesalahan saat membuat rekomendasi.",
        }), 500


@app.get("/buku/<id_buku>/mirip")
def buku_mirip(id_buku):
    try:
        hasil = get_service().get_similar_books(id_buku, k=5)
        status = 200 if hasil.get("status") == "ok" else 404
        write_log(
            "/buku/mirip",
            status,
            hasil.get("jumlah_hasil", 0),
            id_buku=id_buku,
        )
        return jsonify(hasil), status
    except Exception:
        app.logger.exception("Gagal mencari buku serupa.")
        write_log("/buku/mirip", 500, 0, id_buku=id_buku)
        return jsonify({
            "status": "error",
            "error": "Terjadi kesalahan saat mencari buku serupa.",
        }), 500


@app.get("/cari")
def cari_buku():
    query = request.args.get("q", "").strip()
    try:
        hasil = get_service().search_books(query, k=120)
        return jsonify(hasil), 200
    except Exception:
        app.logger.exception("Gagal mencari katalog.")
        return jsonify({
            "status": "error",
            "error": "Terjadi kesalahan saat mencari katalog buku.",
        }), 500


@app.get("/health")
def health():
    return jsonify({"status": "ok", "aplikasi": "BookRec Kelompok 5"}), 200


if __name__ == "__main__":
    init_log_table()
    # Validasi/pemuatan model dilakukan sebelum server menerima permintaan.
    get_service()
    print("BookRec Kelompok 5 berjalan di http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=False)
