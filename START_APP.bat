@echo off
REM Tavul Trader SIMS - Startup Script
REM This script will install dependencies and start the Flask app

echo.
echo ========================================
echo  TAVUL TRADER SIMS - STARTUP SCRIPT
echo ========================================
echo.

REM Change to app directory
cd /d "%~dp0"

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/3] Python found. Installing dependencies...
echo.

REM Install requirements
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [2/3] Dependencies installed successfully!
echo.

REM Clear old database to reset (optional - comment out to keep data)
REM del /q inventory.db 2>nul

echo [3/3] Starting Tavul Trader SIMS...
echo.
echo ========================================
echo  App is starting on: http://localhost:5000/login
echo  Username: admin
echo  Password: Pass@2026!
echo ========================================
echo.

REM Start the Flask app
python app.py

pause
