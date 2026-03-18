@echo off
chcp 65001 >nul
title 完整進階攻擊平台 - 依賴安裝

echo.
echo ========================================
echo   完整進階攻擊平台 v1.0
echo   依賴庫安裝腳本
echo ========================================
echo.

echo 正在安裝核心依賴庫...
echo.

echo 📦 安裝 rich (終端美化)
pip install rich

echo 📦 安裝 paramiko (SSH攻擊)
pip install paramiko

echo 📦 安裝 requests (HTTP攻擊)
pip install requests

echo 📦 安裝 psutil (系統監控)
pip install psutil

echo 📦 安裝 pyautogui (自動化攻擊)
pip install pyautogui

echo 📦 安裝 pyserial (串口攻擊)
pip install pyserial

echo 📦 安裝 pyaudio (聲波攻擊)
pip install pyaudio

echo 📦 安裝 numpy (數值計算)
pip install numpy

echo 📦 安裝 opencv-python (光學攻擊)
pip install opencv-python

echo 📦 安裝 beautifulsoup4 (網頁解析)
pip install beautifulsoup4

echo 📦 安裝 lxml (XML解析)
pip install lxml

echo 📦 安裝 dnspython (DNS攻擊)
pip install dnspython

echo 📦 安裝 python-whois (WHOIS查詢)
pip install python-whois

echo 📦 安裝 cryptography (加密攻擊)
pip install cryptography

echo 📦 安裝 pycryptodome (高級加密)
pip install pycryptodome

echo 📦 安裝 scapy (網路攻擊)
pip install scapy

echo 📦 安裝 nmap-python (端口掃描)
pip install python-nmap

echo.
echo ========================================
echo   依賴庫安裝完成！
echo ========================================
echo.

echo ✅ 所有依賴庫已安裝完成
echo 🚀 現在可以運行完整進階攻擊平台了
echo.

pause
