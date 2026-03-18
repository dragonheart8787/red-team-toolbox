#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
網路追蹤工具
用於追蹤網路活動和連接
"""

import requests
import socket
import dns.resolver
import json
import time
import threading
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.live import Live
from rich.layout import Layout
from rich.text import Text
import psutil
import subprocess
import platform

class NetworkTracker:
    def __init__(self):
        self.console = Console()
        self.tracking_data = []
        self.is_tracking = False
        
    def print_banner(self):
        """顯示工具橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                    網路追蹤工具 v1.0                          ║
║                    Network Tracker                           ║
╚══════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold blue"))
        
    def get_network_connections(self):
        """獲取當前網路連接"""
        connections = []
        
        try:
            # 獲取所有網路連接
            net_connections = psutil.net_connections()
            
            for conn in net_connections:
                if conn.status == 'ESTABLISHED':
                    connection_info = {
                        'local_address': f"{conn.laddr.ip}:{conn.laddr.port}",
                        'remote_address': f"{conn.raddr.ip}:{conn.raddr.port}",
                        'status': conn.status,
                        'pid': conn.pid,
                        'process_name': self.get_process_name(conn.pid) if conn.pid else 'Unknown'
                    }
                    connections.append(connection_info)
                    
        except Exception as e:
            self.console.print(f"[red]❌ 獲取網路連接失敗: {e}[/red]")
            
        return connections
        
    def get_process_name(self, pid):
        """獲取進程名稱"""
        try:
            process = psutil.Process(pid)
            return process.name()
        except:
            return 'Unknown'
            
    def get_network_interfaces(self):
        """獲取網路介面資訊"""
        interfaces = []
        
        try:
            net_if_addrs = psutil.net_if_addrs()
            
            for interface, addresses in net_if_addrs.items():
                for addr in addresses:
                    if addr.family == socket.AF_INET:  # IPv4
                        interface_info = {
                            'name': interface,
                            'address': addr.address,
                            'netmask': addr.netmask,
                            'family': 'IPv4'
                        }
                        interfaces.append(interface_info)
                    elif addr.family == socket.AF_INET6:  # IPv6
                        interface_info = {
                            'name': interface,
                            'address': addr.address,
                            'netmask': addr.netmask,
                            'family': 'IPv6'
                        }
                        interfaces.append(interface_info)
                        
        except Exception as e:
            self.console.print(f"[red]❌ 獲取網路介面失敗: {e}[/red]")
            
        return interfaces
        
    def get_network_stats(self):
        """獲取網路統計資訊"""
        try:
            net_io = psutil.net_io_counters()
            return {
                'bytes_sent': net_io.bytes_sent,
                'bytes_recv': net_io.bytes_recv,
                'packets_sent': net_io.packets_sent,
                'packets_recv': net_io.packets_recv,
                'errin': net_io.errin,
                'errout': net_io.errout,
                'dropin': net_io.dropin,
                'dropout': net_io.dropout
            }
        except Exception as e:
            self.console.print(f"[red]❌ 獲取網路統計失敗: {e}[/red]")
            return None
            
    def trace_route(self, target):
        """路由追蹤"""
        self.console.print(f"\n[bold green]🔍 路由追蹤: {target}[/bold green]")
        
        try:
            if platform.system() == "Windows":
                result = subprocess.run(['tracert', target], 
                                     capture_output=True, text=True, timeout=30)
            else:
                result = subprocess.run(['traceroute', target], 
                                     capture_output=True, text=True, timeout=30)
                
            if result.returncode == 0:
                self.console.print(result.stdout)
                return result.stdout
            else:
                self.console.print(f"[red]❌ 路由追蹤失敗: {result.stderr}[/red]")
                return None
                
        except Exception as e:
            self.console.print(f"[red]❌ 路由追蹤失敗: {e}[/red]")
            return None
            
    def ping_host(self, target):
        """Ping主機"""
        self.console.print(f"\n[bold yellow]🏓 Ping測試: {target}[/bold yellow]")
        
        try:
            if platform.system() == "Windows":
                result = subprocess.run(['ping', '-n', '4', target], 
                                     capture_output=True, text=True, timeout=30)
            else:
                result = subprocess.run(['ping', '-c', '4', target], 
                                     capture_output=True, text=True, timeout=30)
                
            if result.returncode == 0:
                self.console.print(result.stdout)
                return result.stdout
            else:
                self.console.print(f"[red]❌ Ping失敗: {result.stderr}[/red]")
                return None
                
        except Exception as e:
            self.console.print(f"[red]❌ Ping失敗: {e}[/red]")
            return None
            
    def dns_lookup(self, domain):
        """DNS查詢"""
        self.console.print(f"\n[bold cyan]🔍 DNS查詢: {domain}[/bold cyan]")
        
        try:
            # A記錄
            answers = dns.resolver.resolve(domain, 'A')
            self.console.print(f"[green]✅ A記錄:[/green]")
            for answer in answers:
                self.console.print(f"  {answer}")
                
            # AAAA記錄
            try:
                answers = dns.resolver.resolve(domain, 'AAAA')
                self.console.print(f"[green]✅ AAAA記錄:[/green]")
                for answer in answers:
                    self.console.print(f"  {answer}")
            except:
                pass
                
            # MX記錄
            try:
                answers = dns.resolver.resolve(domain, 'MX')
                self.console.print(f"[green]✅ MX記錄:[/green]")
                for answer in answers:
                    self.console.print(f"  {answer}")
            except:
                pass
                
            # NS記錄
            try:
                answers = dns.resolver.resolve(domain, 'NS')
                self.console.print(f"[green]✅ NS記錄:[/green]")
                for answer in answers:
                    self.console.print(f"  {answer}")
            except:
                pass
                
            # TXT記錄
            try:
                answers = dns.resolver.resolve(domain, 'TXT')
                self.console.print(f"[green]✅ TXT記錄:[/green]")
                for answer in answers:
                    self.console.print(f"  {answer}")
            except:
                pass
                
        except Exception as e:
            self.console.print(f"[red]❌ DNS查詢失敗: {e}[/red]")
            
    def monitor_network_activity(self, duration=60):
        """監控網路活動"""
        self.console.print(f"\n[bold magenta]📊 網路活動監控 ({duration}秒)[/bold magenta]")
        
        self.is_tracking = True
        start_time = time.time()
        
        def update_display():
            while self.is_tracking and (time.time() - start_time) < duration:
                # 獲取網路統計
                stats = self.get_network_stats()
                connections = self.get_network_connections()
                
                # 創建顯示表格
                table = Table(title="網路活動監控")
                table.add_column("時間", style="cyan")
                table.add_column("連接數", style="green")
                table.add_column("發送位元組", style="yellow")
                table.add_column("接收位元組", style="blue")
                table.add_column("錯誤數", style="red")
                
                if stats:
                    elapsed = int(time.time() - start_time)
                    table.add_row(
                        f"{elapsed}s",
                        str(len(connections)),
                        f"{stats['bytes_sent']:,}",
                        f"{stats['bytes_recv']:,}",
                        str(stats['errin'] + stats['errout'])
                    )
                    
                self.console.clear()
                self.console.print(table)
                
                # 顯示活躍連接
                if connections:
                    conn_table = Table(title="活躍網路連接")
                    conn_table.add_column("本地地址", style="cyan")
                    conn_table.add_column("遠程地址", style="green")
                    conn_table.add_column("進程", style="yellow")
                    
                    for conn in connections[:10]:  # 只顯示前10個
                        conn_table.add_row(
                            conn['local_address'],
                            conn['remote_address'],
                            conn['process_name']
                        )
                        
                    self.console.print(conn_table)
                    
                time.sleep(1)
                
        # 在新線程中運行監控
        monitor_thread = threading.Thread(target=update_display)
        monitor_thread.start()
        
        # 等待監控完成
        monitor_thread.join()
        self.is_tracking = False
        
    def generate_network_report(self):
        """生成網路報告"""
        self.console.print(f"\n[bold blue]📊 網路狀態報告[/bold blue]")
        self.console.print("=" * 60)
        
        # 網路介面
        interfaces = self.get_network_interfaces()
        if interfaces:
            self.console.print(f"\n[bold]🌐 網路介面:[/bold]")
            for interface in interfaces:
                self.console.print(f"  {interface['name']}: {interface['address']} ({interface['family']})")
                
        # 網路統計
        stats = self.get_network_stats()
        if stats:
            self.console.print(f"\n[bold]📈 網路統計:[/bold]")
            self.console.print(f"  發送位元組: {stats['bytes_sent']:,}")
            self.console.print(f"  接收位元組: {stats['bytes_recv']:,}")
            self.console.print(f"  發送封包: {stats['packets_sent']:,}")
            self.console.print(f"  接收封包: {stats['packets_recv']:,}")
            self.console.print(f"  錯誤數: {stats['errin'] + stats['errout']}")
            self.console.print(f"  丟棄數: {stats['dropin'] + stats['dropout']}")
            
        # 網路連接
        connections = self.get_network_connections()
        if connections:
            self.console.print(f"\n[bold]🔗 活躍連接: {len(connections)}個[/bold]")
            for conn in connections[:5]:  # 只顯示前5個
                self.console.print(f"  {conn['local_address']} -> {conn['remote_address']} ({conn['process_name']})")
                
    def save_network_report(self, data):
        """保存網路報告"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"network_report_{timestamp}.json"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2, default=str)
            self.console.print(f"\n[green]✅ 網路報告已保存到: {filename}[/green]")
        except Exception as e:
            self.console.print(f"[red]❌ 保存報告失敗: {e}[/red]")
            
    def run_network_tracker(self):
        """執行網路追蹤"""
        self.print_banner()
        
        while True:
            self.console.print("\n[bold]請選擇功能:[/bold]")
            self.console.print("1. 顯示網路狀態")
            self.console.print("2. 監控網路活動")
            self.console.print("3. Ping測試")
            self.console.print("4. 路由追蹤")
            self.console.print("5. DNS查詢")
            self.console.print("6. 退出")
            
            choice = input("\n請輸入選項 (1-6): ").strip()
            
            if choice == '1':
                self.generate_network_report()
                
            elif choice == '2':
                duration = input("請輸入監控時間(秒): ").strip()
                try:
                    duration = int(duration)
                    self.monitor_network_activity(duration)
                except ValueError:
                    self.console.print("[red]❌ 請輸入有效的數字[/red]")
                    
            elif choice == '3':
                target = input("請輸入目標主機: ").strip()
                if target:
                    self.ping_host(target)
                    
            elif choice == '4':
                target = input("請輸入目標主機: ").strip()
                if target:
                    self.trace_route(target)
                    
            elif choice == '5':
                domain = input("請輸入域名: ").strip()
                if domain:
                    self.dns_lookup(domain)
                    
            elif choice == '6':
                self.console.print("[yellow]👋 再見！[/yellow]")
                break
                
            else:
                self.console.print("[red]❌ 無效選項[/red]")

def main():
    """主函數"""
    tracker = NetworkTracker()
    tracker.run_network_tracker()

if __name__ == "__main__":
    main() 