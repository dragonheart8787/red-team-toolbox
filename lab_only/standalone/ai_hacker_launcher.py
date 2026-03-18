#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI駭客系統整合啟動器 v1.0
整合WormGPT、FraudGPT和DarkGPT三大AI駭客系統
"""

import os
import sys
import subprocess
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
import colorama
from colorama import Fore, Back, Style

# 初始化顏色輸出
colorama.init(autoreset=True)

class AIHackerLauncher:
    def __init__(self):
        self.console = Console()
        self.ai_systems = {
            '1': {
                'name': 'WormGPT',
                'description': '自動化漏洞利用、代碼生成和攻擊鏈構建',
                'file': 'wormgpt_ai_hacker.py',
                'features': [
                    '自動化漏洞利用',
                    '智能代碼生成',
                    '攻擊鏈構建',
                    '載荷優化',
                    '反檢測技術',
                    '持久化機制',
                    '橫向移動',
                    '資料竊取'
                ]
            },
            '2': {
                'name': 'FraudGPT',
                'description': '欺詐攻擊、社會工程學和身份盜竊',
                'file': 'fraudgpt_ai_hacker.py',
                'features': [
                    '欺詐攻擊自動化',
                    '社會工程學攻擊',
                    '身份盜竊技術',
                    '釣魚攻擊生成',
                    '假網站克隆',
                    '憑證竊取',
                    '金融詐騙',
                    '資料偽造'
                ]
            },
            '3': {
                'name': 'DarkGPT',
                'description': '暗網攻擊、匿名技術和隱秘攻擊',
                'file': 'darkgpt_ai_hacker.py',
                'features': [
                    '暗網攻擊自動化',
                    '匿名技術實現',
                    '隱秘攻擊技術',
                    '加密通信',
                    '匿名網路',
                    '隱藏身份',
                    '暗網市場',
                    '隱秘交易'
                ]
            }
        }
        
    def print_banner(self):
        """顯示工具橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                AI駭客系統整合啟動器 v1.0                      ║
