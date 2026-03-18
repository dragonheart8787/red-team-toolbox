@echo off
chcp 65001 >nul
title AI駭客系統啟動器

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                AI駭客系統啟動器 v1.0                          ║
echo ║              AI Hacker System Launcher                      ║
echo ║                                                              ║
echo ║  三大AI駭客系統:                                              ║
echo ║  • WormGPT - 自動化漏洞利用與攻擊鏈構建                      ║
echo ║  • FraudGPT - 欺詐攻擊與社會工程學                          ║
echo ║  • DarkGPT - 暗網攻擊與匿名技術                              ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

echo 正在檢查Python環境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 錯誤: 未找到Python，請先安裝Python 3.8+
    pause
    exit /b 1
)

echo ✅ Python環境檢查通過
echo.

echo 正在檢查依賴項...
pip show requests >nul 2>&1
if errorlevel 1 (
    echo ⚠️ 警告: 缺少requests模組，正在安裝...
    pip install requests rich colorama beautifulsoup4
)

echo ✅ 依賴項檢查完成
echo.

echo 🚀 啟動AI駭客系統整合啟動器...
echo.

python ai_hacker_launcher.py

echo.
echo 按任意鍵退出...
pause >nul 