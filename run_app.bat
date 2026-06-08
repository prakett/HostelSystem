@echo off
REM ====================================================================
REM Jakarta Hostel Management System - Auto-Launcher
REM This script starts Ollama and the Flask app automatically
REM ====================================================================

echo.
echo ====================================================================
echo    Jakarta Hostel Management System - Launcher
echo ====================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python and add it to your PATH
    pause
    exit /b 1
)

REM Check if Ollama is installed
ollama --version >nul 2>&1
if errorlevel 1 (
    echo WARNING: Ollama is not installed or not in PATH
    echo You can install it from: https://ollama.ai
    echo Or via: choco install ollama
    echo.
    echo Continuing without AI chatbot support...
    echo.
    pause
) else (
    echo [OK] Ollama found!
    echo.
)

REM Start Ollama server in new window
echo Starting Ollama server...
start cmd /k "ollama serve"
echo [OK] Ollama server window opened

REM Wait a moment for server to start
timeout /t 2 /nobreak

REM Start model loading in new window
echo Starting Ollama model loader...
start cmd /k "ollama run dolphin-llama3"
echo [OK] Model loader window opened

REM Wait a bit more
timeout /t 2 /nobreak

REM Start Flask app
echo.
echo ====================================================================
echo Starting Flask Application...
echo ====================================================================
echo.
python app.py

pause

