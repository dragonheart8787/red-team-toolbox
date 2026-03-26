@echo off
chcp 65001 >nul
cls
echo.
echo ========================================
echo VM Detection Tool
echo ========================================
echo.
cd /d "%~dp0"
python vm_check.py
pause

