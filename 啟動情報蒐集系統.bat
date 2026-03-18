@echo off
chcp 65001 >nul
title 情報蒐集與基礎設施分析系統

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║              情報蒐集與基礎設施分析系統                      ║
echo ║      Intelligence Gathering and Infrastructure Analysis      ║
echo ║                                                              ║
echo ║  功能：OSINT情報蒐集、VPN節點分析、基礎設施映射            ║
echo ║  目標：合法且道德的情報分析與基礎設施映射                  ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

echo 正在檢查Python環境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 錯誤：未找到Python環境，請先安裝Python 3.7+
    pause
    exit /b 1
)

echo 正在檢查依賴包...
python -c "import aiohttp, dns.resolver, whois" >nul 2>&1
if errorlevel 1 (
    echo 正在安裝依賴包...
    pip install aiohttp dnspython python-whois
    if errorlevel 1 (
        echo 錯誤：依賴包安裝失敗
        pause
        exit /b 1
    )
)

echo.
echo 系統準備就緒，正在啟動...
echo.

python intelligence_gathering_system.py

echo.
echo 分析完成，按任意鍵退出...
pause >nul 