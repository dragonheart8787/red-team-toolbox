@echo off
chcp 65001 >nul
cls
echo.
echo ================================================
echo   快速开始 - Quick Start
echo ================================================
echo.
echo 最简单的使用方法:
echo.
echo 步骤1: 确保VM正在运行
echo.
echo 步骤2: 选择一种方法获取IP
echo.
echo   方法A - ARP查看 (最快):
echo     运行命令: arp -a | findstr "192.168.56"
echo.
echo   方法B - Ping扫描:
echo     运行: ping 192.168.56.101
echo     运行: ping 192.168.56.102
echo     等等...
echo.
echo   方法C - 自动扫描:
echo     运行: python simple_auto_scan.py
echo.
echo ================================================
echo.

choice /c ABC /n /m "选择方法 (A/B/C): "

if errorlevel 3 goto auto
if errorlevel 2 goto ping
if errorlevel 1 goto arp

:arp
cls
echo.
echo [ARP方法]
echo.
echo 正在查询ARP表...
echo.
arp -a | findstr "192.168.56"
echo.
echo 找到以上IP地址
echo.
goto manual_input

:ping
cls
echo.
echo [Ping方法]
echo.
echo 正在ping常见IP...
echo.
for /L %%i in (100,1,110) do (
    ping -n 1 -w 100 192.168.56.%%i 2>nul | find "TTL=" && echo [活动] 192.168.56.%%i
)
echo.
goto manual_input

:auto
cls
echo.
echo [自动扫描]
echo.
python simple_auto_scan.py
pause
exit /b 0

:manual_input
set /p target_ip="请输入目标IP: "
if "%target_ip%"=="" goto end

echo.
echo 正在测试 %target_ip% ...
echo.
python simple_manual_test.py %target_ip%
pause

:end
exit /b 0

