#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🏠 本地測試功能快速驗證腳本
Quick verification script for local test feature
"""

import socket
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

def check_port(port):
    """檢查端口是否開放"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        return result == 0
    except:
        return False

def main():
    console.print(Panel.fit(
        "[bold green]🏠 本地測試環境檢查[/bold green]\n"
        "[cyan]Checking Local Test Environment[/cyan]",
        border_style="green"
    ))
    
    # 檢測常見測試端口
    test_ports = {
        80: "HTTP/DVWA",
        443: "HTTPS",
        8080: "HTTP-Alt/WebGoat",
        8443: "HTTPS-Alt",
        3000: "Juice Shop",
        3306: "MySQL",
        5432: "PostgreSQL",
        6379: "Redis",
        27017: "MongoDB",
        9200: "Elasticsearch",
    }
    
    console.print("\n[yellow]🔍 正在掃描本地端口...[/yellow]\n")
    
    results = []
    for port, service in test_ports.items():
        is_open = check_port(port)
        results.append({
            'port': port,
            'service': service,
            'status': is_open
        })
        
        if is_open:
            console.print(f"[green]✅ 端口 {port:5d} - {service:20s} [在線][/green]")
        else:
            console.print(f"[dim]⚪ 端口 {port:5d} - {service:20s} [離線][/dim]")
    
    # 統計
    open_count = sum(1 for r in results if r['status'])
    console.print(f"\n[bold cyan]📊 統計結果[/bold cyan]")
    console.print(f"[yellow]• 總共掃描: {len(results)} 個端口[/yellow]")
    console.print(f"[green]• 在線服務: {open_count} 個[/green]")
    console.print(f"[dim]• 離線服務: {len(results) - open_count} 個[/dim]")
    
    # 建議
    console.print(f"\n[bold cyan]💡 測試建議[/bold cyan]")
    
    if open_count > 0:
        console.print("[green]✅ 檢測到本地測試環境，可以開始測試！[/green]")
        console.print("\n[yellow]啟動主程式:[/yellow]")
        console.print("[cyan]  python crto_red_team_assistant.py[/cyan]")
        console.print("[cyan]  然後選擇: 15 (本地測試)[/cyan]")
    else:
        console.print("[yellow]⚠️ 未檢測到本地測試環境[/yellow]")
        console.print("\n[cyan]您可以:[/cyan]")
        console.print("1. 啟動 Docker 測試容器:")
        console.print("   [dim]docker run -d -p 80:80 vulnerables/web-dvwa[/dim]")
        console.print("   [dim]docker run -d -p 8080:8080 webgoat/webgoat[/dim]")
        console.print("   [dim]docker run -d -p 3000:3000 bkimminich/juice-shop[/dim]")
        console.print("\n2. 使用測試環境管理器:")
        console.print("   [dim]python 🎓合法測試環境管理器.py[/dim]")
        console.print("\n3. 手動指定目標測試")
    
    # 功能驗證
    console.print(f"\n[bold cyan]🔧 功能驗證[/bold cyan]")
    
    try:
        import crto_red_team_assistant
        console.print("[green]✅ 主程式模組可用[/green]")
        
        # 檢查新功能是否存在
        if hasattr(crto_red_team_assistant, 'CRTORedTeamAssistant'):
            console.print("[green]✅ CRTORedTeamAssistant 類存在[/green]")
            
            # 檢查本地測試方法
            from crto_red_team_assistant import CRTORedTeamAssistant
            if hasattr(CRTORedTeamAssistant, 'local_test_menu'):
                console.print("[green]✅ local_test_menu 方法存在[/green]")
            else:
                console.print("[red]❌ local_test_menu 方法不存在[/red]")
        else:
            console.print("[red]❌ CRTORedTeamAssistant 類不存在[/red]")
        
        console.print("\n[bold green]🎉 本地測試功能已就緒！[/bold green]")
        
    except Exception as e:
        console.print(f"[red]❌ 功能驗證失敗: {e}[/red]")
        console.print("[yellow]⚠️ 請確保在正確的目錄中運行此腳本[/yellow]")
    
    # 下一步
    console.print(f"\n[bold cyan]🚀 下一步[/bold cyan]")
    console.print("[yellow]1.[/yellow] 運行主程式: [cyan]python crto_red_team_assistant.py[/cyan]")
    console.print("[yellow]2.[/yellow] 選擇選項: [cyan]15[/cyan]")
    console.print("[yellow]3.[/yellow] 開始測試本地環境")
    
    console.print(f"\n[dim]查看詳細說明: 🏠本地测试使用说明.txt[/dim]\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️ 測試被用戶中斷[/yellow]")
    except Exception as e:
        console.print(f"[red]❌ 錯誤: {e}[/red]")

