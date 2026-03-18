@echo off
chcp 65001 >nul
cd /d "%~dp0"
title SickOs / CRTO 滲透測試框架 - 一鍵使用全部功能
python all_in_one_menu.py
pause
