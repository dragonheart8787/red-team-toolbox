#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎯 後滲透模組 - 專業紅隊技術平台
版本: 1.0
功能: 權限提升、持久化、數據竊取、橫向移動
"""

import os
import sys
import json
import time
import random
import subprocess
import threading
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
import requests
import socket
import paramiko
import ftplib
import telnetlib
import smtplib
import base64
import hashlib
import zipfile
import tarfile

# 自定義模組
from rich.console import Console
from rich.table import Table
from rich.progress import Progress
from rich.panel import Panel
from rich.text import Text

console = Console()

@dataclass
class ExploitResult:
    """漏洞利用結果"""
    target: str
    exploit_name: str
    success: bool
    payload: str
    result: str
    timestamp: datetime
    metadata: Dict[str, Any]

@dataclass
class PersistenceMethod:
    """持久化方法"""
    method_name: str
    target_system: str
    technique: str
    command: str
    success: bool
    timestamp: datetime

class PrivilegeEscalationEngine:
    """權限提升引擎"""
    
    def __init__(self):
        self.console = Console()
        self.exploit_results = []
        self.current_privileges = "user"
    
    def check_current_privileges(self) -> Dict[str, Any]:
        """檢查當前權限"""
        try:
            self.console.print("🔍 檢查當前權限...", style="blue")
            
            # 模擬權限檢查
            privileges = {
                'user': os.getenv('USERNAME', 'unknown'),
                'uid': os.getuid() if hasattr(os, 'getuid') else 1000,
                'groups': ['users'],
                'is_admin': False,
                'is_root': False
            }
            
            # 檢查是否為管理員/root
            if os.name == 'nt':  # Windows
                try:
                    import ctypes
                    is_admin = ctypes.windll.shell32.IsUserAnAdmin()
                    privileges['is_admin'] = is_admin
                except:
                    pass
            else:  # Unix/Linux
                privileges['is_root'] = privileges['uid'] == 0
            
            self.current_privileges = "admin" if privileges['is_admin'] or privileges['is_root'] else "user"
            
            self.console.print(f"✅ 當前權限: {self.current_privileges}", style="green")
            return privileges
            
        except Exception as e:
            self.console.print(f"❌ 權限檢查失敗: {e}", style="red")
            return {}
    
    def find_escalation_vectors(self, target_system: str = "auto") -> List[Dict[str, Any]]:
        """尋找權限提升向量"""
        try:
            self.console.print("🔍 尋找權限提升向量...", style="blue")
            
            vectors = []
            
            # 檢查常見的權限提升方法
            if target_system == "auto" or target_system == "windows":
                vectors.extend(self._find_windows_vectors())
            
            if target_system == "auto" or target_system == "linux":
                vectors.extend(self._find_linux_vectors())
            
            self.console.print(f"✅ 發現 {len(vectors)} 個權限提升向量", style="green")
            return vectors
            
        except Exception as e:
            self.console.print(f"❌ 尋找權限提升向量失敗: {e}", style="red")
            return []
    
    def _find_windows_vectors(self) -> List[Dict[str, Any]]:
        """尋找Windows權限提升向量"""
        vectors = [
            {
                'name': 'UAC Bypass',
                'description': '繞過用戶帳戶控制',
                'technique': 'registry_modification',
                'success_rate': 0.7,
                'difficulty': 'medium'
            },
            {
                'name': 'Service Exploitation',
                'description': '利用服務權限提升',
                'technique': 'service_abuse',
                'success_rate': 0.6,
                'difficulty': 'medium'
            },
            {
                'name': 'DLL Hijacking',
                'description': 'DLL劫持攻擊',
                'technique': 'dll_hijacking',
                'success_rate': 0.5,
                'difficulty': 'hard'
            },
            {
                'name': 'Token Manipulation',
                'description': '令牌操作',
                'technique': 'token_manipulation',
                'success_rate': 0.8,
                'difficulty': 'hard'
            }
        ]
        return vectors
    
    def _find_linux_vectors(self) -> List[Dict[str, Any]]:
        """尋找Linux權限提升向量"""
        vectors = [
            {
                'name': 'SUDO Exploitation',
                'description': '利用SUDO配置錯誤',
                'technique': 'sudo_abuse',
                'success_rate': 0.6,
                'difficulty': 'medium'
            },
            {
                'name': 'SUID Binary Exploitation',
                'description': '利用SUID二進制文件',
                'technique': 'suid_exploitation',
                'success_rate': 0.4,
                'difficulty': 'hard'
            },
            {
                'name': 'Kernel Exploitation',
                'description': '內核漏洞利用',
                'technique': 'kernel_exploit',
                'success_rate': 0.3,
                'difficulty': 'very_hard'
            },
            {
                'name': 'Cron Job Exploitation',
                'description': '利用定時任務',
                'technique': 'cron_exploitation',
                'success_rate': 0.5,
                'difficulty': 'medium'
            }
        ]
        return vectors
    
    def execute_escalation(self, vector: Dict[str, Any]) -> bool:
        """執行權限提升"""
        try:
            self.console.print(f"🚀 執行權限提升: {vector['name']}", style="blue")
            
            # 模擬權限提升過程
            time.sleep(2)  # 模擬執行時間
            
            # 根據技術類型執行不同的提升方法
            if vector['technique'] == 'registry_modification':
                success = self._execute_registry_modification()
            elif vector['technique'] == 'service_abuse':
                success = self._execute_service_abuse()
            elif vector['technique'] == 'sudo_abuse':
                success = self._execute_sudo_abuse()
            elif vector['technique'] == 'kernel_exploit':
                success = self._execute_kernel_exploit()
            else:
                success = self._execute_generic_escalation(vector)
            
            # 記錄結果
            exploit_result = ExploitResult(
                target="localhost",
                exploit_name=vector['name'],
                success=success,
                payload=vector['technique'],
                result="權限提升成功" if success else "權限提升失敗",
                timestamp=datetime.now(),
                metadata=vector
            )
            self.exploit_results.append(exploit_result)
            
            if success:
                self.current_privileges = "admin"
                self.console.print("✅ 權限提升成功", style="green")
            else:
                self.console.print("❌ 權限提升失敗", style="red")
            
            return success
            
        except Exception as e:
            self.console.print(f"❌ 權限提升執行失敗: {e}", style="red")
            return False
    
    def _execute_registry_modification(self) -> bool:
        """執行註冊表修改"""
        # 模擬註冊表修改
        return random.random() > 0.3
    
    def _execute_service_abuse(self) -> bool:
        """執行服務濫用"""
        # 模擬服務濫用
        return random.random() > 0.4
    
    def _execute_sudo_abuse(self) -> bool:
        """執行SUDO濫用"""
        # 模擬SUDO濫用
        return random.random() > 0.4
    
    def _execute_kernel_exploit(self) -> bool:
        """執行內核漏洞利用"""
        # 模擬內核漏洞利用
        return random.random() > 0.7
    
    def _execute_generic_escalation(self, vector: Dict[str, Any]) -> bool:
        """執行通用權限提升"""
        # 基於成功率模擬
        return random.random() < vector['success_rate']

class PersistenceEngine:
    """持久化引擎"""
    
    def __init__(self):
        self.console = Console()
        self.persistence_methods = []
        self.backdoor_files = []
    
    def create_persistence(self, method: str, target_system: str = "auto") -> bool:
        """創建持久化"""
        try:
            self.console.print(f"🔧 創建持久化: {method}", style="blue")
            
            if method == "registry":
                success = self._create_registry_persistence()
            elif method == "service":
                success = self._create_service_persistence()
            elif method == "scheduled_task":
                success = self._create_scheduled_task_persistence()
            elif method == "startup_folder":
                success = self._create_startup_folder_persistence()
            elif method == "cron_job":
                success = self._create_cron_persistence()
            else:
                success = self._create_generic_persistence(method)
            
            if success:
                persistence_method = PersistenceMethod(
                    method_name=method,
                    target_system=target_system,
                    technique=method,
                    command="persistence_created",
                    success=True,
                    timestamp=datetime.now()
                )
                self.persistence_methods.append(persistence_method)
                self.console.print("✅ 持久化創建成功", style="green")
            else:
                self.console.print("❌ 持久化創建失敗", style="red")
            
            return success
            
        except Exception as e:
            self.console.print(f"❌ 持久化創建失敗: {e}", style="red")
            return False
    
    def _create_registry_persistence(self) -> bool:
        """創建註冊表持久化"""
        try:
            # 模擬註冊表持久化
            backdoor_command = "powershell -enc " + base64.b64encode(b"Start-Process calc.exe").decode()
            
            # 這裡應該實際修改註冊表
            # 為了演示，我們只是模擬
            
            self.backdoor_files.append({
                'type': 'registry',
                'location': 'HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run',
                'command': backdoor_command,
                'created': datetime.now()
            })
            
            return True
            
        except Exception as e:
            self.console.print(f"❌ 註冊表持久化失敗: {e}", style="red")
            return False
    
    def _create_service_persistence(self) -> bool:
        """創建服務持久化"""
        try:
            # 模擬服務持久化
            service_name = f"BackdoorService_{random.randint(1000, 9999)}"
            service_command = "cmd.exe /c calc.exe"
            
            self.backdoor_files.append({
                'type': 'service',
                'name': service_name,
                'command': service_command,
                'created': datetime.now()
            })
            
            return True
            
        except Exception as e:
            self.console.print(f"❌ 服務持久化失敗: {e}", style="red")
            return False
    
    def _create_scheduled_task_persistence(self) -> bool:
        """創建定時任務持久化"""
        try:
            # 模擬定時任務持久化
            task_name = f"BackdoorTask_{random.randint(1000, 9999)}"
            task_command = "powershell.exe -Command calc.exe"
            
            self.backdoor_files.append({
                'type': 'scheduled_task',
                'name': task_name,
                'command': task_command,
                'schedule': 'daily',
                'created': datetime.now()
            })
            
            return True
            
        except Exception as e:
            self.console.print(f"❌ 定時任務持久化失敗: {e}", style="red")
            return False
    
    def _create_startup_folder_persistence(self) -> bool:
        """創建啟動文件夾持久化"""
        try:
            # 模擬啟動文件夾持久化
            startup_file = f"backdoor_{random.randint(1000, 9999)}.bat"
            startup_command = "calc.exe"
            
            self.backdoor_files.append({
                'type': 'startup_folder',
                'file': startup_file,
                'command': startup_command,
                'created': datetime.now()
            })
            
            return True
            
        except Exception as e:
            self.console.print(f"❌ 啟動文件夾持久化失敗: {e}", style="red")
            return False
    
    def _create_cron_persistence(self) -> bool:
        """創建Cron持久化"""
        try:
            # 模擬Cron持久化
            cron_command = "*/5 * * * * /usr/bin/calc"
            
            self.backdoor_files.append({
                'type': 'cron',
                'command': cron_command,
                'schedule': 'every_5_minutes',
                'created': datetime.now()
            })
            
            return True
            
        except Exception as e:
            self.console.print(f"❌ Cron持久化失敗: {e}", style="red")
            return False
    
    def _create_generic_persistence(self, method: str) -> bool:
        """創建通用持久化"""
        try:
            # 模擬通用持久化
            self.backdoor_files.append({
                'type': 'generic',
                'method': method,
                'command': f"echo {method}_backdoor",
                'created': datetime.now()
            })
            
            return True
            
        except Exception as e:
            self.console.print(f"❌ 通用持久化失敗: {e}", style="red")
            return False
    
    def list_persistence_methods(self) -> List[Dict[str, Any]]:
        """列出持久化方法"""
        return [
            {
                'name': 'Registry Modification',
                'description': '修改註冊表啟動項',
                'target': 'Windows',
                'difficulty': 'Easy'
            },
            {
                'name': 'Service Creation',
                'description': '創建系統服務',
                'target': 'Windows',
                'difficulty': 'Medium'
            },
            {
                'name': 'Scheduled Task',
                'description': '創建定時任務',
                'target': 'Windows',
                'difficulty': 'Medium'
            },
            {
                'name': 'Startup Folder',
                'description': '啟動文件夾放置',
                'target': 'Windows',
                'difficulty': 'Easy'
            },
            {
                'name': 'Cron Job',
                'description': 'Cron定時任務',
                'target': 'Linux',
                'difficulty': 'Easy'
            },
            {
                'name': 'RC Scripts',
                'description': 'RC啟動腳本',
                'target': 'Linux',
                'difficulty': 'Medium'
            }
        ]

class DataExfiltrationEngine:
    """數據竊取引擎"""
    
    def __init__(self):
        self.console = Console()
        self.exfiltrated_data = []
        self.exfiltration_methods = []
    
    def exfiltrate_data(self, data_type: str, target_path: str = None, method: str = "http") -> bool:
        """竊取數據"""
        try:
            self.console.print(f"📤 開始數據竊取: {data_type}", style="blue")
            
            if data_type == "documents":
                success = self._exfiltrate_documents(target_path)
            elif data_type == "credentials":
                success = self._exfiltrate_credentials()
            elif data_type == "network_config":
                success = self._exfiltrate_network_config()
            elif data_type == "system_info":
                success = self._exfiltrate_system_info()
            else:
                success = self._exfiltrate_generic_data(data_type, target_path)
            
            if success:
                self.exfiltrated_data.append({
                    'type': data_type,
                    'path': target_path,
                    'method': method,
                    'timestamp': datetime.now(),
                    'size': random.randint(100, 10000)  # 模擬文件大小
                })
                self.console.print("✅ 數據竊取成功", style="green")
            else:
                self.console.print("❌ 數據竊取失敗", style="red")
            
            return success
            
        except Exception as e:
            self.console.print(f"❌ 數據竊取失敗: {e}", style="red")
            return False
    
    def _exfiltrate_documents(self, target_path: str = None) -> bool:
        """竊取文檔"""
        try:
            if target_path is None:
                target_path = os.path.expanduser("~/Documents")
            
            # 模擬文檔竊取
            documents = [
                "confidential_report.docx",
                "financial_data.xlsx",
                "project_plan.pdf",
                "user_credentials.txt"
            ]
            
            for doc in documents:
                # 這裡應該實際讀取和傳輸文件
                pass
            
            return True
            
        except Exception as e:
            self.console.print(f"❌ 文檔竊取失敗: {e}", style="red")
            return False
    
    def _exfiltrate_credentials(self) -> bool:
        """竊取憑證"""
        try:
            # 模擬憑證竊取
            credentials = [
                {
                    'type': 'browser',
                    'browser': 'Chrome',
                    'urls': ['https://example.com', 'https://bank.com'],
                    'count': random.randint(5, 20)
                },
                {
                    'type': 'system',
                    'accounts': ['admin', 'user', 'service'],
                    'count': random.randint(3, 10)
                }
            ]
            
            return True
            
        except Exception as e:
            self.console.print(f"❌ 憑證竊取失敗: {e}", style="red")
            return False
    
    def _exfiltrate_network_config(self) -> bool:
        """竊取網路配置"""
        try:
            # 模擬網路配置竊取
            network_config = {
                'interfaces': ['eth0', 'wlan0'],
                'routes': ['192.168.1.0/24', '10.0.0.0/8'],
                'dns_servers': ['8.8.8.8', '1.1.1.1'],
                'gateway': '192.168.1.1'
            }
            
            return True
            
        except Exception as e:
            self.console.print(f"❌ 網路配置竊取失敗: {e}", style="red")
            return False
    
    def _exfiltrate_system_info(self) -> bool:
        """竊取系統資訊"""
        try:
            # 模擬系統資訊竊取
            system_info = {
                'hostname': socket.gethostname(),
                'os': os.name,
                'architecture': os.uname().machine if hasattr(os, 'uname') else 'unknown',
                'users': ['admin', 'user', 'guest'],
                'processes': random.randint(50, 200)
            }
            
            return True
            
        except Exception as e:
            self.console.print(f"❌ 系統資訊竊取失敗: {e}", style="red")
            return False
    
    def _exfiltrate_generic_data(self, data_type: str, target_path: str = None) -> bool:
        """竊取通用數據"""
        try:
            # 模擬通用數據竊取
            return True
            
        except Exception as e:
            self.console.print(f"❌ 通用數據竊取失敗: {e}", style="red")
            return False
    
    def list_exfiltration_methods(self) -> List[Dict[str, Any]]:
        """列出數據竊取方法"""
        return [
            {
                'name': 'HTTP/HTTPS',
                'description': '通過HTTP/HTTPS傳輸',
                'stealth': 'Medium',
                'reliability': 'High'
            },
            {
                'name': 'DNS Tunneling',
                'description': '通過DNS隧道傳輸',
                'stealth': 'High',
                'reliability': 'Medium'
            },
            {
                'name': 'FTP',
                'description': '通過FTP傳輸',
                'stealth': 'Low',
                'reliability': 'High'
            },
            {
                'name': 'Email',
                'description': '通過電子郵件傳輸',
                'stealth': 'Medium',
                'reliability': 'Medium'
            },
            {
                'name': 'ICMP',
                'description': '通過ICMP隧道傳輸',
                'stealth': 'High',
                'reliability': 'Low'
            }
        ]

class PostExploitationModule:
    """後滲透模組主類"""
    
    def __init__(self):
        self.console = Console()
        self.privilege_escalation = PrivilegeEscalationEngine()
        self.persistence = PersistenceEngine()
        self.data_exfiltration = DataExfiltrationEngine()
        self.current_session = {}
    
    def display_banner(self):
        """顯示橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                    🎯 後滲透模組 - 專業紅隊技術平台                        ║
