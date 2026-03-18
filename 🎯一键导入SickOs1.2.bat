@echo off
chcp 65001 >nul
title SickOs 1.2 一键导入与测试

echo.
echo ╔════════════════════════════════════════════════╗
echo ║                                                ║
echo ║      🎯 SickOs 1.2 一键导入与测试             ║
echo ║                                                ║
echo ╚════════════════════════════════════════════════╝
echo.

echo [1/6] 检查 VirtualBox...
where VBoxManage >nul 2>&1
if errorlevel 1 (
    echo ❌ VirtualBox 未安装或未添加到PATH
    echo.
    echo 请先安装 VirtualBox:
    echo https://www.virtualbox.org/
    echo.
    pause
    exit /b 1
)
echo ✅ VirtualBox 已安装
echo.

echo [2/6] 检查靶机文件...
set "OVF_PATH=C:\Users\User\Downloads\sick0s1.2\Sick0s1.2\SickOs1.2.ovf"
if not exist "%OVF_PATH%" (
    echo ❌ 未找到 SickOs1.2.ovf
    echo.
    echo 请确认文件位置:
    echo %OVF_PATH%
    echo.
    pause
    exit /b 1
)
echo ✅ 找到靶机文件
echo.

echo [3/6] 导入虚拟机...
echo 这可能需要1-2分钟，请稍候...
echo.

VBoxManage import "%OVF_PATH%" --vsys 0 --vmname "SickOs1.2" 2>nul
if errorlevel 1 (
    echo ⚠️  虚拟机可能已存在，跳过导入
) else (
    echo ✅ 虚拟机导入成功
)
echo.

echo [4/6] 配置网络为 Host-Only...
VBoxManage modifyvm "SickOs1.2" --nic1 hostonly >nul 2>&1
if errorlevel 1 (
    echo ⚠️  网络配置可能已设置
) else (
    echo ✅ 网络配置完成
)
echo.

echo [5/6] 启动虚拟机...
VBoxManage startvm "SickOs1.2" --type headless >nul 2>&1
if errorlevel 1 (
    echo ⚠️  虚拟机可能已在运行
) else (
    echo ✅ 虚拟机启动成功（后台运行）
)
echo.

echo [6/6] 等待系统初始化...
echo 等待30秒让系统完全启动...
timeout /t 30 /nobreak >nul
echo ✅ 系统初始化完成
echo.

echo ════════════════════════════════════════════════
echo.
echo 🎉 SickOs 1.2 已准备就绪！
echo.
echo 📋 下一步操作:
echo.
echo 1. 获取靶机IP地址
echo    命令: nmap -sn 192.168.56.0/24
echo.
echo 2. 启动测试工具
echo    命令: python crto_red_team_assistant.py
echo    然后: 15 → C → [输入IP] → 选择模式
echo.
echo 💡 提示：
echo    • 靶机正在后台运行
echo    • 难度: ⭐⭐⭐⭐ 高级
echo    • 预计时间: 8-12小时
echo.
echo ════════════════════════════════════════════════
echo.

choice /c YN /m "是否立即扫描获取靶机IP"
if errorlevel 2 goto skip_scan
if errorlevel 1 goto do_scan

:do_scan
echo.
echo 正在扫描网络...
echo.
nmap -sn 192.168.56.0/24 2>nul || (
    echo ⚠️  Nmap 未安装，请手动获取IP
    echo.
    echo 或使用VirtualBox查看：
    echo VBoxManage guestproperty enumerate SickOs1.2
    goto skip_scan
)

:skip_scan
echo.
choice /c YN /m "是否启动测试工具"
if errorlevel 2 goto end
if errorlevel 1 goto start_tool

:start_tool
echo.
echo 启动 CRTO 红队助手...
echo.
python crto_red_team_assistant.py
goto end

:end
echo.
echo ════════════════════════════════════════════════
echo.
echo 📖 详细指南:
echo    • ⚡SickOs1.2快速开始.txt
echo    • 🎯SickOs1.2导入测试指南.txt
echo.
echo 🔧 虚拟机管理:
echo    • 停止: VBoxManage controlvm SickOs1.2 poweroff
echo    • 启动: VBoxManage startvm SickOs1.2 --type headless
echo    • 删除: VBoxManage unregistervm SickOs1.2 --delete
echo.
echo Try Harder! 💪
echo.
pause

