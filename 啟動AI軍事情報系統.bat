@echo off
chcp 65001 >nul
title AI軍事情報系統啟動器

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                🤖 AI軍事情報系統啟動器                        ║
echo ║              AI Military Intelligence System Launcher        ║
echo ║                                                              ║
echo ║  🧠 GOD MODE 激活                                            ║
echo ║  🧬 DNA級別分析                                              ║
echo ║  🎯 智能目標評估                                             ║
echo ║  📊 預測性情報分析                                           ║
echo ║  🛡️ 反追蹤保護                                               ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

echo 🔍 檢查Python環境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python未安裝或未添加到PATH
    echo 請先安裝Python 3.8或更高版本
    pause
    exit /b 1
)

echo ✅ Python環境檢查通過

echo.
echo 📦 檢查並安裝依賴包...
pip install aiohttp dnspython python-whois requests paramiko cryptography >nul 2>&1

echo ✅ 依賴包檢查完成

echo.
echo 🚀 啟動AI軍事情報系統...
echo.

python ai_military_intelligence_system.py

echo.
echo ✅ 系統執行完成
pause 