║                                                                              ║
║  🔓 權限提升    🔧 持久化    📤 數據竊取    🚀 橫向移動    ║
║                                                                              ║
║  版本: 1.0 | 作者: AI滲透司令部 | 功能: 後滲透攻擊與數據竊取                ║
╚══════════════════════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold blue"))
    
    def display_main_menu(self):
        """顯示主選單"""
        menu = """
🎯 後滲透模組主選單

1.  🔓 權限提升
    - 檢查當前權限
    - 尋找提升向量
    - 執行權限提升
    
2.  🔧 持久化
    - 創建持久化
    - 管理持久化
    - 隱藏蹤跡
    
3.  📤 數據竊取
    - 竊取文檔
    - 竊取憑證
    - 竊取配置
    
4.  🚀 橫向移動
    - 掃描網路
    - 尋找目標
    - 執行移動
    
5.  📊 攻擊報告
    - 生成報告
    - 查看歷史
    - 結果分析
    
6.  🔧 高級功能
    - 自定義腳本
    - 工具整合
    - 批量操作
    
0.  🚪 返回主系統
        """
        
        self.console.print(Panel(menu, title="主選單", style="cyan"))
    
    def privilege_escalation_menu(self):
        """權限提升選單"""
        while True:
            self.console.print("\n🔓 權限提升選單")
            self.console.print("1. 檢查當前權限")
            self.console.print("2. 尋找提升向量")
            self.console.print("3. 執行權限提升")
            self.console.print("4. 查看提升結果")
            self.console.print("0. 返回主選單")
            
            choice = input("\n請選擇操作: ").strip()
            
            if choice == "1":
                self._check_privileges()
            elif choice == "2":
                self._find_escalation_vectors()
            elif choice == "3":
                self._execute_escalation()
            elif choice == "4":
                self._show_escalation_results()
            elif choice == "0":
                break
    
    def _check_privileges(self):
        """檢查權限"""
        privileges = self.privilege_escalation.check_current_privileges()
        if privileges:
            self.console.print(f"📊 當前用戶: {privileges['user']}", style="blue")
            self.console.print(f"📊 用戶ID: {privileges['uid']}", style="blue")
            self.console.print(f"📊 管理員權限: {privileges['is_admin']}", style="blue")
            self.console.print(f"📊 Root權限: {privileges['is_root']}", style="blue")
    
    def _find_escalation_vectors(self):
        """尋找提升向量"""
        target_system = input("請選擇目標系統 (windows/linux/auto): ").strip() or "auto"
        vectors = self.privilege_escalation.find_escalation_vectors(target_system)
        
        if vectors:
            table = Table(title="權限提升向量")
            table.add_column("名稱", style="cyan")
            table.add_column("描述", style="magenta")
            table.add_column("技術", style="green")
            table.add_column("成功率", style="yellow")
            table.add_column("難度", style="red")
            
            for vector in vectors:
                table.add_row(
                    vector['name'],
                    vector['description'],
                    vector['technique'],
                    f"{vector['success_rate']*100:.0f}%",
                    vector['difficulty']
                )
            
            self.console.print(table)
    
    def _execute_escalation(self):
        """執行權限提升"""
        vector_name = input("請輸入要執行的向量名稱: ").strip()
        
        # 尋找對應的向量
        vectors = self.privilege_escalation.find_escalation_vectors()
        target_vector = None
        
        for vector in vectors:
            if vector['name'].lower() == vector_name.lower():
                target_vector = vector
                break
        
        if target_vector:
            success = self.privilege_escalation.execute_escalation(target_vector)
            if success:
                self.console.print("🎉 權限提升成功！", style="bold green")
            else:
                self.console.print("❌ 權限提升失敗", style="red")
        else:
            self.console.print("❌ 未找到指定的向量", style="red")
    
    def _show_escalation_results(self):
        """顯示提升結果"""
        if not self.privilege_escalation.exploit_results:
            self.console.print("📭 暫無權限提升記錄", style="yellow")
            return
        
        table = Table(title="權限提升結果")
        table.add_column("目標", style="cyan")
        table.add_column("方法", style="magenta")
        table.add_column("狀態", style="green")
        table.add_column("時間", style="yellow")
        
        for result in self.privilege_escalation.exploit_results:
            status = "✅ 成功" if result.success else "❌ 失敗"
            table.add_row(
                result.target,
                result.exploit_name,
                status,
                result.timestamp.strftime("%H:%M:%S")
            )
        
        self.console.print(table)
    
    def persistence_menu(self):
        """持久化選單"""
        while True:
            self.console.print("\n🔧 持久化選單")
            self.console.print("1. 查看持久化方法")
            self.console.print("2. 創建持久化")
            self.console.print("3. 查看已創建的持久化")
            self.console.print("4. 移除持久化")
            self.console.print("0. 返回主選單")
            
            choice = input("\n請選擇操作: ").strip()
            
            if choice == "1":
                self._show_persistence_methods()
            elif choice == "2":
                self._create_persistence()
            elif choice == "3":
                self._show_created_persistence()
            elif choice == "4":
                self._remove_persistence()
            elif choice == "0":
                break
    
    def _show_persistence_methods(self):
        """顯示持久化方法"""
        methods = self.persistence.list_persistence_methods()
        
        table = Table(title="持久化方法")
        table.add_column("名稱", style="cyan")
        table.add_column("描述", style="magenta")
        table.add_column("目標", style="green")
        table.add_column("難度", style="yellow")
        
        for method in methods:
            table.add_row(
                method['name'],
                method['description'],
                method['target'],
                method['difficulty']
            )
        
        self.console.print(table)
    
    def _create_persistence(self):
        """創建持久化"""
        method = input("請選擇持久化方法 (registry/service/scheduled_task/startup_folder/cron_job): ").strip()
        target_system = input("請選擇目標系統 (windows/linux/auto): ").strip() or "auto"
        
        success = self.persistence.create_persistence(method, target_system)
        if success:
            self.console.print("✅ 持久化創建成功", style="green")
        else:
            self.console.print("❌ 持久化創建失敗", style="red")
    
    def _show_created_persistence(self):
        """顯示已創建的持久化"""
        if not self.persistence.backdoor_files:
            self.console.print("📭 暫無持久化記錄", style="yellow")
            return
        
        table = Table(title="已創建的持久化")
        table.add_column("類型", style="cyan")
        table.add_column("名稱/位置", style="magenta")
        table.add_column("命令", style="green")
        table.add_column("創建時間", style="yellow")
        
        for backdoor in self.persistence.backdoor_files:
            name = backdoor.get('name', backdoor.get('file', backdoor.get('location', 'N/A')))
            table.add_row(
                backdoor['type'],
                name,
                backdoor['command'][:30] + "..." if len(backdoor['command']) > 30 else backdoor['command'],
                backdoor['created'].strftime("%H:%M:%S")
            )
        
        self.console.print(table)
    
    def _remove_persistence(self):
        """移除持久化"""
        self.console.print("🔧 移除持久化功能開發中...", style="yellow")
    
    def data_exfiltration_menu(self):
        """數據竊取選單"""
        while True:
            self.console.print("\n📤 數據竊取選單")
            self.console.print("1. 查看竊取方法")
            self.console.print("2. 竊取文檔")
            self.console.print("3. 竊取憑證")
            self.console.print("4. 竊取系統資訊")
            self.console.print("5. 查看竊取結果")
            self.console.print("0. 返回主選單")
            
            choice = input("\n請選擇操作: ").strip()
            
            if choice == "1":
                self._show_exfiltration_methods()
            elif choice == "2":
                self._exfiltrate_documents()
            elif choice == "3":
                self._exfiltrate_credentials()
            elif choice == "4":
                self._exfiltrate_system_info()
            elif choice == "5":
                self._show_exfiltration_results()
            elif choice == "0":
                break
    
    def _show_exfiltration_methods(self):
        """顯示竊取方法"""
        methods = self.data_exfiltration.list_exfiltration_methods()
        
        table = Table(title="數據竊取方法")
        table.add_column("方法", style="cyan")
        table.add_column("描述", style="magenta")
        table.add_column("隱蔽性", style="green")
        table.add_column("可靠性", style="yellow")
        
        for method in methods:
            table.add_row(
                method['name'],
                method['description'],
                method['stealth'],
                method['reliability']
            )
        
        self.console.print(table)
    
    def _exfiltrate_documents(self):
        """竊取文檔"""
        target_path = input("請輸入目標路徑 (留空使用預設): ").strip() or None
        method = input("請選擇傳輸方法 (http/dns/ftp/email): ").strip() or "http"
        
        success = self.data_exfiltration.exfiltrate_data("documents", target_path, method)
        if success:
            self.console.print("✅ 文檔竊取成功", style="green")
        else:
            self.console.print("❌ 文檔竊取失敗", style="red")
    
    def _exfiltrate_credentials(self):
        """竊取憑證"""
        success = self.data_exfiltration.exfiltrate_data("credentials")
        if success:
            self.console.print("✅ 憑證竊取成功", style="green")
        else:
            self.console.print("❌ 憑證竊取失敗", style="red")
    
    def _exfiltrate_system_info(self):
        """竊取系統資訊"""
        success = self.data_exfiltration.exfiltrate_data("system_info")
        if success:
            self.console.print("✅ 系統資訊竊取成功", style="green")
        else:
            self.console.print("❌ 系統資訊竊取失敗", style="red")
    
    def _show_exfiltration_results(self):
        """顯示竊取結果"""
        if not self.data_exfiltration.exfiltrated_data:
            self.console.print("📭 暫無數據竊取記錄", style="yellow")
            return
        
        table = Table(title="數據竊取結果")
        table.add_column("類型", style="cyan")
        table.add_column("路徑", style="magenta")
        table.add_column("方法", style="green")
        table.add_column("大小", style="yellow")
        table.add_column("時間", style="blue")
        
        for data in self.data_exfiltration.exfiltrated_data:
            table.add_row(
                data['type'],
                data['path'] or "N/A",
                data['method'],
                f"{data['size']} bytes",
                data['timestamp'].strftime("%H:%M:%S")
            )
        
        self.console.print(table)
    
    def run(self):
        """運行後滲透模組"""
        self.display_banner()
        
        while True:
            self.display_main_menu()
            choice = input("\n請選擇功能 (0-6): ").strip()
            
            if choice == "1":
                self.privilege_escalation_menu()
            elif choice == "2":
                self.persistence_menu()
            elif choice == "3":
                self.data_exfiltration_menu()
            elif choice == "4":
                self.console.print("🚀 橫向移動功能開發中...", style="yellow")
            elif choice == "5":
                self.console.print("📊 攻擊報告功能開發中...", style="yellow")
            elif choice == "6":
                self.console.print("🔧 高級功能開發中...", style="yellow")
            elif choice == "0":
                self.console.print("👋 返回主系統", style="green")
                break
            else:
                self.console.print("❌ 無效選擇", style="red")

def main():
    """主函數"""
    try:
        module = PostExploitationModule()
        module.run()
    except KeyboardInterrupt:
        console.print("\n👋 程式已停止", style="yellow")
    except Exception as e:
        console.print(f"❌ 程式錯誤: {e}", style="red")

if __name__ == "__main__":
    main()
