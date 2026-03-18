@echo off
chcp 65001 >nul
cd /d "%~dp0"

title SickOs/CRTO 滲透框架 - 完整功能測試

cls
echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║                                                            ║
echo ║      SickOs / CRTO 滲透測試框架 - 完整功能測試             ║
echo ║      Full Feature Test ^& Report Generation                ║
echo ║                                                            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.
echo  正在執行全部功能測試...
echo  測試項目: 模組導入、SickOs 掃描、Kali、CRTO CLI、報告生成等
echo.
echo  使用 --quick 可略過耗時的報告生成步驟
echo ────────────────────────────────────────────────────────────
echo.

python test_all_features.py --quick
set EXIT_CODE=%ERRORLEVEL%

echo.
if %EXIT_CODE%==0 (
    echo  [完成] 測試已執行完畢，報告已生成於「功能測試報告」資料夾
    echo.
    echo  是否開啟報告資料夾？
    choice /c YN /m "  按 Y 開啟，N 離開"
    if errorlevel 2 goto end
    if errorlevel 1 (
        if exist "功能測試報告" (
            explorer "功能測試報告"
        )
    )
) else (
    echo  [警告] 測試執行時發生錯誤，請檢查上方輸出
)

:end
echo.
pause
