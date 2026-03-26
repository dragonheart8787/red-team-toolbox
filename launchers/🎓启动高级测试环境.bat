@echo off
chcp 65001 >nul
title 高级测试环境安装器

echo.
echo ╔════════════════════════════════════════════════╗
echo ║                                                ║
echo ║       🎓 高级测试环境安装器                    ║
echo ║       Advanced Testing Environment             ║
echo ║                                                ║
echo ║       HTB级别 │ 官方认证 │ 本地执行            ║
echo ║                                                ║
echo ╚════════════════════════════════════════════════╝
echo.
echo [信息] 正在启动高级环境安装器...
echo.

python 高级测试环境安装器.py

echo.
echo [信息] 安装器已结束
pause

