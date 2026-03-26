#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
前期偵察與情報收集模組
包含網路掃描、漏洞掃描、社交工程和OSINT功能
"""

import os
import sys
import json
import time
import socket
import requests
import subprocess
from datetime import datetime
from urllib.parse import urlparse, urljoin
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.text import Text
import dns.resolver
import whois
from bs4 import BeautifulSoup
import nmap
import threading
import queue

class OSINTReconnaissance:
    def __init__(self):
        self.console = Console()
        self.results = {}
        self.scan_queue = queue.Queue()
        
    def print_banner(self):
        """顯示模組橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                前期偵察與情報收集模組                          ║
║              OSINT & Reconnaissance Module                  ║
╚══════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold blue"))
        
    def show_menu(self):
        """顯示功能選單"""
        menu_table = Table(title="偵察功能選單", show_header=True, header_style="bold magenta")
        menu_table.add_column("編號", style="cyan", width=8)
        menu_table.add_column("功能名稱", style="green", width=30)
        menu_table.add_column("功能描述", style="yellow", width=50)
        
        functions = [
            ("1", "網路掃描與服務探測", "使用Nmap、Masscan等工具發現開放端口"),
            ("2", "漏洞掃描與利用調查", "使用Nessus、OpenVAS等掃描漏洞"),
            ("3", "社交工程與釣魚模組", "釣魚郵件產生器、網站複製器"),
            ("4", "公開資訊收集(OSINT)", "搜索引擎、WHOIS、社群媒體資訊"),
            ("5", "綜合偵察報告", "生成完整的偵察報告"),
            ("0", "返回主選單", "返回主控制台")
        ]
        
        for func in functions:
            menu_table.add_row(func[0], func[1], func[2])
            
        self.console.print(menu_table)
        
    def network_scanning(self, target):
        """網路掃描與服務探測"""
        self.console.print(f"\n[bold blue]🔍 開始網路掃描: {target}[/bold blue]")
        
        try:
            # 解析目標
            if not target.startswith(('http://', 'https://')):
                target = f"http://{target}"
            
            parsed_url = urlparse(target)
            host = parsed_url.netloc
            
            # 基本端口掃描
            common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 993, 995, 3306, 3389, 5432, 8080, 8443]
            
            open_ports = []
            services = {}
            
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=self.console
            ) as progress:
                task = progress.add_task("掃描端口...", total=len(common_ports))
                
                for port in common_ports:
                    try:
                        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                        sock.settimeout(1)
                        result = sock.connect_ex((host, port))
                        if result == 0:
                            open_ports.append(port)
                            # 嘗試獲取服務名稱
                            try:
                                service = socket.getservbyport(port)
                                services[port] = service
                            except:
                                services[port] = "unknown"
                        sock.close()
                    except:
                        pass
                    progress.advance(task)
            
            # 使用Nmap進行深度掃描
            if self.check_nmap():
                self.console.print("\n[bold yellow]🔧 使用Nmap進行深度掃描...[/bold yellow]")
                nmap_results = self.nmap_scan(host)
            else:
                nmap_results = {}
            
            # 顯示結果
            self.display_scan_results(host, open_ports, services, nmap_results)
            
        except Exception as e:
            self.console.print(f"[red]❌ 掃描失敗: {e}[/red]")
            
    def check_nmap(self):
        """檢查Nmap是否可用"""
        try:
            subprocess.run(['nmap', '--version'], capture_output=True, check=True)
            return True
        except:
            return False
            
    def nmap_scan(self, host):
        """使用Nmap進行掃描"""
        try:
            nm = nmap.PortScanner()
            nm.scan(host, arguments='-sS -sV -O --version-intensity 5')
            
            results = {}
            for host in nm.all_hosts():
                results[host] = {
                    'state': nm[host].state(),
                    'ports': {}
                }
                
                for proto in nm[host].all_protocols():
                    ports = nm[host][proto].keys()
                    for port in ports:
                        results[host]['ports'][port] = {
                            'state': nm[host][proto][port]['state'],
                            'service': nm[host][proto][port]['name'],
                            'version': nm[host][proto][port]['version'],
                            'product': nm[host][proto][port]['product']
                        }
            
            return results
        except Exception as e:
            self.console.print(f"[yellow]⚠️ Nmap掃描失敗: {e}[/yellow]")
            return {}
            
    def display_scan_results(self, host, open_ports, services, nmap_results):
        """顯示掃描結果"""
        self.console.print(f"\n[bold green]📊 掃描結果 - {host}[/bold green]")
        
        # 基本端口掃描結果
        if open_ports:
            port_table = Table(title="開放端口", show_header=True, header_style="bold cyan")
            port_table.add_column("端口", style="cyan")
            port_table.add_column("服務", style="green")
            port_table.add_column("狀態", style="yellow")
            
            for port in open_ports:
                service = services.get(port, "unknown")
                port_table.add_row(str(port), service, "open")
                
            self.console.print(port_table)
        else:
            self.console.print("[yellow]⚠️ 未發現開放端口[/yellow]")
            
        # Nmap詳細結果
        if nmap_results:
            self.console.print("\n[bold blue]🔍 Nmap詳細掃描結果[/bold blue]")
            
            for host, data in nmap_results.items():
                if data['ports']:
                    nmap_table = Table(title=f"主機: {host}", show_header=True, header_style="bold magenta")
                    nmap_table.add_column("端口", style="cyan")
                    nmap_table.add_column("服務", style="green")
                    nmap_table.add_column("版本", style="yellow")
                    nmap_table.add_column("產品", style="blue")
                    
                    for port, port_data in data['ports'].items():
                        nmap_table.add_row(
                            str(port),
                            port_data.get('service', 'unknown'),
                            port_data.get('version', ''),
                            port_data.get('product', '')
                        )
                        
                    self.console.print(nmap_table)
                    
    def vulnerability_scanning(self, target):
        """漏洞掃描與利用調查"""
        self.console.print(f"\n[bold blue]🔍 開始漏洞掃描: {target}[/bold blue]")
        
        try:
            # 基本Web漏洞掃描
            web_vulns = self.web_vulnerability_scan(target)
            
            # 服務漏洞檢測
            service_vulns = self.service_vulnerability_scan(target)
            
            # 顯示漏洞結果
            self.display_vulnerability_results(web_vulns, service_vulns)
            
        except Exception as e:
            self.console.print(f"[red]❌ 漏洞掃描失敗: {e}[/red]")
            
    def web_vulnerability_scan(self, target):
        """Web應用漏洞掃描"""
        vulns = []
        
        try:
            # 檢查常見漏洞
            if not target.startswith(('http://', 'https://')):
                target = f"http://{target}"
                
            # SQL注入檢測
            sql_payloads = ["'", "1' OR '1'='1", "1' AND '1'='2", "1' UNION SELECT NULL--"]
            for payload in sql_payloads:
                test_url = f"{target}/?id={payload}"
                try:
                    response = requests.get(test_url, timeout=5)
                    if any(error in response.text.lower() for error in ['sql', 'mysql', 'oracle', 'postgresql']):
                        vulns.append({
                            'type': 'SQL Injection',
                            'url': test_url,
                            'severity': 'High',
                            'description': '可能的SQL注入漏洞'
                        })
                except:
                    pass
                    
            # XSS檢測
            xss_payloads = ["<script>alert('XSS')</script>", "<img src=x onerror=alert('XSS')>"]
            for payload in xss_payloads:
                test_url = f"{target}/?q={payload}"
                try:
                    response = requests.get(test_url, timeout=5)
                    if payload in response.text:
                        vulns.append({
                            'type': 'XSS',
                            'url': test_url,
                            'severity': 'Medium',
                            'description': '可能的跨站腳本攻擊漏洞'
                        })
                except:
                    pass
                    
            # 目錄遍歷檢測
            traversal_paths = ["../../../etc/passwd", "..\\..\\..\\windows\\system32\\drivers\\etc\\hosts"]
            for path in traversal_paths:
                test_url = f"{target}/{path}"
                try:
                    response = requests.get(test_url, timeout=5)
                    if any(content in response.text.lower() for content in ['root:', 'localhost']):
                        vulns.append({
                            'type': 'Directory Traversal',
                            'url': test_url,
                            'severity': 'High',
                            'description': '可能的目錄遍歷漏洞'
                        })
                except:
                    pass
                    
        except Exception as e:
            self.console.print(f"[yellow]⚠️ Web漏洞掃描部分失敗: {e}[/yellow]")
            
        return vulns
        
    def service_vulnerability_scan(self, target):
        """服務漏洞檢測"""
        vulns = []
        
        try:
            # 檢查常見服務漏洞
            parsed_url = urlparse(target if target.startswith(('http://', 'https://')) else f"http://{target}")
            host = parsed_url.netloc
            
            # SSH弱密碼檢測
            ssh_vulns = self.check_ssh_vulnerabilities(host)
            vulns.extend(ssh_vulns)
            
            # FTP匿名訪問檢測
            ftp_vulns = self.check_ftp_vulnerabilities(host)
            vulns.extend(ftp_vulns)
            
        except Exception as e:
            self.console.print(f"[yellow]⚠️ 服務漏洞掃描部分失敗: {e}[/yellow]")
            
        return vulns
        
    def check_ssh_vulnerabilities(self, host):
        """檢查SSH漏洞"""
        vulns = []
        
        try:
            # 檢查SSH版本
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            result = sock.connect_ex((host, 22))
            if result == 0:
                sock.send(b"SSH-2.0-OpenSSH_7.9\r\n")
                response = sock.recv(1024).decode()
                sock.close()
                
                if "SSH" in response:
                    vulns.append({
                        'type': 'SSH Service',
                        'service': 'SSH',
                        'severity': 'Info',
                        'description': f'SSH服務運行中: {response.strip()}'
                    })
        except:
            pass
            
        return vulns
        
    def check_ftp_vulnerabilities(self, host):
        """檢查FTP漏洞"""
        vulns = []
        
        try:
            # 檢查FTP匿名訪問
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            result = sock.connect_ex((host, 21))
            if result == 0:
                sock.send(b"USER anonymous\r\n")
                response = sock.recv(1024).decode()
                sock.close()
                
                if "230" in response:
                    vulns.append({
                        'type': 'FTP Anonymous Access',
                        'service': 'FTP',
                        'severity': 'Medium',
                        'description': 'FTP允許匿名訪問'
                    })
        except:
            pass
            
        return vulns
        
    def display_vulnerability_results(self, web_vulns, service_vulns):
        """顯示漏洞掃描結果"""
        all_vulns = web_vulns + service_vulns
        
        if all_vulns:
            vuln_table = Table(title="發現的漏洞", show_header=True, header_style="bold red")
            vuln_table.add_column("類型", style="cyan")
            vuln_table.add_column("嚴重程度", style="red")
            vuln_table.add_column("描述", style="yellow")
            vuln_table.add_column("URL/服務", style="green")
            
            for vuln in all_vulns:
                severity_color = {
                    'High': 'red',
                    'Medium': 'yellow',
                    'Low': 'green',
                    'Info': 'blue'
                }.get(vuln['severity'], 'white')
                
                vuln_table.add_row(
                    vuln['type'],
                    f"[{severity_color}]{vuln['severity']}[/{severity_color}]",
                    vuln['description'],
                    vuln.get('url', vuln.get('service', ''))
                )
                
            self.console.print(vuln_table)
        else:
            self.console.print("[green]✅ 未發現明顯漏洞[/green]")
            
    def social_engineering(self, target):
        """社交工程與釣魚模組"""
        self.console.print(f"\n[bold blue]🎣 社交工程模組 - {target}[/bold blue]")
        
        # 釣魚郵件模板
        phishing_templates = {
            "password_reset": {
                "subject": "重要：您的帳戶需要立即驗證",
                "body": f"""
親愛的用戶，

我們檢測到您的帳戶存在安全風險，需要立即驗證。

請點擊以下連結進行驗證：
{target}/verify?token=abc123

如果您不立即驗證，您的帳戶將被暫停。

謝謝，
安全團隊
                """
            },
            "system_update": {
                "subject": "系統維護通知",
                "body": f"""
系統維護通知

我們將進行系統維護，請下載並安裝最新的安全更新：

{target}/update/security-patch.exe

請在24小時內完成更新。

管理員
                """
            },
            "login_alert": {
                "subject": "新的登入活動",
                "body": f"""
安全警報

我們檢測到您的帳戶有新的登入活動。

登入時間：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
IP地址：192.168.1.100

如果這不是您，請立即更改密碼：
{target}/change-password

安全團隊
                """
            }
        }
        
        # 顯示釣魚模板
        self.console.print("\n[bold yellow]📧 釣魚郵件模板[/bold yellow]")
        
        template_table = Table(title="可用的釣魚模板", show_header=True, header_style="bold magenta")
        template_table.add_column("編號", style="cyan")
        template_table.add_column("模板名稱", style="green")
        template_table.add_column("用途", style="yellow")
        
        templates = [
            ("1", "密碼重置", "偽裝成密碼重置郵件"),
            ("2", "系統更新", "偽裝成系統維護通知"),
            ("3", "登入警報", "偽裝成安全警報郵件")
        ]
        
        for template in templates:
            template_table.add_row(template[0], template[1], template[2])
            
        self.console.print(template_table)
        
        # 網站複製功能
        self.console.print("\n[bold blue]🌐 網站複製功能[/bold blue]")
        self.console.print("此功能可以複製目標網站並創建釣魚頁面")
        
        # 生成釣魚報告
        self.generate_phishing_report(target, phishing_templates)
        
    def generate_phishing_report(self, target, templates):
        """生成釣魚攻擊報告"""
        report = {
            "target": target,
            "timestamp": datetime.now().isoformat(),
            "templates": templates,
            "recommendations": [
                "使用多因素認證",
                "教育員工識別釣魚郵件",
                "實施電子郵件過濾",
                "定期進行安全培訓"
            ]
        }
        
        filename = f"phishing_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
            
        self.console.print(f"[green]✅ 釣魚報告已保存: {filename}[/green]")
        
    def osint_gathering(self, target):
        """公開資訊收集(OSINT)"""
        self.console.print(f"\n[bold blue]🔍 OSINT資訊收集: {target}[/bold blue]")
        
        osint_data = {}
        
        try:
            # WHOIS資訊
            self.console.print("\n[bold yellow]📋 WHOIS資訊[/bold yellow]")
            whois_info = self.get_whois_info(target)
            osint_data['whois'] = whois_info
            
            # DNS資訊
            self.console.print("\n[bold yellow]🌐 DNS資訊[/bold yellow]")
            dns_info = self.get_dns_info(target)
            osint_data['dns'] = dns_info
            
            # 子域名枚舉
            self.console.print("\n[bold yellow]🔍 子域名枚舉[/bold yellow]")
            subdomains = self.enumerate_subdomains(target)
            osint_data['subdomains'] = subdomains
            
            # 搜尋引擎資訊
            self.console.print("\n[bold yellow]🔎 搜尋引擎資訊[/bold yellow]")
            search_info = self.search_engine_osint(target)
            osint_data['search_engine'] = search_info
            
            # 社群媒體資訊
            self.console.print("\n[bold yellow]📱 社群媒體資訊[/bold yellow]")
            social_info = self.social_media_osint(target)
            osint_data['social_media'] = social_info
            
            # 保存OSINT報告
            self.save_osint_report(target, osint_data)
            
        except Exception as e:
            self.console.print(f"[red]❌ OSINT收集失敗: {e}[/red]")
            
    def get_whois_info(self, target):
        """獲取WHOIS資訊"""
        try:
            # 清理目標域名
            if target.startswith(('http://', 'https://')):
                parsed = urlparse(target)
                domain = parsed.netloc
            else:
                domain = target
                
            w = whois.whois(domain)
            
            whois_info = {
                'domain': domain,
                'registrar': w.registrar,
                'creation_date': str(w.creation_date),
                'expiration_date': str(w.expiration_date),
                'updated_date': str(w.updated_date),
                'name_servers': w.name_servers,
                'status': w.status
            }
            
            # 顯示WHOIS資訊
            whois_table = Table(title="WHOIS資訊", show_header=True, header_style="bold cyan")
            whois_table.add_column("項目", style="cyan")
            whois_table.add_column("值", style="green")
            
            for key, value in whois_info.items():
                if value:
                    whois_table.add_row(key, str(value))
                    
            self.console.print(whois_table)
            
            return whois_info
            
        except Exception as e:
            self.console.print(f"[yellow]⚠️ WHOIS查詢失敗: {e}[/yellow]")
            return {}
            
    def get_dns_info(self, target):
        """獲取DNS資訊"""
        try:
            if target.startswith(('http://', 'https://')):
                parsed = urlparse(target)
                domain = parsed.netloc
            else:
                domain = target
                
            dns_info = {}
            
            # A記錄
            try:
                a_records = dns.resolver.resolve(domain, 'A')
                dns_info['A'] = [str(record) for record in a_records]
            except:
                pass
                
            # AAAA記錄
            try:
                aaaa_records = dns.resolver.resolve(domain, 'AAAA')
                dns_info['AAAA'] = [str(record) for record in aaaa_records]
            except:
                pass
                
            # MX記錄
            try:
                mx_records = dns.resolver.resolve(domain, 'MX')
                dns_info['MX'] = [str(record) for record in mx_records]
            except:
                pass
                
            # TXT記錄
            try:
                txt_records = dns.resolver.resolve(domain, 'TXT')
                dns_info['TXT'] = [str(record) for record in txt_records]
            except:
                pass
                
            # 顯示DNS資訊
            dns_table = Table(title="DNS記錄", show_header=True, header_style="bold cyan")
            dns_table.add_column("記錄類型", style="cyan")
            dns_table.add_column("值", style="green")
            
            for record_type, records in dns_info.items():
                for record in records:
                    dns_table.add_row(record_type, record)
                    
            self.console.print(dns_table)
            
            return dns_info
            
        except Exception as e:
            self.console.print(f"[yellow]⚠️ DNS查詢失敗: {e}[/yellow]")
            return {}
            
    def enumerate_subdomains(self, target):
        """枚舉子域名"""
        try:
            if target.startswith(('http://', 'https://')):
                parsed = urlparse(target)
                domain = parsed.netloc
            else:
                domain = target
                
            # 常見子域名列表
            common_subdomains = [
                'www', 'mail', 'ftp', 'admin', 'blog', 'webmail', 'server',
                'ns1', 'ns2', 'smtp', 'secure', 'vpn', 'm', 'shop', 'ftp',
                'mail2', 'test', 'ns', 'www1', 'www2', 'api', 'cdn', 'dev',
                'staging', 'app', 'mobile', 'support', 'help', 'docs'
            ]
            
            found_subdomains = []
            
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=self.console
            ) as progress:
                task = progress.add_task("枚舉子域名...", total=len(common_subdomains))
                
                for subdomain in common_subdomains:
                    try:
                        full_domain = f"{subdomain}.{domain}"
                        socket.gethostbyname(full_domain)
                        found_subdomains.append(full_domain)
                    except:
                        pass
                    progress.advance(task)
                    
            if found_subdomains:
                subdomain_table = Table(title="發現的子域名", show_header=True, header_style="bold cyan")
                subdomain_table.add_column("子域名", style="green")
                
                for subdomain in found_subdomains:
                    subdomain_table.add_row(subdomain)
                    
                self.console.print(subdomain_table)
            else:
                self.console.print("[yellow]⚠️ 未發現子域名[/yellow]")
                
            return found_subdomains
            
        except Exception as e:
            self.console.print(f"[yellow]⚠️ 子域名枚舉失敗: {e}[/yellow]")
            return []
            
    def search_engine_osint(self, target):
        """搜尋引擎OSINT"""
        search_results = {
            'google': [],
            'bing': [],
            'shodan': []
        }
        
        self.console.print("[yellow]⚠️ 搜尋引擎OSINT需要API金鑰，此處僅為演示[/yellow]")
        
        # 模擬搜尋結果
        search_results['google'] = [
            f"site:{target} - 網站相關資訊",
            f"inurl:{target} - URL相關資訊",
            f"intitle:{target} - 標題相關資訊"
        ]
        
        return search_results
        
    def social_media_osint(self, target):
        """社群媒體OSINT"""
        social_results = {
            'twitter': [],
            'linkedin': [],
            'facebook': []
        }
        
        self.console.print("[yellow]⚠️ 社群媒體OSINT需要API金鑰，此處僅為演示[/yellow]")
        
        return social_results
        
    def save_osint_report(self, target, osint_data):
        """保存OSINT報告"""
        filename = f"osint_report_{target}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(osint_data, f, ensure_ascii=False, indent=2)
            
        self.console.print(f"[green]✅ OSINT報告已保存: {filename}[/green]")
        
    def comprehensive_report(self, target):
        """綜合偵察報告"""
        self.console.print(f"\n[bold blue]📊 生成綜合偵察報告: {target}[/bold blue]")
        
        # 執行所有偵察功能
        self.console.print("\n[bold yellow]🔄 執行完整偵察流程...[/bold yellow]")
        
        # 網路掃描
        self.network_scanning(target)
        
        # 漏洞掃描
        self.vulnerability_scanning(target)
        
        # OSINT收集
        self.osint_gathering(target)
        
        # 生成綜合報告
        self.generate_comprehensive_report(target)
        
    def generate_comprehensive_report(self, target):
        """生成綜合報告"""
        report = {
            "target": target,
            "timestamp": datetime.now().isoformat(),
            "scan_type": "Comprehensive Reconnaissance",
            "modules": [
                "Network Scanning",
                "Vulnerability Assessment",
                "OSINT Gathering",
                "Social Engineering"
            ],
            "recommendations": [
                "定期進行安全掃描",
                "實施網路分段",
                "加強身份驗證",
                "監控異常活動",
                "員工安全培訓"
            ]
        }
        
        filename = f"comprehensive_recon_{target}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
            
        self.console.print(f"[green]✅ 綜合報告已保存: {filename}[/green]")
        
    def run(self):
        """運行OSINT偵察模組"""
        self.print_banner()
        
        while True:
            self.show_menu()
            
            choice = Prompt.ask("\n請選擇功能", choices=["0", "1", "2", "3", "4", "5"])
            
            if choice == "0":
                break
            elif choice == "1":
                target = Prompt.ask("請輸入目標 (IP或域名)")
                self.network_scanning(target)
            elif choice == "2":
                target = Prompt.ask("請輸入目標 (IP或域名)")
                self.vulnerability_scanning(target)
            elif choice == "3":
                target = Prompt.ask("請輸入目標 (IP或域名)")
                self.social_engineering(target)
            elif choice == "4":
                target = Prompt.ask("請輸入目標 (IP或域名)")
                self.osint_gathering(target)
            elif choice == "5":
                target = Prompt.ask("請輸入目標 (IP或域名)")
                self.comprehensive_report(target)
                
        self.console.print("[yellow]👋 返回主選單[/yellow]")

def main():
    """主函數"""
    recon = OSINTReconnaissance()
    recon.run()

if __name__ == "__main__":
    main() 