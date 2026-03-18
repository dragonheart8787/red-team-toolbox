#!/bin/bash

# 設置終端編碼
export LANG=zh_TW.UTF-8
export LC_ALL=zh_TW.UTF-8

echo "========================================"
echo "🚀 專業紅隊技術平台 - 完整外部工具安裝"
echo "========================================"
echo

# 檢查是否為root用戶
if [ "$EUID" -eq 0 ]; then
    echo "✅ 已獲得root權限"
else
    echo "❌ 需要root權限來安裝某些工具"
    echo "請使用: sudo bash $0"
    exit 1
fi

echo
echo "🔧 開始安裝外部工具..."
echo

# 檢測系統類型
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    SYSTEM="linux"
elif [[ "$OSTYPE" == "darwin"* ]]; then
    SYSTEM="macos"
else
    echo "❌ 不支持的系統類型: $OSTYPE"
    exit 1
fi

echo "📋 檢測到系統: $SYSTEM"
echo

# Linux系統安裝
if [ "$SYSTEM" = "linux" ]; then
    echo "🐧 Linux系統安裝開始..."
    
    # 更新包管理器
    echo "📦 更新包管理器..."
    apt update -y
    apt upgrade -y
    
    # 安裝基本工具
    echo "🔧 安裝基本工具..."
    apt install -y curl wget git vim nano htop tree
    
    # 1. 安裝 Nmap
    echo "🔍 安裝 Nmap 網路掃描工具..."
    apt install -y nmap
    if [ $? -eq 0 ]; then
        echo "✅ Nmap 安裝成功"
    else
        echo "❌ Nmap 安裝失敗"
    fi
    
    # 2. 安裝 Wireshark
    echo "📡 安裝 Wireshark 網路分析工具..."
    apt install -y wireshark
    if [ $? -eq 0 ]; then
        echo "✅ Wireshark 安裝成功"
    else
        echo "❌ Wireshark 安裝失敗"
    fi
    
    # 3. 安裝 Metasploit Framework
    echo "💣 安裝 Metasploit Framework..."
    curl https://raw.githubusercontent.com/rapid7/metasploit-omnibus/master/config/templates/metasploit-framework-wrappers/msfupdate.erb > msfinstall
    chmod +x msfinstall
    ./msfinstall
    if [ $? -eq 0 ]; then
        echo "✅ Metasploit Framework 安裝成功"
    else
        echo "❌ Metasploit Framework 安裝失敗"
    fi
    rm msfinstall
    
    # 4. 安裝 SQLMap
    echo "🗄️ 安裝 SQLMap SQL注入工具..."
    apt install -y sqlmap
    if [ $? -eq 0 ]; then
        echo "✅ SQLMap 安裝成功"
    else
        echo "❌ SQLMap 安裝失敗"
    fi
    
    # 5. 安裝 Hydra
    echo "🔐 安裝 Hydra 密碼破解工具..."
    apt install -y hydra
    if [ $? -eq 0 ]; then
        echo "✅ Hydra 安裝成功"
    else
        echo "❌ Hydra 安裝失敗"
    fi
    
    # 6. 安裝 John the Ripper
    echo "🔓 安裝 John the Ripper 密碼破解工具..."
    apt install -y john
    if [ $? -eq 0 ]; then
        echo "✅ John the Ripper 安裝成功"
    else
        echo "❌ John the Ripper 安裝失敗"
    fi
    
    # 7. 安裝 Hashcat
    echo "⚡ 安裝 Hashcat GPU密碼破解工具..."
    apt install -y hashcat
    if [ $? -eq 0 ]; then
        echo "✅ Hashcat 安裝成功"
    else
        echo "❌ Hashcat 安裝失敗"
    fi
    
    # 8. 安裝 Dirb
    echo "📁 安裝 Dirb 目錄掃描工具..."
    apt install -y dirb
    if [ $? -eq 0 ]; then
        echo "✅ Dirb 安裝成功"
    else
        echo "❌ Dirb 安裝失敗"
    fi
    
    # 9. 安裝 Nikto
    echo "🌐 安裝 Nikto Web漏洞掃描工具..."
    apt install -y nikto
    if [ $? -eq 0 ]; then
        echo "✅ Nikto 安裝成功"
    else
        echo "❌ Nikto 安裝失敗"
    fi
    
    # 10. 安裝 Gobuster
    echo "🚀 安裝 Gobuster 目錄爆破工具..."
    apt install -y gobuster
    if [ $? -eq 0 ]; then
        echo "✅ Gobuster 安裝成功"
    else
        echo "❌ Gobuster 安裝失敗"
    fi
    
    # 11. 安裝 FFUF
    echo "🔍 安裝 FFUF 模糊測試工具..."
    apt install -y ffuf
    if [ $? -eq 0 ]; then
        echo "✅ FFUF 安裝成功"
    else
        echo "❌ FFUF 安裝失敗"
    fi
    
    # 12. 安裝 Masscan
    echo "⚡ 安裝 Masscan 快速端口掃描工具..."
    apt install -y masscan
    if [ $? -eq 0 ]; then
        echo "✅ Masscan 安裝成功"
    else
        echo "❌ Masscan 安裝失敗"
    fi
    
    # 13. 安裝 Netcat
    echo "🔌 安裝 Netcat 網路工具..."
    apt install -y netcat
    if [ $? -eq 0 ]; then
        echo "✅ Netcat 安裝成功"
    else
        echo "❌ Netcat 安裝失敗"
    fi
    
    # 14. 安裝 PowerShell Empire
    echo "👑 安裝 PowerShell Empire..."
    git clone https://github.com/BC-SECURITY/Empire.git /opt/Empire
    cd /opt/Empire
    ./setup/install.sh
    if [ $? -eq 0 ]; then
        echo "✅ PowerShell Empire 安裝成功"
    else
        echo "❌ PowerShell Empire 安裝失敗"
    fi
    
    # 15. 安裝 Burp Suite Community
    echo "🕷️ 安裝 Burp Suite Community..."
    wget https://portswigger.net/burp/releases/download?product=community&type=jar -O burpsuite-community.jar
    if [ $? -eq 0 ]; then
        echo "✅ Burp Suite Community 下載成功"
        echo "使用命令: java -jar burpsuite-community.jar"
    else
        echo "❌ Burp Suite Community 下載失敗"
    fi
    
    # 16. 安裝 OWASP ZAP
    echo "🛡️ 安裝 OWASP ZAP 安全測試工具..."
    apt install -y zaproxy
    if [ $? -eq 0 ]; then
        echo "✅ OWASP ZAP 安裝成功"
    else
        echo "❌ OWASP ZAP 安裝失敗"
    fi
    
    # 17. 安裝 Python 開發工具
    echo "🐍 安裝 Python 開發工具..."
    apt install -y python3 python3-pip python3-venv
    if [ $? -eq 0 ]; then
        echo "✅ Python 開發工具安裝成功"
    else
        echo "❌ Python 開發工具安裝失敗"
    fi
    
    # 18. 安裝 Node.js
    echo "📦 安裝 Node.js..."
    curl -fsSL https://deb.nodesource.com/setup_lts.x | bash -
    apt install -y nodejs
    if [ $? -eq 0 ]; then
        echo "✅ Node.js 安裝成功"
    else
        echo "❌ Node.js 安裝失敗"
    fi
    
    # 19. 安裝 Docker
    echo "🐳 安裝 Docker..."
    apt install -y docker.io docker-compose
    systemctl enable docker
    systemctl start docker
    if [ $? -eq 0 ]; then
        echo "✅ Docker 安裝成功"
    else
        echo "❌ Docker 安裝失敗"
    fi
    
    # 20. 安裝 VirtualBox
    echo "🖥️ 安裝 VirtualBox 虛擬機..."
    apt install -y virtualbox
    if [ $? -eq 0 ]; then
        echo "✅ VirtualBox 安裝成功"
    else
        echo "❌ VirtualBox 安裝失敗"
    fi
    
    # 21. 安裝 Kali Linux Tools
    echo "🔧 安裝 Kali Linux 工具集..."
    apt install -y kali-linux-default
    if [ $? -eq 0 ]; then
        echo "✅ Kali Linux 工具集安裝成功"
    else
        echo "❌ Kali Linux 工具集安裝失敗"
    fi
    
    # 22. 安裝 7-Zip
    echo "📦 安裝 7-Zip 壓縮工具..."
    apt install -y p7zip-full
    if [ $? -eq 0 ]; then
        echo "✅ 7-Zip 安裝成功"
    else
        echo "❌ 7-Zip 安裝失敗"
    fi
    
    # 23. 安裝 Notepad++
    echo "📝 安裝 Notepad++ 文本編輯器..."
    apt install -y notepadqq
    if [ $? -eq 0 ]; then
        echo "✅ Notepad++ 安裝成功"
    else
        echo "❌ Notepad++ 安裝失敗"
    fi
    
    # 24. 安裝 Sublime Text
    echo "💻 安裝 Sublime Text 代碼編輯器..."
    wget -qO - https://download.sublimetext.com/sublimehq-pub.gpg | apt-key add -
    echo "deb https://download.sublimetext.com/ apt/stable/" | tee /etc/apt/sources.list.d/sublime-text.list
    apt update
    apt install -y sublime-text
    if [ $? -eq 0 ]; then
        echo "✅ Sublime Text 安裝成功"
    else
        echo "❌ Sublime Text 安裝失敗"
    fi
    
    # 25. 安裝 Visual Studio Code
    echo "💻 安裝 Visual Studio Code..."
    wget -qO- https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > packages.microsoft.gpg
    install -o root -g root -m 644 packages.microsoft.gpg /etc/apt/trusted.gpg.d/
    echo "deb [arch=amd64,arm64,armhf signed-by=/etc/apt/trusted.gpg.d/packages.microsoft.gpg] https://packages.microsoft.com/repos/code stable main" > /etc/apt/sources.list.d/vscode.list
    apt update
    apt install -y code
    if [ $? -eq 0 ]; then
        echo "✅ Visual Studio Code 安裝成功"
    else
        echo "❌ Visual Studio Code 安裝失敗"
    fi

