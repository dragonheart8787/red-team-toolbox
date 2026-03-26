#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智能目標分析器 - 根據網域內容和功能智能掃描VPN端點和內網網址
"""

import sys
import os
import re
import time
import socket
import dns.resolver
import requests
from urllib.parse import urlparse, urljoin
from rich.console import Console
from rich.prompt import Prompt, IntPrompt
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
from concurrent.futures import ThreadPoolExecutor, as_completed
import whois
import ssl
import json

class IntelligentTargetAnalyzer:
    def __init__(self):
        self.console = Console()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.discovered_targets = {
            'vpn_endpoints': [],
            'internal_networks': [],
            'related_domains': [],
            'subdomains': [],
            'ip_ranges': [],
            'network_services': []
        }
        
    def display_banner(self):
        """顯示智能目標分析器橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║              🧠 智能目標分析器 v2.0 🧠                        ║
║                                                              ║
║  ██╗███╗   ██╗████████╗███████╗██╗  ██╗ █████╗ ███╗   ███╗ ║
║  ██║████╗  ██║╚══██╔══╝██╔════╝██║  ██║██╔══██╗████╗ ████║ ║
║  ██║██╔██╗ ██║   ██║   █████╗  ███████║███████║██╔████╔██║ ║
║  ██║██║╚██╗██║   ██║   ██╔══╝  ██╔══██║██╔══██║██║╚██╔╝██║ ║
║  ██║██║ ╚████║   ██║   ███████╗██║  ██║██║  ██║██║ ╚═╝ ██║ ║
║  ╚═╝╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚═╝ ║
║                                                              ║
║  [bold green]🎯 智能分析網域內容 • 自動發現VPN和內網目標[/bold green]        ║
║  [bold red]⚠️  僅供授權滲透測試使用！[/bold red]                        ║
╚══════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold blue"))
        
    def analyze_domain_description(self, description):
        """分析用戶描述的網域內容和功能"""
        self.console.print(f"\n[bold cyan]🔍 分析網域描述: {description}[/bold cyan]")
        
        # 提取關鍵詞
        keywords = self.extract_keywords(description)
        self.console.print(f"[yellow]📝 提取關鍵詞: {', '.join(keywords)}[/yellow]")
        
        # 分析網域類型
        domain_type = self.classify_domain_type(description, keywords)
        self.console.print(f"[green]🏷️  網域類型: {domain_type}[/green]")
        
        return keywords, domain_type
        
    def extract_keywords(self, description):
        """從描述中提取關鍵詞"""
        # 常見的VPN、內網、企業相關關鍵詞
        vpn_keywords = ['vpn', '遠程', '遠程辦公', '在家辦公', '虛擬專用網', '企業網', '內網', '外網']
        enterprise_keywords = ['企業', '公司', '集團', '組織', '機構', '政府', '學校', '醫院']
        network_keywords = ['網路', '網絡', '連接', '接入', '登入', '登錄', '門戶', '平台']
        security_keywords = ['安全', '認證', '授權', '登入', '登錄', '密碼', '帳號', '用戶']
        
        all_keywords = vpn_keywords + enterprise_keywords + network_keywords + security_keywords
        
        # 提取匹配的關鍵詞
        found_keywords = []
        description_lower = description.lower()
        
        for keyword in all_keywords:
            if keyword in description_lower:
                found_keywords.append(keyword)
                
        return found_keywords
        
    def classify_domain_type(self, description, keywords):
        """分類網域類型"""
        description_lower = description.lower()
        
        if any(word in description_lower for word in ['vpn', '遠程', '在家辦公']):
            return "VPN服務提供商"
        elif any(word in description_lower for word in ['企業', '公司', '集團']):
            return "企業門戶"
        elif any(word in description_lower for word in ['政府', '機構', '組織']):
            return "政府機構"
        elif any(word in description_lower for word in ['學校', '大學', '教育']):
            return "教育機構"
        elif any(word in description_lower for word in ['醫院', '醫療', '健康']):
            return "醫療機構"
        elif any(word in description_lower for word in ['銀行', '金融', '支付']):
            return "金融機構"
        else:
            return "一般網站"
            
    def intelligent_target_discovery(self, base_domain, description):
        """智能目標發現"""
        self.console.print(f"\n[bold cyan]🚀 開始智能目標發現[/bold cyan]")
        self.console.print(f"基礎網域: {base_domain}")
        
        try:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=self.console
            ) as progress:
                
                # 任務1: 分析網域描述
                task1 = progress.add_task("分析網域描述...", total=None)
                keywords, domain_type = self.analyze_domain_description(description)
                progress.update(task1, completed=True)
                
                # 任務2: 智能子域名枚舉
                task2 = progress.add_task("智能子域名枚舉...", total=None)
                subdomains = self.intelligent_subdomain_enumeration(base_domain, domain_type, keywords)
                progress.update(task2, completed=True)
                
                # 任務3: VPN端點發現
                task3 = progress.add_task("VPN端點發現...", total=None)
                vpn_targets = self.discover_vpn_endpoints(base_domain, subdomains, domain_type)
                progress.update(task3, completed=True)
                
                # 任務4: 內網網址發現
                task4 = progress.add_task("內網網址發現...", total=None)
                internal_targets = self.discover_internal_networks(base_domain, subdomains, domain_type)
                progress.update(task4, completed=True)
                
                # 任務5: 相關網域發現
                task5 = progress.add_task("相關網域發現...", total=None)
                related_domains = self.discover_related_domains(base_domain, domain_type, keywords)
                progress.update(task5, completed=True)
                
            # 整合結果
            self.integrate_discovery_results(subdomains, vpn_targets, internal_targets, related_domains)
            
            # 顯示發現結果
            self.display_discovery_results()
            
        except Exception as e:
            self.console.print(f"[red]❌ 智能目標發現失敗: {e}[/red]")
            
    def intelligent_subdomain_enumeration(self, base_domain, domain_type, keywords):
        """智能子域名枚舉"""
        self.console.print(f"\n[bold yellow]🔍 智能子域名枚舉[/bold yellow]")
        
        # 根據網域類型和關鍵詞生成相關子域名
        relevant_subdomains = self.generate_relevant_subdomains(domain_type, keywords)
        
        # 常見子域名
        common_subdomains = [
            'www', 'mail', 'ftp', 'admin', 'portal', 'login', 'vpn', 'remote',
            'internal', 'intranet', 'extranet', 'corp', 'office', 'work',
            'secure', 'auth', 'sso', 'api', 'app', 'mobile', 'webmail'
        ]
        
        # 合併所有子域名
        all_subdomains = list(set(relevant_subdomains + common_subdomains))
        
        discovered_subdomains = []
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console
        ) as progress:
            
            task = progress.add_task("掃描子域名...", total=len(all_subdomains))
            
            for subdomain in all_subdomains:
                try:
                    full_domain = f"{subdomain}.{base_domain}"
                    ip_address = socket.gethostbyname(full_domain)
                    
                    discovered_subdomains.append({
                        'subdomain': subdomain,
                        'full_domain': full_domain,
                        'ip_address': ip_address,
                        'type': self.classify_subdomain_type(subdomain, domain_type)
                    })
                    
                    self.console.print(f"[green]✅ 發現: {full_domain} -> {ip_address}[/green]")
                    
                except socket.gaierror:
                    pass
                except Exception as e:
                    pass
                    
                progress.update(task, advance=1)
                
        return discovered_subdomains
        
    def generate_relevant_subdomains(self, domain_type, keywords):
        """根據網域類型和關鍵詞生成相關子域名"""
        relevant_subdomains = []
        
        if domain_type == "VPN服務提供商":
            relevant_subdomains.extend(['vpn', 'remote', 'secure', 'client', 'portal'])
        elif domain_type == "企業門戶":
            relevant_subdomains.extend(['corp', 'office', 'work', 'internal', 'intranet'])
        elif domain_type == "政府機構":
            relevant_subdomains.extend(['gov', 'admin', 'portal', 'service', 'public'])
        elif domain_type == "教育機構":
            relevant_subdomains.extend(['edu', 'student', 'teacher', 'library', 'research'])
        elif domain_type == "醫療機構":
            relevant_subdomains.extend(['med', 'patient', 'doctor', 'hospital', 'clinic'])
        elif domain_type == "金融機構":
            relevant_subdomains.extend(['bank', 'finance', 'pay', 'secure', 'online'])
            
        # 根據關鍵詞添加更多子域名
        for keyword in keywords:
            if 'vpn' in keyword.lower():
                relevant_subdomains.extend(['vpn', 'remote', 'secure'])
            elif '企業' in keyword or '公司' in keyword:
                relevant_subdomains.extend(['corp', 'office', 'work'])
            elif '內網' in keyword or '內部' in keyword:
                relevant_subdomains.extend(['internal', 'intranet', 'corp'])
            elif '登入' in keyword or '登錄' in keyword:
                relevant_subdomains.extend(['login', 'auth', 'portal'])
                
        return list(set(relevant_subdomains))
        
    def classify_subdomain_type(self, subdomain, domain_type):
        """分類子域名類型"""
        subdomain_lower = subdomain.lower()
        
        if any(word in subdomain_lower for word in ['vpn', 'remote', 'secure']):
            return "VPN相關"
        elif any(word in subdomain_lower for word in ['admin', 'portal', 'login']):
            return "管理入口"
        elif any(word in subdomain_lower for word in ['internal', 'intranet', 'corp']):
            return "內網服務"
        elif any(word in subdomain_lower for word in ['api', 'app', 'mobile']):
            return "應用服務"
        elif any(word in subdomain_lower for word in ['mail', 'webmail', 'smtp']):
            return "郵件服務"
        else:
            return "一般服務"
            
    def discover_vpn_endpoints(self, base_domain, subdomains, domain_type):
        """發現VPN端點"""
        self.console.print(f"\n[bold yellow]🔍 VPN端點發現[/bold yellow]")
        
        vpn_targets = []
        vpn_ports = [443, 1194, 500, 1723, 22, 3389, 5900]
        
        # 檢查主網域
        vpn_targets.extend(self.scan_vpn_ports(base_domain, vpn_ports))
        
        # 檢查子域名
        for subdomain_info in subdomains:
            if subdomain_info['type'] == "VPN相關":
                vpn_targets.extend(self.scan_vpn_ports(subdomain_info['full_domain'], vpn_ports))
                
        return vpn_targets
        
    def scan_vpn_ports(self, hostname, ports):
        """掃描VPN相關端口"""
        vpn_results = []
        
        for port in ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(2)
                result = sock.connect_ex((hostname, port))
                sock.close()
                
                if result == 0:
                    service_info = self.identify_vpn_service(hostname, port)
                    vpn_results.append({
                        'hostname': hostname,
                        'port': port,
                        'service': service_info['service'],
                        'type': service_info['type'],
                        'confidence': service_info['confidence']
                    })
                    
                    self.console.print(f"[green]✅ VPN端點: {hostname}:{port} ({service_info['service']})[/green]")
                    
            except Exception:
                continue
                
        return vpn_results
        
    def identify_vpn_service(self, hostname, port):
        """識別VPN服務類型"""
        if port == 443:
            return {'service': 'HTTPS VPN', 'type': 'SSL VPN', 'confidence': 'High'}
        elif port == 1194:
            return {'service': 'OpenVPN', 'type': 'OpenVPN', 'confidence': 'Very High'}
        elif port == 500:
            return {'service': 'ISAKMP', 'type': 'IPSec VPN', 'confidence': 'High'}
        elif port == 1723:
            return {'service': 'PPTP', 'type': 'PPTP VPN', 'confidence': 'Medium'}
        elif port == 22:
            return {'service': 'SSH', 'type': 'SSH Tunnel', 'confidence': 'Medium'}
        elif port == 3389:
            return {'service': 'RDP', 'type': 'Remote Desktop', 'confidence': 'Low'}
        elif port == 5900:
            return {'service': 'VNC', 'type': 'VNC Remote', 'confidence': 'Low'}
        else:
            return {'service': 'Unknown', 'type': 'Unknown', 'confidence': 'Low'}
            
    def discover_internal_networks(self, base_domain, subdomains, domain_type):
        """發現內網網址"""
        self.console.print(f"\n[bold yellow]🔍 內網網址發現[/bold yellow]")
        
        internal_targets = []
        
        # 檢查內網相關子域名
        for subdomain_info in subdomains:
            if subdomain_info['type'] == "內網服務":
                internal_targets.append({
                    'type': '內網子域名',
                    'domain': subdomain_info['full_domain'],
                    'ip': subdomain_info['ip_address'],
                    'description': f"內網服務: {subdomain_info['subdomain']}"
                })
                
        # 檢查常見內網IP範圍
        internal_ranges = self.get_internal_ip_ranges(domain_type)
        for ip_range in internal_ranges:
            internal_targets.extend(self.scan_internal_range(ip_range))
            
        return internal_targets
        
    def get_internal_ip_ranges(self, domain_type):
        """根據網域類型獲取內網IP範圍"""
        if domain_type == "企業門戶":
            return ['192.168.1.0/24', '10.0.0.0/8', '172.16.0.0/12']
        elif domain_type == "政府機構":
            return ['10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16']
        elif domain_type == "教育機構":
            return ['10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16']
        elif domain_type == "醫療機構":
            return ['10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16']
        else:
            return ['192.168.1.0/24', '10.0.0.0/8']
            
    def scan_internal_range(self, ip_range):
        """掃描內網IP範圍"""
        internal_targets = []
        
        # 簡化掃描，只檢查幾個常見IP
        if '192.168.1.0/24' in ip_range:
            test_ips = ['192.168.1.1', '192.168.1.10', '192.168.1.100']
        elif '10.0.0.0/8' in ip_range:
            test_ips = ['10.0.0.1', '10.0.0.10', '10.0.0.100']
        else:
            test_ips = ['172.16.0.1', '172.16.0.10', '172.16.0.100']
            
        for ip in test_ips:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((ip, 80))
                sock.close()
                
                if result == 0:
                    internal_targets.append({
                        'type': '內網IP',
                        'ip': ip,
                        'description': f"活躍內網主機: {ip}"
                    })
                    
            except Exception:
                continue
                
        return internal_targets
        
    def discover_related_domains(self, base_domain, domain_type, keywords):
        """發現相關網域"""
        self.console.print(f"\n[bold yellow]🔍 相關網域發現[/bold yellow]")
        
        related_domains = []
        
        # 根據關鍵詞生成可能的相關網域
        for keyword in keywords:
            if 'vpn' in keyword.lower():
                related_domains.extend([
                    f"vpn.{base_domain}",
                    f"remote.{base_domain}",
                    f"secure.{base_domain}"
                ])
            elif '企業' in keyword or '公司' in keyword:
                related_domains.extend([
                    f"corp.{base_domain}",
                    f"office.{base_domain}",
                    f"work.{base_domain}"
                ])
            elif '內網' in keyword or '內部' in keyword:
                related_domains.extend([
                    f"internal.{base_domain}",
                    f"intranet.{base_domain}",
                    f"corp.{base_domain}"
                ])
                
        # 檢查這些網域是否存在
        existing_domains = []
        for domain in related_domains:
            try:
                ip_address = socket.gethostbyname(domain)
                existing_domains.append({
                    'domain': domain,
                    'ip': ip_address,
                    'type': '相關網域'
                })
                self.console.print(f"[green]✅ 相關網域: {domain} -> {ip_address}[/green]")
            except socket.gaierror:
                pass
                
        return existing_domains
        
    def integrate_discovery_results(self, subdomains, vpn_targets, internal_targets, related_domains):
        """整合發現結果"""
        self.discovered_targets['subdomains'] = subdomains
        self.discovered_targets['vpn_endpoints'] = vpn_targets
        self.discovered_targets['internal_networks'] = internal_targets
        self.discovered_targets['related_domains'] = related_domains
        
    def display_discovery_results(self):
        """顯示發現結果"""
        self.console.print(f"\n[bold green]🎯 智能目標發現完成！[/bold green]")
        self.console.print("=" * 80)
        
        # 創建結果表格
        table = Table(title="發現結果總覽")
        table.add_column("類型", style="cyan")
        table.add_column("數量", style="magenta")
        table.add_column("詳細資訊", style="green")
        
        # VPN端點
        vpn_count = len(self.discovered_targets['vpn_endpoints'])
        vpn_details = ", ".join([f"{t['hostname']}:{t['port']}" for t in self.discovered_targets['vpn_endpoints'][:3]])
        if vpn_count > 3:
            vpn_details += f" 等{vpn_count}個"
        table.add_row("VPN端點", str(vpn_count), vpn_details)
        
        # 內網網址
        internal_count = len(self.discovered_targets['internal_networks'])
        internal_details = ", ".join([t['ip'] for t in self.discovered_targets['internal_networks'][:3]])
        if internal_count > 3:
            internal_details += f" 等{internal_count}個"
        table.add_row("內網網址", str(internal_count), internal_details)
        
        # 子域名
        subdomain_count = len(self.discovered_targets['subdomains'])
        subdomain_details = ", ".join([t['subdomain'] for t in self.discovered_targets['subdomains'][:3]])
        if subdomain_count > 3:
            subdomain_details += f" 等{subdomain_count}個"
        table.add_row("子域名", str(subdomain_count), subdomain_details)
        
        # 相關網域
        related_count = len(self.discovered_targets['related_domains'])
        related_details = ", ".join([t['domain'] for t in self.discovered_targets['related_domains'][:3]])
        if related_count > 3:
            related_details += f" 等{related_count}個"
        table.add_row("相關網域", str(related_count), related_details)
        
        self.console.print(table)
        
        # 顯示詳細結果
        self.show_detailed_results()
        
    def show_detailed_results(self):
        """顯示詳細結果"""
        self.console.print(f"\n[bold cyan]📋 詳細結果[/bold cyan]")
        
        # VPN端點詳細資訊
        if self.discovered_targets['vpn_endpoints']:
            self.console.print(f"\n[bold yellow]🔐 VPN端點:[/bold yellow]")
            for vpn in self.discovered_targets['vpn_endpoints']:
                self.console.print(f"  • {vpn['hostname']}:{vpn['port']} - {vpn['service']} ({vpn['type']})")
                
        # 內網網址詳細資訊
        if self.discovered_targets['internal_networks']:
            self.console.print(f"\n[bold yellow]🏠 內網網址:[/bold yellow]")
            for internal in self.discovered_targets['internal_networks']:
                self.console.print(f"  • {internal['ip']} - {internal['description']}")
                
        # 子域名詳細資訊
        if self.discovered_targets['subdomains']:
            self.console.print(f"\n[bold yellow]🌐 子域名:[/bold yellow]")
            for subdomain in self.discovered_targets['subdomains']:
                self.console.print(f"  • {subdomain['full_domain']} -> {subdomain['ip_address']} ({subdomain['type']})")
                
    def save_discovery_results(self, filename=None):
        """保存發現結果"""
        if not filename:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"intelligent_discovery_results_{timestamp}.json"
            
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.discovered_targets, f, ensure_ascii=False, indent=2, default=str)
            self.console.print(f"\n[green]✅ 結果已保存到: {filename}[/green]")
        except Exception as e:
            self.console.print(f"[red]❌ 保存失敗: {e}[/red]")
            
    def main_menu(self):
        """主選單"""
        while True:
            try:
                self.console.print(f"\n[bold cyan]選擇操作:[/bold cyan]")
                self.console.print("1. 🎯 開始智能目標發現")
                self.console.print("2. 💾 保存發現結果")
                self.console.print("3. 📊 查看結果摘要")
                self.console.print("4. 🔄 重新分析")
                self.console.print("5. ❌ 退出")
                
                choice = Prompt.ask("請選擇", choices=["1", "2", "3", "4", "5"])
                
                if choice == "1":
                    self.start_intelligent_discovery()
                elif choice == "2":
                    self.save_discovery_results()
                elif choice == "3":
                    self.display_discovery_results()
                elif choice == "4":
                    self.discovered_targets = {
                        'vpn_endpoints': [],
                        'internal_networks': [],
                        'related_domains': [],
                        'subdomains': [],
                        'ip_ranges': [],
                        'network_services': []
                    }
                    self.console.print("[green]✅ 結果已重置[/green]")
                elif choice == "5":
                    self.console.print("[bold green]感謝使用智能目標分析器！[/bold green]")
                    break
                    
            except KeyboardInterrupt:
                self.console.print("\n[bold yellow]操作被用戶中斷[/bold yellow]")
                break
            except Exception as e:
                self.console.print(f"[red]❌ 發生錯誤: {e}[/red]")
                
    def start_intelligent_discovery(self):
        """開始智能目標發現"""
        try:
            # 獲取基礎網域
            base_domain = Prompt.ask("請輸入基礎網域 (例如: example.com)")
            if not base_domain:
                self.console.print("[red]❌ 網域不能為空[/red]")
                return
                
            # 獲取網域描述
            description = Prompt.ask("請描述這個網域的主要內容和功能")
            if not description:
                self.console.print("[red]❌ 描述不能為空[/red]")
                return
                
            # 開始智能發現
            self.intelligent_target_discovery(base_domain, description)
            
        except Exception as e:
            self.console.print(f"[red]❌ 啟動失敗: {e}[/red]")

def main():
    """主函數"""
    try:
        analyzer = IntelligentTargetAnalyzer()
        analyzer.display_banner()
        analyzer.main_menu()
    except KeyboardInterrupt:
        print("\n[bold yellow]程式已中斷[/bold yellow]")
    except Exception as e:
        print(f"[red]❌ 程式錯誤: {e}[/red]")

if __name__ == "__main__":
    main()
