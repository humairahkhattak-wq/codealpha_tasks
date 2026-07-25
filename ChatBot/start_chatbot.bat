@echo off
title CloudSync AI Chatbot Server

:: This command automatically changes the directory to wherever 
:: this folder is placed (e.g., when you shift it to C:\ drive)
cd /d "%~dp0"

echo ===================================================
echo   Starting CloudSync AI Chatbot 
echo ===================================================
echo.
echo Please leave this window open. Closing it will stop the chatbot.
echo.

echo [1/3] Checking virtual environment...
if not exist "venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    python -m venv venv
)

echo [2/3] Activating environment and installing dependencies...
call venv\Scripts\activate.bat
python -m pip install --upgrade pip >nul 2>&1
pip install -r requirements.txt >nul 2>&1

echo [3/3] Starting CloudSync Server (Frontend ^& Backend) on port 5000...
echo.

:: Open the frontend in the default browser after a 3 second delay to ensure the server is ready
start "" cmd /c "timeout /t 3 >nul & start http://127.0.0.1:5000"

:: Start the FastAPI app on port 5000 (serves both frontend HTML and backend API)
python -m uvicorn main:app --host 127.0.0.1 --port 5000

pause
