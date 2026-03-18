@echo off
chcp 65001 >nul
echo ========================================
echo 🤖 本地 AI 模型環境安裝（Windows）
echo ========================================

:: 檢查管理員權限
net session >nul 2>&1
if %errorLevel% == 0 (
    echo ✅ 已獲得管理員權限
) else (
    echo ❌ 需要管理員權限（用於 winget/choco 安裝）
    echo 請右鍵此腳本，選擇「以管理員身份運行」
    pause
    exit /b 1
)

echo.
echo 🧰 檢查 winget 是否可用...
where winget >nul 2>&1
if %errorLevel% NEQ 0 (
    echo ❌ 未找到 winget，請更新至最新 Windows 或安裝App Installer
    echo 下載：Microsoft Store -> App Installer
    pause
    exit /b 1
) else (
    echo ✅ winget 可用
)

echo.
echo 📦 安裝 Ollama（本地LLM推理）...
winget install -e --id Ollama.Ollama --accept-source-agreements --accept-package-agreements
if %errorLevel% == 0 (
    echo ✅ Ollama 安裝完成
) else (
    echo ❌ Ollama 安裝可能失敗，稍後可重試
)

echo.
echo 🚀 啟動 Ollama 服務（若尚未啟動）...
sc query Ollama >nul 2>&1
if %errorLevel% == 0 (
    net start Ollama >nul 2>&1
) else (
    echo ⚠️ 找不到 Ollama 服務，將嘗試直接拉取模型
)

echo.
echo ⬇️ 下載常用本地模型（Llama3、Mistral、Qwen 量化）...
:: 若未啟動，ollama.exe 會自啟背景服務
ollama pull llama3:8b
ollama pull mistral:7b
ollama pull qwen2:7b
if %errorLevel% == 0 (
    echo ✅ 模型下載指令已執行（首次需較長時間，請耐心等待）
) else (
    echo ❌ 模型下載指令執行失敗，請稍後用命令重試（例如：ollama pull llama3:8b）
)

echo.
echo 🐍 安裝 Python AI/Embedding 與檢索套件...
python -m pip install --upgrade pip
python -m pip install sentence-transformers faiss-cpu chromadb langchain transformers accelerate bitsandbytes --upgrade
if %errorLevel% == 0 (
    echo ✅ Python AI 套件安裝完成
) else (
    echo ❌ Python AI 套件安裝部分失敗，稍後可重試
)

echo.
echo 🧪 簡易驗證：顯示 Ollama 版本
ollama --version
if %errorLevel% == 0 (
    echo ✅ Ollama 可用
) else (
    echo ❌ 無法執行 ollama，請重新登入或重啟系統後重試
)

echo.
echo ========================================
echo 🎉 本地 AI 模型環境安裝流程完成
echo - 模型下載可能仍在進行中，請稍候
echo - 驗證模型：ollama run llama3 "Hello"
echo ========================================

echo.
pause
