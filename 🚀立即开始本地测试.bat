@echo off
chcp 65001 >nul
title 立即開始本地測試

echo.
echo ╔════════════════════════════════════════════════╗
echo ║                                                ║
echo ║           🚀 立即開始本地測試                  ║
echo ║                                                ║
echo ╚════════════════════════════════════════════════╝
echo.
echo [信息] 正在啟動 CRTO 紅隊助手...
echo [信息] 啟動後請選擇選項: 15
echo.
echo ════════════════════════════════════════════════
echo.

python crto_red_team_assistant.py

echo.
echo [信息] 程式已結束
pause

