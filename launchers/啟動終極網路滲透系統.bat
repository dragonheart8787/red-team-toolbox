@echo off
chcp 65001 >nul
echo.
echo ========================================
echo    完整網路滲透系統啟動器
echo    Ultimate Network Penetration System
echo ========================================
echo.

REM 檢查Python是否安裝
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 錯誤: 未找到Python，請先安裝Python 3.7+
    pause
    exit /b 1
)

echo ✅ Python已安裝
echo.

REM 檢查並安裝依賴項
echo 📦 檢查並安裝依賴項...
pip install -r requirements.txt >nul 2>&1
if errorlevel 1 (
    echo ⚠️ 警告: 部分依賴項安裝失敗，但將繼續執行
)

echo ✅ 依賴項檢查完成
echo.

REM 啟動系統
echo 🚀 啟動完整網路滲透系統...
echo.
python ultimate_network_penetration_system.py

echo.
echo 按任意鍵退出...
pause >nul 