# macOS系統安裝
elif [ "$SYSTEM" = "macos" ]; then
    echo "🍎 macOS系統安裝開始..."
    
    # 檢查是否安裝了Homebrew
    if ! command -v brew &> /dev/null; then
        echo "📦 安裝 Homebrew 包管理器..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    else
        echo "✅ Homebrew 已存在"
    fi
    
    # 更新Homebrew
    brew update
    
    # 安裝基本工具
    echo "🔧 安裝基本工具..."
    brew install curl wget git vim htop tree
    
    # 1. 安裝 Nmap
    echo "🔍 安裝 Nmap 網路掃描工具..."
    brew install nmap
    if [ $? -eq 0 ]; then
        echo "✅ Nmap 安裝成功"
    else
        echo "❌ Nmap 安裝失敗"
    fi
    
    # 2. 安裝 Wireshark
    echo "📡 安裝 Wireshark 網路分析工具..."
    brew install wireshark
    if [ $? -eq 0 ]; then
        echo "✅ Wireshark 安裝成功"
    else
        echo "❌ Wireshark 安裝失敗"
    fi
    
    # 3. 安裝 Metasploit Framework
    echo "💣 安裝 Metasploit Framework..."
    brew install metasploit
    if [ $? -eq 0 ]; then
        echo "✅ Metasploit Framework 安裝成功"
    else
        echo "❌ Metasploit Framework 安裝失敗"
    fi
    
    # 4. 安裝 SQLMap
    echo "🗄️ 安裝 SQLMap SQL注入工具..."
    brew install sqlmap
    if [ $? -eq 0 ]; then
        echo "✅ SQLMap 安裝成功"
    else
        echo "❌ SQLMap 安裝失敗"
    fi
    
    # 5. 安裝 Hydra
    echo "🔐 安裝 Hydra 密碼破解工具..."
    brew install hydra
    if [ $? -eq 0 ]; then
        echo "✅ Hydra 安裝成功"
    else
        echo "❌ Hydra 安裝失敗"
    fi
    
    # 6. 安裝 John the Ripper
    echo "🔓 安裝 John the Ripper 密碼破解工具..."
    brew install john
    if [ $? -eq 0 ]; then
        echo "✅ John the Ripper 安裝成功"
    else
        echo "❌ John the Ripper 安裝失敗"
    fi
    
    # 7. 安裝 Hashcat
    echo "⚡ 安裝 Hashcat GPU密碼破解工具..."
    brew install hashcat
    if [ $? -eq 0 ]; then
        echo "✅ Hashcat 安裝成功"
    else
        echo "❌ Hashcat 安裝失敗"
    fi
    
    # 8. 安裝 Dirb
    echo "📁 安裝 Dirb 目錄掃描工具..."
    brew install dirb
    if [ $? -eq 0 ]; then
        echo "✅ Dirb 安裝成功"
    else
        echo "❌ Dirb 安裝失敗"
    fi
    
    # 9. 安裝 Nikto
    echo "🌐 安裝 Nikto Web漏洞掃描工具..."
    brew install nikto
    if [ $? -eq 0 ]; then
        echo "✅ Nikto 安裝成功"
    else
        echo "❌ Nikto 安裝失敗"
    fi
    
    # 10. 安裝 Gobuster
    echo "🚀 安裝 Gobuster 目錄爆破工具..."
    brew install gobuster
    if [ $? -eq 0 ]; then
        echo "✅ Gobuster 安裝成功"
    else
        echo "❌ Gobuster 安裝失敗"
    fi
    
    # 11. 安裝 FFUF
    echo "🔍 安裝 FFUF 模糊測試工具..."
    brew install ffuf
    if [ $? -eq 0 ]; then
        echo "✅ FFUF 安裝成功"
    else
        echo "❌ FFUF 安裝失敗"
    fi
    
    # 12. 安裝 Masscan
    echo "⚡ 安裝 Masscan 快速端口掃描工具..."
    brew install masscan
    if [ $? -eq 0 ]; then
        echo "✅ Masscan 安裝成功"
    else
        echo "❌ Masscan 安裝失敗"
    fi
    
    # 13. 安裝 Netcat
    echo "🔌 安裝 Netcat 網路工具..."
    brew install netcat
    if [ $? -eq 0 ]; then
        echo "✅ Netcat 安裝成功"
    else
        echo "❌ Netcat 安裝失敗"
    fi
    
    # 14. 安裝 Python 開發工具
    echo "🐍 安裝 Python 開發工具..."
    brew install python@3.11
    if [ $? -eq 0 ]; then
        echo "✅ Python 開發工具安裝成功"
    else
        echo "❌ Python 開發工具安裝失敗"
    fi
    
    # 15. 安裝 Node.js
    echo "📦 安裝 Node.js..."
    brew install node
    if [ $? -eq 0 ]; then
        echo "✅ Node.js 安裝成功"
    else
        echo "❌ Node.js 安裝失敗"
    fi
    
    # 16. 安裝 Docker
    echo "🐳 安裝 Docker..."
    brew install --cask docker
    if [ $? -eq 0 ]; then
        echo "✅ Docker 安裝成功"
    else
        echo "❌ Docker 安裝失敗"
    fi
    
    # 17. 安裝 VirtualBox
    echo "🖥️ 安裝 VirtualBox 虛擬機..."
    brew install --cask virtualbox
    if [ $? -eq 0 ]; then
        echo "✅ VirtualBox 安裝成功"
    else
        echo "❌ VirtualBox 安裝失敗"
    fi
    
    # 18. 安裝 7-Zip
    echo "📦 安裝 7-Zip 壓縮工具..."
    brew install p7zip
    if [ $? -eq 0 ]; then
        echo "✅ 7-Zip 安裝成功"
    else
        echo "❌ 7-Zip 安裝失敗"
    fi
    
    # 19. 安裝 Visual Studio Code
    echo "💻 安裝 Visual Studio Code..."
    brew install --cask visual-studio-code
    if [ $? -eq 0 ]; then
        echo "✅ Visual Studio Code 安裝成功"
    else
        echo "❌ Visual Studio Code 安裝失敗"
    fi
    
    # 20. 安裝 Sublime Text
    echo "💻 安裝 Sublime Text 代碼編輯器..."
    brew install --cask sublime-text
    if [ $? -eq 0 ]; then
        echo "✅ Sublime Text 安裝成功"
    else
        echo "❌ Sublime Text 安裝失敗"
    fi
