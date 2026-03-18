@echo off
chcp 65001 >nul
cls
echo.
echo ════════════════════════════════════════════════
echo.
echo      ⚡ 最简单的导入方式
echo.
echo ════════════════════════════════════════════════
echo.
echo 这个方法100%%有效，无需配置PATH！
echo.
echo 正在打开 SickOs1.2.ovf ...
echo.

start "" "C:\Users\User\Downloads\sick0s1.2\Sick0s1.2\SickOs1.2.ovf"

timeout /t 2 >nul

echo [OK] OVF文件已打开！
echo.
echo 接下来：
echo.
echo 1. VirtualBox会自动启动
echo 2. 看到"导入虚拟电脑"对话框
echo 3. 点击"导入"按钮
echo 4. 等待1-2分钟导入完成
echo.
echo ════════════════════════════════════════════════
echo.
echo 导入完成后的操作：
echo.
echo [步骤1] 配置网络
echo    选择"SickOs1.2" -^> 设置 -^> 网络
echo    网卡1 -^> Host-Only Adapter
echo    点击"确定"
echo.
echo [步骤2] 启动虚拟机
echo    选择"SickOs1.2"
echo    点击"启动"
echo.
echo [步骤3] 获取IP地址
echo    打开新的命令提示符
echo    运行: nmap -sn 192.168.56.0/24
echo    记下192.168.56.xxx的IP
echo.
echo [步骤4] 开始测试
echo    运行: python crto_red_team_assistant.py
echo    输入: 15
echo    输入: C
echo    输入: 192.168.56.xxx (您的IP)
echo    输入: 1
echo.
echo ════════════════════════════════════════════════
echo.
pause

