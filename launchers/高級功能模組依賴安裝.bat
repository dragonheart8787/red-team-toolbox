@echo off
chcp 65001 >nul
title 🔧 Harpy RedOps - 高級功能模組依賴安裝

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                    🔧 Harpy RedOps                          ║
echo ║                高級功能模組依賴安裝 v1.0                    ║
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
echo 📦 開始安裝高級功能模組依賴套件...
echo.

echo 🔧 安裝核心依賴...
pip install requests
pip install sqlite3
pip install asyncio
pip install threading
pip install queue
pip install subprocess

echo.
echo 🔧 安裝AI和機器學習依賴...
pip install numpy
pip install pandas
pip install scikit-learn
pip install transformers
pip install torch
pip install tensorflow
pip install nltk
pip install spacy

echo.
echo 🔧 安裝網路安全工具依賴...
pip install python-whois
pip install dnspython
pip install beautifulsoup4
pip install lxml
pip install selenium
pip install paramiko
pip install nmap-python
pip install scapy

echo.
echo 🔧 安裝雲端和容器依賴...
pip install boto3
pip install azure-mgmt-compute
pip install google-cloud-compute
pip install docker
pip install kubernetes
pip install pyyaml

echo.
echo 🔧 安裝系統監控和滲透測試依賴...
pip install psutil
pip install pywin32
pip install wmi
pip install cryptography
pip install pycryptodome

echo.
echo 🔧 安裝高級功能依賴...
pip install rich
pip install colorama
pip install tqdm
pip install click
pip install prompt_toolkit

echo.
echo ✅ 所有高級功能模組依賴套件安裝完成！
echo.
echo 📋 已安裝的套件類別:
echo    • 核心網路和系統操作
echo    • AI和機器學習框架
echo    • 網路安全工具
echo    • 雲端和容器工具
echo    • 系統監控和滲透測試工具
echo    • 高級用戶界面工具
echo.

echo 🚀 現在可以啟動高級功能模組了！
echo.
echo 💡 使用提示:
echo    • 運行 '啟動高級功能模組.bat' 來啟動模組選擇器
echo    • 每個模組都有獨立的功能和測試
echo    • 建議先從AI引擎開始測試
echo.

pause
