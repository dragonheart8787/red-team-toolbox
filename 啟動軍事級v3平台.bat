@echo off
chcp 65001 >nul
echo 🚀 啟動進階滲透測試平台 v3.0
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

echo ⚠️  警告: 這是進階v3.0的真實滲透測試工具！
echo ⚠️  具備隱蔽性、繞過檢測、零信任突破等進階能力！
echo ⚠️  僅供授權軍事訓練和專業級滲透測試使用！
echo.

echo 🚀 啟動進階滲透測試平台 v3.0...
python 軍事級滲透測試平台v3.py

echo.
echo ⏹️  進階v3.0平台已退出
pause
