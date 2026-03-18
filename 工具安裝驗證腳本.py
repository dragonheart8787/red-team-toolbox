#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工具安裝驗證腳本 - 檢查所有外部工具是否正確安裝
"""

import os
import sys
import subprocess
import shutil
from typing import Dict, List, Tuple
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
import colorama
from colorama import Fore, Back, Style

# 初始化
colorama.init()
console = Console()

class ToolVerifier:
    """工具驗證器"""
    
    def __init__(self):
        self.tools = {
            # 網路掃描工具
            'nmap': {
                'name': 'Nmap',
                'description': '網路掃描工具',
                'command': 'nmap --version',
                'category': 'Network Scanning'
            },
            'masscan': {
                'name': 'Masscan',
                'description': '快速端口掃描工具',
                'command': 'masscan --version',
                'category': 'Network Scanning'
            },
            
            # 漏洞利用工具
            'msfconsole': {
                'name': 'Metasploit Framework',
                'description': '漏洞利用框架',
                'command': 'msfconsole --version',
                'category': 'Exploitation'
            },
            'sqlmap': {
                'name': 'SQLMap',
                'description': 'SQL注入工具',
                'command': 'sqlmap --version',
                'category': 'Exploitation'
            },
            
            # 密碼破解工具
            'hydra': {
                'name': 'Hydra',
                'description': '密碼破解工具',
                'command': 'hydra -h',
                'category': 'Password Cracking'
            },
            'john': {
                'name': 'John the Ripper',
                'description': '密碼破解工具',
                'command': 'john --version',
                'category': 'Password Cracking'
            },
            'hashcat': {
                'name': 'Hashcat',
                'description': 'GPU密碼破解工具',
                'command': 'hashcat --version',
                'category': 'Password Cracking'
            },
            
            # Web安全工具
            'dirb': {
                'name': 'Dirb',
                'description': '目錄掃描工具',
                'command': 'dirb -h',
                'category': 'Web Security'
            },
            'nikto': {
                'name': 'Nikto',
                'description': 'Web漏洞掃描工具',
                'command': 'nikto -Version',
                'category': 'Web Security'
            },
            'gobuster': {
                'name': 'Gobuster',
                'description': '目錄爆破工具',
                'command': 'gobuster version',
                'category': 'Web Security'
            },
            'ffuf': {
                'name': 'FFUF',
                'description': '模糊測試工具',
                'command': 'ffuf -version',
                'category': 'Web Security'
            },
            
            # 網路工具
            'netcat': {
                'name': 'Netcat',
                'description': '網路工具',
                'command': 'nc -h',
                'category': 'Network Tools'
            },
            'wireshark': {
                'name': 'Wireshark',
                'description': '網路分析工具',
                'command': 'wireshark --version',
                'category': 'Network Tools'
            },
            
            # 開發工具
            'python': {
                'name': 'Python',
                'description': 'Python編程語言',
                'command': 'python --version',
                'category': 'Development'
            },
            'python3': {
                'name': 'Python3',
                'description': 'Python3編程語言',
                'command': 'python3 --version',
                'category': 'Development'
            },
            'pip': {
                'name': 'Pip',
                'description': 'Python包管理器',
                'command': 'pip --version',
                'category': 'Development'
            },
            'pip3': {
                'name': 'Pip3',
                'description': 'Python3包管理器',
                'command': 'pip3 --version',
                'category': 'Development'
            },
            'git': {
                'name': 'Git',
                'description': '版本控制工具',
                'command': 'git --version',
                'category': 'Development'
            },
            'node': {
                'name': 'Node.js',
                'description': 'JavaScript運行時',
                'command': 'node --version',
                'category': 'Development'
            },
            'npm': {
                'name': 'NPM',
                'description': 'Node.js包管理器',
                'command': 'npm --version',
                'category': 'Development'
            },
            
            # 容器化工具
            'docker': {
                'name': 'Docker',
                'description': '容器化工具',
                'command': 'docker --version',
                'category': 'Containerization'
            },
            'docker-compose': {
                'name': 'Docker Compose',
                'description': '容器編排工具',
                'command': 'docker-compose --version',
                'category': 'Containerization'
            },
            
            # 虛擬化工具
            'vboxmanage': {
                'name': 'VirtualBox',
                'description': '虛擬機管理工具',
                'command': 'VBoxManage --version',
                'category': 'Virtualization'
            },
            
            # 壓縮工具
            '7z': {
                'name': '7-Zip',
                'description': '壓縮工具',
                'command': '7z',
                'category': 'Compression'
            },
            
            # 後滲透工具
            'empire': {
                'name': 'PowerShell Empire',
                'description': '後滲透框架',
                'command': 'empire --version',
                'category': 'Post Exploitation'
            }
        }
        
        self.results = {}
        
    def display_banner(self):
        """顯示橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║              🔍 工具安裝驗證系統 v1.0 🔍                    ║
