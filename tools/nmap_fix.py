#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Nmap問題修復工具
解決Nmap路徑問題並提供替代方案
"""

import subprocess
import platform
import os
import sys
from rich.console import Console
from rich.panel import Panel

class NmapFixer:
    def __init__(self):
        self.console = Console()
        
    def check_nmap_installation(self):
        """檢查Nmap是否已安裝"""
        self.console.print("[bold blue]🔍 檢查Nmap安裝狀態...[/bold blue]")
        
        # 嘗試執行nmap命令
        try:
            result = subprocess.run(['nmap', '--version'], 
                                 capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                self.console.print("[green]✅ Nmap已安裝並可用[/green]")
                self.console.print(f"版本資訊: {result.stdout.split()[2]}")
                return True
        except FileNotFoundError:
            pass
            
        self.console.print("[red]❌ Nmap未安裝或不在PATH中[/red]")
        return False
        
    def install_nmap_windows(self):
        """在Windows上安裝Nmap"""
        self.console.print("\n[bold yellow]📥 在Windows上安裝Nmap...[/bold yellow]")
        
        # 提供下載連結
        download_url = "https://nmap.org/dist/nmap-7.94-setup.exe"
        
        self.console.print(f"[bold]請按照以下步驟安裝Nmap:[/bold]")
        self.console.print(f"1. 下載Nmap安裝程式: {download_url}")
        self.console.print("2. 執行安裝程式")
        self.console.print("3. 確保在安裝過程中選擇'Add Nmap to PATH'選項")
        self.console.print("4. 重新啟動命令提示字元")
        self.console.print("5. 執行: nmap --version 確認安裝成功")
        
        return False
        
    def create_nmap_alternative(self):
        """創建Nmap替代方案"""
        self.console.print("\n[bold green]🔧 創建Nmap替代方案...[/bold green]")
        
        # 創建一個簡單的端口掃描替代方案
        alternative_code = '''
import socket
import threading
import time
from concurrent.futures import ThreadPoolExecutor

class SimplePortScanner:
    def __init__(self, target, ports=None):
        self.target = target
        self.ports = ports or range(1, 1025)  # 常用端口
        self.open_ports = []
        
    def scan_port(self, port):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((self.target, port))
            if result == 0:
                service = self.get_service_name(port)
                self.open_ports.append((port, service))
                print(f"✅ 端口 {port} ({service}) 開放")
            sock.close()
        except:
            pass
            
    def get_service_name(self, port):
        services = {
            21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP', 53: 'DNS',
            80: 'HTTP', 110: 'POP3', 143: 'IMAP', 443: 'HTTPS',
            993: 'IMAPS', 995: 'POP3S', 3306: 'MySQL', 3389: 'RDP',
            5432: 'PostgreSQL', 8080: 'HTTP-Proxy', 8443: 'HTTPS-Alt'
        }
        return services.get(port, 'Unknown')
        
    def scan(self):
        print(f"🔍 開始掃描 {self.target}...")
        with ThreadPoolExecutor(max_workers=100) as executor:
            executor.map(self.scan_port, self.ports)
        return self.open_ports

# 使用範例
if __name__ == "__main__":
    scanner = SimplePortScanner("example.com")
    results = scanner.scan()
    print(f"\\n📊 掃描完成，發現 {len(results)} 個開放端口")
'''
        
        # 保存替代方案
        with open('simple_port_scanner.py', 'w', encoding='utf-8') as f:
            f.write(alternative_code)
            
        self.console.print("[green]✅ 已創建簡單端口掃描器: simple_port_scanner.py[/green]")
        self.console.print("使用方法: python simple_port_scanner.py")
        
    def fix_python_nmap(self):
        """修復python-nmap套件"""
        self.console.print("\n[bold yellow]🔧 修復python-nmap套件...[/bold yellow]")
        
        try:
            # 重新安裝python-nmap
            subprocess.run([sys.executable, '-m', 'pip', 'install', '--upgrade', 'python-nmap'])
            self.console.print("[green]✅ python-nmap套件已更新[/green]")
        except Exception as e:
            self.console.print(f"[red]❌ 更新失敗: {e}[/red]")
            
    def create_enhanced_scanner_without_nmap(self):
        """創建不依賴Nmap的增強掃描器"""
        enhanced_code = '''
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
不依賴Nmap的增強掃描器
"""

import requests
import socket
import dns.resolver
import whois
import ssl
import json
import time
import re
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup
from rich.console import Console
from rich.panel import Panel
from concurrent.futures import ThreadPoolExecutor

