@echo off
chcp 65001 >nul
title 智能目標分析器啟動器

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║              🧠 智能目標分析器啟動器 🧠                        ║
echo ║                                                              ║
echo ║  🎯 根據網域內容和功能智能掃描VPN端點和內網網址              ║
echo ║  ⚠️  僅供授權滲透測試使用！                                ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

echo 🔍 檢查Python環境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python未安裝或未添加到PATH
    echo 請先安裝Python 3.6+
    pause
    exit /b 1
)

echo ✅ Python環境檢查通過
echo.

echo 🚀 啟動智能目標分析器...
echo.

python "簡化智能分析器.py"

echo.
echo 📋 分析完成，按任意鍵退出...
pause >nul
