@echo off
chcp 65001 >nul
color 0A
title 立即开始测试

echo.
echo ========================================
echo    🚀 立即开始测试
echo    自动启动并攻击测试环境
echo ========================================
echo.

cd /d "%~dp0"
python "🚀立即开始测试.py"

if errorlevel 1 (
    echo.
    echo [!] 执行出错
    pause
)

