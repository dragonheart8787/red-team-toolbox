@echo off
chcp 65001 >nul
echo 🚀 啟動進階滲透測試平台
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

echo ⚠️  警告: 這是進階的真實滲透測試工具！
echo ⚠️  僅供授權軍事訓練和滲透測試使用！
echo.

echo 🚀 啟動進階滲透測試平台...
python 軍事級滲透測試平台.py

echo.
echo ⏹️  進階平台已退出
pause
