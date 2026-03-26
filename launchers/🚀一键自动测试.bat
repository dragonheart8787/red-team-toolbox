@echo off
chcp 65001 >nul
cls
echo.
echo ════════════════════════════════════════════════
echo.
echo      🚀 SickOs 1.2 一键自动测试
echo.
echo ════════════════════════════════════════════════
echo.
echo 这个工具会自动执行：
echo   ✅ 检查虚拟机状态
echo   ✅ 自动获取目标IP
echo   ✅ 自动端口扫描
echo   ✅ 自动漏洞检测
echo   ✅ 自动密码测试
echo   ✅ 生成详细报告
echo.
echo ════════════════════════════════════════════════
echo.

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [!] Python 未安装
    echo.
    pause
    exit /b 1
)

REM 检查依赖
echo [*] 检查依赖模块...
pip show rich >nul 2>&1
if errorlevel 1 (
    echo [i] 正在安装 rich...
    pip install rich
)

pip show requests >nul 2>&1
if errorlevel 1 (
    echo [i] 正在安装 requests...
    pip install requests
)

pip show paramiko >nul 2>&1
if errorlevel 1 (
    echo [i] 正在安装 paramiko...
    pip install paramiko
)

echo.
echo ════════════════════════════════════════════════
echo.
echo [*] 启动自动化测试...
echo.

python "🤖完全自动测试.py"

echo.
echo ════════════════════════════════════════════════
echo.
pause

