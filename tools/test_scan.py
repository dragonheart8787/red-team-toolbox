#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速測試腳本
用於測試網路滲透工具的基本功能
"""

import requests
import socket
import dns.resolver
from rich.console import Console
from rich.panel import Panel

def test_basic_functionality():
    """測試基本功能"""
    console = Console()
    
    console.print(Panel.fit("🧪 網路滲透工具測試", style="bold blue"))
    
    # 測試目標
    test_url = "https://example.com"
    console.print(f"\n[bold green]測試目標: {test_url}[/bold green]")
    
    try:
        # 測試網路連接
        console.print("\n[bold]1. 測試網路連接...[/bold]")
        response = requests.get(test_url, timeout=10)
        console.print(f"[green]✅ 網路連接正常 (狀態碼: {response.status_code})[/green]")
        
        # 測試DNS解析
        console.print("\n[bold]2. 測試DNS解析...[/bold]")
        domain = "example.com"
        answers = dns.resolver.resolve(domain, 'A')
        for answer in answers:
            console.print(f"[green]✅ DNS解析成功: {domain} -> {answer}[/green]")
            
        # 測試端口掃描
        console.print("\n[bold]3. 測試端口掃描...[/bold]")
        test_ip = "93.184.216.34"  # example.com的IP
        test_ports = [80, 443]
        
        for port in test_ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(2)
                result = sock.connect_ex((test_ip, port))
                if result == 0:
                    service = "HTTP" if port == 80 else "HTTPS"
                    console.print(f"[green]✅ 端口 {port} ({service}) 開放[/green]")
                sock.close()
            except:
                console.print(f"[yellow]⚠️ 端口 {port} 測試失敗[/yellow]")
                
        # 測試SSL證書
        console.print("\n[bold]4. 測試SSL證書...[/bold]")
        import ssl
        context = ssl.create_default_context()
        try:
            with socket.create_connection((domain, 443)) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()
                    console.print(f"[green]✅ SSL證書有效[/green]")
                    console.print(f"  主體: {dict(x[0] for x in cert['subject'])}")
        except Exception as e:
            console.print(f"[yellow]⚠️ SSL證書測試失敗: {e}[/yellow]")
            
        console.print(f"\n[bold green]🎉 所有基本功能測試完成！[/bold green]")
        console.print(f"\n[bold]下一步:[/bold]")
        console.print(f"  基本掃描: python network_recon.py")
        console.print(f"  進階掃描: python advanced_scanner.py")
        
    except Exception as e:
        console.print(f"[red]❌ 測試失敗: {e}[/red]")

if __name__ == "__main__":
    test_basic_functionality() 