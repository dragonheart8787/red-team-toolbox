#!/bin/bash

# 設置終端編碼
export LANG=zh_TW.UTF-8
export LC_ALL=zh_TW.UTF-8

# 顏色定義
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# 清屏
clear

echo -e "${CYAN}╔══════════════════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║                AI駭客系統啟動器 v1.0                          ║${NC}"
echo -e "${CYAN}║              AI Hacker System Launcher                      ║${NC}"
echo -e "${CYAN}║                                                              ║${NC}"
echo -e "${CYAN}║  三大AI駭客系統:                                              ║${NC}"
echo -e "${CYAN}║  • WormGPT - 自動化漏洞利用與攻擊鏈構建                      ║${NC}"
echo -e "${CYAN}║  • FraudGPT - 欺詐攻擊與社會工程學                          ║${NC}"
echo -e "${CYAN}║  • DarkGPT - 暗網攻擊與匿名技術                              ║${NC}"
echo -e "${CYAN}╚══════════════════════════════════════════════════════════════╝${NC}"
echo

# 檢查Python環境
echo -e "${YELLOW}正在檢查Python環境...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ 錯誤: 未找到Python3，請先安裝Python 3.8+${NC}"
    echo -e "${YELLOW}Ubuntu/Debian: sudo apt install python3 python3-pip${NC}"
    echo -e "${YELLOW}CentOS/RHEL: sudo yum install python3 python3-pip${NC}"
    echo -e "${YELLOW}macOS: brew install python3${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Python環境檢查通過${NC}"
echo

# 檢查依賴項
echo -e "${YELLOW}正在檢查依賴項...${NC}"
if ! python3 -c "import requests" &> /dev/null; then
    echo -e "${YELLOW}⚠️ 警告: 缺少requests模組，正在安裝...${NC}"
    pip3 install requests rich colorama beautifulsoup4
fi

if ! python3 -c "import rich" &> /dev/null; then
    echo -e "${YELLOW}⚠️ 警告: 缺少rich模組，正在安裝...${NC}"
    pip3 install rich
fi

echo -e "${GREEN}✅ 依賴項檢查完成${NC}"
echo

# 檢查AI駭客系統文件
echo -e "${YELLOW}正在檢查AI駭客系統文件...${NC}"
if [ ! -f "ai_hacker_launcher.py" ]; then
    echo -e "${RED}❌ 錯誤: 找不到ai_hacker_launcher.py文件${NC}"
    exit 1
fi

if [ ! -f "wormgpt_ai_hacker.py" ]; then
    echo -e "${RED}❌ 錯誤: 找不到wormgpt_ai_hacker.py文件${NC}"
    exit 1
fi

if [ ! -f "fraudgpt_ai_hacker.py" ]; then
    echo -e "${RED}❌ 錯誤: 找不到fraudgpt_ai_hacker.py文件${NC}"
    exit 1
fi

if [ ! -f "darkgpt_ai_hacker.py" ]; then
    echo -e "${RED}❌ 錯誤: 找不到darkgpt_ai_hacker.py文件${NC}"
    exit 1
fi

echo -e "${GREEN}✅ AI駭客系統文件檢查完成${NC}"
echo

# 顯示安全警告
echo -e "${RED}⚠️  重要安全警告 ⚠️${NC}"
echo -e "${RED}此工具僅供授權的滲透測試使用。使用者需對自己的行為負責，${NC}"
echo -e "${RED}並遵守當地的網路安全法規。請勿用於非法活動。${NC}"
echo

# 確認繼續
read -p "是否繼續? (y/N): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo -e "${YELLOW}⚠️ 已取消操作${NC}"
    exit 0
fi

echo -e "${GREEN}🚀 啟動AI駭客系統整合啟動器...${NC}"
echo

# 啟動AI駭客系統
python3 ai_hacker_launcher.py

echo
echo -e "${GREEN}👋 感謝使用AI駭客系統!${NC}"
echo -e "${YELLOW}按任意鍵退出...${NC}"
read -n 1 -s 