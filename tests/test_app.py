"""Uji integrasi endpoint Flask. Jalankan: python -m unittest discover -s tests -v"""
import shutil
import sqlite3
import tempfile
import unittest
from pathlib import Path

import src.app as aplikasi
from src.app import app, init_log_table


class FlaskApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Uji memakai salinan database sementara agar log uji tidak
        # tersimpan ke database/perpustakaan.db milik repository (temuan T2).
        cls._tmpdir = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        cls._db_asli = aplikasi.DB_PATH
        salinan = Path(cls._tmpdir.name) / "perpustakaan_uji.db"
        shutil.copy(cls._db_asli, salinan)
        aplikasi.DB_PATH = salinan

        init_log_table()
        with sqlite3.connect(aplikasi.DB_PATH) as conn:
            cls.id_mhs = conn.execute(
                "SELECT id_mhs FROM mahasiswa ORDER BY id_mhs LIMIT 1"
            ).fetchone()[0]

    @classmethod
    def tearDownClass(cls):
        aplikasi.DB_PATH = cls._db_asli
        cls._tmpdir.cleanup()

    def setUp(self):
        self.client = app.test_client()

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_rekomendasi_mahasiswa(self):
        response = self.client.get(f"/rekomendasi/{self.id_mhs}")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["status"], "ok")
        self.assertEqual(data["jumlah_hasil"], 5)
        self.assertTrue(all("alasan" in item for item in data["rekomendasi"]))

    def test_id_mahasiswa_tidak_dikenal(self):
        response = self.client.get("/rekomendasi/X999")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.get_json()["status"], "not_found")

    def test_buku_serupa(self):
        response = self.client.get("/buku/B001/mirip")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["jumlah_hasil"], 5)
        self.assertTrue(all(item["id_buku"] != "B001" for item in data["buku_serupa"]))

    def test_pencarian_katalog(self):
        response = self.client.get("/cari?q=basis%20data")
        self.assertEqual(response.status_code, 200)
        self.assertGreater(response.get_json()["jumlah_hasil"], 0)


if __name__ == "__main__":
    unittest.main()
