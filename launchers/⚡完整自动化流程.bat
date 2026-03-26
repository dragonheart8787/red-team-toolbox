@echo off
chcp 65001 >nul
cls
echo.
echo ════════════════════════════════════════════════
echo.
echo      ⚡ 完整自动化流程
echo      从导入到测试 - 全自动
echo.
echo ════════════════════════════════════════════════
echo.
echo 这个工具会：
echo.
echo [步骤1] 导入虚拟机（如果未导入）
echo [步骤2] 配置网络为Host-Only
echo [步骤3] 启动虚拟机
echo [步骤4] 等待系统初始化
echo [步骤5] 自动获取IP地址
echo [步骤6] 自动端口扫描
echo [步骤7] 自动漏洞检测
echo [步骤8] 生成测试报告
echo.
echo ════════════════════════════════════════════════
echo.

choice /c YN /m "是否继续"
if errorlevel 2 exit /b 0

cls
echo.
echo ════════════════════════════════════════════════
echo [1/2] 导入和启动虚拟机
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
    echo [!] VirtualBox 未找到，使用手动方式
    echo.
    echo 请手动：
    echo   1. 双击: C:\Users\User\Downloads\sick0s1.2\Sick0s1.2\SickOs1.2.ovf
    echo   2. 点击"导入"
    echo   3. 配置网络为Host-Only
    echo   4. 启动虚拟机
    echo   5. 等待30秒
    echo   6. 按任意键继续自动测试
    echo.
    pause
    goto test
)

echo [*] 导入虚拟机...
"%VBOX_PATH%" import "C:\Users\User\Downloads\sick0s1.2\Sick0s1.2\SickOs1.2.ovf" --vsys 0 --vmname "SickOs1.2" 2>nul
if errorlevel 1 (
    echo [i] 虚拟机已存在，跳过导入
) else (
    echo [OK] 导入完成
)

echo [*] 配置网络...
"%VBOX_PATH%" modifyvm "SickOs1.2" --nic1 hostonly 2>nul
echo [OK] 网络配置完成

echo [*] 启动虚拟机...
"%VBOX_PATH%" startvm "SickOs1.2" --type headless 2>nul
if errorlevel 1 (
    echo [i] 虚拟机已在运行
) else (
    echo [OK] 虚拟机已启动
)

echo [*] 等待系统初始化（30秒）...
timeout /t 30 /nobreak >nul
echo [OK] 初始化完成

:test
echo.
echo ════════════════════════════════════════════════
echo [2/2] 自动化测试
echo ════════════════════════════════════════════════
echo.

REM 安装依赖
echo [*] 检查依赖...
pip show rich >nul 2>&1
if errorlevel 1 pip install rich >nul 2>&1

pip show requests >nul 2>&1
if errorlevel 1 pip install requests >nul 2>&1

pip show paramiko >nul 2>&1
if errorlevel 1 pip install paramiko >nul 2>&1

echo [OK] 依赖就绪
echo.

REM 运行测试
python "🤖完全自动测试.py"

echo.
echo ════════════════════════════════════════════════
echo.
echo 🎉 完整流程执行完毕！
echo.
echo 查看生成的JSON报告了解详细结果
echo.
pause

