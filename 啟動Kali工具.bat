@echo off
chcp 65001 >nul
cd /d "%~dp0"

title Kali 工具編排器 - SickOs 滲透框架

:menu
cls
echo.
echo ================================================================
echo         Kali Linux 內建工具 - SickOs 滲透測試框架
echo ================================================================
echo.
echo   [1] 檢查環境狀態
echo   [2] 執行 Nmap 掃描 (範例: 192.168.56.101)
echo   [3] 執行 Nikto Web 掃描
echo   [4] 執行自訂 Kali 工具
echo   [5] 安裝 WSL2 Kali (指引)
echo   [6] 列出可用工具
echo   [0] 離開
echo.
set /p choice=請選擇 (0-6): 

if "%choice%"=="1" goto status
if "%choice%"=="2" goto nmap
if "%choice%"=="3" goto nikto
if "%choice%"=="4" goto custom
if "%choice%"=="5" goto install
if "%choice%"=="6" goto list
if "%choice%"=="0" exit /b 0
goto menu

:status
python tools\kali_orchestrator.py status
pause
goto menu

:nmap
echo.
set /p target=輸入目標 IP (例如 192.168.56.101): 
python tools\kali_orchestrator.py run nmap -sV -sC %target%
pause
goto menu

:nikto
echo.
set /p target=輸入目標 URL (例如 http://192.168.56.101): 
python tools\kali_orchestrator.py run nikto -h %target%
pause
goto menu

:custom
echo.
echo 範例: nmap -sV 192.168.56.101
echo 範例: gobuster dir -u http://192.168.56.101 -w /usr/share/wordlists/dirb/common.txt
echo.
set /p tool=工具名稱: 
set /p args=參數 (以空格分隔): 
python tools\kali_orchestrator.py run %tool% %args%
pause
goto menu

:install
python tools\kali_orchestrator.py install-wsl
pause
goto menu

:list
python tools\kali_orchestrator.py list
pause
goto menu
