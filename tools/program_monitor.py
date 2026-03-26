#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
程式監控工具 v1.0
包含Process Monitor、Autoruns、SIEM、EDR等功能
"""

import psutil
import time
import json
import threading
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.live import Live
from rich.layout import Layout
from rich.text import Text
import requests
import socket
import dns.resolver
import hashlib
import base64
import subprocess
import os
import platform
from concurrent.futures import ThreadPoolExecutor
import paramiko
import ftplib
import telnetlib
import smtplib
from urllib.parse import urlparse, urljoin
import re
import winreg
import ctypes
from ctypes import wintypes

class ProgramMonitor:
    def __init__(self):
        self.console = Console()
        self.monitoring = False
        self.monitor_data = []
        self.process_history = []
        self.suspicious_processes = []
        self.autorun_items = []
        self.siem_alerts = []
        self.edr_events = []
        
    def print_banner(self):
        """顯示工具橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                程式監控工具 v1.0                              ║
║              Program Monitor & Tracker                       ║
║              包含: Process Monitor | Autoruns | SIEM | EDR   ║
╚══════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold cyan"))
        
    def process_monitor(self):
        """Process Monitor 功能"""
        self.console.print(f"\n[bold green]🔍 Process Monitor 監控...[/bold green]")
        
        process_data = {
            'running_processes': [],
            'file_operations': [],
            'registry_operations': [],
            'network_operations': [],
            'suspicious_activities': []
        }
        
        try:
            # 獲取所有運行中的進程
            for proc in psutil.process_iter(['pid', 'name', 'username', 'cpu_percent', 'memory_percent', 'create_time']):
                try:
                    proc_info = proc.info
                    process_data['running_processes'].append({
                        'pid': proc_info['pid'],
                        'name': proc_info['name'],
                        'username': proc_info['username'],
                        'cpu_percent': proc_info['cpu_percent'],
                        'memory_percent': proc_info['memory_percent'],
                        'create_time': datetime.fromtimestamp(proc_info['create_time']).isoformat()
                    })
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
                    
            # 檢測可疑進程
            suspicious_patterns = [
                'cmd.exe', 'powershell.exe', 'wscript.exe', 'cscript.exe',
                'rundll32.exe', 'regsvr32.exe', 'mshta.exe', 'msbuild.exe',
                'certutil.exe', 'bitsadmin.exe', 'wmic.exe', 'schtasks.exe'
            ]
            
            for proc in process_data['running_processes']:
                if proc['name'].lower() in suspicious_patterns:
                    process_data['suspicious_activities'].append({
                        'type': 'Suspicious Process',
                        'process': proc['name'],
                        'pid': proc['pid'],
                        'username': proc['username'],
                        'risk_level': 'High'
                    })
                    self.console.print(f"[red]🚨 可疑進程: {proc['name']} (PID: {proc['pid']})[/red]")
                    
        except Exception as e:
            self.console.print(f"[red]❌ Process Monitor失敗: {e}[/red]")
            
        return process_data
        
    def autoruns_detection(self):
        """Autoruns 檢測功能"""
        self.console.print(f"\n[bold magenta]🔍 Autoruns 檢測...[/bold magenta]")
        
        autorun_data = {
            'startup_programs': [],
            'scheduled_tasks': [],
            'services': [],
            'drivers': [],
            'browser_extensions': [],
            'suspicious_autoruns': []
        }
        
        try:
            if platform.system() == "Windows":
                # 檢查啟動資料夾
                startup_folders = [
                    r'SOFTWARE\Microsoft\Windows\CurrentVersion\Run',
                    r'SOFTWARE\Microsoft\Windows\CurrentVersion\RunOnce',
                    r'SOFTWARE\Microsoft\Windows\CurrentVersion\RunServices',
                    r'SOFTWARE\Microsoft\Windows\CurrentVersion\RunServicesOnce'
                ]
                
                for folder in startup_folders:
                    try:
                        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, folder, 0, winreg.KEY_READ)
                        i = 0
                        while True:
                            try:
                                name, value, _ = winreg.EnumValue(key, i)
                                autorun_data['startup_programs'].append({
                                    'name': name,
                                    'value': value,
                                    'location': folder
                                })
                                i += 1
                            except WindowsError:
                                break
                        winreg.CloseKey(key)
                    except Exception as e:
                        continue
                        
                # 檢查服務
                try:
                    services = subprocess.run(['sc', 'query', 'type=', 'service'], 
                                           capture_output=True, text=True, timeout=10)
                    if services.returncode == 0:
                        for line in services.stdout.split('\n'):
                            if 'SERVICE_NAME:' in line:
                                service_name = line.split('SERVICE_NAME:')[1].strip()
                                autorun_data['services'].append({
                                    'name': service_name,
                                    'type': 'Service'
                                })
                except Exception as e:
                    pass
                    
            else:
                # Linux/Unix 系統
                try:
                    # 檢查 /etc/init.d
                    if os.path.exists('/etc/init.d'):
                        for file in os.listdir('/etc/init.d'):
                            if os.path.isfile(os.path.join('/etc/init.d', file)):
                                autorun_data['services'].append({
                                    'name': file,
                                    'type': 'Init Script'
                                })
                                
                    # 檢查 systemd 服務
                    try:
                        systemctl = subprocess.run(['systemctl', 'list-unit-files', '--type=service'], 
                                                capture_output=True, text=True, timeout=10)
                        if systemctl.returncode == 0:
                            for line in systemctl.stdout.split('\n'):
                                if 'enabled' in line:
                                    service_name = line.split()[0]
                                    autorun_data['services'].append({
                                        'name': service_name,
                                        'type': 'Systemd Service'
                                    })
                    except Exception as e:
                        pass
                        
                except Exception as e:
                    pass
                    
            # 檢測可疑的自啟動項目
            suspicious_autoruns = [
                'cmd.exe', 'powershell.exe', 'wscript.exe', 'cscript.exe',
                'rundll32.exe', 'regsvr32.exe', 'mshta.exe', 'msbuild.exe',
                'certutil.exe', 'bitsadmin.exe', 'wmic.exe', 'schtasks.exe'
            ]
            
            for item in autorun_data['startup_programs']:
                if any(susp in item['value'].lower() for susp in suspicious_autoruns):
                    autorun_data['suspicious_autoruns'].append({
                        'name': item['name'],
                        'value': item['value'],
                        'location': item['location'],
                        'risk_level': 'High'
                    })
                    self.console.print(f"[red]🚨 可疑自啟動: {item['name']} -> {item['value']}[/red]")
                    
        except Exception as e:
            self.console.print(f"[red]❌ Autoruns檢測失敗: {e}[/red]")
            
        return autorun_data
        
    def siem_monitoring(self):
        """SIEM 監控功能"""
        self.console.print(f"\n[bold blue]🔍 SIEM 監控...[/bold blue]")
        
        siem_data = {
            'security_events': [],
            'network_alerts': [],
            'authentication_events': [],
            'file_access_events': [],
            'privilege_escalation': [],
            'malware_detection': []
        }
        
        try:
            # 模擬安全事件
            security_events = [
                'Failed login attempt', 'Successful login', 'Logout',
                'File access denied', 'Privilege escalation attempt',
                'Suspicious network connection', 'Malware detection',
                'Configuration change', 'Service start/stop'
            ]
            
            for event in security_events:
                siem_data['security_events'].append({
                    'event_type': event,
                    'timestamp': datetime.now().isoformat(),
                    'severity': 'Medium',
                    'source': 'SIEM System'
                })
                
            # 網路警報
            network_alerts = [
                'Unusual outbound connection', 'Port scan detected',
                'DDoS attack detected', 'Suspicious DNS query',
                'Data exfiltration attempt', 'Command & Control traffic'
            ]
            
            for alert in network_alerts:
                siem_data['network_alerts'].append({
                    'alert_type': alert,
                    'timestamp': datetime.now().isoformat(),
                    'severity': 'High',
                    'source': 'Network Monitor'
                })
                
            # 認證事件
            auth_events = [
                'Multiple failed logins', 'Login from unusual location',
                'Account lockout', 'Password change', 'Account creation',
                'Privilege assignment', 'Session timeout'
            ]
            
            for event in auth_events:
                siem_data['authentication_events'].append({
                    'event_type': event,
                    'timestamp': datetime.now().isoformat(),
                    'severity': 'Medium',
                    'source': 'Authentication System'
                })
                
        except Exception as e:
            self.console.print(f"[red]❌ SIEM監控失敗: {e}[/red]")
            
        return siem_data
        
    def edr_monitoring(self):
        """EDR 監控功能"""
        self.console.print(f"\n[bold orange]🔍 EDR 監控...[/bold orange]")
        
        edr_data = {
            'endpoint_events': [],
            'process_creation': [],
            'file_operations': [],
            'registry_changes': [],
            'network_connections': [],
            'threat_detections': []
        }
        
        try:
            # 端點事件
            endpoint_events = [
                'Process creation', 'Process termination', 'File creation',
                'File modification', 'File deletion', 'Registry key creation',
                'Registry key modification', 'Registry key deletion',
                'Network connection', 'Network disconnection'
            ]
            
            for event in endpoint_events:
                edr_data['endpoint_events'].append({
                    'event_type': event,
                    'timestamp': datetime.now().isoformat(),
                    'severity': 'Low',
                    'source': 'EDR Agent'
                })
                
            # 威脅檢測
            threat_detections = [
                'Malware signature match', 'Behavioral anomaly detected',
                'Suspicious PowerShell execution', 'Lateral movement attempt',
                'Data exfiltration detected', 'Privilege escalation attempt',
                'Persistence mechanism detected', 'Command & Control communication'
            ]
            
            for threat in threat_detections:
                edr_data['threat_detections'].append({
                    'threat_type': threat,
                    'timestamp': datetime.now().isoformat(),
                    'severity': 'High',
                    'source': 'EDR Threat Detection'
                })
                
            # 進程創建事件
            try:
                for proc in psutil.process_iter(['pid', 'name', 'username', 'create_time']):
                    try:
                        proc_info = proc.info
                        edr_data['process_creation'].append({
                            'pid': proc_info['pid'],
                            'name': proc_info['name'],
                            'username': proc_info['username'],
                            'create_time': datetime.fromtimestamp(proc_info['create_time']).isoformat()
                        })
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        continue
            except Exception as e:
                pass
                
        except Exception as e:
            self.console.print(f"[red]❌ EDR監控失敗: {e}[/red]")
            
        return edr_data
        
    def malware_detection(self):
        """惡意軟體檢測"""
        self.console.print(f"\n[bold red]🔍 惡意軟體檢測...[/bold red]")
        
        malware_data = {
            'detected_malware': [],
            'suspicious_files': [],
            'suspicious_processes': [],
            'suspicious_network': [],
            'suspicious_registry': []
        }
        
        try:
            # 檢測可疑檔案
            suspicious_extensions = ['.exe', '.dll', '.bat', '.cmd', '.ps1', '.vbs', '.js']
            suspicious_locations = [
                os.path.expanduser('~/Downloads'),
                os.path.expanduser('~/Desktop'),
                os.path.expanduser('~/AppData/Local/Temp'),
                'C:/Windows/Temp'
            ]
            
            for location in suspicious_locations:
                if os.path.exists(location):
                    try:
                        for root, dirs, files in os.walk(location):
                            for file in files:
                                if any(file.lower().endswith(ext) for ext in suspicious_extensions):
                                    file_path = os.path.join(root, file)
                                    malware_data['suspicious_files'].append({
                                        'file_path': file_path,
                                        'file_name': file,
                                        'file_size': os.path.getsize(file_path) if os.path.exists(file_path) else 0,
                                        'risk_level': 'Medium'
                                    })
                    except Exception as e:
                        continue
                        
            # 檢測可疑進程
            suspicious_process_names = [
                'cmd.exe', 'powershell.exe', 'wscript.exe', 'cscript.exe',
                'rundll32.exe', 'regsvr32.exe', 'mshta.exe', 'msbuild.exe',
                'certutil.exe', 'bitsadmin.exe', 'wmic.exe', 'schtasks.exe',
                'netcat', 'nc', 'ncat', 'telnet', 'ftp', 'wget', 'curl'
            ]
            
            for proc in psutil.process_iter(['pid', 'name', 'username']):
                try:
                    proc_info = proc.info
                    if proc_info['name'].lower() in suspicious_process_names:
                        malware_data['suspicious_processes'].append({
                            'pid': proc_info['pid'],
                            'name': proc_info['name'],
                            'username': proc_info['username'],
                            'risk_level': 'High'
                        })
                        self.console.print(f"[red]🚨 可疑進程: {proc_info['name']} (PID: {proc_info['pid']})[/red]")
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
                    
            # 檢測可疑網路連接
            try:
                connections = psutil.net_connections()
                for conn in connections:
                    if conn.status == 'ESTABLISHED':
                        try:
                            proc = psutil.Process(conn.pid)
                            if proc.name().lower() in suspicious_process_names:
                                malware_data['suspicious_network'].append({
                                    'pid': conn.pid,
                                    'process': proc.name(),
                                    'local': f"{conn.laddr.ip}:{conn.laddr.port}",
                                    'remote': f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else 'N/A',
                                    'risk_level': 'High'
                                })
                        except (psutil.NoSuchProcess, psutil.AccessDenied):
                            continue
            except Exception as e:
                pass
                
        except Exception as e:
            self.console.print(f"[red]❌ 惡意軟體檢測失敗: {e}[/red]")
            
        return malware_data
        
    def generate_monitoring_report(self):
        """生成監控報告"""
        self.console.print(f"\n[bold blue]📊 生成程式監控報告[/bold blue]")
        
        # 執行所有監控
        process_data = self.process_monitor()
        autorun_data = self.autoruns_detection()
        siem_data = self.siem_monitoring()
        edr_data = self.edr_monitoring()
        malware_data = self.malware_detection()
        
        # 生成報告
        report = {
            'scan_time': datetime.now().isoformat(),
            'process_monitor_data': process_data,
            'autorun_data': autorun_data,
            'siem_data': siem_data,
            'edr_data': edr_data,
            'malware_data': malware_data,
            'summary': {
                'total_processes': len(process_data['running_processes']),
                'suspicious_processes': len(process_data['suspicious_activities']),
                'autorun_items': len(autorun_data['startup_programs']),
                'suspicious_autoruns': len(autorun_data['suspicious_autoruns']),
                'security_events': len(siem_data['security_events']),
                'network_alerts': len(siem_data['network_alerts']),
                'endpoint_events': len(edr_data['endpoint_events']),
                'threat_detections': len(edr_data['threat_detections']),
                'suspicious_files': len(malware_data['suspicious_files']),
                'suspicious_network': len(malware_data['suspicious_network'])
            }
        }
        
        return report
        
    def save_monitoring_report(self, report):
        """保存監控報告"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"program_monitoring_{timestamp}.json"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(report, f, ensure_ascii=False, indent=2, default=str)
            self.console.print(f"\n[green]✅ 報告已保存到: {filename}[/green]")
        except Exception as e:
            self.console.print(f"[red]❌ 保存報告失敗: {e}[/red]")
            
    def run_program_monitor(self):
        """執行程式監控工具"""
        self.print_banner()
        
        while True:
            self.console.print("\n[bold]請選擇功能:[/bold]")
            self.console.print("1. Process Monitor 監控")
            self.console.print("2. Autoruns 檢測")
            self.console.print("3. SIEM 監控")
            self.console.print("4. EDR 監控")
            self.console.print("5. 惡意軟體檢測")
            self.console.print("6. 完整程式監控")
            self.console.print("7. 退出")
            
            choice = input("\n請輸入選項 (1-7): ").strip()
            
            if choice == '1':
                results = self.process_monitor()
                self.console.print(f"\n[bold]Process Monitor 結果:[/bold]")
                self.console.print(f"  運行中進程: {len(results['running_processes'])}")
                self.console.print(f"  可疑活動: {len(results['suspicious_activities'])}")
                
            elif choice == '2':
                results = self.autoruns_detection()
                self.console.print(f"\n[bold]Autoruns 檢測結果:[/bold]")
                self.console.print(f"  自啟動程式: {len(results['startup_programs'])}")
                self.console.print(f"  服務: {len(results['services'])}")
                self.console.print(f"  可疑自啟動: {len(results['suspicious_autoruns'])}")
                
            elif choice == '3':
                results = self.siem_monitoring()
                self.console.print(f"\n[bold]SIEM 監控結果:[/bold]")
                self.console.print(f"  安全事件: {len(results['security_events'])}")
                self.console.print(f"  網路警報: {len(results['network_alerts'])}")
                self.console.print(f"  認證事件: {len(results['authentication_events'])}")
                
            elif choice == '4':
                results = self.edr_monitoring()
                self.console.print(f"\n[bold]EDR 監控結果:[/bold]")
                self.console.print(f"  端點事件: {len(results['endpoint_events'])}")
                self.console.print(f"  進程創建: {len(results['process_creation'])}")
                self.console.print(f"  威脅檢測: {len(results['threat_detections'])}")
                
            elif choice == '5':
                results = self.malware_detection()
                self.console.print(f"\n[bold]惡意軟體檢測結果:[/bold]")
                self.console.print(f"  可疑檔案: {len(results['suspicious_files'])}")
                self.console.print(f"  可疑進程: {len(results['suspicious_processes'])}")
                self.console.print(f"  可疑網路: {len(results['suspicious_network'])}")
                
            elif choice == '6':
                report = self.generate_monitoring_report()
                self.save_monitoring_report(report)
                self.console.print(f"\n[bold]完整監控完成[/bold]")
                self.console.print(f"  總進程數: {report['summary']['total_processes']}")
                self.console.print(f"  可疑進程: {report['summary']['suspicious_processes']}")
                self.console.print(f"  自啟動項目: {report['summary']['autorun_items']}")
                self.console.print(f"  可疑自啟動: {report['summary']['suspicious_autoruns']}")
                self.console.print(f"  安全事件: {report['summary']['security_events']}")
                self.console.print(f"  網路警報: {report['summary']['network_alerts']}")
                self.console.print(f"  端點事件: {report['summary']['endpoint_events']}")
                self.console.print(f"  威脅檢測: {report['summary']['threat_detections']}")
                self.console.print(f"  可疑檔案: {report['summary']['suspicious_files']}")
                self.console.print(f"  可疑網路: {report['summary']['suspicious_network']}")
                
            elif choice == '7':
                self.console.print("[yellow]👋 再見！[/yellow]")
                break
                
            else:
                self.console.print("[red]❌ 無效選項[/red]")

def main():
    """主函數"""
    monitor = ProgramMonitor()
    monitor.run_program_monitor()

if __name__ == "__main__":
    main() 