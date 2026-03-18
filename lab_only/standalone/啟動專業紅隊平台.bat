@echo off
chcp 65001 >nul
title 專業紅隊技術平台啟動器

echo.
echo ╔══════════════════════════════════════════════════════════════════════════════╗
echo ║                    🏛️ 專業紅隊技術平台 - 啟動器                          ║
echo ║                                                                              ║
echo ║  版本: 2.0 | 作者: AI滲透司令部 | 功能: 專業紅隊技術整合平台                ║
echo ╚══════════════════════════════════════════════════════════════════════════════╝
echo.

echo 🔧 檢查系統環境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python未安裝或未添加到PATH
    echo 請先安裝Python 3.7+
    pause
    exit /b 1
)

echo ✅ Python環境檢查完成

echo.
echo 📦 檢查依賴項...
pip show rich >nul 2>&1
if errorlevel 1 (
    echo ⚠️  檢測到缺少依賴項，正在安裝...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ 依賴項安裝失敗
        pause
        exit /b 1
    )
)

echo ✅ 依賴項檢查完成

echo.
echo 🚀 啟動專業紅隊技術平台...
echo.

python "專業紅隊技術平台啟動器.py"

echo.
echo 👋 程式已結束
pause
