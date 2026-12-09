
@echo off
title Aplikasi Rekomendasi Buku

cd /d "%~dp0"

echo Memeriksa lingkungan Python...

if not exist ".venv\Scripts\python.exe" (
    echo Membuat virtual environment...
    py -m venv .venv
)

echo Memeriksa dan menginstal library...
".venv\Scripts\python.exe" -m pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo Terjadi kesalahan saat menginstal library.
    pause
    exit /b 1
)

echo.
echo Menjalankan aplikasi Flask...
echo Buka browser di http://127.0.0.1:5000

start "" http://127.0.0.1:5000

".venv\Scripts\python.exe" src\app.py

pause
