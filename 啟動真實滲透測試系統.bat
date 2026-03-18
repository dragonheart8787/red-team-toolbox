@echo off
chcp 65001 >nul
echo 🔥 啟動真實滲透測試系統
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

echo ⚠️  警告: 這是真實的滲透測試工具！
echo ⚠️  僅供授權滲透測試和HTB考試使用！
echo.

echo 🚀 啟動真實滲透測試系統...
python 真實滲透測試系統.py

echo.
echo ⏹️  系統已退出
pause
