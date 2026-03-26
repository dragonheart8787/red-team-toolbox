@echo off
chcp 65001 >nul
title 本地LLM安全整合框架啟動器
echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                本地LLM安全整合框架啟動器 v1.0                 ║
echo ║              Safe Local LLM Framework Launcher               ║
echo ║                                                              ║
echo ║  ⚠️  重要聲明:                                                ║
echo ║  • 僅供教育目的使用                                          ║
echo ║  • 需要驗證模型授權                                          ║
echo ║  • 遵守所有相關法律法規                                      ║
echo ║  • 使用者需對自己的行為負責                                  ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.
echo 正在檢查Python環境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 錯誤: 未找到Python，請先安裝Python 3.8+
    echo 下載地址: https://www.python.org/downloads/
    pause
    exit /b 1
)
echo ✅ Python環境檢查通過
echo.
echo 正在檢查依賴項...
pip show torch >nul 2>&1
if errorlevel 1 (
    echo ⚠️ 警告: 缺少PyTorch，正在安裝...
    pip install torch torchvision torchaudio
)
pip show transformers >nul 2>&1
if errorlevel 1 (
    echo ⚠️ 警告: 缺少Transformers，正在安裝...
    pip install transformers accelerate bitsandbytes sentencepiece
)
echo ✅ 依賴項檢查完成
echo.
echo 正在檢查框架文件...
if not exist "safe_local_llm_framework.py" (
    echo ❌ 錯誤: 找不到safe_local_llm_framework.py文件
    echo 請確保文件存在於當前目錄
    pause
    exit /b 1
)
echo ✅ 框架文件檢查完成
echo.
echo ⚠️  重要安全警告 ⚠️
echo 此工具僅供授權的學習和研究使用。使用者需對自己的行為負責，
echo 並遵守當地的網路安全法規。請勿用於非法活動。
echo.
set /p confirm="是否繼續? (y/N): "
if /i not "%confirm%"=="y" (
    echo ⚠️ 已取消操作
    pause
    exit /b 0
)
echo.
echo 🚀 啟動本地LLM安全整合框架...
echo.
python safe_local_llm_framework.py
echo.
echo 按任意鍵退出...
pause >nul 