@echo off
chcp 65001 >nul
cls
echo.
echo ================================================================
echo.
echo            最简单的方法 - EASIEST WAY
echo            SickOs 1.2 Testing
echo.
echo ================================================================
echo.
echo.
echo 第1步: 获取IP地址
echo ----------------------------------------------------------------
echo.
echo 正在查询网络中的主机...
echo.

REM 使用ARP获取IP
echo [使用ARP扫描]
arp -a | findstr /C:"192.168.56." | findstr /V "192.168.56.1 192.168.56.255"

echo.
echo.
echo 看到类似 "192.168.56.101" 的IP了吗?
echo.
echo ================================================================
echo.

set /p target_ip="请输入看到的IP地址: "

if "%target_ip%"=="" (
    echo.
    echo 未输入IP，退出
    pause
    exit /b 1
)

cls
echo.
echo ================================================================
echo   正在测试: %target_ip%
echo ================================================================
echo.

REM 快速ping测试
echo [测试连接]
ping -n 1 %target_ip% | find "TTL=" >nul
if errorlevel 1 (
    echo ✗ 无法ping通 %target_ip%
    echo.
    echo 请检查:
    echo   1. IP地址是否正确
    echo   2. VM是否在运行
    echo   3. 网络配置是否为Host-Only
    echo.
    pause
    exit /b 1
) else (
    echo ✓ 主机在线
)

echo.
echo [扫描端口]
echo.

REM 扫描常见端口
for %%p in (22 80 443 3128) do (
    powershell -Command "$tcpClient = New-Object System.Net.Sockets.TcpClient; try { $tcpClient.Connect('%target_ip%', %%p); $tcpClient.Close(); Write-Host '  Port %%p OPEN' } catch { }"
)

echo.
echo ================================================================
echo.
echo 测试完成!
echo.
echo 下一步操作:
echo   1. 浏览器打开: http://%target_ip%
echo   2. 完整测试: python simple_manual_test.py %target_ip%
echo.
echo ================================================================
echo.

choice /c YN /m "是否在浏览器中打开 http://%target_ip%"
if errorlevel 2 goto end
if errorlevel 1 start http://%target_ip%

:end
pause