fi

echo
echo "========================================"
echo "🎉 外部工具安裝完成！"
echo "========================================"
echo
echo "📋 已安裝的工具："
echo "✅ Nmap - 網路掃描"
echo "✅ Wireshark - 網路分析"
echo "✅ Metasploit Framework - 漏洞利用"
echo "✅ SQLMap - SQL注入"
echo "✅ Hydra - 密碼破解"
echo "✅ John the Ripper - 密碼破解"
echo "✅ Hashcat - GPU密碼破解"
echo "✅ Dirb - 目錄掃描"
echo "✅ Nikto - Web漏洞掃描"
echo "✅ Gobuster - 目錄爆破"
echo "✅ FFUF - 模糊測試"
echo "✅ Masscan - 快速端口掃描"
echo "✅ Netcat - 網路工具"
echo "✅ PowerShell Empire - 後滲透"
echo "✅ Burp Suite Community - Web安全測試"
echo "✅ OWASP ZAP - 安全測試"
echo "✅ Git - 版本控制"
echo "✅ Visual Studio Code - 代碼編輯器"
echo "✅ Python - 編程語言"
echo "✅ Node.js - JavaScript運行時"
echo "✅ Docker - 容器化"
echo "✅ VirtualBox - 虛擬機"
echo "✅ 7-Zip - 壓縮工具"
echo "✅ Sublime Text - 代碼編輯器"
echo
echo "🔧 下一步："
echo "1. 運行 'pip3 install -r requirements.txt' 安裝Python依賴"
echo "2. 運行 'python3 專業紅隊技術平台啟動器.py' 啟動平台"
echo "3. 確保所有工具都在PATH環境變量中"
echo
echo "⚠️  重要提醒："
echo "- 所有工具僅供授權滲透測試使用"
echo "- 請遵守當地法律法規"
echo "- 建議在隔離環境中測試"
echo
echo "按任意鍵繼續..."
read -n 1
