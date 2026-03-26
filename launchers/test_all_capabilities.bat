@echo off
chcp 65001 > nul
setlocal

:: =============================================
:: CRTO AI Assistant - 全功能自動化測試腳本
:: =============================================
echo.
echo [INFO] 開始執行全功能自動化測試...
echo.

set PYTHON_CMD=python
set SCRIPT_PATH=crto_ai_assistant.py
set ARTIFACTS_DIR=artifacts
set SCRIPTS_DIR=scripts
set TEST_POC_NAME=test_poc_auto
set TEST_TARGET_HTTP=http://127.0.0.1
set TEST_TARGET_BIN=./test_bin
set TEST_DOMAIN=test.local

:: 清理舊的 artifacts
if exist %ARTIFACTS_DIR% (
    echo [SETUP] 正在清理舊的 %ARTIFACTS_DIR% ...
    rmdir /s /q %ARTIFACTS_DIR%
)
mkdir %ARTIFACTS_DIR%

:: 清理舊的 exploit registry
if exist exploits\registry.json (
    echo [SETUP] 正在清理舊的 exploit registry ...
    del exploits\registry.json
)

:: =============================================
:: 1. 測試 `show` 和 `schema`
:: =============================================
echo.
echo [TEST 1/7] 測試 'show' 和 'schema' 指令...
%PYTHON_CMD% %SCRIPT_PATH% show enum > nul || (echo [FAIL] show enum 失敗 & exit /b 1)
%PYTHON_CMD% %SCRIPT_PATH% schema enum > nul || (echo [FAIL] schema enum 失敗 & exit /b 1)
echo [OK] 'show' 和 'schema' 指令測試通過。

:: =============================================
:: 2. 測試 `export`
:: =============================================
echo.
echo [TEST 2/7] 測試 'export' 指令...
%PYTHON_CMD% %SCRIPT_PATH% export opsec --filename test_opsec_export.md || (echo [FAIL] export opsec 失敗 & exit /b 1)
if not exist "%ARTIFACTS_DIR%\test_opsec_export.md" (
    echo [FAIL] 找不到匯出的檔案 test_opsec_export.md
    exit /b 1
)
echo [OK] 'export' 指令測試通過。

:: =============================================
:: 3. 測試 `template`
:: =============================================
echo.
echo [TEST 3/7] 測試 'template' 指令...
%PYTHON_CMD% %SCRIPT_PATH% template web --target %TEST_TARGET_HTTP% || (echo [FAIL] template web 失敗 & exit /b 1)
%PYTHON_CMD% %SCRIPT_PATH% template pwn --target %TEST_TARGET_BIN% || (echo [FAIL] template pwn 失敗 & exit /b 1)
%PYTHON_CMD% %SCRIPT_PATH% template crto --domain %TEST_DOMAIN% || (echo [FAIL] template crto 失敗 & exit /b 1)
echo [OK] 'template' 指令測試通過。

:: =============================================
:: 4. 測試 `exec`
:: =============================================
echo.
echo [TEST 4/7] 測試 'exec' 指令...
%PYTHON_CMD% %SCRIPT_PATH% exec --cmd "echo test_exec_dry_run" --allow "echo" --dry-run || (echo [FAIL] exec dry-run 失敗 & exit /b 1)
%PYTHON_CMD% %SCRIPT_PATH% exec --cmd "echo test_exec_run" --allow "echo" --confirm || (echo [FAIL] exec run 失敗 & exit /b 1)
echo [OK] 'exec' 指令測試通過。

:: =============================================
:: 5. 測試 `exploit`
:: =============================================
echo.
echo [TEST 5/7] 測試 'exploit' 管理流程...
%PYTHON_CMD% %SCRIPT_PATH% exploit register %TEST_POC_NAME% %SCRIPTS_DIR%/exploit_scaffold.py --desc "自動化測試PoC" || (echo [FAIL] exploit register 失敗 & exit /b 1)
%PYTHON_CMD% %SCRIPT_PATH% exploit list || (echo [FAIL] exploit list 失敗 & exit /b 1)
%PYTHON_CMD% %SCRIPT_PATH% exploit run %TEST_POC_NAME% -- --target %TEST_TARGET_HTTP% --note "auto_test" || (echo [FAIL] exploit run 失敗 & exit /b 1)
echo [OK] 'exploit' 管理流程測試通過。

:: =============================================
:: 6. 測試 `plan` (標準模式)
:: =============================================
echo.
echo [TEST 6/7] 測試 'plan' 指令 (標準模式)...
%PYTHON_CMD% %SCRIPT_PATH% plan web --target %TEST_TARGET_HTTP% || (echo [FAIL] plan web 失敗 & exit /b 1)
%PYTHON_CMD% %SCRIPT_PATH% plan pwn --target %TEST_TARGET_BIN% || (echo [FAIL] plan pwn 失敗 & exit /b 1)
echo [OK] 'plan' (標準模式) 測試通過。

:: =============================================
:: 7. 測試 `plan` (AI 輔助模式)
:: =============================================
echo.
echo [TEST 7/7] 測試 'plan' 指令 (AI 輔助模式)...
%PYTHON_CMD% %SCRIPT_PATH% plan web --target %TEST_TARGET_HTTP% --vuln_type SQLi --with-llm || (echo [FAIL] plan web --with-llm 失敗 & exit /b 1)
%PYTHON_CMD% %SCRIPT_PATH% plan pwn --target %TEST_TARGET_BIN% --vuln_type "Stack Buffer Overflow" --with-llm || (echo [FAIL] plan pwn --with-llm 失敗 & exit /b 1)
echo [OK] 'plan' (AI 輔助模式) 測試通過。


echo.
echo [SUCCESS] 所有功能測試已成功完成！
echo.

endlocal