║              AI Hacker System Launcher                      ║
║                                                              ║
║  三大AI駭客系統:                                              ║
║  • WormGPT - 自動化漏洞利用與攻擊鏈構建                      ║
║  • FraudGPT - 欺詐攻擊與社會工程學                          ║
║  • DarkGPT - 暗網攻擊與匿名技術                              ║
║                                                              ║
║  選擇您要使用的AI駭客系統來駭入指定目標                      ║
╚══════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold red"))
        
    def show_menu(self):
        """顯示選單"""
        self.console.print(f"\n[bold cyan]🤖 請選擇AI駭客系統:[/bold cyan]")
        
        table = Table(title="AI駭客系統選單")
        table.add_column("編號", style="cyan", justify="center")
        table.add_column("系統名稱", style="green")
        table.add_column("描述", style="yellow")
        
        for key, system in self.ai_systems.items():
            table.add_row(key, system['name'], system['description'])
            
        self.console.print(table)
        
        # 顯示詳細功能
        self.console.print(f"\n[bold yellow]📋 詳細功能說明:[/bold yellow]")
        for key, system in self.ai_systems.items():
            self.console.print(f"\n[bold green]{key}. {system['name']}[/bold green]")
            for feature in system['features']:
                self.console.print(f"   • {feature}")
                
    def get_user_choice(self):
        """獲取用戶選擇"""
        while True:
            choice = input(f"\n請輸入選擇 (1-3): ").strip()
            
            if choice in self.ai_systems:
                return choice
            else:
                self.console.print(f"[red]❌ 無效選擇，請輸入1-3[/red]")
                
    def get_target(self):
        """獲取攻擊目標"""
        self.console.print(f"\n[bold cyan]🎯 請輸入攻擊目標:[/bold cyan]")
        
        target = input("目標URL (例如: http://example.com): ").strip()
        
        if not target:
            self.console.print(f"[red]❌ 請輸入有效的目標URL[/red]")
            return None
            
        return target
        
    def launch_ai_system(self, choice, target):
        """啟動AI駭客系統"""
        system = self.ai_systems[choice]
        
        self.console.print(f"\n[bold green]🚀 啟動 {system['name']}...[/bold green]")
        self.console.print(f"[yellow]目標: {target}[/yellow]")
        self.console.print(f"[yellow]描述: {system['description']}[/yellow]")
        
        # 檢查文件是否存在
        if not os.path.exists(system['file']):
            self.console.print(f"[red]❌ 找不到 {system['file']} 文件[/red]")
            return False
            
        try:
            # 啟動AI駭客系統
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=self.console
            ) as progress:
                task = progress.add_task(f"啟動 {system['name']}...", total=None)
                
                # 執行AI駭客系統
                result = subprocess.run([
                    sys.executable, 
                    system['file']
                ], capture_output=True, text=True)
                
                progress.update(task, completed=True)
                
                if result.returncode == 0:
                    self.console.print(f"[green]✅ {system['name']} 執行完成![/green]")
                    return True
                else:
                    self.console.print(f"[red]❌ {system['name']} 執行失敗[/red]")
                    if result.stderr:
                        self.console.print(f"[red]錯誤信息: {result.stderr}[/red]")
                    return False
                    
        except KeyboardInterrupt:
            self.console.print(f"\n[yellow]⚠️ {system['name']} 執行已中斷[/yellow]")
            return False
        except Exception as e:
            self.console.print(f"\n[red]❌ {system['name']} 執行失敗: {e}[/red]")
            return False
            
    def show_system_info(self, choice):
        """顯示系統詳細信息"""
        system = self.ai_systems[choice]
        
        self.console.print(f"\n[bold cyan]📊 {system['name']} 系統信息[/bold cyan]")
        
        info_table = Table(title=f"{system['name']} 詳細信息")
        info_table.add_column("項目", style="cyan")
        info_table.add_column("內容", style="green")
        
        info_table.add_row("系統名稱", system['name'])
        info_table.add_row("描述", system['description'])
        info_table.add_row("文件", system['file'])
        info_table.add_row("功能數量", str(len(system['features'])))
        
        self.console.print(info_table)
        
        self.console.print(f"\n[bold yellow]🔧 主要功能:[/bold yellow]")
        for i, feature in enumerate(system['features'], 1):
            self.console.print(f"   {i}. {feature}")
            
    def show_usage_tips(self):
        """顯示使用提示"""
        self.console.print(f"\n[bold cyan]💡 使用提示:[/bold cyan]")
        
        tips = [
            "• 確保目標URL格式正確 (例如: http://example.com)",
            "• 建議在測試環境中使用",
            "• 遵守當地法律法規",
            "• 僅用於授權的滲透測試",
            "• 注意保護個人隱私",
            "• 定期更新系統和工具"
        ]
        
        for tip in tips:
            self.console.print(f"[yellow]{tip}[/yellow]")
            
    def show_safety_warning(self):
        """顯示安全警告"""
        warning = """
⚠️  重要安全警告 ⚠️

此工具僅供授權的滲透測試使用。使用者需對自己的行為負責，
並遵守當地的網路安全法規。請勿用於非法活動。

使用前請確保：
• 已獲得目標系統的授權
• 了解相關法律法規
• 在安全的測試環境中使用
• 保護敏感信息的安全
        """
        
        self.console.print(Panel(warning, style="bold red"))
        
    def run(self):
        """運行啟動器"""
        self.print_banner()
        
        # 顯示安全警告
        self.show_safety_warning()
        
        # 確認繼續
        confirm = input("\n是否繼續? (y/N): ").strip().lower()
        if confirm != 'y':
            self.console.print(f"\n[yellow]⚠️ 已取消操作[/yellow]")
            return
            
        while True:
            try:
                # 顯示選單
                self.show_menu()
                
                # 獲取用戶選擇
                choice = self.get_user_choice()
                
                # 顯示系統信息
                self.show_system_info(choice)
                
                # 獲取目標
                target = self.get_target()
                if not target:
                    continue
                    
                # 確認攻擊
                system = self.ai_systems[choice]
                confirm = input(f"\n確認使用 {system['name']} 攻擊 {target}? (y/N): ").strip().lower()
                if confirm != 'y':
                    self.console.print(f"\n[yellow]⚠️ 已取消攻擊[/yellow]")
                    continue
                    
                # 啟動AI駭客系統
                success = self.launch_ai_system(choice, target)
                
                if success:
                    self.console.print(f"\n[bold green]✅ 攻擊完成![/bold green]")
                else:
                    self.console.print(f"\n[red]❌ 攻擊失敗[/red]")
                    
                # 詢問是否繼續
                continue_choice = input("\n是否繼續使用其他AI駭客系統? (y/N): ").strip().lower()
                if continue_choice != 'y':
                    break
                    
            except KeyboardInterrupt:
                self.console.print(f"\n[yellow]⚠️ 操作已中斷[/yellow]")
                break
            except Exception as e:
                self.console.print(f"\n[red]❌ 發生錯誤: {e}[/red]")
                break
                
        # 顯示使用提示
        self.show_usage_tips()
        
        self.console.print(f"\n[bold green]👋 感謝使用AI駭客系統整合啟動器![/bold green]")

def main():
    """主函數"""
    launcher = AIHackerLauncher()
    launcher.run()

if __name__ == "__main__":
    main() 