@echo off
chcp 65001 >nul
title 🔧 AI自動化滲透司令部 - 依賴安裝

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                    🔧 Harpy RedOps                          ║
echo ║                AI自動化滲透司令部 - 依賴安裝                ║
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
echo 📦 開始安裝依賴套件...
echo.

echo 🔧 安裝核心依賴...
pip install requests
pip install asyncio
pip install threading
pip install queue
pip install subprocess

echo.
echo 🔧 安裝高級功能依賴...
pip install rich
pip install colorama
pip install cryptography
pip install paramiko
pip install nmap-python
pip install scapy

echo.
echo 🔧 安裝AI和機器學習依賴...
pip install numpy
pip install pandas
pip install scikit-learn
pip install transformers
pip install torch
pip install tensorflow

echo.
echo 🔧 安裝網路安全工具依賴...
pip install python-whois
pip install dnspython
pip install beautifulsoup4
pip install lxml
pip install selenium

echo.
echo 🔧 安裝系統監控依賴...
pip install psutil
pip install pywin32
pip install wmi

echo.
echo ✅ 所有依賴套件安裝完成！
echo.
echo 📋 已安裝的套件:
echo    • 核心網路和系統操作
echo    • AI和機器學習框架
echo    • 網路安全工具
echo    • 系統監控和滲透測試工具
echo.

echo 🚀 現在可以啟動AI自動化滲透司令部了！
echo.
pause
