@echo off
REM System Monitor Dashboard - Launcher
REM Run the main application

echo Starting System Monitor Dashboard...

REM Check if virtual environment exists
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
)

REM Run the main application from scripts/ folder
python scripts/main.py

if errorlevel 1 (
    echo.
    echo Error: Application failed to start!
    pause
)
