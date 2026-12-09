"""Uji integrasi endpoint Flask. Jalankan: python -m unittest discover -s tests -v"""
import sqlite3
import unittest

from src.app import app, init_log_table, DB_PATH


class FlaskApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        init_log_table()
        with sqlite3.connect(DB_PATH) as conn:
            cls.id_mhs = conn.execute(
                "SELECT id_mhs FROM mahasiswa ORDER BY id_mhs LIMIT 1"
            ).fetchone()[0]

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