║                                                              ║
║  ███████╗███████╗ ██████╗ ██████╗ ████████╗███████╗███████╗ ║
║  ██╔════╝██╔════╝██╔═══██╗██╔══██╗╚══██╔══╝██╔════╝██╔════╝ ║
║  ███████╗███████╗██║   ██║██████╔╝   ██║   █████╗  ███████╗ ║
║  ╚════██║╚════██║██║   ██║██╔══██╗   ██║   ██╔══╝  ╚════██║ ║
║  ███████║███████║╚██████╔╝██║  ██║   ██║   ███████╗███████║ ║
║  ╚══════╝╚══════╝ ╚═════╝ ╚═╝  ╚═╝   ╚═╝   ╚══════╝╚══════╝ ║
║                                                              ║
║  🔍 驗證所有外部工具的安裝狀態                              ║
║  [bold red]⚠️  僅供授權滲透測試使用！[/bold red]                        ║
╚══════════════════════════════════════════════════════════════╝
        """
        console.print(Panel(banner, style="bold blue"))
        
    def check_tool(self, tool_key: str, tool_info: Dict) -> Tuple[bool, str]:
        """檢查單個工具"""
        try:
            # 檢查命令是否存在
            result = subprocess.run(
                tool_info['command'].split(),
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0 or result.stderr == '':
                return True, "✅ 已安裝並可正常使用"
            else:
                return False, f"❌ 安裝異常: {result.stderr[:100]}"
                
        except FileNotFoundError:
            return False, "❌ 未找到命令"
        except subprocess.TimeoutExpired:
            return False, "❌ 執行超時"
        except Exception as e:
            return False, f"❌ 檢查失敗: {str(e)}"
            
    def verify_all_tools(self):
        """驗證所有工具"""
        console.print("\n🔍 開始驗證工具安裝狀態...")
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            
            task = progress.add_task("驗證工具...", total=len(self.tools))
            
            for tool_key, tool_info in self.tools.items():
                progress.update(task, description=f"檢查 {tool_info['name']}...")
                
                is_installed, message = self.check_tool(tool_key, tool_info)
                self.results[tool_key] = {
                    'installed': is_installed,
                    'message': message,
                    'info': tool_info
                }
                
                progress.advance(task)
                
    def display_results(self):
        """顯示驗證結果"""
        console.print("\n📊 工具安裝驗證結果")
        console.print("=" * 80)
        
        # 按類別分組顯示
        categories = {}
        for tool_key, result in self.results.items():
            category = result['info']['category']
            if category not in categories:
                categories[category] = []
            categories[category].append((tool_key, result))
            
        for category, tools in categories.items():
            console.print(f"\n[bold cyan]{category}[/bold cyan]")
            console.print("-" * 40)
            
            table = Table(show_header=True, header_style="bold magenta")
            table.add_column("工具名稱", style="cyan")
            table.add_column("描述", style="green")
            table.add_column("狀態", style="yellow")
            table.add_column("詳細信息", style="white")
            
            for tool_key, result in tools:
                status_style = "green" if result['installed'] else "red"
                status_icon = "✅" if result['installed'] else "❌"
                
                table.add_row(
                    result['info']['name'],
                    result['info']['description'],
                    f"{status_icon} {'已安裝' if result['installed'] else '未安裝'}",
                    result['message']
                )
                
            console.print(table)
            
    def generate_summary(self):
        """生成總結報告"""
        total_tools = len(self.tools)
        installed_tools = sum(1 for result in self.results.values() if result['installed'])
        failed_tools = total_tools - installed_tools
        
        console.print("\n📈 安裝統計")
        console.print("=" * 40)
        console.print(f"總工具數量: {total_tools}")
        console.print(f"成功安裝: {installed_tools}")
        console.print(f"安裝失敗: {failed_tools}")
        console.print(f"成功率: {(installed_tools/total_tools)*100:.1f}%")
        
        if failed_tools > 0:
            console.print(f"\n[bold red]❌ 安裝失敗的工具:[/bold red]")
            for tool_key, result in self.results.items():
                if not result['installed']:
                    console.print(f"  - {result['info']['name']}: {result['message']}")
                    
        if installed_tools == total_tools:
            console.print(f"\n[bold green]🎉 所有工具都已成功安裝！[/bold green]")
        else:
            console.print(f"\n[bold yellow]⚠️  部分工具安裝失敗，請檢查安裝腳本[/bold yellow]")
            
    def check_python_dependencies(self):
        """檢查Python依賴"""
        console.print("\n🐍 檢查Python依賴...")
        
        try:
            with open('requirements.txt', 'r', encoding='utf-8') as f:
                requirements = [line.strip() for line in f if line.strip() and not line.startswith('#')]
                
            installed_packages = []
            missing_packages = []
            
            for req in requirements:
                package_name = req.split('>=')[0].split('==')[0]
                try:
                    __import__(package_name.replace('-', '_'))
                    installed_packages.append(package_name)
                except ImportError:
                    missing_packages.append(package_name)
                    
            console.print(f"已安裝的Python包: {len(installed_packages)}/{len(requirements)}")
            
            if missing_packages:
                console.print(f"[bold red]缺少的Python包:[/bold red]")
                for pkg in missing_packages:
                    console.print(f"  - {pkg}")
                console.print(f"\n[bold yellow]請運行: pip install -r requirements.txt[/bold yellow]")
            else:
                console.print("[bold green]✅ 所有Python依賴都已安裝[/bold green]")
                
        except FileNotFoundError:
            console.print("[bold red]❌ 未找到 requirements.txt 文件[/bold red]")
            
    def main(self):
        """主函數"""
        self.display_banner()
        
        # 驗證所有工具
        self.verify_all_tools()
        
        # 顯示結果
        self.display_results()
        
        # 生成總結
        self.generate_summary()
        
        # 檢查Python依賴
        self.check_python_dependencies()
        
        console.print(f"\n🔧 下一步建議:")
        console.print("1. 如果所有工具都已安裝，可以啟動平台")
        console.print("2. 運行 'python 專業紅隊技術平台啟動器.py'")
        console.print("3. 如有缺失工具，請重新運行安裝腳本")
        
        console.print(f"\n⚠️  重要提醒:")
        console.print("- 所有工具僅供授權滲透測試使用")
        console.print("- 請遵守當地法律法規")
        console.print("- 建議在隔離環境中測試")

if __name__ == "__main__":
    verifier = ToolVerifier()
    verifier.main()

