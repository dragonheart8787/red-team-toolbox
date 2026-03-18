#!/bin/bash
export LANG=zh_TW.UTF-8
export LC_ALL=zh_TW.UTF-8

# 顏色定義
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

clear
echo -e "${CYAN}╔══════════════════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║                本地LLM安全整合框架啟動器 v1.0                 ║${NC}"
echo -e "${CYAN}║              Safe Local LLM Framework Launcher               ║${NC}"
echo -e "${CYAN}║                                                              ║${NC}"
echo -e "${CYAN}║  ⚠️  重要聲明:                                                ║${NC}"
echo -e "${CYAN}║  • 僅供教育目的使用                                          ║${NC}"
echo -e "${CYAN}║  • 需要驗證模型授權                                          ║${NC}"
echo -e "${CYAN}║  • 遵守所有相關法律法規                                      ║${NC}"
echo -e "${CYAN}║  • 使用者需對自己的行為負責                                  ║${NC}"
echo -e "${CYAN}╚══════════════════════════════════════════════════════════════╝${NC}"
echo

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

echo -e "${YELLOW}正在檢查依賴項...${NC}"
if ! python3 -c "import torch" &> /dev/null; then
    echo -e "${YELLOW}⚠️ 警告: 缺少PyTorch，正在安裝...${NC}"
    pip3 install torch torchvision torchaudio
fi
if ! python3 -c "import transformers" &> /dev/null; then
    echo -e "${YELLOW}⚠️ 警告: 缺少Transformers，正在安裝...${NC}"
    pip3 install transformers accelerate bitsandbytes sentencepiece
fi
echo -e "${GREEN}✅ 依賴項檢查完成${NC}"
echo

echo -e "${YELLOW}正在檢查框架文件...${NC}"
if [ ! -f "safe_local_llm_framework.py" ]; then
    echo -e "${RED}❌ 錯誤: 找不到safe_local_llm_framework.py文件${NC}"
    exit 1
fi
echo -e "${GREEN}✅ 框架文件檢查完成${NC}"
echo

echo -e "${RED}⚠️  重要安全警告 ⚠️${NC}"
echo -e "${RED}此工具僅供授權的學習和研究使用。使用者需對自己的行為負責，${NC}"
echo -e "${RED}並遵守當地的網路安全法規。請勿用於非法活動。${NC}"
echo

read -p "是否繼續? (y/N): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo -e "${YELLOW}⚠️ 已取消操作${NC}"
    exit 0
fi

echo -e "${GREEN}🚀 啟動本地LLM安全整合框架...${NC}"
echo

python3 safe_local_llm_framework.py

echo
echo -e "${GREEN}👋 感謝使用本地LLM安全整合框架!${NC}"
echo -e "${YELLOW}按任意鍵退出...${NC}"
read -n 1 -s 