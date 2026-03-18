@echo off
chcp 65001 >nul
echo 🔥 HTB考試真實滲透測試系統依賴安裝器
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

echo 📦 開始安裝HTB考試必要依賴包...
echo.

echo 🔧 安裝基礎網路工具...
pip install requests
pip install urllib3
pip install socket

echo.
echo 🔓 安裝攻擊工具依賴...
pip install paramiko
pip install ftplib
pip install telnetlib
pip install smtplib

echo.
echo 🌐 安裝Web攻擊工具...
pip install beautifulsoup4
pip install lxml
pip install html5lib

echo.
echo 🛠️ 安裝其他工具...
pip install colorama
pip install rich
pip install psutil

echo.
echo ========================================
echo ✅ HTB考試依賴安裝完成！
echo ========================================
echo.
echo 📋 已安裝的套件:
pip list | findstr -i "requests urllib3 paramiko beautifulsoup4 colorama rich psutil"
echo.
echo 🚀 現在可以運行真實滲透測試系統了！
echo 🎯 專為HTB考試設計，包含實際攻擊功能
echo.
pause