class EnhancedScannerWithoutNmap:
    def __init__(self, target_url):
        self.target_url = target_url
        self.console = Console()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
    def scan_ports_enhanced(self, ip_address):
        """增強版端口掃描（不依賴Nmap）"""
        common_ports = [
            21, 22, 23, 25, 53, 80, 110, 143, 443, 993, 995,
            3306, 3389, 5432, 8080, 8443, 27017, 6379, 11211
        ]
        
        open_ports = []
        self.console.print(f"\\n[bold green]🔍 增強版端口掃描: {ip_address}[/bold green]")
        
        def scan_single_port(port):
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(2)
                result = sock.connect_ex((ip_address, port))
                if result == 0:
                    service = self.get_service_name(port)
                    banner = self.get_banner(sock)
                    return (port, service, banner)
                sock.close()
            except:
                pass
            return None
            
        with ThreadPoolExecutor(max_workers=50) as executor:
            futures = [executor.submit(scan_single_port, port) for port in common_ports]
            
            for future in futures:
                result = future.result()
                if result:
                    port, service, banner = result
                    open_ports.append({
                        'port': port,
                        'service': service,
                        'banner': banner
                    })
                    self.console.print(f"[green]✅ 端口 {port} ({service}) 開放[/green]")
                    if banner:
                        self.console.print(f"    Banner: {banner}")
                        
        return open_ports
        
    def get_service_name(self, port):
        """獲取端口對應的服務名稱"""
        services = {
            21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP', 53: 'DNS',
            80: 'HTTP', 110: 'POP3', 143: 'IMAP', 443: 'HTTPS',
            993: 'IMAPS', 995: 'POP3S', 3306: 'MySQL', 3389: 'RDP',
            5432: 'PostgreSQL', 8080: 'HTTP-Proxy', 8443: 'HTTPS-Alt',
            27017: 'MongoDB', 6379: 'Redis', 11211: 'Memcached'
        }
        return services.get(port, 'Unknown')
        
    def get_banner(self, sock):
        """獲取服務banner"""
        try:
            sock.send(b"\\r\\n")
            banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
            return banner if banner else None
        except:
            return None
            
    def run_enhanced_scan(self):
        """執行增強掃描"""
        self.console.print(Panel.fit("🔧 增強版掃描器（無Nmap依賴）", style="bold blue"))
        
        # 獲取IP地址
        domain = urlparse(self.target_url).netloc
        try:
            answers = dns.resolver.resolve(domain, 'A')
            ip_address = str(answers[0])
            
            # 執行端口掃描
            open_ports = self.scan_ports_enhanced(ip_address)
            
            # 生成報告
            self.console.print(f"\\n[bold]📊 掃描結果:[/bold]")
            self.console.print(f"目標: {self.target_url}")
            self.console.print(f"IP地址: {ip_address}")
            self.console.print(f"開放端口: {len(open_ports)}個")
            
            for port_info in open_ports:
                self.console.print(f"  {port_info['port']} - {port_info['service']}")
                
        except Exception as e:
            self.console.print(f"[red]❌ 掃描失敗: {e}[/red]")

def main():
    console = Console()
    console.print("[bold blue]增強版掃描器（無Nmap依賴）[/bold blue]")
    
    target_url = input("請輸入目標網址: ").strip()
    if not target_url.startswith(('http://', 'https://')):
        target_url = 'https://' + target_url
        
    scanner = EnhancedScannerWithoutNmap(target_url)
    scanner.run_enhanced_scan()

if __name__ == "__main__":
    main()
'''
        
        with open('enhanced_scanner_no_nmap.py', 'w', encoding='utf-8') as f:
            f.write(enhanced_code)
            
        self.console.print("[green]✅ 已創建無Nmap依賴的增強掃描器: enhanced_scanner_no_nmap.py[/green]")
        
    def run_fix(self):
        """執行修復流程"""
        self.console.print(Panel.fit("🔧 Nmap問題修復工具", style="bold blue"))
        
        # 檢查Nmap安裝
        if not self.check_nmap_installation():
            # 根據作業系統提供安裝指導
            if platform.system() == "Windows":
                self.install_nmap_windows()
            else:
                self.console.print("\n[bold yellow]📥 安裝Nmap:[/bold yellow]")
                self.console.print("Linux: sudo apt-get install nmap")
                self.console.print("macOS: brew install nmap")
                
        # 修復python-nmap套件
        self.fix_python_nmap()
        
        # 創建替代方案
        self.create_nmap_alternative()
        self.create_enhanced_scanner_without_nmap()
        
        self.console.print("\n[bold green]🎉 修復完成！[/bold green]")
        self.console.print("\n[bold]可用的工具:[/bold]")
        self.console.print("1. enhanced_scanner.py - 完整增強掃描器")
        self.console.print("2. enhanced_scanner_no_nmap.py - 無Nmap依賴版本")
        self.console.print("3. simple_port_scanner.py - 簡單端口掃描器")

def main():
    fixer = NmapFixer()
    fixer.run_fix()

if __name__ == "__main__":
    main() 