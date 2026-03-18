@echo off
chcp 65001 >nul
title 完整進階攻擊平台 v1.0

echo.
echo ========================================
echo   完整進階攻擊平台 v1.0
echo   擁有所有攻擊能力的完整進階攻擊系統
echo ========================================
echo.

echo 正在檢查Python環境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 錯誤: 未找到Python環境
    echo 請先安裝Python 3.7+
    pause
    exit /b 1
)

echo ✅ Python環境檢查通過
echo.

echo 正在檢查依賴庫...
python -c "import rich, paramiko, requests, psutil" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  警告: 缺少部分依賴庫
    echo 正在安裝依賴庫...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ 依賴庫安裝失敗
        pause
        exit /b 1
    )
)

echo ✅ 依賴庫檢查通過
echo.

echo 🚀 啟動完整進階攻擊平台...
echo.

python "終極軍事級攻擊平台.py"

if errorlevel 1 (
    echo.
    echo ❌ 程式執行失敗
    pause
) else (
    echo.
    echo ✅ 程式執行完成
)

pause
