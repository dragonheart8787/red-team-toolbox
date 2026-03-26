#!/bin/bash

# 設定顏色
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# 顯示橫幅
echo -e "${CYAN}"
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║              🎯 自動目標發現系統 v1.0 🎯                    ║"
echo "║                                                              ║"
echo "║  自動發現內網IP和VPN目標，整合滲透測試目標識別               ║"
echo "║                                                              ║"
echo -e "║  ${RED}⚠️  僅供授權滲透測試使用！${CYAN}                        ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo -e "${NC}"

# 檢查Python是否安裝
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo -e "${RED}❌ 錯誤: 未找到Python，請先安裝Python 3.7+${NC}"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

echo -e "${GREEN}✅ Python環境檢查通過${NC}"
echo

echo -e "${YELLOW}🔍 檢查依賴項...${NC}"

# 檢查並安裝必要的依賴項
check_and_install() {
    local package=$1
    local import_name=${2:-$1}
    
    if ! $PYTHON_CMD -c "import $import_name" 2>/dev/null; then
        echo -e "${YELLOW}📦 安裝 $package...${NC}"
        pip3 install $package || pip install $package
    fi
}

# 安裝依賴項
check_and_install "rich"
check_and_install "colorama"
check_and_install "requests"
check_and_install "dnspython" "dns.resolver"
check_and_install "python-whois" "whois"

echo
echo -e "${GREEN}✅ 依賴項檢查完成${NC}"
echo

echo -e "${RED}⚠️  重要安全警告 ⚠️${NC}"
echo -e "${RED}本工具僅供授權的滲透測試使用！${NC}"
echo -e "${RED}請確保您有合法的授權才能使用此工具！${NC}"
echo -e "${RED}違法使用將承擔法律責任！${NC}"
echo

read -p "您確認有合法授權使用此工具嗎？(y/N): " confirm

if [[ ! $confirm =~ ^[Yy]$ ]]; then
    echo -e "${YELLOW}⚠️  已取消啟動${NC}"
    exit 0
fi

echo
echo -e "${GREEN}🚀 啟動自動目標發現系統...${NC}"
echo

# 啟動自動目標發現系統
$PYTHON_CMD automatic_target_discovery.py

echo
echo -e "${GREEN}✅ 自動目標發現系統執行完成${NC}"

