@echo off
setlocal
title AGROVISION AI — RUNNER

echo ==========================================
echo 🌿 AGROVISION AI PROJECT RUNNER 🌿
echo ==========================================
echo.
echo [1/3] Setting Up Virtual Environment...
cd backend
if not exist venv (
    python -m venv venv
)
echo.

:: --- BACKEND START ---
echo [2/3] Starting Backend Server...
:: Using START to run in separate windows
start "Backend" cmd /k ".\venv\Scripts\activate && pip install -r requirements.txt && python app.py"

:: --- FRONTEND START ---
echo [3/3] Starting Frontend UI...
cd ..\frontend
start "Frontend" cmd /k "npm install && npm start"

echo.
echo ==========================================
echo ✅ SYSTEM IS STARTING...
echo.
echo 📍 Backend: http://localhost:5000
echo 📍 Frontend: http://localhost:5173
echo ==========================================
echo.
echo IMPORTANT (If PowerShell errors):
echo Run: Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
echo Then activate venv manually.
echo.
pause
