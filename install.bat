@echo off
echo 正在安裝網路滲透測試工具...
echo.

REM 檢查Python是否已安裝
python --version >nul 2>&1
if errorlevel 1 (
    echo 錯誤: 未找到Python，請先安裝Python 3.7+
    pause
    exit /b 1
)

echo Python已安裝，正在安裝依賴套件...
echo.

REM 安裝依賴套件
pip install -r requirements.txt

if errorlevel 1 (
    echo 錯誤: 依賴套件安裝失敗
    pause
    exit /b 1
)

echo.
echo ✅ 安裝完成！
echo.
echo 使用方法:
echo   基本掃描: python network_recon.py
echo   進階掃描: python advanced_scanner.py
echo.
echo 注意: 請確保您有權限對目標進行掃描
echo.
pause 