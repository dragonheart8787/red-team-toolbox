#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主控制台
整合所有滲透測試工具
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
import subprocess
import sys
import os

class MainConsole:
    def __init__(self):
        self.console = Console()
        
    def print_banner(self):
        """顯示主橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                滲透測試工具套件 v5.0                          ║
║              Penetration Testing Toolkit                    ║
║                                                              ║
║  功能包含:                                                    ║
║  • 網路偵察與掃描                                            ║
║  • 漏洞掃描與利用                                            ║
║  • 後滲透測試                                                ║
║  • 資料外洩模擬                                              ║
║  • 橫向移動技術                                              ║
║  • 進階監控與追蹤                                            ║
║  • 進階滲透測試                                              ║
║  • AI 驅動攻擊引擎                                           ║
║  • 密碼學分析                                                ║
║  • 完整滲透測試套件                                          ║
╚══════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold red"))
        
    def show_menu(self):
        """顯示主選單"""
        menu = """
[bold cyan]請選擇工具:[/bold cyan]

[bold]基本工具:[/bold]
1.  網路偵察 (Network Reconnaissance)
2.  進階掃描器 (Advanced Scanner)
3.  增強掃描器 (Enhanced Scanner)
4.  簡單端口掃描器 (Simple Port Scanner)

[bold]進階工具:[/bold]
5.  進階滲透測試套件 (Advanced Pentest Suite)
6.  進階監控工具 (Advanced Monitor)
7.  威脅分析器 (Threat Analyzer)
8.  惡意軟體模擬器 (Malware Simulator)

[bold]專業工具:[/bold]
9.  綜合滲透測試 (Comprehensive Pentest)
10. 後台資料提取器 (Backend Data Extractor)
11. 國家檢測器 (Country Detector)
12. 資料外洩模擬 (Data Exfiltration)
13. 橫向移動工具 (Lateral Movement)
14. 後滲透測試 (Post Exploitation)
15. 利用框架 (Exploitation Framework)
16. OSINT偵察 (OSINT Reconnaissance)

[bold]進階工具:[/bold]
17. 進階滲透測試 (Advanced Pentest)
18. 網路追蹤器 (Network Tracker)

[bold]專業工具:[/bold]
19. 完整滲透測試套件 (Full Pentest Suite)
20. AI 攻擊引擎 (AI Attack Engine)
21. 密碼學分析工具 (Crypto Analyzer)

[bold]新增工具:[/bold]
22. 網站滲透與後台入侵工具 (Web Pentest Tools)
23. 動態及手動掃描工具 (Dynamic Manual Scanner)
24. 程式監控工具 (Program Monitor)

[bold]綜合滲透工具:[/bold]
25. 綜合滲透測試套件 (Comprehensive Penetration Suite)
26. Web Shell與後台控制 (Web Shell Backdoor Controller)
27. 進階程式監控 (Advanced Process Monitor)
28. 高級攻擊鏈滲透測試 (Advanced Attack Chain)

[bold]AI與量子工具:[/bold]
29. AI增強滲透測試 (AI Enhanced Pentest)
30. 量子密碼破解工具 (Quantum Crypto Breaker)
31. 社交工程攻擊 (Social Engineering Attacks)

[bold]AI駭客系統:[/bold]
32. AI駭客系統整合啟動器 (AI Hacker Launcher)
33. WormGPT AI駭客系統 (WormGPT AI Hacker)
34. FraudGPT AI駭客系統 (FraudGPT AI Hacker)
35. DarkGPT AI駭客系統 (DarkGPT AI Hacker)

[bold]進階攻擊鏈系統:[/bold]
36. 進階攻擊鏈系統 (Advanced Attack Chain System)

[bold]工具管理:[/bold]
37. Nmap修復工具 (Nmap Fix)
38. 檢查依賴項 (Check Dependencies)
39. 顯示幫助 (Show Help)
40. 退出 (Exit)

