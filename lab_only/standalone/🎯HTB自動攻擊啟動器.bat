@echo off
chcp 65001 >nul
color 0A
title HTB 自動攻擊系統

echo.
echo ========================================
echo    🎯 HTB 自動攻擊系統啟動器
echo    HackTheBox 完整攻擊鏈自動化
echo ========================================
echo.
echo [*] 正在啟動 CRTO 紅隊助手...
echo.

python crto_red_team_assistant.py

if errorlevel 1 (
    echo.
    echo [!] 啟動失敗，請檢查 Python 環境
    pause
)

