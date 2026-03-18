@echo off
chcp 65001 >nul
title 本地測試功能驗證

echo ╔════════════════════════════════════════════════╗
echo ║                                                ║
echo ║         🏠 本地測試功能快速驗證                ║
echo ║                                                ║
echo ╚════════════════════════════════════════════════╝
echo.
echo [1/3] 檢查 Python 環境...
python --version
if errorlevel 1 (
    echo ❌ Python 未安裝！
    pause
    exit
)
echo ✅ Python 已安裝
echo.

echo [2/3] 檢查主程式文件...
if exist "crto_red_team_assistant.py" (
    echo ✅ 主程式存在
) else (
    echo ❌ 主程式不存在！
    pause
    exit
)
echo.

echo [3/3] 運行驗證腳本...
echo.
python test_local.py
echo.
echo ════════════════════════════════════════════════
echo.
echo 💡 提示: 查看上方輸出了解本地環境狀態
echo.
echo 🚀 立即開始測試:
echo    python crto_red_team_assistant.py
echo    然後選擇: 15
echo.
echo 📖 詳細說明: 🏠本地测试使用说明.txt
echo.
pause