[bold red]⚠️ 警告: 此工具僅供授權測試使用！[/bold red]
        """
        self.console.print(menu)
        
    def run_tool(self, tool_number):
        """執行指定工具"""
        tools = {
            1: "network_recon.py",
            2: "advanced_scanner.py", 
            3: "enhanced_scanner.py",
            4: "simple_port_scanner.py",
            5: "advanced_pentest_suite.py",
            6: "advanced_monitor.py",
            7: "threat_analyzer.py",
            8: "malware_simulator.py",
            9: "comprehensive_pentest.py",
            10: "backend_data_extractor.py",
            11: "country_detector.py",
            12: "data_exfiltration.py",
            13: "lateral_movement.py",
            14: "post_exploitation.py",
            15: "exploitation_framework.py",
            16: "osint_reconnaissance.py",
            17: "super_advanced_pentest.py",
            18: "network_tracker.py",
            19: "ultimate_pentest_suite.py",
            20: "ai_attack_engine.py",
            21: "quantum_crypto_breaker.py",
            22: "web_pentest_tools.py",
            23: "dynamic_manual_scanner.py",
            24: "program_monitor.py",
            25: "comprehensive_penetration_suite.py",
            26: "web_shell_backdoor_controller.py",
            27: "advanced_process_monitor.py",
            28: "advanced_attack_chain.py",
            29: "ai_enhanced_pentest.py",
            30: "quantum_crypto_breaker.py",
            31: "social_engineering_attacks.py",
            32: "ai_hacker_launcher.py",
            33: "wormgpt_ai_hacker.py",
            34: "fraudgpt_ai_hacker.py",
            35: "darkgpt_ai_hacker.py",
            36: "advanced_attack_chain_system.py",
            37: "nmap_fix.py"
        }
        
        if tool_number in tools:
            tool_file = tools[tool_number]
            # 高風險工具已移至 lab_only/standalone/
            if not os.path.exists(tool_file) and os.path.exists(os.path.join("lab_only", "standalone", tool_file)):
                tool_file = os.path.join("lab_only", "standalone", tool_file)
            if os.path.exists(tool_file):
                self.console.print(f"\n[bold green]🚀 啟動 {tool_file}...[/bold green]")
                try:
                    subprocess.run([sys.executable, tool_file], check=True)
                except subprocess.CalledProcessError as e:
                    self.console.print(f"[red]❌ 工具執行失敗: {e}[/red]")
                except KeyboardInterrupt:
                    self.console.print("\n[yellow]⚠️ 工具執行已中斷[/yellow]")
            else:
                self.console.print(f"[red]❌ 找不到工具檔案: {tool_file}[/red]")
        else:
            self.console.print("[red]❌ 無效的工具編號[/red]")
            
    def show_help(self):
        """顯示幫助資訊"""
        help_text = """
[bold cyan]滲透測試工具套件使用指南[/bold cyan]

[bold]基本工具說明:[/bold]
• 網路偵察: 基本的網路資訊收集和端口掃描
• 進階掃描器: 包含Nmap的深度掃描功能
• 增強掃描器: 額外的網站資訊收集功能
• 簡單端口掃描器: 快速端口掃描

[bold]進階工具說明:[/bold]
• 進階滲透測試套件: 間諜軟體、RAT、鍵盤側錄器等檢測
• 進階監控工具: 系統和網路活動監控
• 威脅分析器: 各種威脅類型的分析
• 惡意軟體模擬器: 惡意軟體行為模擬

[bold]專業工具說明:[/bold]
• 綜合滲透測試: 完整的漏洞掃描和測試
• 後台資料提取器: 提取網站後台資訊
• 國家檢測器: 檢測網站託管國家
• 資料外洩模擬: 模擬資料外洩攻擊
• 橫向移動工具: 網路內橫向移動技術
• 後滲透測試: 取得控制權後的測試
• 利用框架: 漏洞利用和攻擊載荷
• OSINT偵察: 開源情報收集

[bold]超級進階工具說明:[/bold]
• 超級進階滲透測試: 程式追蹤、網站監控、使用者追蹤、後台管理、密碼破解和防火牆繞過
• 網路追蹤器: 網路連接和活動追蹤

[bold]終極工具說明:[/bold]
• 終極滲透測試套件: AI驅動攻擊、零日漏洞利用、量子密碼破解、高級社會工程學、生物識別繞過、物聯網設備滲透、區塊鏈安全測試、雲端安全評估
• AI攻擊引擎: 機器學習驅動的漏洞發現、自動化攻擊和預測分析
• 量子密碼破解工具: 量子隨機數生成、量子因數分解和後量子密碼分析

[bold]新增工具說明:[/bold]
• 網站滲透與後台入侵工具: Burp Suite功能、Web Shell檢測、後台管理面板檢測、SQL注入測試、XSS測試
• 動態及手動掃描工具: W3af漏洞掃描、Wappalyzer技術檢測、Gobuster目錄掃描、Katana爬蟲、Ffuf模糊測試
• 程式監控工具: Process Monitor監控、Autoruns檢測、SIEM監控、EDR監控、惡意軟體檢測

