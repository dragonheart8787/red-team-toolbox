#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎓 高級測試環境安裝器
Advanced Penetration Testing Environment Installer

HTB級別、有认证、本地可執行的專業測試環境
"""

import os
import sys
import subprocess
import urllib.request
import shutil
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, BarColumn, DownloadColumn, TransferSpeedColumn, TextColumn

console = Console()

class AdvancedTestEnvironment:
    """高級測試環境管理器"""
    
    def __init__(self):
        self.base_dir = Path("advanced_environments")
        self.base_dir.mkdir(exist_ok=True)
        self.console = Console()
    
    def display_menu(self):
        """显示主菜单"""
        self.console.print(Panel.fit(
            "[bold red]🎓 高級測試環境安裝器[/bold red]\n"
            "[bold cyan]HTB級別 | 官方认证 | 本地執行[/bold cyan]\n"
            "[yellow]專業滲透測試環境[/yellow]",
            border_style="red"
        ))
        
        table = Table(title="🏆 HTB級別測試環境")
        table.add_column("编号", justify="center", style="cyan", width=6)
        table.add_column("環境名称", style="yellow", width=30)
        table.add_column("难度", justify="center", style="magenta", width=12)
        table.add_column("认证", style="green", width=15)
        table.add_column("大小", justify="right", style="blue", width=10)
        
        # VulnHub 官方靶機
        self.console.print("\n[bold cyan]═══ VulnHub 官方靶機 (HTB风格) ═══[/bold cyan]")
        table.add_row("1", "Mr-Robot: 1", "⭐⭐⭐ 中等", "VulnHub认证", "~3GB")
        table.add_row("2", "Kioptrix系列", "⭐⭐ 中等", "经典靶機", "~2GB")
        table.add_row("3", "PwnLab: init", "⭐⭐⭐ 中等", "VulnHub认证", "~500MB")
        table.add_row("4", "Stapler: 1", "⭐⭐⭐ 中等", "VulnHub认证", "~1GB")
        table.add_row("5", "SickOs系列", "⭐⭐⭐⭐ 困难", "VulnHub认证", "~2GB")
        
        # OSCP风格练习
        self.console.print("\n[bold red]═══ OSCP风格练习環境 ═══[/bold red]")
        table.add_row("6", "OffSec Proving Grounds", "⭐⭐⭐⭐⭐ 困难", "OffSec官方", "在线")
        table.add_row("7", "Metasploitable 3", "⭐⭐⭐ 中等", "Rapid7官方", "~4GB")
        table.add_row("8", "HackTheBox Boxes (导出)", "⭐⭐⭐⭐⭐ 困难", "HTB风格", "各异")
        
        # 專業认证環境
        self.console.print("\n[bold green]═══ 專業认证平台 ═══[/bold green]")
        table.add_row("9", "TryHackMe本地環境", "⭐⭐⭐⭐ 困难", "THM认证", "Docker")
        table.add_row("10", "PentesterLab练习", "⭐⭐⭐⭐⭐ 困难", "官方认证", "在线")
        
        # 完整实验室
        self.console.print("\n[bold yellow]═══ 完整实验室環境 ═══[/bold yellow]")
        table.add_row("11", "Virtual Hacking Lab", "⭐⭐⭐⭐⭐ 困难", "VHL认证", "~10GB")
        table.add_row("12", "OSCP Lab環境（模拟）", "⭐⭐⭐⭐⭐ 困难", "OSCP风格", "~15GB")
        
        # 快速选项
        table.add_row("", "", "", "", "")
        table.add_row("A", "推荐组合 (HTB級別)", "⭐⭐⭐⭐", "精选", "~8GB")
        table.add_row("B", "OSCP备考環境", "⭐⭐⭐⭐⭐", "全套", "~20GB")
        table.add_row("C", "在线平台引导", "各异", "官方", "0MB")
        
        table.add_row("0", "返回", "", "", "")
        
        self.console.print(table)
    
    def install_mr_robot(self):
        """安裝 Mr-Robot 靶機"""
        self.console.print("\n[bold cyan]📦 Mr-Robot: 1 靶機[/bold cyan]\n")
        self.console.print("[yellow]这是一个HTB风格的经典靶機[/yellow]")
        self.console.print("[cyan]包含：Web滲透、提权、CTF风格挑战[/cyan]\n")
        
        self.console.print("[bold]下載資訊：[/bold]")
        self.console.print("• 来源：VulnHub官方")
        self.console.print("• 大小：约3GB")
        self.console.print("• 格式：.ova (VirtualBox/VMware)")
        self.console.print("• 难度：中等到困难")
        self.console.print("• 目標：3个flag (user.txt, root.txt, key-1-of-3.txt)\n")
        
        self.console.print("[bold red]⚠️ 需要 VirtualBox 或 VMware[/bold red]\n")
        
        choice = self.console.input("[yellow]是否打开下載页面? (y/n): [/yellow]").lower()
        if choice == 'y':
            import webbrowser
            webbrowser.open("https://www.vulnhub.com/entry/mr-robot-1,151/")
            
            self.console.print("\n[green]✅ 已打开下載页面[/green]")
            self.console.print("\n[cyan]下載后的使用步骤：[/cyan]")
            self.console.print("1. 下載 .ova 文件")
            self.console.print("2. 在 VirtualBox 中：文件 → 导入虛擬电脑")
            self.console.print("3. 选择下載的 .ova 文件")
            self.console.print("4. 导入后啟動虛擬机")
            self.console.print("5. 使用主机的 crto_red_team_assistant.py 掃描虛擬机IP")
            self.console.print("\n[yellow]💡 提示：虛擬机通常使用 DHCP 獲取IP[/yellow]")
    
    def install_metasploitable3(self):
        """安裝 Metasploitable 3"""
        self.console.print("\n[bold cyan]📦 Metasploitable 3[/bold cyan]\n")
        self.console.print("[yellow]Rapid7官方的高級滲透測試環境[/yellow]")
        self.console.print("[cyan]包含：真实的企业级漏洞、多种服务、复杂網路[/cyan]\n")
        
        self.console.print("[bold]環境資訊：[/bold]")
        self.console.print("• 来源：Rapid7官方")
        self.console.print("• 系統：Windows Server + Ubuntu")
        self.console.print("• 大小：约4GB")
        self.console.print("• 难度：中等到困难")
        self.console.print("• 包含：50+个真实漏洞\n")
        
        self.console.print("[cyan]选择安裝方式：[/cyan]")
        self.console.print("[yellow]1.[/yellow] 使用 Vagrant 自動构建（推荐）")
        self.console.print("[yellow]2.[/yellow] 手动下載虛擬机镜像")
        self.console.print("[yellow]3.[/yellow] 查看安裝文档")
        
        choice = self.console.input("\n[yellow]请选择 [1-3]: [/yellow]").strip()
        
        if choice == '1':
            self.console.print("\n[bold cyan]使用 Vagrant 自動构建[/bold cyan]\n")
            self.console.print("[yellow]前提条件：[/yellow]")
            self.console.print("• 已安裝 VirtualBox")
            self.console.print("• 已安裝 Vagrant (https://www.vagrantup.com/)")
            self.console.print("• 至少 60GB 可用空间\n")
            
            self.console.print("[cyan]构建命令：[/cyan]")
            self.console.print("git clone https://github.com/rapid7/metasploitable3.git")
            self.console.print("cd metasploitable3")
            self.console.print("vagrant up")
            
            proceed = self.console.input("\n[yellow]是否现在執行? (y/n): [/yellow]").lower()
            if proceed == 'y':
                try:
                    self.console.print("\n[yellow]正在克隆仓库...[/yellow]")
                    os.chdir(self.base_dir)
                    subprocess.run(["git", "clone", "https://github.com/rapid7/metasploitable3.git"])
                    
                    self.console.print("[green]✅ 克隆完成[/green]")
                    self.console.print("\n[cyan]请手动執行：[/cyan]")
                    self.console.print(f"cd {self.base_dir / 'metasploitable3'}")
                    self.console.print("vagrant up")
                except:
                    self.console.print("[red]❌ 需要先安裝 git[/red]")
        
        elif choice == '2':
            import webbrowser
            webbrowser.open("https://github.com/rapid7/metasploitable3")
            self.console.print("\n[green]✅ 已打开專案页面[/green]")
        
        elif choice == '3':
            import webbrowser
            webbrowser.open("https://github.com/rapid7/metasploitable3/wiki")
            self.console.print("\n[green]✅ 已打开安裝文档[/green]")
    
    def install_vulnhub_recommended(self):
        """安裝VulnHub推荐组合"""
        self.console.print("\n[bold cyan]📦 VulnHub HTB級別推荐组合[/bold cyan]\n")
        
        recommended = [
            {
                "name": "Mr-Robot: 1",
                "difficulty": "⭐⭐⭐ 中等",
                "url": "https://www.vulnhub.com/entry/mr-robot-1,151/",
                "size": "~3GB",
                "features": "Web滲透、提权、3个flag"
            },
            {
                "name": "Kioptrix: Level 1",
                "difficulty": "⭐⭐ 简单-中等",
                "url": "https://www.vulnhub.com/entry/kioptrix-level-1-1,22/",
                "size": "~200MB",
                "features": "经典入门、基礎提权"
            },
            {
                "name": "SickOs: 1.2",
                "difficulty": "⭐⭐⭐⭐ 困难",
                "url": "https://www.vulnhub.com/entry/sickos-12,144/",
                "size": "~500MB",
                "features": "高級Web滲透、Linux提权"
            },
            {
                "name": "Stapler: 1",
                "difficulty": "⭐⭐⭐ 中等",
                "url": "https://www.vulnhub.com/entry/stapler-1,150/",
                "size": "~1GB",
                "features": "多路径利用、真实场景"
            },
            {
                "name": "PwnLab: init",
                "difficulty": "⭐⭐⭐ 中等",
                "url": "https://www.vulnhub.com/entry/pwnlab-init,158/",
                "size": "~500MB",
                "features": "文件包含、SQL注入、提权"
            }
        ]
        
        table = Table(title="🎯 推荐靶機列表")
        table.add_column("名称", style="yellow")
        table.add_column("难度", style="magenta")
        table.add_column("大小", style="blue")
        table.add_column("特色", style="green")
        
        for vm in recommended:
            table.add_row(vm["name"], vm["difficulty"], vm["size"], vm["features"])
        
        self.console.print(table)
        
        self.console.print("\n[cyan]这些靶機具有以下特点：[/cyan]")
        self.console.print("✅ HTB风格的挑战难度")
        self.console.print("✅ VulnHub官方认证")
        self.console.print("✅ 完全本地運行")
        self.console.print("✅ 包含详细WriteUp")
        self.console.print("✅ 真实的滲透測試场景")
        
        self.console.print("\n[yellow]下載方式：[/yellow]")
        self.console.print("1. 訪問 VulnHub 官网")
        self.console.print("2. 下載 .ova 文件")
        self.console.print("3. 导入 VirtualBox/VMware")
        self.console.print("4. 使用 crto_red_team_assistant.py 測試\n")
        
        choice = self.console.input("[yellow]是否打开 VulnHub 官网? (y/n): [/yellow]").lower()
        if choice == 'y':
            import webbrowser
            webbrowser.open("https://www.vulnhub.com/")
            self.console.print("\n[green]✅ 已打开 VulnHub 官网[/green]")
    
    def oscp_preparation_lab(self):
        """OSCP备考環境"""
        self.console.print("\n[bold red]🎓 OSCP备考環境配置[/bold red]\n")
        self.console.print("[yellow]这是一个完整的OSCP級別本地实验室[/yellow]\n")
        
        self.console.print("[bold cyan]環境组成：[/bold cyan]")
        self.console.print("1. 🖥️  攻擊机：Kali Linux (完整工具链)")
        self.console.print("2. 🎯 靶機群：10+个OSCP风格靶機")
        self.console.print("3. 📚 资源库：滲透測試腳本和工具")
        self.console.print("4. 📝 笔记系統：CherryTree模板\n")
        
        self.console.print("[bold cyan]推荐的OSCP风格靶機：[/bold cyan]")
        oscp_vms = [
            "Kioptrix 1-5 系列",
            "FristiLeaks: 1.3",
            "Stapler: 1",
            "PwnLab: init",
            "Lord Of The Root",
            "Brainpan: 1",
            "HackLAB: Vulnix",
            "SickOs: 1.2",
            "IMF: 1",
            "Billu: b0x"
        ]
        
        for i, vm in enumerate(oscp_vms, 1):
            self.console.print(f"  {i}. {vm}")
        
        self.console.print("\n[bold cyan]配置步骤：[/bold cyan]")
        self.console.print("1. 安裝 VirtualBox")
        self.console.print("2. 下載 Kali Linux OVA")
        self.console.print("3. 从 VulnHub 下載推荐靶機")
        self.console.print("4. 配置内网網路 (Host-Only)")
        self.console.print("5. 開始练习！\n")
        
        self.console.print("[cyan]选择操作：[/cyan]")
        self.console.print("[yellow]1.[/yellow] 下載 Kali Linux")
        self.console.print("[yellow]2.[/yellow] 訪問 VulnHub 下載靶機")
        self.console.print("[yellow]3.[/yellow] 查看详细配置指南")
        self.console.print("[yellow]4.[/yellow] 下載 OSCP备考资源")
        
        choice = self.console.input("\n[yellow]请选择 [1-4]: [/yellow]").strip()
        
        import webbrowser
        if choice == '1':
            webbrowser.open("https://www.kali.org/get-kali/#kali-virtual-machines")
            self.console.print("\n[green]✅ 已打开 Kali Linux 下載页面[/green]")
        elif choice == '2':
            webbrowser.open("https://www.vulnhub.com/")
            self.console.print("\n[green]✅ 已打开 VulnHub[/green]")
        elif choice == '3':
            self.show_oscp_lab_guide()
        elif choice == '4':
            webbrowser.open("https://github.com/0x4D31/awesome-oscp")
            self.console.print("\n[green]✅ 已打开 OSCP 资源集合[/green]")
    
    def show_oscp_lab_guide(self):
        """显示OSCP实验室配置指南"""
        self.console.print("\n[bold cyan]📖 OSCP本地实验室配置指南[/bold cyan]\n")
        
        self.console.print("[bold]第1步：准备攻擊机[/bold]")
        self.console.print("1. 下載 Kali Linux VM")
        self.console.print("2. 导入 VirtualBox")
        self.console.print("3. 配置網路：Host-Only + NAT")
        self.console.print("4. 安裝额外工具\n")
        
        self.console.print("[bold]第2步：准备靶機[/bold]")
        self.console.print("1. 訪問 VulnHub")
        self.console.print("2. 下載推荐的靶機 (.ova)")
        self.console.print("3. 逐个导入 VirtualBox")
        self.console.print("4. 全部配置为 Host-Only 網路\n")
        
        self.console.print("[bold]第3步：網路配置[/bold]")
        self.console.print("1. VirtualBox → 工具 → 網路")
        self.console.print("2. 创建 Host-Only 網路 (如 192.168.56.0/24)")
        self.console.print("3. 禁用 DHCP")
        self.console.print("4. 所有VM連接到此網路\n")
        
        self.console.print("[bold]第4步：開始滲透[/bold]")
        self.console.print("1. 啟動 Kali 和目標靶機")
        self.console.print("2. 在 Kali 中掃描網路")
        self.console.print("3. 使用 crto_red_team_assistant.py 辅助")
        self.console.print("4. 练习提权和后滲透\n")
        
        self.console.print("[yellow]💡 提示：建议按难度顺序练习[/yellow]")
    
    def online_platforms_guide(self):
        """在线平台引导"""
        self.console.print("\n[bold green]🌐 專業在线滲透測試平台[/bold green]\n")
        
        platforms = [
            {
                "name": "HackTheBox",
                "cert": "✅ 官方认证 (CPTS)",
                "price": "免费/VIP €10/月",
                "url": "https://www.hackthebox.com/",
                "features": "• 200+ 真实靶機\n• HTB官方认证\n• Active/Retired机器\n• Pro Labs"
            },
            {
                "name": "TryHackMe",
                "cert": "✅ 官方认证证书",
                "price": "免费/Premium $10/月",
                "url": "https://tryhackme.com/",
                "features": "• 结构化学习路径\n• 新手友好\n• 800+ 房间\n• CTF挑战"
            },
            {
                "name": "Offensive Security PG",
                "cert": "✅ OffSec官方",
                "price": "$19/月",
                "url": "https://www.offensive-security.com/labs/",
                "features": "• OSCP风格\n• 100+ 靶機\n• 官方WriteUp\n• 最接近真实考试"
            },
            {
                "name": "PentesterLab",
                "cert": "✅ 專業认证",
                "price": "免费/Pro $20/月",
                "url": "https://pentesterlab.com/",
                "features": "• 专注Web安全\n• 详细教程\n• 实战演练\n• Badge系統"
            },
            {
                "name": "VulnHub (本地)",
                "cert": "✅ 社区认证",
                "price": "完全免费",
                "url": "https://www.vulnhub.com/",
                "features": "• 500+ 靶機\n• 完全本地\n• 无需联网\n• 社区WriteUp"
            }
        ]
        
        for platform in platforms:
            self.console.print(f"[bold cyan]{platform['name']}[/bold cyan]")
            self.console.print(f"认证：{platform['cert']}")
            self.console.print(f"价格：[yellow]{platform['price']}[/yellow]")
            self.console.print(f"特点：\n{platform['features']}")
            self.console.print()
        
        self.console.print("[bold yellow]💡 推荐学习路线：[/bold yellow]")
        self.console.print("1. TryHackMe（入门）→ 建立基礎")
        self.console.print("2. HackTheBox（中级）→ 实战练习")
        self.console.print("3. Proving Grounds（高級）→ OSCP备考")
        self.console.print("4. VulnHub（本地）→ 离线练习\n")
        
        self.console.print("[cyan]选择平台打开：[/cyan]")
        self.console.print("[yellow]1.[/yellow] HackTheBox")
        self.console.print("[yellow]2.[/yellow] TryHackMe")
        self.console.print("[yellow]3.[/yellow] Proving Grounds")
        self.console.print("[yellow]4.[/yellow] PentesterLab")
        self.console.print("[yellow]5.[/yellow] VulnHub")
        
        choice = self.console.input("\n[yellow]请选择 [1-5]: [/yellow]").strip()
        
        import webbrowser
        urls = {
            '1': "https://www.hackthebox.com/",
            '2': "https://tryhackme.com/",
            '3': "https://www.offensive-security.com/labs/",
            '4': "https://pentesterlab.com/",
            '5': "https://www.vulnhub.com/"
        }
        
        if choice in urls:
            webbrowser.open(urls[choice])
            self.console.print("\n[green]✅ 已打开平台网站[/green]")
    
    def run(self):
        """運行安裝器"""
        while True:
            self.display_menu()
            
            choice = self.console.input("\n[yellow]请选择環境 (0-12, A-C): [/yellow]").strip().upper()
            
            if choice == '0':
                self.console.print("[green]👋 感谢使用！[/green]")
                break
            elif choice == '1':
                self.install_mr_robot()
            elif choice == '3':
                self.install_mr_robot()  # PwnLab类似流程
            elif choice == '7':
                self.install_metasploitable3()
            elif choice == 'A':
                self.install_vulnhub_recommended()
            elif choice == 'B':
                self.oscp_preparation_lab()
            elif choice == 'C':
                self.online_platforms_guide()
            else:
                self.console.print("[yellow]⚠️ 功能开发中，请选择其他选项[/yellow]")
            
            self.console.input("\n[dim]按 Enter 继续...[/dim]")
            self.console.clear()


def main():
    console.print("\n[bold red]🎓 高級測試環境安裝器 v1.0[/bold red]")
    console.print("[cyan]HTB級別 | 官方认证 | 專業環境[/cyan]\n")
    
    installer = AdvancedTestEnvironment()
    
    try:
        installer.run()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️ 已取消[/yellow]")
    except Exception as e:
        console.print(f"\n[red]❌ 錯誤: {e}[/red]")


if __name__ == "__main__":
    main()

