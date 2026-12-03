# Panduan Kontribusi — Kelompok 5

Panduan proyek mewajibkan **setiap anggota memiliki commit di repository**. Karena itu semua perubahan masuk dari akun GitHub masing-masing, bukan diunggah oleh satu orang.

## Persiapan (sekali saja)

1. Minta Rachel (pemilik repo) menambahkan akunmu: *Settings → Collaborators → Add people*.
2. Pasang Git, lalu atur identitas yang sama dengan akun GitHub:
   ```bash
   git config --global user.name "Nama Lengkap"
   git config --global user.email "email-akun-github@contoh.com"
   ```
3. Clone repository:
   ```bash
   git clone https://github.com/ravincode/ai-kelompok-05.git
   cd ai-kelompok-05
   ```

## Alur kerja setiap kartu Kanban

```bash
git checkout main
git pull                                  # ambil perubahan terbaru
git checkout -b app/k20-endpoint-rekomendasi   # satu branch per kartu
# ... kerjakan ...
git add <berkas yang diubah>
git commit -m "feat(app): endpoint /rekomendasi dengan alasan (K20)"
git push -u origin app/k20-endpoint-rekomendasi
```

Lalu buka **Pull Request** di GitHub, tautkan kartunya, dan minta satu anggota lain mereview. Setelah disetujui, PR di-merge ke `main`.

### Nama branch
`<area>/<id-kartu>-<ringkas>`, dengan area `data`, `model`, `app`, `qa`, atau `docs`. Contoh: `docs/k04-dokumen-desain`.

### Pesan commit
`<jenis>(<area>): <ringkasan> (<id-kartu>)`, dengan jenis:
- `feat` — fitur baru
- `fix` — perbaikan bug
- `docs` — dokumen
- `test` — pengujian
- `refactor` — merapikan kode tanpa mengubah perilaku
- `data` — perubahan data

## Aturan

- Jangan push langsung ke `main`; selalu lewat Pull Request.
- Jangan commit `rahasia/`, data dengan id mahasiswa asli, atau berkas `.venv/`.
- Commit kecil dan sering lebih baik daripada satu commit besar di akhir.
- Tabel hasil di `results/` dibangkitkan skrip, bukan diedit tangan.
- Isi logbook harian di `docs/logbook/` dan commit dari akunmu sendiri.
