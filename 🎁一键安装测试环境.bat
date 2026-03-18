@echo off
chcp 65001 >nul
title 本地測試環境自動安裝器

echo.
echo ╔════════════════════════════════════════════════╗
echo ║                                                ║
echo ║      🎁 本地測試環境自動安裝器                 ║
echo ║                                                ║
echo ╚════════════════════════════════════════════════╝
echo.
echo [信息] 正在啟動安裝器...
echo.

python 本地測試環境安裝器.py

echo.
echo [信息] 安裝器已結束
pause

