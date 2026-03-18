@echo off
chcp 65001 >nul
echo 🚀 真實專業級量子進階滲透測試平台 v5.0 依賴安裝器
echo ========================================
echo.

echo 🔍 檢查Python環境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 錯誤: 未找到Python，請先安裝Python 3.7+
    pause
    exit /b 1
)

echo ✅ Python環境檢查通過
echo.

echo 📦 開始安裝真實專業級量子進階依賴包...
echo.

echo 🔧 安裝基礎網路工具...
pip install requests
pip install urllib3

echo.
echo 🔓 安裝真實攻擊工具依賴...
pip install paramiko
pip install ftplib
pip install telnetlib
pip install smtplib

echo.
echo 🌐 安裝真實Web攻擊工具...
pip install beautifulsoup4
pip install lxml
pip install html5lib

echo.
echo 🛠️ 安裝其他工具...
pip install colorama
pip install rich
pip install psutil

echo.
echo 🔐 安裝真實專業級加密工具...
pip install cryptography
pip install pycryptodome

echo.
echo ⚡ 安裝真實量子級工具...
pip install numpy
pip install scipy

echo.
echo ========================================
echo ✅ 真實專業級量子進階依賴安裝完成！
echo ========================================
echo.
echo 📋 已安裝的套件:
pip list | findstr -i "requests urllib3 paramiko telnetlib smtplib beautifulsoup4 colorama rich psutil cryptography numpy"
echo.
echo 🚀 現在可以運行真實專業級量子進階滲透測試平台 v5.0了！
echo 🎯 專為真實專業級攻擊設計，具備真正的專業級攻擊能力
echo.
pause
