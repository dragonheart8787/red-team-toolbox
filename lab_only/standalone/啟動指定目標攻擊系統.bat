@echo off
chcp 65001 >nul
echo 🎯 啟動指定目標攻擊系統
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

echo 🚀 啟動指定目標攻擊系統...
python 指定目標攻擊系統.py

echo.
echo ⏹️  系統已退出
pause
