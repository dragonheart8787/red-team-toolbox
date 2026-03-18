@echo off
chcp 65001 >nul
cls
echo.
echo ================================================================
echo.
echo            直接测试 - DIRECT TEST
echo            无需检查虚拟机软件
echo.
echo ================================================================
echo.
echo.
echo 方法1: ARP扫描获取IP (推荐)
echo ----------------------------------------------------------------
echo.
arp -a | findstr /C:"192.168.56." | findstr /V "192.168.56.1 192.168.56.255"
echo.
echo.
echo 方法2: 常见IP快速测试
echo ----------------------------------------------------------------
echo.
echo 正在ping常见IP...
echo.

for %%i in (101 102 103 104 105) do (
    ping -n 1 -w 200 192.168.56.%%i 2>nul | find "TTL=" >nul && (
        echo [活动] 192.168.56.%%i
    )
)

echo.
echo ================================================================
echo.

set /p target_ip="请输入目标IP (例如 192.168.56.101): "

if "%target_ip%"=="" (
    echo.
    echo 未输入IP
    pause
    exit /b 1
)

cls
echo.
echo ================================================================
echo   测试目标: %target_ip%
echo ================================================================
echo.

REM Ping测试
echo [1/3] 连接测试...
ping -n 1 %target_ip% | find "TTL=" >nul
if errorlevel 1 (
    echo   ✗ 无法ping通
    echo.
) else (
    echo   ✓ 主机在线
    echo.
)

REM 端口扫描
echo [2/3] 端口扫描...
echo.

for %%p in (21 22 80 443 3128 3306 8080) do (
    powershell -Command "$t = New-Object System.Net.Sockets.TcpClient; try { $t.Connect('%target_ip%', %%p); $t.Close(); Write-Host '  ✓ Port %%p OPEN' } catch { }" 2>nul
)

echo.
echo [3/3] 完整测试...
echo.

REM 运行Python测试
python simple_manual_test.py %target_ip%

echo.
echo ================================================================
echo.

choice /c YN /m "是否在浏览器中打开 http://%target_ip%"
if errorlevel 2 goto end
if errorlevel 1 start http://%target_ip%

:end
pause

