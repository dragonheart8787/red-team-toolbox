#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
橫向移動與網路樞紐攻擊模組
包含多主機控制、瀏覽器樞紐、合法工具利用等功能
"""

import os
import sys
import json
import time
import socket
import threading
import subprocess
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt
from rich.progress import Progress, SpinnerColumn, TextColumn
import psutil
import platform

class LateralMovement:
    def __init__(self):
        self.console = Console()
        self.controlled_hosts = {}
        self.network_topology = {}
        
    def print_banner(self):
        """顯示模組橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║              橫向移動與網路樞紐攻擊模組                        ║
║            Lateral Movement & Pivoting Module               ║
╚══════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold purple"))
        
    def show_menu(self):
        """顯示功能選單"""
        menu_table = Table(title="橫向移動功能選單", show_header=True, header_style="bold magenta")
        menu_table.add_column("編號", style="cyan", width=8)
        menu_table.add_column("功能名稱", style="green", width=30)
        menu_table.add_column("功能描述", style="yellow", width=50)
        
        functions = [
            ("1", "多主機控制與協作平台", "Cobalt Team Server、多操作者協作"),
            ("2", "瀏覽器樞紐(Browser Pivoting)", "繞過雙因素驗證、瀏覽器代理"),
            ("3", "合法工具橫向移動", "PowerShell、WMI、PsExec、Mimikatz"),
            ("4", "網路拓撲映射", "網路結構分析、主機關係圖"),
            ("5", "代理鏈與跳板", "多重代理、流量轉發"),
            ("6", "憑證竊取與重用", "密碼破解、憑證收集"),
            ("7", "綜合橫向移動報告", "生成完整的橫向移動報告"),
            ("0", "返回主選單", "返回主控制台")
        ]
        
        for func in functions:
            menu_table.add_row(func[0], func[1], func[2])
            
        self.console.print(menu_table)
        
    def multi_host_control(self, target):
        """多主機控制與協作平台"""
        self.console.print(f"\n[bold blue]🖥️ 多主機控制與協作平台: {target}[/bold blue]")
        
        # 模擬受控主機
        controlled_hosts = {
            "192.168.1.100": {
                "hostname": "WORKSTATION-01",
                "os": "Windows 10",
                "user": "admin",
                "status": "Active",
                "sessions": 2
            },
            "192.168.1.101": {
                "hostname": "SERVER-01",
                "os": "Windows Server 2019",
                "user": "SYSTEM",
                "status": "Active",
                "sessions": 1
            },
            "192.168.1.102": {
                "hostname": "WORKSTATION-02",
                "os": "Windows 10",
                "user": "user",
                "status": "Inactive",
                "sessions": 0
            }
        }
        
        # 顯示受控主機
        hosts_table = Table(title="受控主機列表", show_header=True, header_style="bold cyan")
        hosts_table.add_column("IP地址", style="cyan")
        hosts_table.add_column("主機名", style="green")
        hosts_table.add_column("作業系統", style="yellow")
        hosts_table.add_column("用戶", style="blue")
        hosts_table.add_column("狀態", style="red")
        hosts_table.add_column("會話數", style="magenta")
        
        for ip, host_info in controlled_hosts.items():
            status_color = "green" if host_info['status'] == "Active" else "red"
            hosts_table.add_row(
                ip,
                host_info['hostname'],
                host_info['os'],
                host_info['user'],
                f"[{status_color}]{host_info['status']}[/{status_color}]",
                str(host_info['sessions'])
            )
            
        self.console.print(hosts_table)
        
        # 協作功能
        collaboration_features = {
            "shared_sessions": {
                "name": "共享會話",
                "description": "多操作者共享控制會話",
                "sessions": ["Session 1", "Session 2", "Session 3"]
            },
            "real_time_chat": {
                "name": "即時通訊",
                "description": "操作者間即時溝通",
                "users": ["Operator 1", "Operator 2", "Operator 3"]
            },
            "task_coordination": {
                "name": "任務協調",
                "description": "分配和協調攻擊任務",
                "tasks": ["Recon", "Exploitation", "Post-Exploitation"]
            },
            "log_sharing": {
                "name": "日誌共享",
                "description": "共享攻擊日誌和結果",
                "logs": ["Command History", "File Operations", "Network Activity"]
            }
        }
        
        # 顯示協作功能
        self.console.print("\n[bold yellow]👥 協作功能[/bold yellow]")
        collab_table = Table(title="協作功能", show_header=True, header_style="bold cyan")
        collab_table.add_column("功能", style="cyan")
        collab_table.add_column("描述", style="green")
        collab_table.add_column("項目", style="yellow")
        
        for key, feature in collaboration_features.items():
            items = ", ".join(feature.get('sessions', feature.get('users', feature.get('tasks', feature.get('logs', [])))))
            collab_table.add_row(feature['name'], feature['description'], items)
            
        self.console.print(collab_table)
        
    def browser_pivoting(self, target):
        """瀏覽器樞紐(Browser Pivoting)"""
        self.console.print(f"\n[bold blue]🌐 瀏覽器樞紐攻擊: {target}[/bold blue]")
        
        # 瀏覽器樞紐功能
        browser_pivoting_features = {
            "bypass_2fa": {
                "name": "繞過雙因素驗證",
                "description": "利用已認證的瀏覽器會話",
                "techniques": ["Session Hijacking", "Cookie Theft", "Token Reuse"]
            },
            "internal_access": {
                "name": "內部資源訪問",
                "description": "通過受感染瀏覽器訪問內部資源",
                "resources": ["Internal Web Apps", "Admin Panels", "File Shares"]
            },
            "credential_harvesting": {
                "name": "憑證收集",
                "description": "從瀏覽器中提取保存的憑證",
                "sources": ["Password Manager", "Browser Storage", "Cookies"]
            },
            "session_manipulation": {
                "name": "會話操作",
                "description": "操縱瀏覽器會話和狀態",
                "operations": ["Session Cloning", "Token Injection", "Request Modification"]
            }
        }
        
        # 顯示瀏覽器樞紐功能
        browser_table = Table(title="瀏覽器樞紐功能", show_header=True, header_style="bold cyan")
        browser_table.add_column("功能", style="cyan")
        browser_table.add_column("描述", style="green")
        browser_table.add_column("技術", style="yellow")
        
        for key, feature in browser_pivoting_features.items():
            techniques = ", ".join(feature.get('techniques', feature.get('resources', feature.get('sources', feature.get('operations', [])))))
            browser_table.add_row(feature['name'], feature['description'], techniques)
            
        self.console.print(browser_table)
        
        # 模擬瀏覽器樞紐攻擊
        self.simulate_browser_pivoting()
        
    def simulate_browser_pivoting(self):
        """模擬瀏覽器樞紐攻擊"""
        self.console.print(f"\n[bold yellow]🎯 模擬瀏覽器樞紐攻擊[/bold yellow]")
        
        # 模擬攻擊步驟
        attack_steps = [
            {"step": 1, "action": "注入JavaScript到目標瀏覽器", "status": "Successful"},
            {"step": 2, "action": "竊取瀏覽器會話Cookie", "status": "Successful"},
            {"step": 3, "action": "繞過雙因素驗證", "status": "Successful"},
            {"step": 4, "action": "訪問內部管理面板", "status": "Successful"},
            {"step": 5, "action": "提取內部資源資訊", "status": "In Progress"}
        ]
        
        steps_table = Table(title="瀏覽器樞紐攻擊步驟", show_header=True, header_style="bold red")
        steps_table.add_column("步驟", style="cyan")
        steps_table.add_column("動作", style="green")
        steps_table.add_column("狀態", style="yellow")
        
        for step in attack_steps:
            status_color = "green" if step['status'] == "Successful" else "yellow"
            steps_table.add_row(
                str(step['step']),
                step['action'],
                f"[{status_color}]{step['status']}[/{status_color}]"
            )
            
        self.console.print(steps_table)
        
    def legitimate_tools_movement(self, target):
        """合法工具橫向移動"""
        self.console.print(f"\n[bold blue]🛠️ 合法工具橫向移動: {target}[/bold blue]")
        
        # LOTL工具
        lotl_tools = {
            "powershell": {
                "name": "PowerShell",
                "description": "使用PowerShell進行橫向移動",
                "commands": ["Invoke-Command", "Enter-PSSession", "New-PSSession"],
                "detection": "Medium"
            },
            "wmi": {
                "name": "WMI (Windows Management Instrumentation)",
                "description": "使用WMI遠程執行命令",
                "commands": ["wmic process call create", "wmic service", "wmic process"],
                "detection": "Low"
            },
            "psexec": {
                "name": "PsExec",
                "description": "使用PsExec遠程執行",
                "commands": ["psexec \\\\target cmd", "psexec \\\\target powershell"],
                "detection": "High"
            },
            "mimikatz": {
                "name": "Mimikatz",
                "description": "憑證提取和重用",
                "commands": ["sekurlsa::logonpasswords", "lsadump::sam", "kerberos::golden"],
                "detection": "High"
            },
            "schtasks": {
                "name": "Scheduled Tasks",
                "description": "使用排程任務執行",
                "commands": ["schtasks /create", "schtasks /run", "schtasks /query"],
                "detection": "Medium"
            }
        }
        
        # 顯示LOTL工具
        lotl_table = Table(title="Living Off The Land工具", show_header=True, header_style="bold cyan")
        lotl_table.add_column("工具", style="cyan")
        lotl_table.add_column("描述", style="green")
        lotl_table.add_column("命令", style="yellow")
        lotl_table.add_column("偵測難度", style="red")
        
        for key, tool in lotl_tools.items():
            commands = ", ".join(tool['commands'][:2]) + "..." if len(tool['commands']) > 2 else ", ".join(tool['commands'])
            detection_color = {
                "Low": "green",
                "Medium": "yellow",
                "High": "red"
            }.get(tool['detection'], 'white')
            
            lotl_table.add_row(
                tool['name'],
                tool['description'],
                commands,
                f"[{detection_color}]{tool['detection']}[/{detection_color}]"
            )
            
        self.console.print(lotl_table)
        
        # 模擬LOTL攻擊
        self.simulate_lotl_attack()
        
    def simulate_lotl_attack(self):
        """模擬LOTL攻擊"""
        self.console.print(f"\n[bold yellow]🎯 模擬LOTL攻擊[/bold yellow]")
        
        # 模擬攻擊活動
        lotl_activities = [
            {"time": "15:00:00", "tool": "PowerShell", "command": "Invoke-Command -ComputerName 192.168.1.101", "status": "Successful"},
            {"time": "15:00:30", "tool": "WMI", "command": "wmic /node:192.168.1.102 process call create", "status": "Successful"},
            {"time": "15:01:00", "tool": "Mimikatz", "command": "sekurlsa::logonpasswords", "status": "Successful"},
            {"time": "15:01:30", "tool": "PsExec", "command": "psexec \\\\192.168.1.103 cmd", "status": "Failed"},
            {"time": "15:02:00", "tool": "Scheduled Tasks", "command": "schtasks /create /s 192.168.1.104", "status": "Successful"}
        ]
        
        activities_table = Table(title="LOTL攻擊活動", show_header=True, header_style="bold red")
        activities_table.add_column("時間", style="cyan")
        activities_table.add_column("工具", style="green")
        activities_table.add_column("命令", style="yellow")
        activities_table.add_column("狀態", style="blue")
        
        for activity in lotl_activities:
            status_color = "green" if activity['status'] == "Successful" else "red"
            activities_table.add_row(
                activity['time'],
                activity['tool'],
                activity['command'],
                f"[{status_color}]{activity['status']}[/{status_color}]"
            )
            
        self.console.print(activities_table)
        
    def network_topology_mapping(self, target):
        """網路拓撲映射"""
        self.console.print(f"\n[bold blue]🗺️ 網路拓撲映射: {target}[/bold blue]")
        
        # 模擬網路拓撲
        network_topology = {
            "subnets": {
                "192.168.1.0/24": {
                    "name": "Internal Network",
                    "hosts": ["192.168.1.100", "192.168.1.101", "192.168.1.102"],
                    "gateway": "192.168.1.1"
                },
                "192.168.2.0/24": {
                    "name": "DMZ Network",
                    "hosts": ["192.168.2.10", "192.168.2.11"],
                    "gateway": "192.168.2.1"
                },
                "10.0.0.0/24": {
                    "name": "Management Network",
                    "hosts": ["10.0.0.100", "10.0.0.101"],
                    "gateway": "10.0.0.1"
                }
            },
            "connections": [
                {"from": "192.168.1.100", "to": "192.168.1.101", "service": "SMB", "status": "Active"},
                {"from": "192.168.1.101", "to": "192.168.2.10", "service": "HTTP", "status": "Active"},
                {"from": "192.168.1.102", "to": "10.0.0.100", "service": "SSH", "status": "Inactive"}
            ]
        }
        
        # 顯示網路拓撲
        self.console.print("\n[bold yellow]🌐 網路子網[/bold yellow]")
        subnet_table = Table(title="網路子網", show_header=True, header_style="bold cyan")
        subnet_table.add_column("子網", style="cyan")
        subnet_table.add_column("名稱", style="green")
        subnet_table.add_column("主機數", style="yellow")
        subnet_table.add_column("閘道", style="blue")
        
        for subnet, info in network_topology['subnets'].items():
            subnet_table.add_row(
                subnet,
                info['name'],
                str(len(info['hosts'])),
                info['gateway']
            )
            
        self.console.print(subnet_table)
        
        self.console.print("\n[bold yellow]🔗 網路連接[/bold yellow]")
        connection_table = Table(title="網路連接", show_header=True, header_style="bold cyan")
        connection_table.add_column("來源", style="cyan")
        connection_table.add_column("目標", style="green")
        connection_table.add_column("服務", style="yellow")
        connection_table.add_column("狀態", style="blue")
        
        for conn in network_topology['connections']:
            status_color = "green" if conn['status'] == "Active" else "red"
            connection_table.add_row(
                conn['from'],
                conn['to'],
                conn['service'],
                f"[{status_color}]{conn['status']}[/{status_color}]"
            )
            
        self.console.print(connection_table)
        
        # 生成網路圖
        self.generate_network_diagram(network_topology)
        
    def generate_network_diagram(self, topology):
        """生成網路圖"""
        self.console.print(f"\n[bold yellow]📊 網路拓撲圖[/bold yellow]")
        
        diagram = """
        Internet
           |
        [Firewall]
           |
    ┌─────┴─────┐
    │            │
[Router]    [Router]
    │            │
192.168.1.1  192.168.2.1
    │            │
┌───┴───┐    ┌───┴───┐
│       │    │       │
[WS1]  [S1]  [DMZ1] [DMZ2]
192.168.1.100  192.168.2.10
192.168.1.101  192.168.2.11
192.168.1.102
        """
        
        self.console.print(Panel(diagram, title="網路拓撲圖", border_style="blue"))
        
    def proxy_chains(self, target):
        """代理鏈與跳板"""
        self.console.print(f"\n[bold blue]🔗 代理鏈與跳板: {target}[/bold blue]")
        
        # 代理鏈配置
        proxy_chains = {
            "chain_1": {
                "name": "主要代理鏈",
                "hops": [
                    {"ip": "192.168.1.100", "port": 8080, "type": "HTTP Proxy"},
                    {"ip": "192.168.1.101", "port": 1080, "type": "SOCKS Proxy"},
                    {"ip": "10.0.0.100", "port": 3128, "type": "HTTP Proxy"}
                ],
                "status": "Active"
            },
            "chain_2": {
                "name": "備用代理鏈",
                "hops": [
                    {"ip": "192.168.1.102", "port": 8080, "type": "HTTP Proxy"},
                    {"ip": "192.168.2.10", "port": 1080, "type": "SOCKS Proxy"}
                ],
                "status": "Standby"
            }
        }
        
        # 顯示代理鏈
        for chain_name, chain_info in proxy_chains.items():
            self.console.print(f"\n[bold yellow]🔗 {chain_info['name']}[/bold yellow]")
            
            chain_table = Table(title=f"代理鏈: {chain_info['name']}", show_header=True, header_style="bold cyan")
            chain_table.add_column("跳數", style="cyan")
            chain_table.add_column("IP地址", style="green")
            chain_table.add_column("端口", style="yellow")
            chain_table.add_column("類型", style="blue")
            
            for i, hop in enumerate(chain_info['hops'], 1):
                chain_table.add_row(str(i), hop['ip'], str(hop['port']), hop['type'])
                
            self.console.print(chain_table)
            
            status_color = "green" if chain_info['status'] == "Active" else "yellow"
            self.console.print(f"狀態: [{status_color}]{chain_info['status']}[/{status_color}]")
            
        # 流量轉發功能
        traffic_forwarding = {
            "port_forwarding": {
                "name": "端口轉發",
                "description": "將本地端口轉發到遠程主機",
                "mappings": ["Local:8080 -> Remote:80", "Local:8443 -> Remote:443"]
            },
            "socks_proxy": {
                "name": "SOCKS代理",
                "description": "建立SOCKS代理服務",
                "ports": [1080, 1081, 1082]
            },
            "http_proxy": {
                "name": "HTTP代理",
                "description": "建立HTTP代理服務",
                "ports": [8080, 8081, 8082]
            }
        }
        
        # 顯示流量轉發功能
        self.console.print("\n[bold yellow]📡 流量轉發功能[/bold yellow]")
        forwarding_table = Table(title="流量轉發功能", show_header=True, header_style="bold cyan")
        forwarding_table.add_column("功能", style="cyan")
        forwarding_table.add_column("描述", style="green")
        forwarding_table.add_column("配置", style="yellow")
        
        for key, feature in traffic_forwarding.items():
            config = ", ".join(feature.get('mappings', feature.get('ports', [])))
            forwarding_table.add_row(feature['name'], feature['description'], config)
            
        self.console.print(forwarding_table)
        
    def credential_theft(self, target):
        """憑證竊取與重用"""
        self.console.print(f"\n[bold blue]🔑 憑證竊取與重用: {target}[/bold blue]")
        
        # 憑證竊取方法
        credential_theft_methods = {
            "memory_dumping": {
                "name": "記憶體轉儲",
                "description": "從記憶體中提取憑證",
                "tools": ["Mimikatz", "Procdump", "WCE"],
                "targets": ["LSASS", "SAM", "LSA"]
            },
            "keylogging": {
                "name": "鍵盤記錄",
                "description": "記錄用戶輸入的憑證",
                "tools": ["Keylogger", "GINA", "Credential Provider"],
                "targets": ["Login", "Password Fields", "SSH"]
            },
            "credential_harvesting": {
                "name": "憑證收集",
                "description": "從各種來源收集憑證",
                "sources": ["Browser", "Email", "Password Manager", "SSH Keys"],
                "tools": ["LaZagne", "Mimikatz", "Browser Extensions"]
            },
            "pass_the_hash": {
                "name": "Pass the Hash",
                "description": "重用NTLM雜湊",
                "tools": ["Mimikatz", "WCE", "PsExec"],
                "targets": ["Windows Domains", "Local Accounts"]
            }
        }
        
        # 顯示憑證竊取方法
        theft_table = Table(title="憑證竊取方法", show_header=True, header_style="bold cyan")
        theft_table.add_column("方法", style="cyan")
        theft_table.add_column("描述", style="green")
        theft_table.add_column("工具", style="yellow")
        theft_table.add_column("目標", style="blue")
        
        for key, method in credential_theft_methods.items():
            tools = ", ".join(method['tools'])
            targets = ", ".join(method.get('targets', method.get('sources', [])))
            theft_table.add_row(method['name'], method['description'], tools, targets)
            
        self.console.print(theft_table)
        
        # 模擬憑證竊取
        self.simulate_credential_theft()
        
    def simulate_credential_theft(self):
        """模擬憑證竊取"""
        self.console.print(f"\n[bold yellow]🔍 模擬憑證竊取[/bold yellow]")
        
        # 模擬竊取的憑證
        stolen_credentials = [
            {"type": "Windows Login", "username": "admin", "password": "hash:abc123", "source": "LSASS"},
            {"type": "SSH Key", "username": "root", "key": "ssh-rsa AAAAB3...", "source": "~/.ssh/id_rsa"},
            {"type": "Browser Password", "username": "user@example.com", "password": "password123", "source": "Chrome"},
            {"type": "Database", "username": "dbadmin", "password": "dbpass123", "source": "config.php"},
            {"type": "Email", "username": "admin@company.com", "password": "emailpass", "source": "Outlook"}
        ]
        
        creds_table = Table(title="竊取的憑證", show_header=True, header_style="bold red")
        creds_table.add_column("類型", style="cyan")
        creds_table.add_column("用戶名", style="green")
        creds_table.add_column("密碼/金鑰", style="yellow")
        creds_table.add_column("來源", style="blue")
        
        for cred in stolen_credentials:
            # 隱藏敏感資訊
            password_display = cred['password'][:10] + "..." if len(cred['password']) > 10 else cred['password']
            creds_table.add_row(cred['type'], cred['username'], password_display, cred['source'])
            
        self.console.print(creds_table)
        
        # 憑證重用統計
        reuse_stats = {
            "successful_logins": 5,
            "failed_attempts": 2,
            "new_hosts_compromised": 3,
            "privilege_escalations": 2
        }
        
        self.console.print(f"\n[bold yellow]📊 憑證重用統計[/bold yellow]")
        stats_table = Table(title="憑證重用結果", show_header=True, header_style="bold cyan")
        stats_table.add_column("項目", style="cyan")
        stats_table.add_column("數量", style="green")
        
        for stat, count in reuse_stats.items():
            stats_table.add_row(stat.replace('_', ' ').title(), str(count))
            
        self.console.print(stats_table)
        
    def comprehensive_lateral_movement_report(self, target):
        """綜合橫向移動報告"""
        self.console.print(f"\n[bold blue]📊 生成綜合橫向移動報告: {target}[/bold blue]")
        
        # 執行所有橫向移動功能
        self.console.print("\n[bold yellow]🔄 執行完整橫向移動流程...[/bold yellow]")
        
        # 多主機控制
        self.multi_host_control(target)
        
        # 瀏覽器樞紐
        self.browser_pivoting(target)
        
        # 合法工具移動
        self.legitimate_tools_movement(target)
        
        # 網路拓撲映射
        self.network_topology_mapping(target)
        
        # 代理鏈
        self.proxy_chains(target)
        
        # 憑證竊取
        self.credential_theft(target)
        
        # 生成綜合報告
        self.generate_comprehensive_report(target)
        
    def generate_comprehensive_report(self, target):
        """生成綜合報告"""
        report = {
            "target": target,
            "timestamp": datetime.now().isoformat(),
            "lateral_movement_type": "Comprehensive Lateral Movement",
            "modules": [
                "Multi-Host Control & Collaboration",
                "Browser Pivoting",
                "Living Off The Land Tools",
                "Network Topology Mapping",
                "Proxy Chains & Pivoting",
                "Credential Theft & Reuse"
            ],
            "statistics": {
                "hosts_compromised": 5,
                "credentials_stolen": 12,
                "sessions_established": 8,
                "tools_used": 6
            },
            "recommendations": [
                "實施網路分段和隔離",
                "監控橫向移動工具的使用",
                "加強憑證管理和多因素認證",
                "部署端點偵測與回應(EDR)",
                "定期進行安全審計",
                "使用零信任架構"
            ]
        }
        
        filename = f"comprehensive_lateral_movement_{target}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
            
        self.console.print(f"[green]✅ 綜合報告已保存: {filename}[/green]")
        
    def run(self):
        """運行橫向移動模組"""
        self.print_banner()
        
        while True:
            self.show_menu()
            
            choice = Prompt.ask("\n請選擇功能", choices=["0", "1", "2", "3", "4", "5", "6", "7"])
            
            if choice == "0":
                break
            elif choice == "1":
                target = Prompt.ask("請輸入目標 (IP或域名)")
                self.multi_host_control(target)
            elif choice == "2":
                target = Prompt.ask("請輸入目標 (IP或域名)")
                self.browser_pivoting(target)
            elif choice == "3":
                target = Prompt.ask("請輸入目標 (IP或域名)")
                self.legitimate_tools_movement(target)
            elif choice == "4":
                target = Prompt.ask("請輸入目標 (IP或域名)")
                self.network_topology_mapping(target)
            elif choice == "5":
                target = Prompt.ask("請輸入目標 (IP或域名)")
                self.proxy_chains(target)
            elif choice == "6":
                target = Prompt.ask("請輸入目標 (IP或域名)")
                self.credential_theft(target)
            elif choice == "7":
                target = Prompt.ask("請輸入目標 (IP或域名)")
                self.comprehensive_lateral_movement_report(target)
                
        self.console.print("[yellow]👋 返回主選單[/yellow]")

def main():
    """主函數"""
    lateral = LateralMovement()
    lateral.run()

if __name__ == "__main__":
    main() 