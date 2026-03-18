#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
網路滲透測試工具
用於收集目標網站的各種資訊
"""

import requests
import socket
import dns.resolver
import whois
import ssl
import json
import time
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
import colorama
from colorama import Fore, Back, Style

# 初始化顏色輸出
colorama.init(autoreset=True)

class NetworkReconnaissance:
    def __init__(self, target_url):
        self.target_url = target_url
        self.console = Console()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
    def print_banner(self):
        """顯示工具橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                    網路滲透測試工具 v1.0                      ║
║                     Network Reconnaissance                   ║
╚══════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold blue"))
        
    def get_domain_info(self):
        """獲取域名資訊"""
        try:
            domain = urlparse(self.target_url).netloc
            self.console.print(f"\n[bold green]🔍 域名資訊分析: {domain}[/bold green]")
            
            # DNS解析
            ip_addresses = []
            for record_type in ['A', 'AAAA', 'MX', 'NS', 'TXT']:
                try:
                    answers = dns.resolver.resolve(domain, record_type)
                    for answer in answers:
                        ip_addresses.append(str(answer))
                except:
                    continue
            
            # WHOIS查詢
            try:
                w = whois.whois(domain)
                whois_info = {
                    '註冊商': w.registrar,
                    '創建日期': w.creation_date,
                    '到期日期': w.expiration_date,
                    '狀態': w.status
                }
            except:
                whois_info = {'錯誤': '無法獲取WHOIS資訊'}
                
            return {
                'domain': domain,
                'ip_addresses': ip_addresses,
                'whois': whois_info
            }
        except Exception as e:
            self.console.print(f"[red]❌ 域名資訊獲取失敗: {e}[/red]")
            return None
            
    def scan_ports(self, ip_address):
        """掃描常用端口"""
        common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 993, 995, 3306, 3389, 5432, 8080, 8443]
        open_ports = []
        
        self.console.print(f"\n[bold yellow]🔌 端口掃描: {ip_address}[/bold yellow]")
        
        for port in common_ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((ip_address, port))
                if result == 0:
                    service = self.get_service_name(port)
                    open_ports.append({'port': port, 'service': service})
                    self.console.print(f"[green]✅ 端口 {port} ({service}) 開放[/green]")
                sock.close()
            except:
                continue
                
        return open_ports
        
    def get_service_name(self, port):
        """獲取端口對應的服務名稱"""
        services = {
            21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP', 53: 'DNS',
            80: 'HTTP', 110: 'POP3', 143: 'IMAP', 443: 'HTTPS',
            993: 'IMAPS', 995: 'POP3S', 3306: 'MySQL', 3389: 'RDP',
            5432: 'PostgreSQL', 8080: 'HTTP-Proxy', 8443: 'HTTPS-Alt'
        }
        return services.get(port, 'Unknown')
        
    def check_ssl_certificate(self):
        """檢查SSL證書"""
        try:
            domain = urlparse(self.target_url).netloc
            context = ssl.create_default_context()
            with socket.create_connection((domain, 443)) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()
                    
            cert_info = {
                '主體': dict(x[0] for x in cert['subject']),
                '發行者': dict(x[0] for x in cert['issuer']),
                '有效期至': cert['notAfter'],
                '有效期從': cert['notBefore']
            }
            
            self.console.print(f"\n[bold cyan]🔒 SSL證書資訊:[/bold cyan]")
            for key, value in cert_info.items():
                self.console.print(f"  {key}: {value}")
                
            return cert_info
        except Exception as e:
            self.console.print(f"[red]❌ SSL證書檢查失敗: {e}[/red]")
            return None
            
    def find_admin_panels(self):
        """尋找後台管理介面"""
        admin_paths = [
            '/admin', '/admin.php', '/admin.html', '/administrator',
            '/wp-admin', '/wp-login.php', '/login', '/login.php',
            '/cpanel', '/webmail', '/phpmyadmin', '/mysql',
            '/panel', '/dashboard', '/manage', '/management',
            '/backend', '/admin-panel', '/admincp', '/admin_area'
        ]
        
        found_panels = []
        self.console.print(f"\n[bold magenta]🔍 搜尋後台管理介面...[/bold magenta]")
        
        for path in admin_paths:
            try:
                url = urljoin(self.target_url, path)
                response = self.session.get(url, timeout=5)
                if response.status_code == 200:
                    found_panels.append({
                        'url': url,
                        'status': response.status_code,
                        'title': self.extract_title(response.text)
                    })
                    self.console.print(f"[green]✅ 發現後台: {url}[/green]")
            except:
                continue
                
        return found_panels
        
    def extract_title(self, html_content):
        """提取HTML頁面標題"""
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            title = soup.find('title')
            return title.text.strip() if title else '無標題'
        except:
            return '無標題'
            
    def analyze_web_technologies(self):
        """分析網站技術架構"""
        try:
            response = self.session.get(self.target_url, timeout=10)
            headers = response.headers
            server_info = headers.get('Server', '未知')
            powered_by = headers.get('X-Powered-By', '未知')
            
            # 分析HTML內容
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 尋找框架和技術
            technologies = {
                '伺服器': server_info,
                'Powered-By': powered_by,
                '框架': [],
                'JavaScript庫': [],
                'CSS框架': []
            }
            
            # 檢查常見框架
            if 'wordpress' in response.text.lower():
                technologies['框架'].append('WordPress')
            if 'laravel' in response.text.lower():
                technologies['框架'].append('Laravel')
            if 'django' in response.text.lower():
                technologies['框架'].append('Django')
            if 'react' in response.text.lower():
                technologies['框架'].append('React')
            if 'vue' in response.text.lower():
                technologies['框架'].append('Vue.js')
                
            # 檢查JavaScript庫
            scripts = soup.find_all('script', src=True)
            for script in scripts:
                src = script['src'].lower()
                if 'jquery' in src:
                    technologies['JavaScript庫'].append('jQuery')
                if 'bootstrap' in src:
                    technologies['CSS框架'].append('Bootstrap')
                    
            return technologies
        except Exception as e:
            self.console.print(f"[red]❌ 技術分析失敗: {e}[/red]")
            return None
            
    def generate_report(self, data):
        """生成詳細報告"""
        self.console.print(f"\n[bold red]📊 滲透測試報告[/bold red]")
        self.console.print("=" * 60)
        
        # 域名資訊
        if data.get('domain_info'):
            self.console.print(f"\n[bold]🌐 目標域名: {data['domain_info']['domain']}[/bold]")
            self.console.print(f"IP地址: {', '.join(data['domain_info']['ip_addresses'])}")
            
        # 開放端口
        if data.get('open_ports'):
            self.console.print(f"\n[bold]🔌 開放端口:[/bold]")
            for port_info in data['open_ports']:
                self.console.print(f"  {port_info['port']} - {port_info['service']}")
                
        # 後台管理介面
        if data.get('admin_panels'):
            self.console.print(f"\n[bold]🔐 發現的後台管理介面:[/bold]")
            for panel in data['admin_panels']:
                self.console.print(f"  {panel['url']} - {panel['title']}")
                
        # 技術架構
        if data.get('technologies'):
            self.console.print(f"\n[bold]⚙️ 技術架構:[/bold]")
            tech = data['technologies']
            self.console.print(f"  伺服器: {tech['伺服器']}")
            self.console.print(f"  框架: {', '.join(tech['框架']) if tech['框架'] else '未知'}")
            self.console.print(f"  JavaScript庫: {', '.join(tech['JavaScript庫']) if tech['JavaScript庫'] else '無'}")
            
    def run_full_scan(self):
        """執行完整掃描"""
        self.print_banner()
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console
        ) as progress:
            
            # 域名資訊
            task = progress.add_task("分析域名資訊...", total=None)
            domain_info = self.get_domain_info()
            progress.update(task, completed=True)
            
            # IP地址和端口掃描
            if domain_info and domain_info['ip_addresses']:
                task = progress.add_task("掃描端口...", total=None)
                open_ports = self.scan_ports(domain_info['ip_addresses'][0])
                progress.update(task, completed=True)
            else:
                open_ports = []
                
            # SSL證書檢查
            task = progress.add_task("檢查SSL證書...", total=None)
            ssl_info = self.check_ssl_certificate()
            progress.update(task, completed=True)
            
            # 後台管理介面搜尋
            task = progress.add_task("搜尋後台管理介面...", total=None)
            admin_panels = self.find_admin_panels()
            progress.update(task, completed=True)
            
            # 技術架構分析
            task = progress.add_task("分析技術架構...", total=None)
            technologies = self.analyze_web_technologies()
            progress.update(task, completed=True)
            
        # 生成報告
        scan_data = {
            'domain_info': domain_info,
            'open_ports': open_ports,
            'ssl_info': ssl_info,
            'admin_panels': admin_panels,
            'technologies': technologies
        }
        
        self.generate_report(scan_data)
        
        # 保存報告到文件
        self.save_report(scan_data)
        
    def save_report(self, data):
        """保存報告到文件"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"recon_report_{timestamp}.json"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2, default=str)
            self.console.print(f"\n[green]✅ 報告已保存到: {filename}[/green]")
        except Exception as e:
            self.console.print(f"[red]❌ 保存報告失敗: {e}[/red]")

def main():
    """主函數"""
    console = Console()
    
    console.print("[bold blue]網路滲透測試工具[/bold blue]")
    console.print("請輸入目標網址 (例如: https://example.com):")
    
    target_url = input("> ").strip()
    
    if not target_url:
        console.print("[red]❌ 請輸入有效的網址[/red]")
        return
        
    if not target_url.startswith(('http://', 'https://')):
        target_url = 'https://' + target_url
        
    try:
        recon = NetworkReconnaissance(target_url)
        recon.run_full_scan()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️ 掃描已中斷[/yellow]")
    except Exception as e:
        console.print(f"[red]❌ 掃描失敗: {e}[/red]")

if __name__ == "__main__":
    main() 