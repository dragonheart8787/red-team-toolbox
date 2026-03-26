@echo off
chcp 65001 >nul
echo ========================================
echo 🚀 專業紅隊技術平台 - 完整外部工具安裝
echo ========================================
echo.

:: 檢查管理員權限
net session >nul 2>&1
if %errorLevel% == 0 (
    echo ✅ 已獲得管理員權限
) else (
    echo ❌ 需要管理員權限來安裝某些工具
    echo 請右鍵點擊此腳本，選擇"以管理員身份運行"
    pause
    exit /b 1
)

echo.
echo 🔧 開始安裝外部工具...
echo.

:: 1. 安裝 Chocolatey (Windows 包管理器)
echo 📦 安裝 Chocolatey 包管理器...
if not exist "C:\ProgramData\chocolatey\bin\choco.exe" (
    echo 正在下載並安裝 Chocolatey...
    powershell -Command "Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))"
    if %errorLevel% == 0 (
        echo ✅ Chocolatey 安裝成功
    ) else (
        echo ❌ Chocolatey 安裝失敗
    )
) else (
    echo ✅ Chocolatey 已存在
)

:: 刷新環境變量
call refreshenv

:: 2. 安裝 Nmap
echo.
echo 🔍 安裝 Nmap 網路掃描工具...
choco install nmap -y
if %errorLevel% == 0 (
    echo ✅ Nmap 安裝成功
) else (
    echo ❌ Nmap 安裝失敗
)

:: 3. 安裝 Wireshark
echo.
echo 📡 安裝 Wireshark 網路分析工具...
choco install wireshark -y
if %errorLevel% == 0 (
    echo ✅ Wireshark 安裝成功
) else (
    echo ❌ Wireshark 安裝失敗
)

:: 4. 安裝 Metasploit Framework
echo.
echo 💣 安裝 Metasploit Framework...
choco install metasploit -y
if %errorLevel% == 0 (
    echo ✅ Metasploit Framework 安裝成功
) else (
    echo ❌ Metasploit Framework 安裝失敗
)

:: 5. 安裝 SQLMap
echo.
echo 🗄️ 安裝 SQLMap SQL注入工具...
choco install sqlmap -y
if %errorLevel% == 0 (
    echo ✅ SQLMap 安裝成功
) else (
    echo ❌ SQLMap 安裝失敗
)

:: 6. 安裝 Hydra
echo.
echo 🔐 安裝 Hydra 密碼破解工具...
choco install hydra -y
if %errorLevel% == 0 (
    echo ✅ Hydra 安裝成功
) else (
    echo ❌ Hydra 安裝失敗
)

:: 7. 安裝 John the Ripper
echo.
echo 🔓 安裝 John the Ripper 密碼破解工具...
choco install johntheripper -y
if %errorLevel% == 0 (
    echo ✅ John the Ripper 安裝成功
) else (
    echo ❌ John the Ripper 安裝失敗
)

:: 8. 安裝 Hashcat
echo.
echo ⚡ 安裝 Hashcat GPU密碼破解工具...
choco install hashcat -y
if %errorLevel% == 0 (
    echo ✅ Hashcat 安裝成功
) else (
    echo ❌ Hashcat 安裝失敗
)

:: 9. 安裝 Dirb
echo.
echo 📁 安裝 Dirb 目錄掃描工具...
choco install dirb -y
if %errorLevel% == 0 (
    echo ✅ Dirb 安裝成功
) else (
    echo ❌ Dirb 安裝失敗
)

:: 10. 安裝 Nikto
echo.
echo 🌐 安裝 Nikto Web漏洞掃描工具...
choco install nikto -y
if %errorLevel% == 0 (
    echo ✅ Nikto 安裝成功
) else (
    echo ❌ Nikto 安裝失敗
)

:: 11. 安裝 Gobuster
echo.
echo 🚀 安裝 Gobuster 目錄爆破工具...
choco install gobuster -y
if %errorLevel% == 0 (
    echo ✅ Gobuster 安裝成功
) else (
    echo ❌ Gobuster 安裝失敗
)

