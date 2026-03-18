#!/bin/bash

# 專業紅隊技術平台啟動器
# 版本: 2.0

# 設置終端編碼
export LANG=zh_TW.UTF-8
export LC_ALL=zh_TW.UTF-8

# 顏色定義
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}"
echo "╔══════════════════════════════════════════════════════════════════════════════╗"
echo "║                    🏛️ 專業紅隊技術平台 - 啟動器                          ║"
echo "║                                                                              ║"
echo "║  版本: 2.0 | 作者: AI滲透司令部 | 功能: 專業紅隊技術整合平台                ║"
echo "╚══════════════════════════════════════════════════════════════════════════════╝"
echo -e "${NC}"

echo -e "${YELLOW}🔧 檢查系統環境...${NC}"

# 檢查Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python3未安裝${NC}"
    echo "請先安裝Python 3.7+"
    exit 1
fi

echo -e "${GREEN}✅ Python環境檢查完成${NC}"

echo -e "${YELLOW}📦 檢查依賴項...${NC}"

# 檢查pip
if ! command -v pip3 &> /dev/null; then
    echo -e "${RED}❌ pip3未安裝${NC}"
    echo "請先安裝pip3"
    exit 1
fi

# 檢查rich依賴
if ! python3 -c "import rich" &> /dev/null; then
    echo -e "${YELLOW}⚠️  檢測到缺少依賴項，正在安裝...${NC}"
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ 依賴項安裝失敗${NC}"
        exit 1
    fi
fi

echo -e "${GREEN}✅ 依賴項檢查完成${NC}"

echo -e "${YELLOW}🚀 啟動專業紅隊技術平台...${NC}"
echo ""

# 啟動主程序
python3 "專業紅隊技術平台啟動器.py"

echo ""
echo -e "${GREEN}👋 程式已結束${NC}"
