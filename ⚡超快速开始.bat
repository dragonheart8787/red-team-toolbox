@echo off
chcp 65001 >nul
title 超快速开始 - SickOs 1.2

cls
echo.
echo ╔════════════════════════════════════════════════╗
echo ║                                                ║
echo ║      ⚡ 超快速开始 - SickOs 1.2               ║
echo ║      最简单的方式启动测试                      ║
echo ║                                                ║
echo ╚════════════════════════════════════════════════╝
echo.

echo 选择操作:
echo.
echo [1] 导入 SickOs 1.2 (首次使用)
echo [2] 启动已导入的 SickOs 1.2
echo [3] 获取靶机IP地址
echo [4] 启动测试工具
echo [5] 停止虚拟机
echo [0] 退出
echo.

choice /c 123450 /n /m "请选择 [1-5, 0退出]: "

if errorlevel 6 goto end
if errorlevel 5 goto stop_vm
if errorlevel 4 goto start_tool
if errorlevel 3 goto get_ip
if errorlevel 2 goto start_vm
if errorlevel 1 goto import_vm

:import_vm
echo.
echo 正在导入虚拟机...
start "" "C:\Users\User\Downloads\sick0s1.2\Sick0s1.2\SickOs1.2.ovf"
echo.
echo ✅ 已打开 OVF 文件
echo    VirtualBox 会自动启动导入
echo    点击"导入"按钮即可
echo.
pause
goto menu

:start_vm
echo.
echo 正在启动虚拟机...
VBoxManage startvm "SickOs1.2" --type headless 2>nul
if errorlevel 1 (
    echo ❌ 启动失败，虚拟机可能已在运行或未导入
) else (
    echo ✅ 虚拟机已启动（后台运行）
    echo    等待30秒后可以扫描IP...
)
echo.
pause
goto menu

:get_ip
echo.
echo 正在扫描网络获取IP...
echo.
nmap -sn 192.168.56.0/24 2>nul || (
    echo ⚠️  Nmap 未安装
    echo.
    echo 替代方案：
    echo    arp -a ^| findstr "192.168.56"
    echo.
)
echo.
pause
goto menu

:start_tool
echo.
echo 启动测试工具...
echo.
echo 提示：
echo    1. 输入: 15
echo    2. 输入: C
echo    3. 输入靶机IP (例: 192.168.56.101)
echo    4. 选择测试模式
echo.
pause
python crto_red_team_assistant.py
goto menu

:stop_vm
echo.
echo 正在停止虚拟机...
VBoxManage controlvm "SickOs1.2" poweroff 2>nul
if errorlevel 1 (
    echo ❌ 停止失败，虚拟机可能未运行
) else (
    echo ✅ 虚拟机已停止
)
echo.
pause
goto menu

:menu
cls
echo.
echo ╔════════════════════════════════════════════════╗
echo ║                                                ║
echo ║      ⚡ 超快速开始 - SickOs 1.2               ║
echo ║                                                ║
echo ╚════════════════════════════════════════════════╝
echo.
echo 选择操作:
echo.
echo [1] 导入 SickOs 1.2 (首次使用)
echo [2] 启动已导入的 SickOs 1.2
echo [3] 获取靶机IP地址
echo [4] 启动测试工具
echo [5] 停止虚拟机
echo [0] 退出
echo.
choice /c 123450 /n /m "请选择 [1-5, 0退出]: "
if errorlevel 6 goto end
if errorlevel 5 goto stop_vm
if errorlevel 4 goto start_tool
if errorlevel 3 goto get_ip
if errorlevel 2 goto start_vm
if errorlevel 1 goto import_vm

:end
echo.
echo 👋 再见！
echo.
exit /b 0

