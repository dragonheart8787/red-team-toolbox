@echo off
chcp 65001 >nul
title 進階攻擊鏈系統啟動器

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                 🎯 進階攻擊鏈系統啟動器 🎯                    ║
echo ║              Advanced Attack Chain System Launcher           ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

echo [bold red]⚠️  重要警告: 此工具僅供授權測試使用！[/bold red]
echo.

REM 檢查Python環境
echo [yellow]🔍 檢查Python環境...[/yellow]
python --version >nul 2>&1
if errorlevel 1 (
    echo [red]❌ 錯誤: 未找到Python環境[/red]
    echo 請先安裝Python 3.7或更高版本
    pause
    exit /b 1
)

REM 檢查依賴項
echo [yellow]🔍 檢查依賴項...[/yellow]
python -c "import rich, colorama, requests, dns, whois, cryptography" >nul 2>&1
if errorlevel 1 (
    echo [yellow]⚠️  缺少依賴項，正在安裝...[/yellow]
    pip install rich colorama requests dnspython python-whois cryptography
    if errorlevel 1 (
        echo [red]❌ 依賴項安裝失敗[/red]
        pause
        exit /b 1
    )
)

REM 檢查主程式檔案
echo [yellow]🔍 檢查主程式檔案...[/yellow]
if not exist "advanced_attack_chain_system.py" (
    echo [red]❌ 錯誤: 找不到主程式檔案 advanced_attack_chain_system.py[/red]
    pause
    exit /b 1
)

echo [green]✅ 環境檢查完成[/green]
echo.

REM 顯示安全警告
echo [bold red]⚠️  安全警告:[/bold red]
echo • 此工具僅供授權滲透測試使用
echo • 嚴禁用於非法活動
echo • 必須在合法環境中運行
echo • 使用者需承擔所有責任
echo.

set /p confirm="確認已了解上述警告並同意在授權環境中使用？(y/N): "
if /i not "%confirm%"=="y" (
    echo [yellow]⚠️  已取消啟動[/yellow]
    pause
    exit /b 0
)

echo.
echo [bold green]🚀 啟動進階攻擊鏈系統...[/bold green]
echo.

REM 啟動主程式
python advanced_attack_chain_system.py

echo.
echo [yellow]⚠️  程式已結束[/yellow]
pause 