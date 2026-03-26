@echo off
chcp 65001 >nul
cls
echo.
echo ================================================================
echo.
echo         SickOs 1.2 Testing Toolkit
echo         One-Stop Solution for VM Testing
echo.
echo ================================================================
echo.
echo Choose an option:
echo.
echo   1. Check VM Status      - Detect if VM is running and get IP
echo   2. Full Auto Test       - Complete automated penetration test
echo   3. Exit
echo.
echo ================================================================
echo.

choice /c 123 /n /m "Enter your choice (1-3): "

if errorlevel 3 goto end
if errorlevel 2 goto autotest
if errorlevel 1 goto check

:check
cls
echo.
echo Running VM Detection...
echo.
call check.bat
goto end

:autotest
cls
echo.
echo Running Full Auto Test...
echo.
call autotest.bat
goto end

:end
exit /b 0