:: 12. 安裝 FFUF
echo.
echo 🔍 安裝 FFUF 模糊測試工具...
choco install ffuf -y
if %errorLevel% == 0 (
    echo ✅ FFUF 安裝成功
) else (
    echo ❌ FFUF 安裝失敗
)

:: 13. 安裝 Masscan
echo.
echo ⚡ 安裝 Masscan 快速端口掃描工具...
choco install masscan -y
if %errorLevel% == 0 (
    echo ✅ Masscan 安裝成功
) else (
    echo ❌ Masscan 安裝失敗
)

:: 14. 安裝 Netcat
echo.
echo 🔌 安裝 Netcat 網路工具...
choco install netcat -y
if %errorLevel% == 0 (
    echo ✅ Netcat 安裝成功
) else (
    echo ❌ Netcat 安裝失敗
)

:: 15. 安裝 PowerShell Empire
echo.
echo 👑 安裝 PowerShell Empire...
choco install powershell-empire -y
if %errorLevel% == 0 (
    echo ✅ PowerShell Empire 安裝成功
) else (
    echo ❌ PowerShell Empire 安裝失敗
)

:: 16. 安裝 Cobalt Strike (如果可用)
echo.
echo 💎 嘗試安裝 Cobalt Strike (需要授權)...
echo 注意：Cobalt Strike 需要商業授權，此處僅為演示
echo 如需使用，請聯繫官方獲取授權

:: 17. 安裝 Burp Suite Community
echo.
echo 🕷️ 安裝 Burp Suite Community...
choco install burp-suite-community -y
if %errorLevel% == 0 (
    echo ✅ Burp Suite Community 安裝成功
) else (
    echo ❌ Burp Suite Community 安裝失敗
)

:: 18. 安裝 OWASP ZAP
echo.
echo 🛡️ 安裝 OWASP ZAP 安全測試工具...
choco install owasp-zap -y
if %errorLevel% == 0 (
    echo ✅ OWASP ZAP 安裝成功
) else (
    echo ❌ OWASP ZAP 安裝失敗
)

:: 19. 安裝 Git
echo.
echo 📚 安裝 Git 版本控制工具...
choco install git -y
if %errorLevel% == 0 (
    echo ✅ Git 安裝成功
) else (
    echo ❌ Git 安裝失敗
)

:: 20. 安裝 Visual Studio Code
echo.
echo 💻 安裝 Visual Studio Code...
choco install vscode -y
if %errorLevel% == 0 (
    echo ✅ Visual Studio Code 安裝成功
) else (
    echo ❌ Visual Studio Code 安裝失敗
)

:: 21. 安裝 Python 開發工具
echo.
echo 🐍 安裝 Python 開發工具...
choco install python -y
choco install pip -y
if %errorLevel% == 0 (
    echo ✅ Python 開發工具安裝成功
) else (
    echo ❌ Python 開發工具安裝失敗
)

:: 22. 安裝 Node.js
echo.
echo 📦 安裝 Node.js...
choco install nodejs -y
if %errorLevel% == 0 (
    echo ✅ Node.js 安裝成功
) else (
    echo ❌ Node.js 安裝失敗
)

:: 23. 安裝 Docker
echo.
echo 🐳 安裝 Docker...
choco install docker-desktop -y
if %errorLevel% == 0 (
    echo ✅ Docker 安裝成功
) else (
    echo ❌ Docker 安裝失敗
)

:: 24. 安裝 VirtualBox
echo.
echo 🖥️ 安裝 VirtualBox 虛擬機...
choco install virtualbox -y
if %errorLevel% == 0 (
    echo ✅ VirtualBox 安裝成功
) else (
    echo ❌ VirtualBox 安裝失敗
)

:: 25. 安裝 Kali Linux Tools
echo.
echo 🔧 安裝 Kali Linux 工具集...
choco install kali-linux-tools -y
if %errorLevel% == 0 (
    echo ✅ Kali Linux 工具集安裝成功
) else (
    echo ❌ Kali Linux 工具集安裝失敗
)

:: 26. 安裝 Windows Subsystem for Linux (WSL)
echo.
echo 🐧 安裝 Windows Subsystem for Linux...
choco install wsl -y
if %errorLevel% == 0 (
    echo ✅ WSL 安裝成功
) else (
    echo ❌ WSL 安裝失敗
)

