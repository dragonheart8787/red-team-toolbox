#!/bin/bash

# 情報蒐集與基礎設施分析系統啟動腳本

echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║              情報蒐集與基礎設施分析系統                      ║"
echo "║      Intelligence Gathering and Infrastructure Analysis      ║"
echo "║                                                              ║"
echo "║  功能：OSINT情報蒐集、VPN節點分析、基礎設施映射            ║"
echo "║  目標：合法且道德的情報分析與基礎設施映射                  ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# 檢查Python環境
echo "正在檢查Python環境..."
if ! command -v python3 &> /dev/null; then
    echo "錯誤：未找到Python3環境，請先安裝Python 3.7+"
    exit 1
fi

# 檢查pip
if ! command -v pip3 &> /dev/null; then
    echo "錯誤：未找到pip3，請先安裝pip"
    exit 1
fi

# 檢查依賴包
echo "正在檢查依賴包..."
python3 -c "import aiohttp, dns.resolver, whois" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "正在安裝依賴包..."
    pip3 install aiohttp dnspython python-whois
    if [ $? -ne 0 ]; then
        echo "錯誤：依賴包安裝失敗"
        exit 1
    fi
fi

echo ""
echo "系統準備就緒，正在啟動..."
echo ""

# 運行情報蒐集系統
python3 intelligence_gathering_system.py

echo ""
echo "分析完成！" 