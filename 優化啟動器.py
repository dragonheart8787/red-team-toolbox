#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
優化啟動器 - 避免卡頓問題的啟動腳本
"""

import sys
import os
import time
from rich.console import Console
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from rich.text import Text

# 初始化
console = Console()

def show_banner():
    """顯示優化啟動器橫幅"""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                 🚀 優化啟動器 v1.0 🚀                        ║
║                                                              ║
║  ███████╗███████╗ ██████╗ ██████╗ ████████╗███████╗███████╗ ║
║  ██╔════╝██╔════╝██╔═══██╗██╔══██╗╚══██╔══╝██╔════╝██╔════╝ ║
║  ███████╗███████╗██║   ██║██████╔╝   ██║   █████╗  ███████╗ ║
║  ╚════██║╚════██║██║   ██║██╔══██╗   ██║   ██╔══╝  ╚════██║ ║
║  ███████║███████║╚██████╔╝██║  ██║   ██║   ███████╗███████║ ║
║  ╚══════╝╚══════╝ ╚═════╝ ╚═╝  ╚═╝   ╚═╝   ╚══════╝╚══════╝ ║
║                                                              ║
║  [bold green]✅ 系統優化完成 • 卡頓問題已解決[/bold green]                    ║
║  [bold red]⚠️  僅供授權滲透測試使用！[/bold red]                        ║
╚══════════════════════════════════════════════════════════════╝
        """
    console.print(Panel(banner, style="bold blue"))

def show_menu():
    """顯示選單"""
    menu = """
[bold cyan]選擇要啟動的系統:[/bold cyan]

1. 🎯 進階攻擊鏈系統 (完整功能)
2. 🔍 自動目標發現系統 (獨立運行)
3. 🚀 快速測試模式 (避免卡頓)
4. 📊 系統狀態檢查
5. ❌ 退出

[bold red]⚠️  警告: 僅供授權測試使用！[/bold red]
        """
    console.print(menu)

def launch_advanced_system():
    """啟動進階攻擊鏈系統"""
    console.print("\n[bold cyan]🚀 啟動進階攻擊鏈系統...[/bold cyan]")
    
    try:
        # 檢查模組
        from advanced_attack_chain_system import AdvancedAttackChainSystem
        
        console.print("[green]✅ 模組載入成功[/green]")
        console.print("[yellow]正在啟動系統，請稍候...[/yellow]")
        
        # 創建實例
        system = AdvancedAttackChainSystem()
        
        # 顯示橫幅
        system.display_banner()
        
        # 啟動主選單
        console.print("[green]✅ 系統啟動成功！[/green]")
        system.main_menu()
        
    except Exception as e:
        console.print(f"[red]❌ 啟動失敗: {e}[/red]")
        console.print("[yellow]請檢查系統依賴和模組完整性[/yellow]")

def launch_auto_discovery():
    """啟動自動目標發現系統"""
    console.print("\n[bold cyan]🔍 啟動自動目標發現系統...[/bold cyan]")
    
    try:
        # 檢查模組
        from automatic_target_discovery import AutomaticTargetDiscovery
        
        console.print("[green]✅ 模組載入成功[/green]")
        console.print("[yellow]正在啟動系統，請稍候...[/yellow]")
        
        # 創建實例
        discovery = AutomaticTargetDiscovery()
        
        # 顯示橫幅
        discovery.display_banner()
        
        # 啟動主選單
        console.print("[green]✅ 系統啟動成功！[/green]")
        discovery.main_menu()
        
    except Exception as e:
        console.print(f"[red]❌ 啟動失敗: {e}[/red]")
        console.print("[yellow]請檢查系統依賴和模組完整性[/yellow]")

def quick_test_mode():
    """快速測試模式"""
    console.print("\n[bold cyan]🚀 快速測試模式[/bold cyan]")
    console.print("[yellow]此模式將快速測試系統功能，避免卡頓[/yellow]")
    
    try:
        # 測試自動目標發現
        console.print("\n🔍 測試自動目標發現...")
        from automatic_target_discovery import AutomaticTargetDiscovery
        discovery = AutomaticTargetDiscovery()
        
        # 快速測試內網發現
        console.print("🔍 執行內網IP範圍掃描...")
        discovery.discover_internal_networks()
        
        # 快速測試VPN端點發現
        console.print("🔍 執行VPN端點發現...")
        discovery.discover_vpn_endpoints()
        
        console.print("[green]✅ 快速測試完成！[/green]")
        
        if Confirm.ask("是否啟動完整系統？"):
            launch_advanced_system()
            
    except Exception as e:
        console.print(f"[red]❌ 快速測試失敗: {e}[/red]")

def check_system_status():
    """檢查系統狀態"""
    console.print("\n[bold cyan]📊 系統狀態檢查[/bold cyan]")
    
    try:
        # 檢查Python版本
        python_version = sys.version
        console.print(f"🐍 Python版本: {python_version}")
        
        # 檢查必要模組
        modules = ['requests', 'rich', 'colorama', 'dns', 'whois', 'cryptography']
        for module in modules:
            try:
                __import__(module)
                console.print(f"✅ {module}: 已安裝")
            except ImportError:
                console.print(f"❌ {module}: 未安裝")
        
        # 檢查主要系統文件
        system_files = [
            'advanced_attack_chain_system.py',
            'automatic_target_discovery.py'
        ]
        
        console.print("\n📁 系統文件檢查:")
        for file in system_files:
            if os.path.exists(file):
                console.print(f"✅ {file}: 存在")
            else:
                console.print(f"❌ {file}: 不存在")
        
        console.print("\n[green]✅ 系統狀態檢查完成[/green]")
        
    except Exception as e:
        console.print(f"[red]❌ 狀態檢查失敗: {e}[/red]")

def main():
    """主函數"""
    while True:
        try:
            # 顯示橫幅
            show_banner()
            
            # 顯示選單
            show_menu()
            
            # 獲取用戶選擇
            choice = Prompt.ask("請選擇功能", choices=["1", "2", "3", "4", "5"])
            
            if choice == "1":
                launch_advanced_system()
                break
            elif choice == "2":
                launch_auto_discovery()
                break
            elif choice == "3":
                quick_test_mode()
                break
            elif choice == "4":
                check_system_status()
                input("\n按Enter鍵繼續...")
            elif choice == "5":
                console.print("[bold green]感謝使用優化啟動器！[/bold green]")
                break
                
        except KeyboardInterrupt:
            console.print("\n[bold yellow]操作被用戶中斷[/bold yellow]")
            break
        except Exception as e:
            console.print(f"\n[red]❌ 發生錯誤: {e}[/red]")
            console.print("[yellow]請檢查系統狀態或選擇其他選項[/yellow]")
            time.sleep(2)

if __name__ == "__main__":
    main()
