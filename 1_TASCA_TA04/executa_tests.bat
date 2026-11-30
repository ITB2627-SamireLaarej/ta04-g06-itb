@echo off
cd /d "%~dp0"
title TA04 - Tests Unitarsis - Grup G6
echo ===================================================
echo   EXECUTANT PROVES UNITARIES (TESTS)
echo ===================================================
echo.
python -m unittest tests/test_main.py
echo.
pause