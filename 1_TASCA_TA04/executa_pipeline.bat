@echo off
cd /d "%~dp0"
title TA04 - Grup G6 - ITB
echo ===================================================
echo   TA04 - PIPELINE D'INCIDENCIES TIC (GRUP G6)
echo ===================================================
echo.
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Python no esta instal-lat en aquest ordinador.
    echo Baixa't Python de: https://www.python.org/downloads/
    echo Recorda marcar la casella 'Add python.exe to PATH'!
    echo.
    pause
    exit /b
)

python main.py
echo.
pause