@echo off
chcp 65001 >nul
cls
echo.
echo ================================================================
echo.
echo            纯扫描模式 - PURE SCAN MODE
echo            直接扫描，无虚拟机检查
echo.
echo ================================================================
echo.
echo 选择扫描方式:
echo.
echo   1. Python自动扫描 192.168.56.0/24
echo   2. ARP表查看 (最快)
echo   3. Ping扫描常见IP
echo   4. 手动输入IP直接测试
echo   5. 退出
echo.
echo ================================================================
echo.

choice /c 12345 /n /m "请选择 (1-5): "

if errorlevel 5 goto end
if errorlevel 4 goto manual
if errorlevel 3 goto ping_scan
if errorlevel 2 goto arp_scan
if errorlevel 1 goto python_scan

:python_scan
cls
echo.
echo [Python自动扫描]
echo.
python no_vm_scan.py
goto end

:arp_scan
cls
echo.
echo [ARP扫描]
echo.
echo 正在查询ARP表...
echo.
arp -a | findstr "192.168.56"
echo.
echo ================================================================
echo.
set /p target_ip="请输入目标IP: "
if not "%target_ip%"=="" (
    python simple_manual_test.py %target_ip%
)
pause
goto end

:ping_scan
cls
echo.
echo [Ping扫描]
echo.
echo 扫描 192.168.56.100-110...
echo.
for /L %%i in (100,1,110) do (
    ping -n 1 -w 200 192.168.56.%%i 2>nul | find "TTL=" >nul && (
        echo [✓] 192.168.56.%%i 在线
    )
)
echo.
echo ================================================================
echo.
set /p target_ip="请输入目标IP: "
if not "%target_ip%"=="" (
    python simple_manual_test.py %target_ip%
)
pause
goto end

:manual
cls
echo.
echo [手动输入]
echo.
set /p target_ip="请输入目标IP: "
if "%target_ip%"=="" (
    echo 未输入IP
    pause
    goto end
)

echo.
echo 测试 %target_ip% ...
echo.
python simple_manual_test.py %target_ip%
pause
goto end

:end
exit /b 0

