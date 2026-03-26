@echo off
chcp 65001 >nul
cls
echo.
echo ================================================================
echo.
echo        SickOs 1.2 学术报告生成器
echo        Academic Report Generator
echo.
echo ================================================================
echo.
echo 这个工具会生成一份完整的学术级技术报告，包含:
echo.
echo   ✓ 系统架构设计
echo   ✓ 功能模块介绍
echo   ✓ 完整测试结果
echo   ✓ 程序代码分析
echo   ✓ 性能评估数据
echo   ✓ 源代码清单
echo.
echo 输出格式: Microsoft Word (.docx)
echo.
echo ================================================================
echo.

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] Python 未安装
    echo.
    pause
    exit /b 1
)

REM 检查python-docx
echo [1/2] 检查依赖...
pip show python-docx >nul 2>&1
if errorlevel 1 (
    echo.
    echo [提示] 正在安装 python-docx...
    pip install python-docx
    if errorlevel 1 (
        echo.
        echo [错误] 安装失败
        pause
        exit /b 1
    )
)

echo       ✓ 依赖已就绪
echo.

REM 生成报告
echo [2/2] 生成报告...
echo.
python generate_report.py

echo.
echo ================================================================
echo.

if errorlevel 1 (
    echo [错误] 报告生成失败
    echo.
    pause
    exit /b 1
)

echo.
echo 报告已生成！
echo.
echo 查找文件名类似:
echo   SickOs_测试框架技术报告_YYYYMMDD_HHMMSS.docx
echo.
echo 使用 Microsoft Word 打开此文档。
echo.

choice /c YN /m "是否打开报告文件夹"
if errorlevel 2 goto end
if errorlevel 1 start .

:end
pause

