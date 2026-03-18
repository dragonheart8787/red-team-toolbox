@echo off
chcp 65001 >nul
title 滲透測試工具套件 Web UI

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║              滲透測試工具套件 Web UI 啟動器                  ║
echo ║            Penetration Testing Toolkit Web UI               ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

echo [INFO] 正在檢查 Python 環境...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python 未安裝或未添加到 PATH
    echo [INFO] 請安裝 Python 3.7+ 並添加到系統 PATH
    pause
    exit /b 1
)

echo [INFO] 正在檢查依賴項...
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo [WARN] Flask 未安裝，正在安裝...
    pip install flask
)

echo [INFO] 正在啟動 Web UI 服務器...
echo [INFO] 服務地址: http://localhost:5000
echo [INFO] 按 Ctrl+C 停止服務器
echo.
echo ⚠️  警告: 此工具僅供授權測試使用！
echo.

python web_ui_server.py

echo.
echo [INFO] Web UI 服務器已停止
pause