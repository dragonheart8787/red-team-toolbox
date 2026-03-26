@echo off
chcp 65001 >nul
echo ========================================
echo 🚀 專業紅隊技術平台 - 一鍵完整安裝
echo ========================================
echo.

:: 檢查管理員權限
net session >nul 2>&1
if %errorLevel% == 0 (
    echo ✅ 已獲得管理員權限
) else (
    echo ❌ 需要管理員權限來安裝某些工具
    echo 請右鍵點擊此腳本，選擇"以管理員身份運行"
    pause
    exit /b 1
)

echo.
echo 🔧 開始一鍵安裝流程...
echo.

:: 步驟1: 安裝外部工具
echo 📦 步驟1: 安裝外部工具...
echo 正在執行完整外部工具安裝腳本...
call "完整外部工具安裝腳本.bat"
if %errorLevel% == 0 (
    echo ✅ 外部工具安裝完成
) else (
    echo ❌ 外部工具安裝失敗
    pause
    exit /b 1
)

echo.
echo 🔄 等待5秒後繼續...
timeout /t 5 /nobreak >nul

:: 步驟2: 安裝Python依賴
echo 🐍 步驟2: 安裝Python依賴...
echo 正在安裝Python依賴包...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if %errorLevel% == 0 (
    echo ✅ Python依賴安裝完成
) else (
    echo ❌ Python依賴安裝失敗
    echo 嘗試使用pip3...
    pip3 install -r requirements.txt
    if %errorLevel% == 0 (
        echo ✅ Python依賴安裝完成
    ) else (
        echo ❌ Python依賴安裝失敗
        pause
        exit /b 1
    )
)

echo.
echo 🔄 等待3秒後繼續...
timeout /t 3 /nobreak >nul

:: 步驟2.5: 安裝本地AI模型環境
echo 🤖 步驟2.5: 安裝本地AI模型環境（Ollama + 模型 + Python AI套件）...
call "本地AI模型安裝.bat"
if %errorLevel% == 0 (
    echo ✅ 本地AI模型安裝流程完成
) else (
    echo ❌ 本地AI模型安裝流程出現錯誤（可稍後重試）
)

:: 在最終驗證前，追加AI工具檢查
echo 檢查Ollama...
ollama --version >nul 2>&1
if %errorLevel% == 0 (
    echo ✅ Ollama 可用
) else (
    echo ❌ Ollama 不可用（可能需要重啟或重登）
)

:: 步驟3: 驗證工具安裝
echo 🔍 步驟3: 驗證工具安裝...
echo 正在驗證所有工具的安裝狀態...
python 工具安裝驗證腳本.py
if %errorLevel% == 0 (
    echo ✅ 工具驗證完成
) else (
    echo ❌ 工具驗證失敗
    pause
    exit /b 1
)

echo.
echo 🔄 等待3秒後繼續...
timeout /t 3 /nobreak >nul

:: 步驟4: 創建快捷方式
echo 🔗 步驟4: 創建快捷方式...
echo 正在創建桌面快捷方式...

:: 創建啟動腳本
echo @echo off > "%USERPROFILE%\Desktop\啟動專業紅隊平台.bat"
echo chcp 65001 ^>nul >> "%USERPROFILE%\Desktop\啟動專業紅隊平台.bat"
echo cd /d "%~dp0" >> "%USERPROFILE%\Desktop\啟動專業紅隊平台.bat"
echo python 專業紅隊技術平台啟動器.py >> "%USERPROFILE%\Desktop\啟動專業紅隊平台.bat"
echo pause >> "%USERPROFILE%\Desktop\啟動專業紅隊平台.bat"

:: 創建驗證腳本
echo @echo off > "%USERPROFILE%\Desktop\驗證工具安裝.bat"
echo chcp 65001 ^>nul >> "%USERPROFILE%\Desktop\驗證工具安裝.bat"
echo cd /d "%~dp0" >> "%USERPROFILE%\Desktop\驗證工具安裝.bat"
echo python 工具安裝驗證腳本.py >> "%USERPROFILE%\Desktop\驗證工具安裝.bat"
echo pause >> "%USERPROFILE%\Desktop\驗證工具安裝.bat"

if %errorLevel% == 0 (
    echo ✅ 快捷方式創建完成
) else (
    echo ❌ 快捷方式創建失敗
)

echo.
echo 🔄 等待2秒後繼續...
timeout /t 2 /nobreak >nul

:: 步驟5: 系統優化
echo ⚙️ 步驟5: 系統優化...
echo 正在進行系統優化設置...

:: 設置環境變量
setx PATH "%PATH%;C:\Program Files\Nmap;C:\Program Files\Wireshark" /M
if %errorLevel% == 0 (
    echo ✅ 環境變量設置完成
) else (
    echo ❌ 環境變量設置失敗
)

:: 創建工作目錄
if not exist "%USERPROFILE%\Documents\RedTeam" (
    mkdir "%USERPROFILE%\Documents\RedTeam"
    echo ✅ 工作目錄創建完成
) else (
    echo ✅ 工作目錄已存在
)

echo.
echo 🔄 等待2秒後繼續...
timeout /t 2 /nobreak >nul

:: 步驟6: 最終驗證
echo 🎯 步驟6: 最終驗證...
echo 正在進行最終系統驗證...

:: 檢查關鍵工具
echo 檢查Nmap...
nmap --version >nul 2>&1
if %errorLevel% == 0 (
    echo ✅ Nmap 可用
) else (
    echo ❌ Nmap 不可用
)

echo 檢查Python...
python --version >nul 2>&1
if %errorLevel% == 0 (
    echo ✅ Python 可用
) else (
    echo ❌ Python 不可用
)

echo 檢查主程序...
if exist "專業紅隊技術平台啟動器.py" (
    echo ✅ 主程序文件存在
) else (
    echo ❌ 主程序文件不存在
)

echo.
echo ========================================
echo 🎉 一鍵安裝完成！
echo ========================================
echo.
echo 📋 安裝總結：
echo ✅ 外部工具安裝完成
echo ✅ Python依賴安裝完成
echo ✅ 工具驗證完成
echo ✅ 快捷方式創建完成
echo ✅ 系統優化完成
echo ✅ 最終驗證完成
echo.
echo 🔧 可用的啟動方式：
echo 1. 桌面快捷方式: "啟動專業紅隊平台.bat"
echo 2. 直接運行: python 專業紅隊技術平台啟動器.py
echo 3. 驗證工具: python 工具安裝驗證腳本.py
echo.
echo 📁 工作目錄: %USERPROFILE%\Documents\RedTeam
echo.
echo ⚠️  重要提醒：
echo - 所有工具僅供授權滲透測試使用
echo - 請遵守當地法律法規
echo - 建議在隔離環境中測試
echo - 首次使用前請閱讀使用指南
echo.
echo 🚀 現在可以啟動平台了！
echo.
pause

