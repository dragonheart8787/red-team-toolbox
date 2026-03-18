#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🏠 本地測試環境自動安裝器
Local Testing Environment Auto Installer

支持自動下載和部署多種本地測試環境
"""

import os
import sys
import subprocess
import platform
import urllib.request
import zipfile
import shutil
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, BarColumn, TextColumn, DownloadColumn, TransferSpeedColumn

console = Console()

class LocalTestEnvironmentInstaller:
    """本地測試環境安裝器"""
    
    def __init__(self):
        self.base_dir = Path("local_test_environments")
        self.base_dir.mkdir(exist_ok=True)
        self.console = Console()
        
    def display_menu(self):
        """顯示主菜單"""
        self.console.print(Panel.fit(
            "[bold green]🏠 本地測試環境安裝器[/bold green]\n"
            "[cyan]自動下載和部署本地測試環境[/cyan]",
            border_style="green"
        ))
        
        table = Table(title="📦 可用的測試環境")
        table.add_column("編號", justify="center", style="cyan", width=6)
        table.add_column("環境名稱", style="yellow", width=25)
        table.add_column("類型", style="green", width=15)
        table.add_column("難度", justify="center", style="magenta", width=10)
        table.add_column("大小", justify="right", style="blue", width=10)
        
        # Docker 環境（推薦）
        table.add_row("1", "DVWA", "Web漏洞", "⭐ 簡單", "Docker")
        table.add_row("2", "WebGoat", "Web教學", "⭐⭐ 中等", "Docker")
        table.add_row("3", "Juice Shop", "Web安全", "⭐⭐ 中等", "Docker")
        table.add_row("4", "Mutillidae II", "Web漏洞", "⭐⭐ 中等", "Docker")
        table.add_row("5", "bWAPP", "Web漏洞", "⭐⭐ 中等", "Docker")
        
        # 輕量級環境（無需Docker）
        table.add_row("6", "XSS Game", "XSS練習", "⭐ 簡單", "100MB")
        table.add_row("7", "SQLi Lab", "SQL注入", "⭐ 簡單", "50MB")
        table.add_row("8", "Upload Lab", "文件上傳", "⭐ 簡單", "30MB")
        
        # 完整虛擬機
        table.add_row("9", "Metasploitable2", "完整靶機", "⭐⭐⭐ 困難", "1.7GB")
        table.add_row("10", "OWASP BWA", "完整環境", "⭐⭐⭐ 困難", "3.5GB")
        
        # 全部安裝
        table.add_row("A", "全部Docker環境", "批量安裝", "⭐⭐", "Docker")
        table.add_row("B", "推薦組合", "快速開始", "⭐", "Docker")
        
        table.add_row("0", "返回", "退出", "", "")
        
        self.console.print(table)
    
    def check_docker(self):
        """檢查Docker是否安裝"""
        try:
            result = subprocess.run(
                ["docker", "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                self.console.print("[green]✅ Docker 已安裝[/green]")
                self.console.print(f"[dim]{result.stdout.strip()}[/dim]")
                return True
            return False
        except:
            return False
    
    def install_docker_guide(self):
        """顯示Docker安裝指南"""
        self.console.print("\n[yellow]⚠️ 未檢測到 Docker[/yellow]\n")
        self.console.print("[cyan]Docker 安裝指南：[/cyan]\n")
        
        if platform.system() == "Windows":
            self.console.print("📥 [bold]Windows 安裝步驟：[/bold]")
            self.console.print("1. 訪問: https://www.docker.com/products/docker-desktop")
            self.console.print("2. 下載 Docker Desktop for Windows")
            self.console.print("3. 運行安裝程序")
            self.console.print("4. 重啟計算機")
            self.console.print("5. 啟動 Docker Desktop\n")
            
            choice = self.console.input("[yellow]是否現在打開下載頁面? (y/n): [/yellow]").lower()
            if choice == 'y':
                import webbrowser
                webbrowser.open("https://www.docker.com/products/docker-desktop")
        else:
            self.console.print("📥 [bold]Linux/Mac 安裝命令：[/bold]")
            self.console.print("Linux: curl -fsSL https://get.docker.com | sh")
            self.console.print("Mac: brew install --cask docker")
    
    def install_dvwa(self):
        """安裝 DVWA"""
        self.console.print("\n[bold cyan]📦 安裝 DVWA (Damn Vulnerable Web App)[/bold cyan]\n")
        
        if not self.check_docker():
            self.install_docker_guide()
            return
        
        self.console.print("[yellow]正在下載並啟動 DVWA...[/yellow]")
        
        try:
            # 停止並刪除舊容器
            subprocess.run(["docker", "stop", "dvwa"], capture_output=True)
            subprocess.run(["docker", "rm", "dvwa"], capture_output=True)
            
            # 拉取並運行
            self.console.print("[dim]執行: docker pull vulnerables/web-dvwa[/dim]")
            result = subprocess.run(
                ["docker", "pull", "vulnerables/web-dvwa"],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                self.console.print("[green]✅ 下載完成[/green]")
                
                # 運行容器
                self.console.print("[yellow]正在啟動容器...[/yellow]")
                subprocess.run([
                    "docker", "run", "-d",
                    "--name", "dvwa",
                    "-p", "80:80",
                    "vulnerables/web-dvwa"
                ])
                
                self.console.print("\n[bold green]🎉 DVWA 安裝成功！[/bold green]\n")
                self.console.print("[cyan]訪問地址:[/cyan] http://localhost")
                self.console.print("[cyan]默認帳號:[/cyan] admin")
                self.console.print("[cyan]默認密碼:[/cyan] password")
                self.console.print("\n[yellow]提示:[/yellow] 首次訪問需要點擊 'Create / Reset Database'")
                
                choice = self.console.input("\n[yellow]是否現在打開瀏覽器訪問? (y/n): [/yellow]").lower()
                if choice == 'y':
                    import webbrowser
                    webbrowser.open("http://localhost")
            else:
                self.console.print(f"[red]❌ 下載失敗: {result.stderr}[/red]")
                
        except Exception as e:
            self.console.print(f"[red]❌ 安裝失敗: {e}[/red]")
    
    def install_webgoat(self):
        """安裝 WebGoat"""
        self.console.print("\n[bold cyan]📦 安裝 WebGoat[/bold cyan]\n")
        
        if not self.check_docker():
            self.install_docker_guide()
            return
        
        self.console.print("[yellow]正在下載並啟動 WebGoat...[/yellow]")
        
        try:
            subprocess.run(["docker", "stop", "webgoat"], capture_output=True)
            subprocess.run(["docker", "rm", "webgoat"], capture_output=True)
            
            self.console.print("[dim]執行: docker pull webgoat/webgoat[/dim]")
            result = subprocess.run(
                ["docker", "pull", "webgoat/webgoat"],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                self.console.print("[green]✅ 下載完成[/green]")
                
                self.console.print("[yellow]正在啟動容器...[/yellow]")
                subprocess.run([
                    "docker", "run", "-d",
                    "--name", "webgoat",
                    "-p", "8080:8080",
                    "-p", "9090:9090",
                    "webgoat/webgoat"
                ])
                
                self.console.print("\n[bold green]🎉 WebGoat 安裝成功！[/bold green]\n")
                self.console.print("[cyan]訪問地址:[/cyan] http://localhost:8080/WebGoat")
                self.console.print("[cyan]首次訪問:[/cyan] 需要註冊帳號")
                self.console.print("\n[yellow]提示:[/yellow] WebGoat 是一個互動式教學平台")
                
                choice = self.console.input("\n[yellow]是否現在打開瀏覽器訪問? (y/n): [/yellow]").lower()
                if choice == 'y':
                    import webbrowser
                    webbrowser.open("http://localhost:8080/WebGoat")
            else:
                self.console.print(f"[red]❌ 下載失敗: {result.stderr}[/red]")
                
        except Exception as e:
            self.console.print(f"[red]❌ 安裝失敗: {e}[/red]")
    
    def install_juice_shop(self):
        """安裝 OWASP Juice Shop"""
        self.console.print("\n[bold cyan]📦 安裝 OWASP Juice Shop[/bold cyan]\n")
        
        if not self.check_docker():
            self.install_docker_guide()
            return
        
        self.console.print("[yellow]正在下載並啟動 Juice Shop...[/yellow]")
        
        try:
            subprocess.run(["docker", "stop", "juice-shop"], capture_output=True)
            subprocess.run(["docker", "rm", "juice-shop"], capture_output=True)
            
            self.console.print("[dim]執行: docker pull bkimminich/juice-shop[/dim]")
            result = subprocess.run(
                ["docker", "pull", "bkimminich/juice-shop"],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                self.console.print("[green]✅ 下載完成[/green]")
                
                self.console.print("[yellow]正在啟動容器...[/yellow]")
                subprocess.run([
                    "docker", "run", "-d",
                    "--name", "juice-shop",
                    "-p", "3000:3000",
                    "bkimminich/juice-shop"
                ])
                
                self.console.print("\n[bold green]🎉 Juice Shop 安裝成功！[/bold green]\n")
                self.console.print("[cyan]訪問地址:[/cyan] http://localhost:3000")
                self.console.print("[cyan]特色:[/cyan] 現代化的易受攻擊電商應用")
                self.console.print("\n[yellow]提示:[/yellow] 包含100+個安全挑戰")
                
                choice = self.console.input("\n[yellow]是否現在打開瀏覽器訪問? (y/n): [/yellow]").lower()
                if choice == 'y':
                    import webbrowser
                    webbrowser.open("http://localhost:3000")
            else:
                self.console.print(f"[red]❌ 下載失敗: {result.stderr}[/red]")
                
        except Exception as e:
            self.console.print(f"[red]❌ 安裝失敗: {e}[/red]")
    
    def install_mutillidae(self):
        """安裝 Mutillidae II"""
        self.console.print("\n[bold cyan]📦 安裝 Mutillidae II[/bold cyan]\n")
        
        if not self.check_docker():
            self.install_docker_guide()
            return
        
        self.console.print("[yellow]正在下載並啟動 Mutillidae II...[/yellow]")
        
        try:
            subprocess.run(["docker", "stop", "mutillidae"], capture_output=True)
            subprocess.run(["docker", "rm", "mutillidae"], capture_output=True)
            
            self.console.print("[dim]執行: docker pull citizenstig/nowasp[/dim]")
            result = subprocess.run(
                ["docker", "pull", "citizenstig/nowasp"],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                self.console.print("[green]✅ 下載完成[/green]")
                
                self.console.print("[yellow]正在啟動容器...[/yellow]")
                subprocess.run([
                    "docker", "run", "-d",
                    "--name", "mutillidae",
                    "-p", "8081:80",
                    "citizenstig/nowasp"
                ])
                
                self.console.print("\n[bold green]🎉 Mutillidae II 安裝成功！[/bold green]\n")
                self.console.print("[cyan]訪問地址:[/cyan] http://localhost:8081/mutillidae")
                self.console.print("[cyan]特色:[/cyan] OWASP Top 10 漏洞實例")
                
                choice = self.console.input("\n[yellow]是否現在打開瀏覽器訪問? (y/n): [/yellow]").lower()
                if choice == 'y':
                    import webbrowser
                    webbrowser.open("http://localhost:8081/mutillidae")
            else:
                self.console.print(f"[red]❌ 下載失敗: {result.stderr}[/red]")
                
        except Exception as e:
            self.console.print(f"[red]❌ 安裝失敗: {e}[/red]")
    
    def install_bwapp(self):
        """安裝 bWAPP"""
        self.console.print("\n[bold cyan]📦 安裝 bWAPP (Buggy Web Application)[/bold cyan]\n")
        
        if not self.check_docker():
            self.install_docker_guide()
            return
        
        self.console.print("[yellow]正在下載並啟動 bWAPP...[/yellow]")
        
        try:
            subprocess.run(["docker", "stop", "bwapp"], capture_output=True)
            subprocess.run(["docker", "rm", "bwapp"], capture_output=True)
            
            self.console.print("[dim]執行: docker pull raesene/bwapp[/dim]")
            result = subprocess.run(
                ["docker", "pull", "raesene/bwapp"],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                self.console.print("[green]✅ 下載完成[/green]")
                
                self.console.print("[yellow]正在啟動容器...[/yellow]")
                subprocess.run([
                    "docker", "run", "-d",
                    "--name", "bwapp",
                    "-p", "8082:80",
                    "raesene/bwapp"
                ])
                
                self.console.print("\n[bold green]🎉 bWAPP 安裝成功！[/bold green]\n")
                self.console.print("[cyan]訪問地址:[/cyan] http://localhost:8082")
                self.console.print("[cyan]默認帳號:[/cyan] bee")
                self.console.print("[cyan]默認密碼:[/cyan] bug")
                self.console.print("\n[yellow]提示:[/yellow] 包含100+個Web漏洞")
                
                choice = self.console.input("\n[yellow]是否現在打開瀏覽器訪問? (y/n): [/yellow]").lower()
                if choice == 'y':
                    import webbrowser
                    webbrowser.open("http://localhost:8082")
            else:
                self.console.print(f"[red]❌ 下載失敗: {result.stderr}[/red]")
                
        except Exception as e:
            self.console.print(f"[red]❌ 安裝失敗: {e}[/red]")
    
    def install_all_docker(self):
        """安裝所有Docker環境"""
        self.console.print("\n[bold cyan]📦 批量安裝所有 Docker 環境[/bold cyan]\n")
        
        if not self.check_docker():
            self.install_docker_guide()
            return
        
        environments = [
            ("DVWA", self.install_dvwa),
            ("WebGoat", self.install_webgoat),
            ("Juice Shop", self.install_juice_shop),
            ("Mutillidae II", self.install_mutillidae),
            ("bWAPP", self.install_bwapp),
        ]
        
        self.console.print(f"[yellow]將安裝 {len(environments)} 個環境...[/yellow]\n")
        
        for i, (name, install_func) in enumerate(environments, 1):
            self.console.print(f"\n[cyan]═══ [{i}/{len(environments)}] {name} ═══[/cyan]")
            install_func()
            self.console.print()
        
        self.console.print("\n[bold green]🎉 所有環境安裝完成！[/bold green]\n")
        self.show_all_environments()
    
    def install_recommended(self):
        """安裝推薦組合"""
        self.console.print("\n[bold cyan]📦 安裝推薦組合 (初學者友好)[/bold cyan]\n")
        
        if not self.check_docker():
            self.install_docker_guide()
            return
        
        self.console.print("[yellow]推薦組合包括:[/yellow]")
        self.console.print("  1. DVWA - 最適合初學者")
        self.console.print("  2. Juice Shop - 現代化應用")
        self.console.print()
        
        choice = self.console.input("[yellow]確認安裝? (y/n): [/yellow]").lower()
        if choice == 'y':
            self.console.print("\n[cyan]═══ [1/2] DVWA ═══[/cyan]")
            self.install_dvwa()
            
            self.console.print("\n[cyan]═══ [2/2] Juice Shop ═══[/cyan]")
            self.install_juice_shop()
            
            self.console.print("\n[bold green]🎉 推薦環境安裝完成！[/bold green]\n")
            self.show_all_environments()
    
    def show_all_environments(self):
        """顯示所有已安裝的環境"""
        self.console.print("\n[bold cyan]📋 已安裝的測試環境：[/bold cyan]\n")
        
        try:
            result = subprocess.run(
                ["docker", "ps", "--format", "{{.Names}}\t{{.Ports}}\t{{.Status}}"],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0 and result.stdout.strip():
                table = Table()
                table.add_column("容器名稱", style="cyan")
                table.add_column("訪問地址", style="yellow")
                table.add_column("狀態", style="green")
                
                for line in result.stdout.strip().split('\n'):
                    parts = line.split('\t')
                    if len(parts) >= 3:
                        name = parts[0]
                        ports = parts[1]
                        status = parts[2]
                        
                        # 解析端口
                        url = "N/A"
                        if "80" in ports and "8080" not in ports:
                            url = "http://localhost"
                        elif "8080" in ports:
                            url = "http://localhost:8080"
                        elif "3000" in ports:
                            url = "http://localhost:3000"
                        elif "8081" in ports:
                            url = "http://localhost:8081"
                        elif "8082" in ports:
                            url = "http://localhost:8082"
                        
                        table.add_row(name, url, status)
                
                self.console.print(table)
            else:
                self.console.print("[yellow]暫無運行中的環境[/yellow]")
                
        except Exception as e:
            self.console.print(f"[red]❌ 獲取環境列表失敗: {e}[/red]")
    
    def run(self):
        """運行安裝器"""
        while True:
            self.display_menu()
            
            choice = self.console.input("\n[yellow]請選擇要安裝的環境 (0-10, A, B): [/yellow]").strip().upper()
            
            if choice == '0':
                self.console.print("[green]👋 感謝使用！[/green]")
                break
            elif choice == '1':
                self.install_dvwa()
            elif choice == '2':
                self.install_webgoat()
            elif choice == '3':
                self.install_juice_shop()
            elif choice == '4':
                self.install_mutillidae()
            elif choice == '5':
                self.install_bwapp()
            elif choice == 'A':
                self.install_all_docker()
            elif choice == 'B':
                self.install_recommended()
            elif choice == '9' or choice == '10':
                self.console.print("[yellow]⚠️ 虛擬機環境需要手動下載[/yellow]")
                self.console.print("訪問: https://sourceforge.net/projects/metasploitable/")
            else:
                self.console.print("[red]❌ 無效的選擇[/red]")
            
            self.console.input("\n[dim]按 Enter 繼續...[/dim]")
            self.console.clear()


def main():
    console.print("\n[bold green]🏠 本地測試環境自動安裝器 v1.0[/bold green]\n")
    
    installer = LocalTestEnvironmentInstaller()
    
    try:
        installer.run()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️ 安裝被用戶中斷[/yellow]")
    except Exception as e:
        console.print(f"\n[red]❌ 發生錯誤: {e}[/red]")


if __name__ == "__main__":
    main()

