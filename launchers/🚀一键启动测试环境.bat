@echo off
chcp 65001 >nul
color 0A
title 合法测试环境管理器

echo.
echo ========================================
echo    🎓 合法测试环境管理器
echo    专业 • 知名 • 免费 • 合法
echo ========================================
echo.
echo [*] 正在启动测试环境管理器...
echo.

python 🎓合法测试环境管理器.py

if errorlevel 1 (
    echo.
    echo [!] 启动失败，请检查 Python 环境
    pause
)

