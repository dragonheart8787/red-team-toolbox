@echo off
chcp 65001 >nul
echo 🚀 啟動進階防禦破解平台 v6.0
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

echo ⚠️  警告: 這是進階防禦破解平台v6.0的真實滲透測試工具！
echo ⚠️  具備真正的進階防禦突破能力！
echo ⚠️  能夠突破進階多層防禦、硬體防火牆、零信任架構、實體隔離！
echo ⚠️  僅供專業級軍事訓練和最高級別滲透測試使用！
echo.

echo 🚀 啟動進階防禦破解平台 v6.0...
python 軍事級防禦破解平台.py

echo.
echo ⏹️  進階防禦破解平台v6.0已退出
pause