:: 27. 安裝 Windows Terminal
echo.
echo 🖥️ 安裝 Windows Terminal...
choco install microsoft-windows-terminal -y
if %errorLevel% == 0 (
    echo ✅ Windows Terminal 安裝成功
) else (
    echo ❌ Windows Terminal 安裝失敗
)

:: 28. 安裝 7-Zip
echo.
echo 📦 安裝 7-Zip 壓縮工具...
choco install 7zip -y
if %errorLevel% == 0 (
    echo ✅ 7-Zip 安裝成功
) else (
    echo ❌ 7-Zip 安裝失敗
)

:: 29. 安裝 WinRAR
echo.
echo 📦 安裝 WinRAR 壓縮工具...
choco install winrar -y
if %errorLevel% == 0 (
    echo ✅ WinRAR 安裝成功
) else (
    echo ❌ WinRAR 安裝失敗
)

:: 30. 安裝 Notepad++
echo.
echo 📝 安裝 Notepad++ 文本編輯器...
choco install notepadplusplus -y
if %errorLevel% == 0 (
    echo ✅ Notepad++ 安裝成功
) else (
    echo ❌ Notepad++ 安裝失敗
)

:: 刷新環境變量
call refreshenv

echo.
echo ========================================
echo 🎉 外部工具安裝完成！
echo ========================================
echo.
echo 📋 已安裝的工具：
echo ✅ Nmap - 網路掃描
echo ✅ Wireshark - 網路分析
echo ✅ Metasploit Framework - 漏洞利用
echo ✅ SQLMap - SQL注入
echo ✅ Hydra - 密碼破解
echo ✅ John the Ripper - 密碼破解
echo ✅ Hashcat - GPU密碼破解
echo ✅ Dirb - 目錄掃描
echo ✅ Nikto - Web漏洞掃描
echo ✅ Gobuster - 目錄爆破
echo ✅ FFUF - 模糊測試
echo ✅ Masscan - 快速端口掃描
echo ✅ Netcat - 網路工具
echo ✅ PowerShell Empire - 後滲透
echo ✅ Burp Suite Community - Web安全測試
echo ✅ OWASP ZAP - 安全測試
echo ✅ Git - 版本控制
echo ✅ Visual Studio Code - 代碼編輯器
echo ✅ Python - 編程語言
echo ✅ Node.js - JavaScript運行時
echo ✅ Docker - 容器化
echo ✅ VirtualBox - 虛擬機
echo ✅ Kali Linux Tools - 滲透測試工具
echo ✅ WSL - Linux子系統
echo ✅ Windows Terminal - 終端
echo ✅ 7-Zip - 壓縮工具
echo ✅ WinRAR - 壓縮工具
echo ✅ Notepad++ - 文本編輯器
echo.
echo 🔧 下一步：
echo 1. 運行 'python -m pip install -r requirements.txt' 安裝Python依賴
echo 2. 運行 'python 專業紅隊技術平台啟動器.py' 啟動平台
echo 3. 確保所有工具都在PATH環境變量中
echo.
echo ⚠️  重要提醒：
echo - 所有工具僅供授權滲透測試使用
echo - 請遵守當地法律法規
echo - 建議在隔離環境中測試
echo.
pause

:: =============================
:: 追加安裝：網路與服務枚舉工具
:: =============================
echo.
echo 📦 安裝進階網路與服務枚舉工具...
choco install amass -y
choco install subfinder -y
choco install nuclei -y
choco install httpx -y
choco install naabu -y
choco install massdns -y
choco install feroxbuster -y
choco install kiterunner -y
if %errorLevel% == 0 (
    echo ✅ 進階枚舉工具安裝完成
) else (
    echo ❌ 進階枚舉工具安裝部分失敗，稍後可重試
)

:: =============================
:: 追加安裝：AD/內網與橫向工具
:: =============================
echo.
echo 🧭 安裝 AD/內網與橫向工具...
choco install bloodhound -y
choco install crackmapexec -y
choco install impacket -y
choco install evil-winrm -y
choco install responder -y
choco install mitm6 -y
if %errorLevel% == 0 (
    echo ✅ AD/內網工具安裝完成
) else (
    echo ❌ AD/內網工具安裝部分失敗，稍後可重試
)

