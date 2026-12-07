@echo off
REM Created: 2026-12-08 07:00 (KST)
REM Double-click this file in Windows Explorer to launch the desktop recognizer.
cd /d "%~dp0"
echo Installing required packages (first run only)...
python -m pip install -r requirements.txt --quiet
echo Starting the handwritten digit recognizer...
python desktop_version\digit_recognition.py
pause
