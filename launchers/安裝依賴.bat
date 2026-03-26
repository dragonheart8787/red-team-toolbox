@echo off
chcp 65001 >nul
echo ========================================
echo 🚀 AI滲透測試系統依賴安裝器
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

echo 📦 開始安裝依賴包...
echo.

echo 🔧 安裝基礎依賴...
pip install requests
pip install psutil
pip install colorama

echo.
echo 🤖 安裝AI相關依賴...
pip install openai
pip install anthropic

echo.
echo 🌐 安裝網路掃描依賴...
pip install dnspython
pip install python-whois
pip install cryptography

echo.
echo 🎨 安裝UI相關依賴...
pip install rich
pip install prompt_toolkit

echo.
echo 📊 安裝其他工具依賴...
pip install ipaddress
pip install concurrent-futures

echo.
echo ========================================
echo ✅ 依賴安裝完成！
echo ========================================
echo.
echo 📋 已安裝的套件:
pip list | findstr -i "requests psutil colorama openai anthropic dnspython python-whois cryptography rich prompt_toolkit"
echo.
echo 🚀 現在可以運行AI滲透測試系統了！
echo.
pause
