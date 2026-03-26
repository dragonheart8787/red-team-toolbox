@echo off
chcp 65001 >nul
cls
echo.
echo ========================================
echo SickOs 1.2 Auto Test Tool
echo ========================================
echo.
echo This will automatically:
echo   - Check VM status
echo   - Get target IP
echo   - Scan ports
echo   - Detect vulnerabilities
echo   - Test weak passwords
echo   - Generate report
echo.
echo ========================================
echo.

cd /d "%~dp0"

REM Check dependencies
echo Checking dependencies...
pip show requests >nul 2>&1
if errorlevel 1 (
    echo Installing requests...
    pip install requests >nul 2>&1
)

pip show paramiko >nul 2>&1
if errorlevel 1 (
    echo Installing paramiko...
    pip install paramiko >nul 2>&1
)

echo.
echo Starting auto test...
echo.

python vm_auto_test.py

echo.
pause

