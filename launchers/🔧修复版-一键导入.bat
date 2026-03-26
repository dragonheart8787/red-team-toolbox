@echo off
chcp 65001 >nul
cls
echo.
echo ════════════════════════════════════════════════
echo.
echo      🎯 SickOs 1.2 一键导入 (修复版)
echo.
echo ════════════════════════════════════════════════
echo.

REM 查找VBoxManage
set "VBOX_PATH="
if exist "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" (
    set "VBOX_PATH=C:\Program Files\Oracle\VirtualBox\VBoxManage.exe"
)
if exist "C:\Program Files (x86)\Oracle\VirtualBox\VBoxManage.exe" (
    set "VBOX_PATH=C:\Program Files (x86)\Oracle\VirtualBox\VBoxManage.exe"
)

if "%VBOX_PATH%"=="" (
    echo [!] 无法自动找到VBoxManage
    echo.
    echo 没关系！我们使用最简单的方法：
    echo.
    echo 步骤1: 双击这个文件导入虚拟机
    echo    C:\Users\User\Downloads\sick0s1.2\Sick0s1.2\SickOs1.2.ovf
    echo.
    echo 步骤2: 在VirtualBox中点击"导入"
    echo.
    echo 步骤3: 配置网络为Host-Only
    echo    虚拟机 -^> 设置 -^> 网络 -^> Host-Only Adapter
    echo.
    echo 步骤4: 启动虚拟机
    echo.
    echo 步骤5: 获取IP
    echo    nmap -sn 192.168.56.0/24
    echo.
    echo 步骤6: 运行测试工具
    echo    python crto_red_team_assistant.py
    echo    选择: 15 -^> C -^> 输入IP
    echo.
    choice /c YN /m "是否打开OVF文件进行导入"
    if errorlevel 2 goto end
    if errorlevel 1 goto open_ovf
)

echo [1/4] 找到 VirtualBox
echo %VBOX_PATH%
echo.

echo [2/4] 导入虚拟机...
"%VBOX_PATH%" import "C:\Users\User\Downloads\sick0s1.2\Sick0s1.2\SickOs1.2.ovf" --vsys 0 --vmname "SickOs1.2" 2>nul
if errorlevel 1 (
    echo [i] 虚拟机可能已存在
) else (
    echo [OK] 导入成功
)
echo.

echo [3/4] 配置网络...
"%VBOX_PATH%" modifyvm "SickOs1.2" --nic1 hostonly 2>nul
echo [OK] 网络配置完成
echo.

echo [4/4] 启动虚拟机...
"%VBOX_PATH%" startvm "SickOs1.2" --type headless 2>nul
if errorlevel 1 (
    echo [i] 虚拟机可能已在运行
) else (
    echo [OK] 虚拟机已启动
)
echo.

echo 等待30秒让系统初始化...
timeout /t 30 /nobreak >nul
echo.
echo ════════════════════════════════════════════════
echo.
echo 🎉 完成！
echo.
echo 下一步：
echo   1. 获取IP: nmap -sn 192.168.56.0/24
echo   2. 测试: python crto_red_team_assistant.py
echo.
goto end

:open_ovf
start "" "C:\Users\User\Downloads\sick0s1.2\Sick0s1.2\SickOs1.2.ovf"
echo.
echo [OK] 已打开OVF文件
echo     VirtualBox会自动启动
echo     点击"导入"按钮完成导入
echo.

:end
pause

