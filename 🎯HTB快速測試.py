#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎯 HTB 自動攻擊快速測試腳本
用於驗證 HTB 攻擊功能是否正常
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

def test_htb_attacker():
    """測試HTB攻擊器"""
    console.print(Panel.fit(
        "[bold green]🎯 HTB 自動攻擊系統測試[/bold green]\n"
        "[cyan]正在驗證所有模組...[/cyan]",
        border_style="green"
    ))
    
    results = []
    
    # 測試 1: 導入檢查
    console.print("\n[yellow]測試 1: 檢查必要模組導入...[/yellow]")
    try:
        import socket
        import platform
        import hashlib
        import requests
        from rich.progress import Progress
        results.append(("模組導入", "✅ 通過", "green"))
        console.print("[green]✅ 所有必要模組已安裝[/green]")
    except ImportError as e:
        results.append(("模組導入", f"❌ 失敗: {e}", "red"))
        console.print(f"[red]❌ 模組導入失敗: {e}[/red]")
    
    # 測試 2: HTBAutoAttacker 類檢查
    console.print("\n[yellow]測試 2: 檢查 HTBAutoAttacker 類...[/yellow]")
    try:
        from crto_red_team_assistant import HTBAutoAttacker
        results.append(("HTBAutoAttacker", "✅ 通過", "green"))
        console.print("[green]✅ HTBAutoAttacker 類可用[/green]")
    except ImportError as e:
        results.append(("HTBAutoAttacker", f"❌ 失敗: {e}", "red"))
        console.print(f"[red]❌ HTBAutoAttacker 導入失敗: {e}[/red]")
        return
    
    # 測試 3: 創建攻擊器實例
    console.print("\n[yellow]測試 3: 創建攻擊器實例...[/yellow]")
    try:
        attacker = HTBAutoAttacker("127.0.0.1", "1")
        results.append(("實例創建", "✅ 通過", "green"))
        console.print("[green]✅ 攻擊器實例創建成功[/green]")
    except Exception as e:
        results.append(("實例創建", f"❌ 失敗: {e}", "red"))
        console.print(f"[red]❌ 實例創建失敗: {e}[/red]")
        return
    
    # 測試 4: 測試基本方法
    console.print("\n[yellow]測試 4: 測試基本方法...[/yellow]")
    try:
        # 測試服務識別
        service = attacker._identify_service(80)
        assert service == 'http', "服務識別失敗"
        
        # 測試模式名稱
        mode_name = attacker._get_mode_name()
        assert mode_name == '快速攻擊', "模式名稱錯誤"
        
        results.append(("基本方法", "✅ 通過", "green"))
        console.print("[green]✅ 基本方法測試通過[/green]")
    except Exception as e:
        results.append(("基本方法", f"❌ 失敗: {e}", "red"))
        console.print(f"[red]❌ 基本方法測試失敗: {e}[/red]")
    
    # 測試 5: 測試漏洞檢測邏輯
    console.print("\n[yellow]測試 5: 測試漏洞檢測邏輯...[/yellow]")
    try:
        # 這些方法應該可以正常調用而不報錯
        attacker._check_file_upload("http://test.com", 80)
        attacker._check_mysql_weak_password(3306)
        
        results.append(("漏洞檢測", "✅ 通過", "green"))
        console.print("[green]✅ 漏洞檢測邏輯正常[/green]")
    except Exception as e:
        results.append(("漏洞檢測", f"❌ 失敗: {e}", "red"))
        console.print(f"[red]❌ 漏洞檢測失敗: {e}[/red]")
    
    # 顯示測試結果
    console.print("\n" + "="*60)
    table = Table(title="🎯 HTB 攻擊系統測試結果")
    table.add_column("測試項目", style="cyan")
    table.add_column("結果", style="magenta")
    
    for test_name, result, color in results:
        table.add_row(test_name, f"[{color}]{result}[/{color}]")
    
    console.print(table)
    
    # 總結
    passed = sum(1 for _, result, _ in results if "✅" in result)
    total = len(results)
    
    if passed == total:
        console.print(f"\n[bold green]🎉 所有測試通過！({passed}/{total})[/bold green]")
        console.print("[green]HTB 自動攻擊系統已就緒，可以開始使用！[/green]")
    else:
        console.print(f"\n[bold yellow]⚠️ 部分測試失敗 ({passed}/{total})[/bold yellow]")
        console.print("[yellow]請檢查失敗的項目並修復問題[/yellow]")

def show_quick_start_guide():
    """顯示快速開始指南"""
    console.print("\n" + "="*60)
    console.print(Panel(
        "[bold cyan]🚀 快速開始指南[/bold cyan]\n\n"
        "[yellow]1. 啟動主程式:[/yellow]\n"
        "   python crto_red_team_assistant.py\n\n"
        "[yellow]2. 選擇 HTB 攻擊:[/yellow]\n"
        "   選擇選項 14 - HTB自動攻擊\n\n"
        "[yellow]3. 輸入目標 IP:[/yellow]\n"
        "   例如: 10.10.10.100\n\n"
        "[yellow]4. 選擇攻擊模式:[/yellow]\n"
        "   1 - 快速攻擊 (推薦)\n"
        "   2 - 完整攻擊\n"
        "   3 - 自定義攻擊\n\n"
        "[green]更多詳情請查看: 🎯HTB自動攻擊使用說明.md[/green]",
        border_style="cyan"
    ))

def main():
    """主函數"""
    console.print("""
    ╔════════════════════════════════════════╗
    ║   🎯 HTB 自動攻擊系統快速測試       ║
    ║   HackTheBox Auto Attack Tester      ║
    ╚════════════════════════════════════════╝
    """, style="bold green")
    
    # 運行測試
    test_htb_attacker()
    
    # 顯示快速開始指南
    show_quick_start_guide()
    
    console.print("\n[bold cyan]測試完成！按 Enter 鍵退出...[/bold cyan]")
    input()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️ 測試被用戶中斷[/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[red]❌ 測試發生錯誤: {e}[/red]")
        import traceback
        traceback.print_exc()
        sys.exit(1)

