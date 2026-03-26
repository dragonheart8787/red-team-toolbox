@echo off
chcp 65001 >nul
echo 🚀 快速安裝AI滲透測試系統依賴
echo ========================================
echo.

echo 📦 安裝核心依賴...
pip install requests psutil colorama rich dnspython python-whois cryptography

echo.
echo ✅ 安裝完成！
echo 🚀 現在可以運行系統了
pause