:: Kerbrute、Certipy 常以手動/二進位發佈，透過 pip/下載補充
:: Kerbrute: 提供二進位；Certipy: Python 套件

:: =============================
:: 追加安裝：隧道與轉發
:: =============================
echo.
echo 🌉 安裝隧道與轉發工具...
choco install chisel -y
choco install frp -y
choco install socat -y
if %errorLevel% == 0 (
    echo ✅ 隧道與轉發工具安裝完成
) else (
    echo ❌ 隧道與轉發工具安裝部分失敗，稍後可重試
)

:: =============================
:: 追加安裝：雲端與容器
:: =============================
echo.
echo ☁️ 安裝雲端 CLI 與容器掃描工具...
choco install awscli -y
choco install azure-cli -y
choco install gcloudsdk -y
choco install kubernetes-cli -y
choco install k9s -y
choco install trivy -y
choco install grype -y
choco install dive -y
if %errorLevel% == 0 (
    echo ✅ 雲端與容器工具安裝完成
) else (
    echo ❌ 雲端與容器工具安裝部分失敗，稍後可重試
)

:: kube-hunter、kube-bench、kubeshark 以 pip/二進位補足

:: =============================
:: 追加安裝：程式碼安全與祕密偵測
:: =============================
echo.
echo 🔐 安裝程式碼安全工具...
choco install semgrep -y
choco install gitleaks -y
if %errorLevel% == 0 (
    echo ✅ 程式碼安全工具安裝完成
) else (
    echo ❌ 程式碼安全工具安裝部分失敗，稍後可重試
)

:: =============================
:: 追加安裝：字典/字典集
:: =============================
echo.
echo 📚 安裝字典/字典集...
choco install seclists -y
if %errorLevel% == 0 (
    echo ✅ SecLists 安裝完成
) else (
    echo ❌ SecLists 安裝失敗，稍後可重試
)

:: =============================
:: 追加安裝：防禦/取證/YARA/Sysmon
:: =============================
echo.
echo 🛡️ 安裝防禦與取證相關工具...
choco install sysmon -y
choco install yara -y
if %errorLevel% == 0 (
    echo ✅ 防禦/取證工具安裝完成
) else (
    echo ❌ 防禦/取證工具安裝部分失敗，稍後可重試
)

:: =============================
:: Python pip 及 pipx 額外工具補充
:: =============================
echo.
echo 🐍 安裝 pip 進階工具與安全模組...
python -m pip install --upgrade pip pipx
pipx ensurepath

:: pip 套件：雲端審計與K8s、憑證、祕密檢索、AI等
echo.
echo 📦 透過 pip/pipx 安裝額外工具與模組...
python -m pip install \
    certipy-ad \
    shodan \
    awscli-local \
    scout-suite \
    prowler \
    pacu \
    kube-hunter \
    kube-bench \
    kubeshark \
    trufflehog \
    hashid \
    pyopenssl \
    dnspython \
    python-whois \
    pefile capstone \
    semgrep \
    sigma-cli \
    pandas numpy tqdm rich \
    scikit-learn xgboost lightgbm pyod \
    spacy nltk \
    sentence-transformers faiss-cpu \
    reportlab weasyprint
if %errorLevel% == 0 (
    echo ✅ pip 套件安裝完成
) else (
    echo ❌ 部分 pip 套件安裝失敗，稍後可重試
)

:: 下載 Kerbrute（提示手動）：
echo.
echo 📥 Kerbrute 需要從官方釋出頁下載二進位：https://github.com/ropnop/kerbrute/releases

:: =============================
:: Android/行動測試常用 (可選)
:: =============================
echo.
echo 📱 可選：安裝 Android 平台工具（ADB）...
choco install adb -y
if %errorLevel% == 0 (
    echo ✅ ADB 安裝完成
) else (
    echo ❌ ADB 安裝失敗（可略過或稍後重試）
)

:: =============================
:: 收尾
:: =============================
echo.
echo ✅ 進階工具擴充步驟已執行完成（如有失敗項可重跑）
