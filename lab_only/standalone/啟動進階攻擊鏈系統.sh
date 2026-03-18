#!/bin/bash

# 進階攻擊鏈系統啟動器
# Advanced Attack Chain System Launcher

echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                 🎯 進階攻擊鏈系統啟動器 🎯                    ║"
echo "║              Advanced Attack Chain System Launcher           ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

echo "⚠️  重要警告: 此工具僅供授權測試使用！"
echo ""

# 檢查Python環境
echo "🔍 檢查Python環境..."
if ! command -v python3 &> /dev/null; then
    echo "❌ 錯誤: 未找到Python3環境"
    echo "請先安裝Python 3.7或更高版本"
    exit 1
fi

# 檢查依賴項
echo "🔍 檢查依賴項..."
python3 -c "import rich, colorama, requests, dns, whois, cryptography" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  缺少依賴項，正在安裝..."
    pip3 install rich colorama requests dnspython python-whois cryptography
    if [ $? -ne 0 ]; then
        echo "❌ 依賴項安裝失敗"
        exit 1
    fi
fi

# 檢查主程式檔案
echo "🔍 檢查主程式檔案..."
if [ ! -f "advanced_attack_chain_system.py" ]; then
    echo "❌ 錯誤: 找不到主程式檔案 advanced_attack_chain_system.py"
    exit 1
fi

echo "✅ 環境檢查完成"
echo ""

# 顯示安全警告
echo "⚠️  安全警告:"
echo "• 此工具僅供授權滲透測試使用"
echo "• 嚴禁用於非法活動"
echo "• 必須在合法環境中運行"
echo "• 使用者需承擔所有責任"
echo ""

read -p "確認已了解上述警告並同意在授權環境中使用？(y/N): " confirm
if [[ ! $confirm =~ ^[Yy]$ ]]; then
    echo "⚠️  已取消啟動"
    exit 0
fi

echo ""
echo "🚀 啟動進階攻擊鏈系統..."
echo ""

# 啟動主程式
python3 advanced_attack_chain_system.py

echo ""
echo "⚠️  程式已結束" 