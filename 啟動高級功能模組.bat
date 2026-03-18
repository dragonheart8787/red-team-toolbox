@echo off
chcp 65001 >nul
title 🚀 Harpy RedOps - 高級功能模組啟動器

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                    🚀 Harpy RedOps                          ║
echo ║                高級功能模組啟動器 v1.0                      ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

echo 🔧 檢查Python環境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 錯誤: 未找到Python，請先安裝Python 3.7+
    pause
    exit /b 1
)

echo ✅ Python環境檢查通過

echo.
echo 🔧 檢查依賴套件...
python -c "import requests, sqlite3, asyncio, threading, queue, subprocess, numpy, pandas" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  警告: 缺少部分依賴套件，正在安裝...
    pip install requests sqlite3 asyncio threading queue subprocess numpy pandas
    echo ✅ 依賴安裝完成
)

echo.
echo 🚀 高級功能模組啟動器
echo.
echo 📋 可用模組:
echo    1. 🤖 高級深度學習AI引擎
echo    2. 🌐 雲端和容器化攻擊模組
echo    3. 📱 移動端和IoT攻擊模組
echo    4. 🔐 零信任和現代防護繞過模組
echo    5. 🌍 全球化和多語言支持模組
echo    6. 🧬 生物特徵和物理安全攻擊模組
echo    7. 🚗 車載系統和工業控制攻擊模組
echo    8. 🎯 量子計算和後量子密碼攻擊模組
echo    9. 🔮 預測性攻擊和威脅情報模組
echo    0. 🚪 退出
echo.

:menu_loop
set /p choice="請選擇要啟動的模組 (0-9): "

if "%choice%"=="1" (
    echo.
    echo 🚀 啟動高級深度學習AI引擎...
    python AI_Advanced_Learning_Engine.py
    goto menu_loop
)

if "%choice%"=="2" (
    echo.
    echo 🚀 啟動雲端和容器化攻擊模組...
    python Cloud_Container_Attack_Module.py
    goto menu_loop
)

if "%choice%"=="3" (
    echo.
    echo 🚀 啟動移動端和IoT攻擊模組...
    python Mobile_IoT_Attack_Module.py
    goto menu_loop
)

if "%choice%"=="4" (
    echo.
    echo 🚀 啟動零信任和現代防護繞過模組...
    python Zero_Trust_Bypass_Module.py
    goto menu_loop
)

if "%choice%"=="5" (
    echo.
    echo 🚀 啟動全球化和多語言支持模組...
    echo ⚠️  此模組正在開發中...
    goto menu_loop
)

if "%choice%"=="6" (
    echo.
    echo 🚀 啟動生物特徵和物理安全攻擊模組...
    echo ⚠️  此模組正在開發中...
    goto menu_loop
)

if "%choice%"=="7" (
    echo.
    echo 🚀 啟動車載系統和工業控制攻擊模組...
    echo ⚠️  此模組正在開發中...
    goto menu_loop
)

if "%choice%"=="8" (
    echo.
    echo 🚀 啟動量子計算和後量子密碼攻擊模組...
    echo ⚠️  此模組正在開發中...
    goto menu_loop
)

if "%choice%"=="9" (
    echo.
    echo 🚀 啟動預測性攻擊和威脅情報模組...
    echo ⚠️  此模組正在開發中...
    goto menu_loop
)

if "%choice%"=="0" (
    echo.
    echo 👋 感謝使用Harpy RedOps高級功能模組！
    pause
    exit /b 0
)

echo.
echo ❌ 無效選擇，請輸入0-9之間的數字
goto menu_loop
