@echo off
chcp 65001 >nul
cls
echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║                                                            ║
echo ║              快速開始 - SickOs 1.2 測試                    ║
echo ║              Quick Start - No VM Check                    ║
echo ║                                                            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.
echo.
echo  最簡單的方法:
echo  ────────────────────────────────────────────────────────────
echo.
echo  步驟1: 查看網路中的主機
echo.

arp -a | findstr "192.168.56" | findstr /V "255"

echo.
echo  ────────────────────────────────────────────────────────────
echo.
echo  看到 192.168.56.xxx 的IP了嗎？
echo.
echo  如果沒看到，嘗試 ping:
echo.

for %%i in (101 102 103) do (
    ping -n 1 -w 100 192.168.56.%%i 2>nul | find "TTL=" >nul && echo     192.168.56.%%i - 在線
)

echo.
echo  ────────────────────────────────────────────────────────────
echo.

set /p ip="  請輸入目標IP: "

if "%ip%"=="" (
    echo.
    echo  未輸入IP
    echo.
    pause
    exit /b
)

cls
echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║  正在測試: %ip%
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM 快速測試
echo  [測試連線]
ping -n 1 %ip% | find "TTL=" >nul && (
    echo    ✓ 主機在線
) || (
    echo    ✗ 無法 ping 通
)

echo.
echo  [掃描埠口]
echo.

for %%p in (22 80 443 3128) do (
    powershell -Command "$t=New-Object System.Net.Sockets.TcpClient;try{$t.Connect('%ip%',%%p);$t.Close();Write-Host '    ✓ Port %%p'}catch{}" 2>nul
)

echo.
echo  ────────────────────────────────────────────────────────────
echo.
echo  完整測試? (包含漏洞掃描)
echo.

choice /c YN /m "  執行完整測試"
if errorlevel 2 goto browser
if errorlevel 1 (
    echo.
    python tools\simple_manual_test.py %ip%
)

:browser
echo.
choice /c YN /m "  在瀏覽器中開啟 http://%ip%"
if errorlevel 2 goto end
if errorlevel 1 start http://%ip%

:end
echo.
pause
