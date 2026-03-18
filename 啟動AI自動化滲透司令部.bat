@echo off
chcp 65001 >nul
title 🚀 Harpy RedOps - AI自動化滲透司令部

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                    🚀 Harpy RedOps                          ║
echo ║                AI自動化滲透司令部 v1.0                      ║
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
python -c "import requests, sqlite3, asyncio, threading, queue, subprocess" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  警告: 缺少部分依賴套件，正在安裝...
    pip install requests
    echo ✅ 依賴安裝完成
)

echo.
echo 🚀 啟動AI自動化滲透司令部...
echo.
echo 📋 功能說明:
echo    • 完全自動化APT級紅隊攻擊流程
echo    • AI驅動的戰略決策和戰術調整
echo    • 整合Sliver/Mythic C2控制
echo    • 從滲透到清理的全自動化流程
echo    • 智能風險評估和策略適應
echo.

echo ⚠️  重要提醒:
echo    • 本系統僅用於合法的滲透測試和紅隊演練
echo    • 請確保您有適當的授權和許可
echo    • 所有攻擊行為都將被記錄和審計
echo.

echo 🎯 準備啟動...
timeout /t 3 /nobreak >nul

echo.
echo 🚀 正在啟動AI自動化滲透司令部...
python AI_RedOps_Automated_Commander.py

echo.
echo ⏹️  AI自動化滲透司令部已關閉
pause
