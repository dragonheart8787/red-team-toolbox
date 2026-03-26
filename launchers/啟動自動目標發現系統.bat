@echo off
chcp 65001 >nul
color 0A
title 自動目標發現系統 - Automatic Target Discovery System

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║              🎯 自動目標發現系統 v1.0 🎯                    ║
echo ║                                                              ║
echo ║  自動發現內網IP和VPN目標，整合滲透測試目標識別               ║
echo ║                                                              ║
echo ║  [91m⚠️  僅供授權滲透測試使用！[0m                        ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

REM 檢查Python是否安裝
python --version >nul 2>&1
if errorlevel 1 (
    echo [91m❌ 錯誤: 未找到Python，請先安裝Python 3.7+[0m
    pause
    exit /b 1
)

echo [92m✅ Python環境檢查通過[0m
echo.

echo [93m🔍 檢查依賴項...[0m

REM 檢查並安裝必要的依賴項
python -c "import rich" 2>nul || (
    echo [93m📦 安裝 rich...[0m
    pip install rich
)

python -c "import colorama" 2>nul || (
    echo [93m📦 安裝 colorama...[0m
    pip install colorama
)

python -c "import requests" 2>nul || (
    echo [93m📦 安裝 requests...[0m
    pip install requests
)

python -c "import dns.resolver" 2>nul || (
    echo [93m📦 安裝 dnspython...[0m
    pip install dnspython
)

python -c "import whois" 2>nul || (
    echo [93m📦 安裝 python-whois...[0m
    pip install python-whois
)

python -c "import ipaddress" 2>nul || (
    echo [93m📦 安裝 ipaddress...[0m
    pip install ipaddress
)

echo.
echo [92m✅ 依賴項檢查完成[0m
echo.

echo [91m⚠️  重要安全警告 ⚠️[0m
echo [91m本工具僅供授權的滲透測試使用！[0m
echo [91m請確保您有合法的授權才能使用此工具！[0m
echo [91m違法使用將承擔法律責任！[0m
echo.

set /p confirm="您確認有合法授權使用此工具嗎？(y/N): "
if /i not "%confirm%"=="y" (
    echo [93m⚠️  已取消啟動[0m
    pause
    exit /b 0
)

echo.
echo [92m🚀 啟動自動目標發現系統...[0m
echo.

REM 啟動自動目標發現系統
python automatic_target_discovery.py

echo.
echo [92m✅ 自動目標發現系統執行完成[0m
pause