[bold]綜合滲透工具說明:[/bold]
• 綜合滲透測試套件: Burp Suite、W3af、Wappalyzer、Gobuster、Katana、FFuf、Web Shell檢測、RAT模擬、進程監控
• Web Shell與後台控制: Web Shell檢測、RAT模擬、遠程控制、持久化機制
• 進階程式監控: Process Monitor、Autoruns、SIEM、EDR、惡意程式偵測

[bold]AI與量子工具說明:[/bold]
• AI增強滲透測試: AI驅動的漏洞分析、攻擊模式識別、行為分析、自動化攻擊建議
• 量子密碼破解工具: 量子哈希分析、量子RSA攻擊、量子密鑰恢復、後量子密碼分析
• 社交工程攻擊: 目標社交檔案分析、釣魚攻擊活動、憑證竊取模擬、社交工程技術

[bold]AI駭客系統說明:[/bold]
• AI駭客系統整合啟動器: 整合WormGPT、FraudGPT、DarkGPT三大AI駭客系統
• WormGPT AI駭客系統: 自動化漏洞利用、代碼生成和攻擊鏈構建
• FraudGPT AI駭客系統: 欺詐攻擊、社會工程學和身份盜竊
• DarkGPT AI駭客系統: 暗網攻擊、匿名技術和隱秘攻擊

[bold]使用注意事項:[/bold]
1. 僅在授權的目標上使用
2. 遵守當地法律法規
3. 不要用於非法活動
4. 建議在測試環境中使用
5. 定期更新工具和依賴項

[bold]技術支援:[/bold]
如有問題，請檢查:
• Python版本 (建議3.7+)
• 必要的依賴項是否已安裝
• 網路連接是否正常
• 目標是否可達
        """
        self.console.print(Panel(help_text, title="幫助", border_style="blue"))
        
    def check_dependencies(self):
        """檢查依賴項"""
        self.console.print("\n[bold yellow]🔍 檢查依賴項...[/bold yellow]")
        
        required_packages = [
            'requests', 'rich', 'psutil', 'nmap', 'paramiko',
            'beautifulsoup4', 'colorama', 'dns', 'urllib3',
            'numpy', 'pandas', 'scikit-learn', 'tensorflow',
            'opencv-python', 'Pillow', 'face-recognition',
            'pyautogui', 'keyboard', 'mouse', 'clipboard',
            'qrcode', 'python-barcode', 'speechrecognition',
            'sympy', 'quantumrandom', 'matplotlib', 'seaborn',
            'plotly', 'networkx', 'igraph', 'pygame',
            'pytesseract', 'pytorch', 'torchvision', 'transformers',
            'datasets', 'accelerate', 'bitsandbytes', 'peft', 'trl'
        ]
        
        missing_packages = []
        
        for package in required_packages:
            try:
                __import__(package)
                self.console.print(f"[green]✅ {package}[/green]")
            except ImportError:
                missing_packages.append(package)
                self.console.print(f"[red]❌ {package}[/red]")
                
        if missing_packages:
            self.console.print(f"\n[bold red]缺少以下套件:[/bold red]")
            for package in missing_packages:
                self.console.print(f"  pip install {package}")
        else:
            self.console.print(f"\n[bold green]✅ 所有依賴項都已安裝[/bold green]")
            
    def run(self):
        """執行主控制台"""
        self.print_banner()
        
        while True:
            try:
                self.show_menu()
                choice = input("\n請輸入選項 (1-35): ").strip()
                
                if choice == '33':
                    self.check_dependencies()
                elif choice == '34':
                    self.show_help()
                elif choice == '35':
                    self.console.print("[yellow]👋 再見！[/yellow]")
                    break
                elif choice.isdigit() and 1 <= int(choice) <= 32:
                    self.run_tool(int(choice))
                else:
                    self.console.print("[red]❌ 無效選項[/red]")
                    
                input("\n按 Enter 繼續...")
                
            except KeyboardInterrupt:
                self.console.print("\n[yellow]⚠️ 程式已中斷[/yellow]")
                break
            except Exception as e:
                self.console.print(f"[red]❌ 發生錯誤: {e}[/red]")

def main():
    """主函數"""
    console = MainConsole()
    console.run()

if __name__ == "__main__":
    main() 