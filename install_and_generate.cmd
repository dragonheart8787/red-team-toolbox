@echo off
setlocal enabledelayedexpansion

chcp 65001 >nul
cd /d "%~dp0"

cls
echo.
echo ================================================================
echo.
echo        安裝依賴並生成學術報告
echo.
echo ================================================================
echo.

echo [步驟 1/3] 檢查 Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo   [X] Python 未安裝
    echo.
    echo   請先安裝 Python 3.6+
    echo   下載網址: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)
echo   [OK] Python 已安裝
echo.

echo [步驟 2/3] 安裝 python-docx...
python -m pip install python-docx --quiet
if errorlevel 1 (
    echo   [!] 安裝可能失敗，嘗試繼續...
) else (
    echo   [OK] python-docx 已就緒
)
echo.

echo [步驟 3/3] 生成報告...
echo.
python tools\generate_report.py
if errorlevel 1 (
    echo.
    echo   [X] 生成失敗
    echo.
    pause
    exit /b 1
)

echo.
echo ================================================================
echo   [OK] 報告已生成！
echo ================================================================
echo.
echo 尋找檔案: SickOs_測試框架技術報告_*.docx
echo.
echo 按任意鍵開啟資料夾...
pause >nul
explorer .

exit /b 0
