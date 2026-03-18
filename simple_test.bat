@echo off
chcp 65001 >nul
cls
echo.
echo ================================================
echo   简单测试 - Simple Test
echo ================================================
echo.
echo 请选择测试方式:
echo.
echo   1. 自动扫描 (推荐)
echo   2. 手动输入IP
echo   3. 使用ARP扫描
echo   4. 使用ping扫描
echo   5. 退出
echo.
echo ================================================
echo.

choice /c 12345 /n /m "请选择 (1-5): "

if errorlevel 5 goto end
if errorlevel 4 goto ping_scan
if errorlevel 3 goto arp_scan
if errorlevel 2 goto manual
if errorlevel 1 goto auto

:auto
cls
echo.
echo [自动扫描模式]
echo.
python simple_auto_scan.py
pause
goto end

:manual
cls
echo.
echo [手动输入模式]
echo.
set /p target_ip="请输入目标IP (例如: 192.168.56.101): "
python simple_manual_test.py %target_ip%
pause
goto end

:arp_scan
cls
echo.
echo [ARP扫描模式]
echo.
echo 正在使用ARP扫描网络...
echo.
arp -a | findstr "192.168.56"
echo.
echo 找到以上主机，请记下IP地址
echo.
set /p target_ip="请输入目标IP: "
python simple_manual_test.py %target_ip%
pause
goto end

:ping_scan
cls
echo.
echo [Ping扫描模式]
echo.
echo 正在ping扫描常见IP...
echo.
for /L %%i in (100,1,110) do (
    ping -n 1 -w 100 192.168.56.%%i | find "TTL=" && echo [找到] 192.168.56.%%i
)
echo.
set /p target_ip="请输入目标IP: "
python simple_manual_test.py %target_ip%
pause
goto end

:end
exit /b 0

