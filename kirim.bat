@echo off
title Kail Rahasia - kirim ke Firebase
cd /d "%~dp0"
if not exist "firebase.json" goto belum
if exist "online\bangun.py" python online\bangun.py
if not exist "publik\index.html" goto belum
if exist "firebase-tools.exe" goto login
echo Ngunduh alat resmi Firebase dari GitHub, sekitar 330 MB. Cukup sekali aja.
curl -L --fail -o "firebase-tools.tmp" "https://github.com/firebase/firebase-tools/releases/download/v16.0.1/firebase-tools-win.exe"
if errorlevel 1 goto gagal
ren "firebase-tools.tmp" "firebase-tools.exe"
:login
echo.
echo Browser bakal kebuka. Masuk pakai akun Google yang punya proyek kail-rahasia.
"%~dp0firebase-tools.exe" login
if errorlevel 1 goto gagal
echo.
echo Ngirim aturan keamanan dan game...
"%~dp0firebase-tools.exe" deploy --only firestore:rules,database,hosting --project kail-rahasia
if errorlevel 1 goto gagal
echo.
echo BERES. Buka di HP: https://kail-rahasia.firebaseapp.com
pause
exit /b 0
:belum
echo File zip-nya harus di-extract dulu, baru klik dua kali file ini.
pause
exit /b 1
:gagal
echo.
echo GAGAL. Foto layar ini terus kirim ke chat.
pause
exit /b 1
