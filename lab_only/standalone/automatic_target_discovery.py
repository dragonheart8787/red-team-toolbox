#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自動目標發現系統 - Automatic Target Discovery System
自動發現內網IP和VPN目標，整合滲透測試目標識別
"""

import os
import sys
import time
import json
import socket
import threading
import subprocess
import ipaddress
import requests
import asyncio
import aiohttp
from datetime import datetime
from typing import Dict, List, Optional, Tuple
import dns.resolver
import concurrent.futures
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.prompt import Prompt, Confirm
import colorama
from colorama import Fore, Back, Style

# 初始化
colorama.init()
console = Console()

class AutomaticTargetDiscovery:
    """自動目標發現系統"""
    
    def __init__(self):
        self.discovered_targets = []
        self.internal_networks = []
        self.vpn_endpoints = []
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.results = {}
        
    def display_banner(self):
        """顯示系統橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║              🎯 自動目標發現系統 v1.0 🎯                    ║
║                                                              ║
║  ████████╗ █████╗ ██████╗  ██████╗ ███████╗████████╗        ║
║  ╚══██╔══╝██╔══██╗██╔══██╗██╔════╝ ██╔════╝╚══██╔══╝        ║
║     ██║   ███████║██████╔╝██║  ███╗█████╗     ██║           ║
║     ██║   ██╔══██║██╔══██╗██║   ██║██╔══╝     ██║           ║
║     ██║   ██║  ██║██║  ██║╚██████╔╝███████╗   ██║           ║
║     ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝           ║
║                                                              ║
║  🔍 自動發現內網IP • VPN端點 • 滲透目標                     ║
║  [bold red]⚠️  僅供授權滲透測試使用！[/bold red]                        ║
╚══════════════════════════════════════════════════════════════╝
        """
        console.print(Panel(banner, style="bold blue"))

    def main_menu(self):
        """主選單"""
        while True:
            console.print("\n" + "="*60)
            console.print("[bold cyan]🎯 自動目標發現系統主選單[/bold cyan]")
            console.print("="*60)
            
            menu = """
[bold]目標發現功能:[/bold]
1. 內網IP範圍掃描
2. VPN端點發現
3. 活躍主機探測
4. 服務端口掃描
5. 網路拓撲分析

[bold]自動化功能:[/bold]
6. 全自動目標發現
7. 智能網路探測
8. 被動目標收集

[bold]結果管理:[/bold]
9. 查看發現的目標
10. 生成目標報告
11. 導出目標清單
12. 退出

