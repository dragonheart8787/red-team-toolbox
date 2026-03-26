@echo off
chcp 65001 >nul
title 一键测试系统

echo.
echo ╔════════════════════════════════════════════════╗
echo ║                                                ║
echo ║         🚀 一键测试系统                        ║
echo ║         One-Click Testing System               ║
echo ║                                                ║
echo ╚════════════════════════════════════════════════╝
echo.
echo [信息] 正在启动一键测试...
echo [信息] 将自动完成：
echo        ✅ 检查 Docker
echo        ✅ 下载测试环境
echo        ✅ 启动测试
echo.
echo ════════════════════════════════════════════════
echo.

python 一键测试.py

echo.
echo ════════════════════════════════════════════════
echo.
echo [信息] 测试系统已结束
pause