[bold red]⚠️  警告: 僅供授權測試使用！[/bold red]
            """
            console.print(menu)
            
            choice = Prompt.ask("請選擇功能", choices=["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"])
            
            if choice == "1":
                self.discover_internal_networks()
            elif choice == "2":
                self.discover_vpn_endpoints()
            elif choice == "3":
                self.discover_active_hosts()
            elif choice == "4":
                self.scan_service_ports()
            elif choice == "5":
                self.analyze_network_topology()
            elif choice == "6":
                self.full_automatic_discovery()
            elif choice == "7":
                self.intelligent_network_probe()
            elif choice == "8":
                self.passive_target_collection()
            elif choice == "9":
                self.show_discovered_targets()
            elif choice == "10":
                self.generate_target_report()
            elif choice == "11":
                self.export_target_list()
            elif choice == "12":
                console.print("[bold green]感謝使用自動目標發現系統！[/bold green]")
                break

    def discover_internal_networks(self):
        """發現內網IP範圍"""
        console.print("\n[bold cyan]🔍 內網IP範圍掃描[/bold cyan]")
        
        with Progress() as progress:
            task = progress.add_task("掃描內網範圍...", total=100)
            
            # 獲取本機網路資訊
            progress.update(task, advance=20, description="獲取本機網路資訊...")
            local_networks = self.get_local_networks()
            
            # 發現內網範圍
            progress.update(task, advance=30, description="發現內網範圍...")
            internal_ranges = self.discover_internal_ranges(local_networks)
            
            # 掃描活躍主機
            progress.update(task, advance=30, description="掃描活躍主機...")
            active_hosts = self.scan_internal_hosts(internal_ranges)
            
            # 分析結果
            progress.update(task, advance=20, description="分析掃描結果...")
            self.analyze_internal_network_results(active_hosts)
            
        self.results['internal_networks'] = {
            'local_networks': local_networks,
            'internal_ranges': internal_ranges,
            'active_hosts': active_hosts
        }
        
        console.print(f"[green]✅ 發現 {len(active_hosts)} 個活躍內網主機[/green]")

    def get_local_networks(self):
        """獲取本機網路資訊"""
        local_networks = []
        
        try:
            # 獲取本機IP地址
            result = subprocess.run(['ipconfig', '/all'], capture_output=True, text=True, shell=True)
            if result.returncode != 0:
                # Linux/macOS
                result = subprocess.run(['ifconfig'], capture_output=True, text=True)
            
            output = result.stdout
            
            # 解析網路介面
            import re
            ip_pattern = r'(\d+\.\d+\.\d+\.\d+)'
            ips = re.findall(ip_pattern, output)
            
            for ip in ips:
                try:
                    ip_obj = ipaddress.ip_address(ip)
                    if ip_obj.is_private and not ip_obj.is_loopback:
                        # 計算網路範圍
                        if ip.startswith('192.168.'):
                            network = f"{'.'.join(ip.split('.')[:-1])}.0/24"
                        elif ip.startswith('10.'):
                            network = f"{'.'.join(ip.split('.')[:-1])}.0/24"
                        elif ip.startswith('172.'):
                            network = f"{'.'.join(ip.split('.')[:-1])}.0/24"
                        else:
                            continue
                            
                        if network not in local_networks:
                            local_networks.append(network)
                except:
                    continue
                    
        except Exception as e:
            console.print(f"[red]❌ 獲取本機網路資訊失敗: {e}[/red]")
            
        return local_networks

    def discover_internal_ranges(self, local_networks):
        """發現內網範圍"""
        internal_ranges = []
        
        # 常見內網範圍
        common_ranges = [
            '192.168.0.0/24',
            '192.168.1.0/24',
            '192.168.2.0/24',
            '192.168.10.0/24',
            '192.168.100.0/24',
            '10.0.0.0/24',
            '10.0.1.0/24',
            '10.1.0.0/24',
            '172.16.0.0/24',
            '172.16.1.0/24'
        ]
        
        # 添加本機網路
        internal_ranges.extend(local_networks)
        
        # 添加常見範圍
        for range_ip in common_ranges:
            if range_ip not in internal_ranges:
                internal_ranges.append(range_ip)
                
        return internal_ranges

    def scan_internal_hosts(self, internal_ranges):
        """掃描內網活躍主機"""
        active_hosts = []
        
        def ping_host(ip):
            try:
                # Windows ping
                result = subprocess.run(['ping', '-n', '1', '-w', '1000', ip], 
                                      capture_output=True, text=True, timeout=2)
                if result.returncode == 0:
                    return ip
                    
                # Linux/macOS ping
                result = subprocess.run(['ping', '-c', '1', '-W', '1', ip], 
                                      capture_output=True, text=True, timeout=2)
                if result.returncode == 0:
                    return ip
            except:
                pass
            return None
        
        # 併發掃描
        with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
            futures = []
            
            for network in internal_ranges:
                try:
                    net = ipaddress.ip_network(network, strict=False)
                    for ip in net.hosts():
                        if len(futures) < 254:  # 限制掃描範圍
                            futures.append(executor.submit(ping_host, str(ip)))
                except:
                    continue
            
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    active_hosts.append(result)
                    
        return active_hosts

    def analyze_internal_network_results(self, active_hosts):
        """分析內網掃描結果"""
        console.print(f"\n[yellow]📊 內網掃描結果分析[/yellow]")
        
        table = Table(title="發現的內網主機")
        table.add_column("IP地址", style="cyan")
        table.add_column("網路段", style="green")
        table.add_column("主機類型", style="yellow")
        
        for ip in active_hosts:
            network_segment = '.'.join(ip.split('.')[:-1]) + '.0/24'
            host_type = self.identify_host_type(ip)
            table.add_row(ip, network_segment, host_type)
            
        console.print(table)

    def identify_host_type(self, ip):
        """識別主機類型"""
        # 基於IP模式識別
        if ip.endswith('.1'):
            return "可能是路由器/閘道"
        elif ip.endswith('.254') or ip.endswith('.253'):
            return "可能是網路設備"
        elif ip.split('.')[-1] in ['2', '3', '4', '5']:
            return "可能是伺服器"
        else:
            return "工作站/終端設備"

    def discover_vpn_endpoints(self):
        """發現VPN端點"""
        console.print("\n[bold cyan]🔍 VPN端點發現[/bold cyan]")
        
        with Progress() as progress:
            task = progress.add_task("掃描VPN端點...", total=100)
            
            # 掃描常見VPN端口
            progress.update(task, advance=25, description="掃描VPN端口...")
            vpn_ports = self.scan_vpn_ports()
            
            # DNS查詢VPN域名
            progress.update(task, advance=25, description="查詢VPN域名...")
            vpn_domains = self.discover_vpn_domains()
            
            # SSL/TLS證書分析
            progress.update(task, advance=25, description="分析SSL證書...")
            vpn_ssl_info = self.analyze_vpn_ssl()
            
            # 整合VPN發現結果
            progress.update(task, advance=25, description="整合發現結果...")
            self.integrate_vpn_results(vpn_ports, vpn_domains, vpn_ssl_info)
            
        self.results['vpn_discovery'] = {
            'vpn_ports': vpn_ports,
            'vpn_domains': vpn_domains,
            'ssl_info': vpn_ssl_info
        }
        
        console.print(f"[green]✅ 發現 {len(self.vpn_endpoints)} 個VPN端點[/green]")

    def scan_vpn_ports(self):
        """掃描VPN相關端口"""
        vpn_ports = {
            1723: 'PPTP VPN',
            500: 'IPSec IKE',
            4500: 'IPSec NAT-T',
            1701: 'L2TP',
            443: 'SSL VPN',
            993: 'OpenVPN (SSL)',
            1194: 'OpenVPN (UDP)',
            8080: 'SSL VPN (Alt)',
            8443: 'SSL VPN (Alt)',
            10443: 'SSL VPN (Alt)'
        }
        
        discovered_vpn = []
        
        def scan_port(ip, port, service):
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(2)
                result = sock.connect_ex((ip, port))
                sock.close()
                
                if result == 0:
                    return {'ip': ip, 'port': port, 'service': service}
            except:
                pass
            return None
        
        # 掃描本機網路的VPN端口
        local_networks = self.get_local_networks()
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
            futures = []
            
            for network in local_networks:
                try:
                    net = ipaddress.ip_network(network, strict=False)
                    for ip in list(net.hosts())[:20]:  # 限制掃描範圍
                        for port, service in vpn_ports.items():
                            futures.append(executor.submit(scan_port, str(ip), port, service))
                except:
                    continue
            
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    discovered_vpn.append(result)
                    
        return discovered_vpn

    def discover_vpn_domains(self):
        """發現VPN相關域名"""
        vpn_domains = []
        
        # 常見VPN域名模式
        vpn_keywords = [
            'vpn', 'ssl', 'remote', 'access', 'gateway',
            'secure', 'connect', 'tunnel', 'anyconnect'
        ]
        
        # 假設有一個基礎域名
        base_domain = Prompt.ask("請輸入要掃描的基礎域名 (可選)", default="")
        
        if base_domain:
            for keyword in vpn_keywords:
                vpn_subdomain = f"{keyword}.{base_domain}"
                try:
                    socket.gethostbyname(vpn_subdomain)
                    vpn_domains.append(vpn_subdomain)
                except:
                    continue
                    
        return vpn_domains

    def analyze_vpn_ssl(self):
        """分析VPN SSL證書"""
        ssl_info = []
        
        # 分析發現的VPN端點的SSL證書
        for endpoint in self.vpn_endpoints:
            if endpoint.get('port') in [443, 8443, 10443]:
                cert_info = self.get_ssl_certificate(endpoint['ip'], endpoint['port'])
                if cert_info:
                    ssl_info.append({
                        'endpoint': endpoint,
                        'certificate': cert_info
                    })
                    
        return ssl_info

    def get_ssl_certificate(self, hostname, port):
        """獲取SSL證書資訊"""
        try:
            import ssl
            context = ssl.create_default_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE
            
            with socket.create_connection((hostname, port), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    cert = ssock.getpeercert()
                    return {
                        'subject': cert.get('subject'),
                        'issuer': cert.get('issuer'),
                        'version': cert.get('version'),
                        'serial_number': cert.get('serialNumber'),
                        'not_before': cert.get('notBefore'),
                        'not_after': cert.get('notAfter')
                    }
        except:
            return None

    def integrate_vpn_results(self, vpn_ports, vpn_domains, vpn_ssl_info):
        """整合VPN發現結果"""
        # 整合端口掃描結果
        for vpn_port in vpn_ports:
            self.vpn_endpoints.append({
                'type': 'port_scan',
                'ip': vpn_port['ip'],
                'port': vpn_port['port'],
                'service': vpn_port['service'],
                'status': 'active'
            })
        
        # 整合域名發現結果
        for domain in vpn_domains:
            try:
                ip = socket.gethostbyname(domain)
                self.vpn_endpoints.append({
                    'type': 'dns_discovery',
                    'domain': domain,
                    'ip': ip,
                    'status': 'resolved'
                })
            except:
                continue

    def discover_active_hosts(self):
        """發現活躍主機"""
        console.print("\n[bold cyan]🔍 活躍主機探測[/bold cyan]")
        
        # 如果還沒有掃描過內網，先掃描
        if 'internal_networks' not in self.results:
            self.discover_internal_networks()
        
        active_hosts = self.results.get('internal_networks', {}).get('active_hosts', [])
        
        # 詳細分析每個活躍主機
        host_details = []
        
        with Progress() as progress:
            task = progress.add_task("分析活躍主機...", total=len(active_hosts))
            
            for host in active_hosts:
                progress.update(task, advance=1, description=f"分析主機 {host}...")
                
                host_info = self.analyze_host_details(host)
                host_details.append(host_info)
                
        self.results['active_hosts'] = host_details
        
        # 顯示詳細結果
        self.display_host_analysis_results(host_details)

    def analyze_host_details(self, host_ip):
        """分析主機詳細資訊"""
        host_info = {
            'ip': host_ip,
            'hostname': '',
            'os_guess': '',
            'open_ports': [],
            'services': [],
            'vulnerability_indicators': []
        }
        
        try:
            # 嘗試反向DNS查詢
            try:
                hostname = socket.gethostbyaddr(host_ip)[0]
                host_info['hostname'] = hostname
            except:
                pass
            
            # 快速端口掃描
            common_ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 1723, 3389, 5900]
            
            for port in common_ports:
                if self.check_port_open(host_ip, port):
                    host_info['open_ports'].append(port)
                    service = self.identify_service(host_ip, port)
                    if service:
                        host_info['services'].append(service)
            
            # 作業系統猜測
            host_info['os_guess'] = self.guess_operating_system(host_info)
            
            # 漏洞指標
            host_info['vulnerability_indicators'] = self.identify_vulnerability_indicators(host_info)
            
        except Exception as e:
            console.print(f"[red]❌ 分析主機 {host_ip} 失敗: {e}[/red]")
            
        return host_info

    def check_port_open(self, ip, port, timeout=1):
        """檢查端口是否開放"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex((ip, port))
            sock.close()
            return result == 0
        except:
            return False

    def identify_service(self, ip, port):
        """識別服務"""
        service_map = {
            21: 'FTP',
            22: 'SSH',
            23: 'Telnet',
            25: 'SMTP',
            53: 'DNS',
            80: 'HTTP',
            110: 'POP3',
            135: 'RPC',
            139: 'NetBIOS',
            143: 'IMAP',
            443: 'HTTPS',
            445: 'SMB',
            993: 'IMAPS',
            995: 'POP3S',
            1723: 'PPTP',
            3389: 'RDP',
            5900: 'VNC'
        }
        
        service_name = service_map.get(port, f'Unknown ({port})')
        
        # 嘗試獲取服務橫幅
        banner = self.get_service_banner(ip, port)
        
        return {
            'port': port,
            'service': service_name,
            'banner': banner
        }

    def get_service_banner(self, ip, port, timeout=2):
        """獲取服務橫幅"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            sock.connect((ip, port))
            
            # 發送HTTP請求獲取響應
            if port in [80, 443, 8080, 8443]:
                sock.send(b'HEAD / HTTP/1.0\r\n\r\n')
            
            banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
            sock.close()
            
            return banner[:200]  # 限制長度
        except:
            return ''

    def guess_operating_system(self, host_info):
        """猜測作業系統"""
        open_ports = host_info['open_ports']
        hostname = host_info['hostname'].lower()
        
        # 基於端口組合猜測
        if 3389 in open_ports or 445 in open_ports or 135 in open_ports:
            return 'Windows'
        elif 22 in open_ports and 80 in open_ports:
            return 'Linux/Unix'
        elif 'win' in hostname or 'pc' in hostname:
            return 'Windows'
        elif hostname.startswith('ubuntu') or hostname.startswith('centos'):
            return 'Linux'
        else:
            return 'Unknown'

    def identify_vulnerability_indicators(self, host_info):
        """識別漏洞指標"""
        indicators = []
        open_ports = host_info['open_ports']
        
        # 高風險端口
        if 23 in open_ports:
            indicators.append('Telnet服務 - 明文傳輸風險')
        if 21 in open_ports:
            indicators.append('FTP服務 - 可能存在匿名訪問')
        if 139 in open_ports or 445 in open_ports:
            indicators.append('SMB服務 - 可能存在共享漏洞')
        if 3389 in open_ports:
            indicators.append('RDP服務 - 爆破攻擊目標')
        if 1723 in open_ports:
            indicators.append('PPTP VPN - 已知加密弱點')
            
        return indicators

    def display_host_analysis_results(self, host_details):
        """顯示主機分析結果"""
        console.print(f"\n[yellow]📊 活躍主機詳細分析[/yellow]")
        
        for host in host_details:
            console.print(f"\n[bold cyan]主機: {host['ip']}[/bold cyan]")
            if host['hostname']:
                console.print(f"主機名: {host['hostname']}")
            console.print(f"作業系統: {host['os_guess']}")
            
            if host['open_ports']:
                console.print(f"開放端口: {', '.join(map(str, host['open_ports']))}")
            
            if host['services']:
                console.print("服務詳情:")
                for service in host['services']:
                    console.print(f"  - {service['port']}/{service['service']}")
                    if service['banner']:
                        console.print(f"    橫幅: {service['banner'][:100]}...")
            
            if host['vulnerability_indicators']:
                console.print("[red]漏洞指標:[/red]")
                for indicator in host['vulnerability_indicators']:
                    console.print(f"  - {indicator}")

    def scan_service_ports(self):
        """掃描服務端口"""
        console.print("\n[bold cyan]🔍 服務端口掃描[/bold cyan]")
        
        target_ip = Prompt.ask("請輸入目標IP地址 (回車使用自動發現的主機)")
        
        if not target_ip and 'active_hosts' in self.results:
            # 使用已發現的主機
            hosts = [host['ip'] for host in self.results['active_hosts']]
        elif target_ip:
            hosts = [target_ip]
        else:
            console.print("[red]❌ 沒有可掃描的目標[/red]")
            return
        
        # 詳細端口掃描
        detailed_results = []
        
        with Progress() as progress:
            task = progress.add_task("掃描服務端口...", total=len(hosts))
            
            for host in hosts:
                progress.update(task, advance=1, description=f"掃描 {host}...")
                port_scan_result = self.detailed_port_scan(host)
                detailed_results.append(port_scan_result)
                
        self.results['detailed_port_scan'] = detailed_results
        self.display_port_scan_results(detailed_results)

    def detailed_port_scan(self, target_ip):
        """詳細端口掃描"""
        # 常見端口列表
        common_ports = list(range(1, 1025))  # 1-1024
        additional_ports = [1433, 1521, 3306, 5432, 5984, 6379, 8080, 8443, 9200, 27017]
        
        scan_ports = common_ports + additional_ports
        
        open_ports = []
        
        def scan_single_port(port):
            if self.check_port_open(target_ip, port, timeout=0.5):
                service = self.identify_service(target_ip, port)
                return {'port': port, 'service': service}
            return None
        
        # 併發掃描
        with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
            futures = [executor.submit(scan_single_port, port) for port in scan_ports]
            
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    open_ports.append(result)
        
        return {
            'ip': target_ip,
            'open_ports': open_ports,
            'scan_time': datetime.now().isoformat()
        }

    def display_port_scan_results(self, scan_results):
        """顯示端口掃描結果"""
        console.print(f"\n[yellow]📊 詳細端口掃描結果[/yellow]")
        
        for result in scan_results:
            console.print(f"\n[bold cyan]目標: {result['ip']}[/bold cyan]")
            console.print(f"掃描時間: {result['scan_time']}")
            console.print(f"開放端口數量: {len(result['open_ports'])}")
            
            if result['open_ports']:
                table = Table(title=f"{result['ip']} 開放端口")
                table.add_column("端口", style="cyan")
                table.add_column("服務", style="green")
                table.add_column("橫幅", style="yellow")
                
                for port_info in result['open_ports']:
                    port = str(port_info['port'])
                    service = port_info['service']['service']
                    banner = port_info['service']['banner'][:50] + "..." if len(port_info['service']['banner']) > 50 else port_info['service']['banner']
                    
                    table.add_row(port, service, banner)
                
                console.print(table)

    def analyze_network_topology(self):
        """分析網路拓撲"""
        console.print("\n[bold cyan]🔍 網路拓撲分析[/bold cyan]")
        
        # 收集網路拓撲資訊
        topology_info = {
            'gateways': [],
            'subnets': [],
            'routers': [],
            'switches': [],
            'vlans': []
        }
        
        with Progress() as progress:
            task = progress.add_task("分析網路拓撲...", total=100)
            
            # 發現網關
            progress.update(task, advance=25, description="發現網關...")
            gateways = self.discover_gateways()
            topology_info['gateways'] = gateways
            
            # 發現子網
            progress.update(task, advance=25, description="發現子網...")
            subnets = self.discover_subnets()
            topology_info['subnets'] = subnets
            
            # 路由表分析
            progress.update(task, advance=25, description="分析路由表...")
            routing_info = self.analyze_routing_table()
            topology_info['routing'] = routing_info
            
            # 網路設備識別
            progress.update(task, advance=25, description="識別網路設備...")
            network_devices = self.identify_network_devices()
            topology_info['devices'] = network_devices
            
        self.results['network_topology'] = topology_info
        self.display_topology_results(topology_info)

    def discover_gateways(self):
        """發現網關"""
        gateways = []
        
        try:
            # Windows
            result = subprocess.run(['route', 'print'], capture_output=True, text=True)
            if result.returncode != 0:
                # Linux/macOS
                result = subprocess.run(['route', '-n'], capture_output=True, text=True)
            
            output = result.stdout
            
            # 解析預設網關
            import re
            gateway_pattern = r'0\.0\.0\.0\s+0\.0\.0\.0\s+(\d+\.\d+\.\d+\.\d+)'
            matches = re.findall(gateway_pattern, output)
            
            for gateway in matches:
                if gateway not in gateways:
                    gateways.append({
                        'ip': gateway,
                        'type': 'default_gateway',
                        'reachable': self.check_port_open(gateway, 80) or self.check_port_open(gateway, 443)
                    })
                    
        except Exception as e:
            console.print(f"[red]❌ 發現網關失敗: {e}[/red]")
            
        return gateways

    def discover_subnets(self):
        """發現子網"""
        subnets = []
        
        # 基於已發現的主機分析子網
        if 'active_hosts' in self.results:
            host_ips = [host['ip'] for host in self.results['active_hosts']]
            
            # 按網段分組
            subnet_groups = {}
            for ip in host_ips:
                subnet = '.'.join(ip.split('.')[:-1]) + '.0/24'
                if subnet not in subnet_groups:
                    subnet_groups[subnet] = []
                subnet_groups[subnet].append(ip)
            
            for subnet, hosts in subnet_groups.items():
                subnets.append({
                    'network': subnet,
                    'host_count': len(hosts),
                    'hosts': hosts
                })
                
        return subnets

    def analyze_routing_table(self):
        """分析路由表"""
        routing_info = {}
        
        try:
            # 獲取路由表
            result = subprocess.run(['route', 'print'], capture_output=True, text=True)
            if result.returncode != 0:
                result = subprocess.run(['route', '-n'], capture_output=True, text=True)
            
            routing_info['raw_output'] = result.stdout
            routing_info['routes'] = self.parse_routing_table(result.stdout)
            
        except Exception as e:
            routing_info['error'] = str(e)
            
        return routing_info

    def parse_routing_table(self, route_output):
        """解析路由表"""
        routes = []
        
        lines = route_output.split('\n')
        for line in lines:
            if '.' in line and len(line.split()) >= 3:
                parts = line.split()
                if len(parts) >= 4:
                    try:
                        route = {
                            'destination': parts[0],
                            'gateway': parts[1] if parts[1] != '0.0.0.0' else 'local',
                            'interface': parts[-1] if parts[-1] else 'unknown'
                        }
                        routes.append(route)
                    except:
                        continue
                        
        return routes

    def identify_network_devices(self):
        """識別網路設備"""
        devices = []
        
        if 'active_hosts' in self.results:
            for host in self.results['active_hosts']:
                device_type = self.classify_network_device(host)
                if device_type != 'workstation':
                    devices.append({
                        'ip': host['ip'],
                        'type': device_type,
                        'hostname': host.get('hostname', ''),
                        'confidence': self.calculate_device_confidence(host, device_type)
                    })
                    
        return devices

    def classify_network_device(self, host_info):
        """分類網路設備"""
        open_ports = host_info.get('open_ports', [])
        hostname = host_info.get('hostname', '').lower()
        
        # 路由器特徵
        if any(keyword in hostname for keyword in ['router', 'gw', 'gateway', 'rt']):
            return 'router'
        
        # 交換機特徵
        if any(keyword in hostname for keyword in ['switch', 'sw']):
            return 'switch'
        
        # 防火牆特徵
        if any(keyword in hostname for keyword in ['firewall', 'fw', 'palo', 'fortigate']):
            return 'firewall'
        
        # VPN設備特徵
        if 1723 in open_ports or 500 in open_ports or 4500 in open_ports:
            return 'vpn_device'
        
        # 伺服器特徵
        if len(open_ports) > 5 or any(port in open_ports for port in [80, 443, 22, 21, 25]):
            return 'server'
        
        return 'workstation'

    def calculate_device_confidence(self, host_info, device_type):
        """計算設備類型置信度"""
        confidence = 0.5  # 基礎置信度
        
        # 基於主機名
        hostname = host_info.get('hostname', '').lower()
        if device_type in hostname:
            confidence += 0.3
        
        # 基於開放端口
        open_ports = host_info.get('open_ports', [])
        if device_type == 'router' and any(port in open_ports for port in [80, 443, 23, 22]):
            confidence += 0.2
        
        return min(confidence, 1.0)

    def display_topology_results(self, topology_info):
        """顯示拓撲分析結果"""
        console.print(f"\n[yellow]📊 網路拓撲分析結果[/yellow]")
        
        # 顯示網關
        if topology_info['gateways']:
            console.print(f"\n[bold cyan]發現的網關:[/bold cyan]")
            for gateway in topology_info['gateways']:
                status = "可達" if gateway['reachable'] else "不可達"
                console.print(f"  - {gateway['ip']} ({gateway['type']}) - {status}")
        
        # 顯示子網
        if topology_info['subnets']:
            console.print(f"\n[bold cyan]發現的子網:[/bold cyan]")
            for subnet in topology_info['subnets']:
                console.print(f"  - {subnet['network']} ({subnet['host_count']} 個主機)")
        
        # 顯示網路設備
        if topology_info['devices']:
            console.print(f"\n[bold cyan]識別的網路設備:[/bold cyan]")
            table = Table(title="網路設備")
            table.add_column("IP地址", style="cyan")
            table.add_column("設備類型", style="green")
            table.add_column("主機名", style="yellow")
            table.add_column("置信度", style="red")
            
            for device in topology_info['devices']:
                confidence = f"{device['confidence']:.1%}"
                table.add_row(
                    device['ip'],
                    device['type'],
                    device['hostname'],
                    confidence
                )
            
            console.print(table)

    def full_automatic_discovery(self):
        """全自動目標發現"""
        console.print("\n[bold cyan]🚀 全自動目標發現[/bold cyan]")
        
        console.print("[yellow]開始全自動目標發現流程...[/yellow]")
        
        # 執行完整的發現流程
        self.discover_internal_networks()
        self.discover_vpn_endpoints()
        self.analyze_network_topology()
        
        # 整合所有發現的目標
        self.integrate_all_targets()
        
        console.print("[green]✅ 全自動目標發現完成[/green]")

    def intelligent_network_probe(self):
        """智能網路探測"""
        console.print("\n[bold cyan]🧠 智能網路探測[/bold cyan]")
        
        # 智能探測邏輯
        probe_results = {}
        
        with Progress() as progress:
            task = progress.add_task("智能網路探測...", total=100)
            
            # 自適應掃描
            progress.update(task, advance=25, description="自適應網路掃描...")
            adaptive_scan = self.adaptive_network_scan()
            probe_results['adaptive_scan'] = adaptive_scan
            
            # 行為分析
            progress.update(task, advance=25, description="網路行為分析...")
            behavior_analysis = self.network_behavior_analysis()
            probe_results['behavior_analysis'] = behavior_analysis
            
            # 威脅建模
            progress.update(task, advance=25, description="構建威脅模型...")
            threat_model = self.build_threat_model()
            probe_results['threat_model'] = threat_model
            
            # 目標優先級排序
            progress.update(task, advance=25, description="目標優先級排序...")
            target_priorities = self.prioritize_targets()
            probe_results['priorities'] = target_priorities
            
        self.results['intelligent_probe'] = probe_results
        self.display_intelligent_probe_results(probe_results)

    def adaptive_network_scan(self):
        """自適應網路掃描"""
        # 基於網路回應調整掃描策略
        scan_strategy = {
            'speed': 'medium',
            'depth': 'moderate',
            'stealth': 'balanced'
        }
        
        # 分析網路回應時間
        if 'active_hosts' in self.results:
            avg_response_time = self.calculate_average_response_time()
            
            if avg_response_time < 50:  # 快速網路
                scan_strategy['speed'] = 'fast'
                scan_strategy['depth'] = 'deep'
            elif avg_response_time > 200:  # 慢速網路
                scan_strategy['speed'] = 'slow'
                scan_strategy['stealth'] = 'high'
        
        return scan_strategy

    def calculate_average_response_time(self):
        """計算平均回應時間"""
        # 簡化實現
        return 100  # 毫秒

    def network_behavior_analysis(self):
        """網路行為分析"""
        behavior_patterns = {
            'traffic_patterns': [],
            'communication_flows': [],
            'service_interactions': []
        }
        
        # 分析網路流量模式
        if 'active_hosts' in self.results:
            for host in self.results['active_hosts']:
                pattern = self.analyze_host_traffic_pattern(host)
                behavior_patterns['traffic_patterns'].append(pattern)
        
        return behavior_patterns

    def analyze_host_traffic_pattern(self, host_info):
        """分析主機流量模式"""
        return {
            'ip': host_info['ip'],
            'pattern_type': 'normal',  # 簡化實現
            'activity_level': 'medium',
            'risk_indicators': []
        }

    def build_threat_model(self):
        """構建威脅模型"""
        threat_model = {
            'attack_vectors': [],
            'entry_points': [],
            'high_value_targets': [],
            'attack_paths': []
        }
        
        # 識別攻擊向量
        if 'active_hosts' in self.results:
            for host in self.results['active_hosts']:
                vectors = self.identify_attack_vectors(host)
                threat_model['attack_vectors'].extend(vectors)
        
        return threat_model

    def identify_attack_vectors(self, host_info):
        """識別攻擊向量"""
        vectors = []
        open_ports = host_info.get('open_ports', [])
        
        for port in open_ports:
            if port in [21, 22, 23, 3389]:  # 遠程訪問服務
                vectors.append({
                    'host': host_info['ip'],
                    'port': port,
                    'vector_type': 'remote_access',
                    'risk_level': 'high'
                })
            elif port in [80, 443]:  # Web服務
                vectors.append({
                    'host': host_info['ip'],
                    'port': port,
                    'vector_type': 'web_service',
                    'risk_level': 'medium'
                })
        
        return vectors

    def prioritize_targets(self):
        """目標優先級排序"""
        priorities = []
        
        if 'active_hosts' in self.results:
            for host in self.results['active_hosts']:
                priority_score = self.calculate_target_priority(host)
                priorities.append({
                    'ip': host['ip'],
                    'priority_score': priority_score,
                    'priority_level': self.get_priority_level(priority_score),
                    'reasons': self.get_priority_reasons(host)
                })
        
        # 按優先級排序
        priorities.sort(key=lambda x: x['priority_score'], reverse=True)
        
        return priorities

    def calculate_target_priority(self, host_info):
        """計算目標優先級分數"""
        score = 0
        open_ports = host_info.get('open_ports', [])
        
        # 基於開放端口評分
        score += len(open_ports) * 10
        
        # 高風險服務加分
        if 3389 in open_ports:  # RDP
            score += 50
        if 22 in open_ports:    # SSH
            score += 30
        if 445 in open_ports:   # SMB
            score += 40
        
        # 漏洞指標加分
        vulnerability_indicators = host_info.get('vulnerability_indicators', [])
        score += len(vulnerability_indicators) * 20
        
        return score

    def get_priority_level(self, score):
        """獲取優先級等級"""
        if score >= 100:
            return 'Critical'
        elif score >= 70:
            return 'High'
        elif score >= 40:
            return 'Medium'
        else:
            return 'Low'

    def get_priority_reasons(self, host_info):
        """獲取優先級原因"""
        reasons = []
        open_ports = host_info.get('open_ports', [])
        
        if 3389 in open_ports:
            reasons.append('RDP服務可能存在爆破風險')
        if 445 in open_ports:
            reasons.append('SMB服務可能存在共享漏洞')
        if len(open_ports) > 10:
            reasons.append('開放端口數量較多')
        
        vulnerability_indicators = host_info.get('vulnerability_indicators', [])
        if vulnerability_indicators:
            reasons.append(f'發現 {len(vulnerability_indicators)} 個漏洞指標')
        
        return reasons

    def display_intelligent_probe_results(self, probe_results):
        """顯示智能探測結果"""
        console.print(f"\n[yellow]📊 智能網路探測結果[/yellow]")
        
        # 顯示目標優先級
        if 'priorities' in probe_results:
            console.print(f"\n[bold cyan]目標優先級排序:[/bold cyan]")
            
            table = Table(title="目標優先級")
            table.add_column("IP地址", style="cyan")
            table.add_column("優先級", style="green")
            table.add_column("分數", style="yellow")
            table.add_column("原因", style="red")
            
            for target in probe_results['priorities'][:10]:  # 顯示前10個
                reasons = '; '.join(target['reasons'][:2])  # 顯示前兩個原因
                table.add_row(
                    target['ip'],
                    target['priority_level'],
                    str(target['priority_score']),
                    reasons
                )
            
            console.print(table)

    def passive_target_collection(self):
        """被動目標收集"""
        console.print("\n[bold cyan]🔍 被動目標收集[/bold cyan]")
        
        passive_results = {}
        
        with Progress() as progress:
            task = progress.add_task("被動目標收集...", total=100)
            
            # ARP表分析
            progress.update(task, advance=25, description="分析ARP表...")
            arp_analysis = self.analyze_arp_table()
            passive_results['arp_analysis'] = arp_analysis
            
            # DNS快取分析
            progress.update(task, advance=25, description="分析DNS快取...")
            dns_cache = self.analyze_dns_cache()
            passive_results['dns_cache'] = dns_cache
            
            # 網路連接分析
            progress.update(task, advance=25, description="分析網路連接...")
            network_connections = self.analyze_network_connections()
            passive_results['network_connections'] = network_connections
            
            # 瀏覽器歷史分析
            progress.update(task, advance=25, description="分析瀏覽器歷史...")
            browser_history = self.analyze_browser_history()
            passive_results['browser_history'] = browser_history
            
        self.results['passive_collection'] = passive_results
        self.display_passive_collection_results(passive_results)

    def analyze_arp_table(self):
        """分析ARP表"""
        arp_entries = []
        
        try:
            result = subprocess.run(['arp', '-a'], capture_output=True, text=True)
            output = result.stdout
            
            lines = output.split('\n')
            for line in lines:
                if '(' in line and ')' in line:
                    # 解析ARP條目
                    import re
                    match = re.search(r'\((.*?)\).*?([a-fA-F0-9-]{17})', line)
                    if match:
                        ip = match.group(1)
                        mac = match.group(2)
                        arp_entries.append({
                            'ip': ip,
                            'mac': mac,
                            'vendor': self.identify_mac_vendor(mac)
                        })
                        
        except Exception as e:
            console.print(f"[red]❌ 分析ARP表失敗: {e}[/red]")
            
        return arp_entries

    def identify_mac_vendor(self, mac):
        """識別MAC地址廠商"""
        # 簡化的廠商識別
        vendor_prefixes = {
            '00:50:56': 'VMware',
            '08:00:27': 'VirtualBox',
            '00:0C:29': 'VMware',
            '00:16:3E': 'Xen',
            '52:54:00': 'QEMU'
        }
        
        mac_prefix = mac[:8].upper()
        return vendor_prefixes.get(mac_prefix, 'Unknown')

    def analyze_dns_cache(self):
        """分析DNS快取"""
        dns_entries = []
        
        try:
            # Windows
            result = subprocess.run(['ipconfig', '/displaydns'], capture_output=True, text=True)
            if result.returncode != 0:
                # Linux (如果有systemd-resolved)
                result = subprocess.run(['systemd-resolve', '--status'], capture_output=True, text=True)
            
            # 簡化的DNS快取解析
            output = result.stdout
            
            import re
            domain_pattern = r'([a-zA-Z0-9.-]+\.[a-zA-Z]{2,})'
            domains = re.findall(domain_pattern, output)
            
            for domain in set(domains):  # 去重
                dns_entries.append({
                    'domain': domain,
                    'type': 'cached_lookup'
                })
                
        except Exception as e:
            console.print(f"[red]❌ 分析DNS快取失敗: {e}[/red]")
            
        return dns_entries

    def analyze_network_connections(self):
        """分析網路連接"""
        connections = []
        
        try:
            # 使用netstat獲取網路連接
            result = subprocess.run(['netstat', '-an'], capture_output=True, text=True)
            output = result.stdout
            
            lines = output.split('\n')
            for line in lines:
                if 'ESTABLISHED' in line or 'LISTEN' in line:
                    parts = line.split()
                    if len(parts) >= 4:
                        local_addr = parts[1]
                        foreign_addr = parts[2]
                        state = parts[3]
                        
                        connections.append({
                            'local_address': local_addr,
                            'foreign_address': foreign_addr,
                            'state': state
                        })
                        
        except Exception as e:
            console.print(f"[red]❌ 分析網路連接失敗: {e}[/red]")
            
        return connections

    def analyze_browser_history(self):
        """分析瀏覽器歷史"""
        # 注意：這是一個簡化的示例，實際實現需要考慮隱私和權限問題
        browser_data = {
            'internal_sites': [],
            'admin_panels': [],
            'vpn_portals': []
        }
        
        # 模擬瀏覽器歷史分析
        console.print("[yellow]⚠️  瀏覽器歷史分析需要適當的權限[/yellow]")
        
        return browser_data

    def display_passive_collection_results(self, passive_results):
        """顯示被動收集結果"""
        console.print(f"\n[yellow]📊 被動目標收集結果[/yellow]")
        
        # 顯示ARP表分析
        if 'arp_analysis' in passive_results and passive_results['arp_analysis']:
            console.print(f"\n[bold cyan]ARP表發現的設備:[/bold cyan]")
            
            table = Table(title="ARP表條目")
            table.add_column("IP地址", style="cyan")
            table.add_column("MAC地址", style="green")
            table.add_column("廠商", style="yellow")
            
            for entry in passive_results['arp_analysis'][:10]:
                table.add_row(entry['ip'], entry['mac'], entry['vendor'])
            
            console.print(table)
        
        # 顯示DNS快取
        if 'dns_cache' in passive_results and passive_results['dns_cache']:
            console.print(f"\n[bold cyan]DNS快取發現的域名:[/bold cyan]")
            domains = [entry['domain'] for entry in passive_results['dns_cache'][:20]]
            console.print(', '.join(domains))

    def integrate_all_targets(self):
        """整合所有發現的目標"""
        all_targets = []
        
        # 整合內網主機
        if 'active_hosts' in self.results:
            for host in self.results['active_hosts']:
                target = {
                    'ip': host['ip'],
                    'type': 'internal_host',
                    'hostname': host.get('hostname', ''),
                    'os': host.get('os_guess', ''),
                    'open_ports': host.get('open_ports', []),
                    'vulnerability_indicators': host.get('vulnerability_indicators', []),
                    'priority': self.calculate_target_priority(host)
                }
                all_targets.append(target)
        
        # 整合VPN端點
        for vpn_endpoint in self.vpn_endpoints:
            target = {
                'ip': vpn_endpoint.get('ip', ''),
                'type': 'vpn_endpoint',
                'service': vpn_endpoint.get('service', ''),
                'port': vpn_endpoint.get('port', ''),
                'domain': vpn_endpoint.get('domain', ''),
                'priority': 80  # VPN端點通常是高價值目標
            }
            all_targets.append(target)
        
        # 按優先級排序
        all_targets.sort(key=lambda x: x.get('priority', 0), reverse=True)
        
        self.discovered_targets = all_targets
        
        console.print(f"\n[green]✅ 共發現 {len(all_targets)} 個潛在目標[/green]")

    def show_discovered_targets(self):
        """顯示發現的目標"""
        console.print("\n[bold cyan]🎯 發現的滲透目標[/bold cyan]")
        
        if not self.discovered_targets:
            # 如果沒有目標，嘗試整合
            self.integrate_all_targets()
        
        if not self.discovered_targets:
            console.print("[red]❌ 沒有發現任何目標[/red]")
            return
        
        table = Table(title="滲透目標清單")
        table.add_column("IP地址", style="cyan")
        table.add_column("類型", style="green")
        table.add_column("主機名", style="yellow")
        table.add_column("開放端口", style="blue")
        table.add_column("優先級", style="red")
        
        for target in self.discovered_targets:
            ports = ', '.join(map(str, target.get('open_ports', [])))
            if len(ports) > 30:
                ports = ports[:30] + "..."
            
            priority_level = self.get_priority_level(target.get('priority', 0))
            
            table.add_row(
                target.get('ip', ''),
                target.get('type', ''),
                target.get('hostname', ''),
                ports,
                priority_level
            )
        
        console.print(table)

    def generate_target_report(self):
        """生成目標報告"""
        console.print("\n[bold cyan]📊 生成目標報告[/bold cyan]")
        
        if not self.discovered_targets:
            self.integrate_all_targets()
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'session_id': self.session_id,
            'summary': {
                'total_targets': len(self.discovered_targets),
                'internal_hosts': len([t for t in self.discovered_targets if t['type'] == 'internal_host']),
                'vpn_endpoints': len([t for t in self.discovered_targets if t['type'] == 'vpn_endpoint']),
                'high_priority_targets': len([t for t in self.discovered_targets if t.get('priority', 0) >= 100])
            },
            'targets': self.discovered_targets,
            'discovery_results': self.results
        }
        
        # 儲存報告
        filename = f"target_discovery_report_{self.session_id}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        console.print(f"[green]✅ 目標報告已儲存: {filename}[/green]")
        
        # 顯示報告摘要
        self.display_report_summary(report)

    def display_report_summary(self, report):
        """顯示報告摘要"""
        console.print(f"\n[yellow]📋 目標發現報告摘要[/yellow]")
        
        summary = report['summary']
        
        console.print(f"總目標數量: {summary['total_targets']}")
        console.print(f"內網主機: {summary['internal_hosts']}")
        console.print(f"VPN端點: {summary['vpn_endpoints']}")
        console.print(f"高優先級目標: {summary['high_priority_targets']}")
        
        # 顯示前5個高優先級目標
        if self.discovered_targets:
            console.print(f"\n[bold cyan]前5個高優先級目標:[/bold cyan]")
            
            for i, target in enumerate(self.discovered_targets[:5], 1):
                priority_level = self.get_priority_level(target.get('priority', 0))
                console.print(f"{i}. {target.get('ip', '')} ({target.get('type', '')}) - {priority_level}")

    def export_target_list(self):
        """導出目標清單"""
        console.print("\n[bold cyan]📤 導出目標清單[/bold cyan]")
        
        if not self.discovered_targets:
            self.integrate_all_targets()
        
        if not self.discovered_targets:
            console.print("[red]❌ 沒有可導出的目標[/red]")
            return
        
        # 多種格式導出
        formats = {
            '1': 'JSON',
            '2': 'CSV',
            '3': '文本清單',
            '4': 'Nmap目標格式'
        }
        
        console.print("選擇導出格式:")
        for key, format_name in formats.items():
            console.print(f"{key}. {format_name}")
        
        choice = Prompt.ask("請選擇格式", choices=list(formats.keys()))
        
        filename_base = f"targets_{self.session_id}"
        
        if choice == '1':  # JSON
            self.export_json_targets(filename_base)
        elif choice == '2':  # CSV
            self.export_csv_targets(filename_base)
        elif choice == '3':  # 文本清單
            self.export_text_targets(filename_base)
        elif choice == '4':  # Nmap格式
            self.export_nmap_targets(filename_base)

    def export_json_targets(self, filename_base):
        """導出JSON格式目標"""
        filename = f"{filename_base}.json"
        
        export_data = {
            'targets': self.discovered_targets,
            'export_time': datetime.now().isoformat(),
            'total_count': len(self.discovered_targets)
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)
        
        console.print(f"[green]✅ JSON格式目標清單已導出: {filename}[/green]")

    def export_csv_targets(self, filename_base):
        """導出CSV格式目標"""
        filename = f"{filename_base}.csv"
        
        import csv
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['IP地址', '類型', '主機名', '開放端口', '優先級分數', '優先級等級'])
            
            for target in self.discovered_targets:
                ports = '; '.join(map(str, target.get('open_ports', [])))
                priority_level = self.get_priority_level(target.get('priority', 0))
                
                writer.writerow([
                    target.get('ip', ''),
                    target.get('type', ''),
                    target.get('hostname', ''),
                    ports,
                    target.get('priority', 0),
                    priority_level
                ])
        
        console.print(f"[green]✅ CSV格式目標清單已導出: {filename}[/green]")

    def export_text_targets(self, filename_base):
        """導出文本格式目標"""
        filename = f"{filename_base}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("滲透測試目標清單\n")
            f.write("=" * 50 + "\n\n")
            
            for i, target in enumerate(self.discovered_targets, 1):
                f.write(f"{i}. IP: {target.get('ip', '')}\n")
                f.write(f"   類型: {target.get('type', '')}\n")
                f.write(f"   主機名: {target.get('hostname', '')}\n")
                f.write(f"   開放端口: {', '.join(map(str, target.get('open_ports', [])))}\n")
                f.write(f"   優先級: {self.get_priority_level(target.get('priority', 0))}\n")
                f.write("\n")
        
        console.print(f"[green]✅ 文本格式目標清單已導出: {filename}[/green]")

    def export_nmap_targets(self, filename_base):
        """導出Nmap格式目標"""
        filename = f"{filename_base}_nmap.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            for target in self.discovered_targets:
                ip = target.get('ip', '')
                if ip:
                    f.write(ip + "\n")
        
        console.print(f"[green]✅ Nmap格式目標清單已導出: {filename}[/green]")
        console.print(f"[yellow]使用方法: nmap -iL {filename} [其他選項][/yellow]")

def main():
    """主函數"""
    try:
        discovery = AutomaticTargetDiscovery()
        discovery.display_banner()
        discovery.main_menu()
    except KeyboardInterrupt:
        console.print("\n[bold red]⚠️ 程式被中斷[/bold red]")
    except Exception as e:
        console.print(f"\n[bold red]❌ 錯誤: {e}[/bold red]")

if __name__ == "__main__":
    main()

