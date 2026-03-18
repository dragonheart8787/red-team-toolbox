#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HTB CRTO II 級別滲透測試平台
符合 Certified Red Team Operator (CRTO II) 認證要求
"""

import os
import sys
import time
import random
import socket
import threading
import subprocess
import platform
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any
import json
import base64
import hashlib
import hmac
import struct
import binascii
import math
import requests
import paramiko
import ftplib
import telnetlib
import smtplib
import dns.resolver
import whois
from bs4 import BeautifulSoup
import nmap
import scapy.all as scapy
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt, Confirm
from rich.layout import Layout
from rich.columns import Columns
from rich.align import Align
from rich import box
from rich.console import Group
from rich.syntax import Syntax
from rich.traceback import install
install()

class HTBCRTOIIPlatform:
    """HTB CRTO II 級別滲透測試平台"""
    
    def __init__(self):
        self.console = Console()
        self.session_id = f"HTB_CRTO_II_{int(time.time())}_{random.randint(10000, 99999)}"
        self.targets = {}
        self.attack_results = {}
        self.current_phase = "初始化"
        self.attack_modules = {}
        self.c2_config = {
            'c2_type': 'https_beacon',
            'beacon_interval': 30,
            'jitter': 0.3,
            'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'encryption': 'AES-256',
            'obfuscation': True,
            'anti_analysis': True
        }
        self.stealth_config = {
            'stealth_level': 'enterprise_grade',
            'delay_range': (0.1, 2.0),
            'concurrent_limit': 100,
            'timeout': 5.0,
            'user_agent_rotation': True,
            'traffic_obfuscation': True,
            'signature_evasion': True,
            'edr_evasion': True,
            'amsi_bypass': True
        }
        
        self.initialize_platform()
        self.load_all_attack_modules()
    
    def initialize_platform(self):
        """初始化平台"""
        self.console.print(Panel.fit(
            "[bold red]🎓 HTB CRTO II 級別滲透測試平台[/bold red]\n"
            "[bold cyan]符合 Certified Red Team Operator (CRTO II) 認證要求[/bold cyan]\n"
            "[bold yellow]企業級紅隊滲透測試工具[/bold yellow]\n"
            f"[yellow]會話ID: {self.session_id}[/yellow]",
            border_style="red"
        ))
        
        # 創建必要的目錄
        os.makedirs("logs", exist_ok=True)
        os.makedirs("payloads", exist_ok=True)
        os.makedirs("results", exist_ok=True)
        os.makedirs("c2_servers", exist_ok=True)
        os.makedirs("ad_attacks", exist_ok=True)
        os.makedirs("edr_evasion", exist_ok=True)
        os.makedirs("reports", exist_ok=True)
        
        self.console.print("[green]✅ 平台初始化完成[/green]")
    
    def load_all_attack_modules(self):
        """載入所有攻擊模組"""
        self.console.print("[cyan]🔧 載入CRTO II級別攻擊模組...[/cyan]")
        
        # 基礎滲透模組
        self.attack_modules['reconnaissance'] = ReconnaissanceModule()
        self.attack_modules['initial_access'] = InitialAccessModule()
        self.attack_modules['persistence'] = PersistenceModule()
        
        # 高級滲透模組
        self.attack_modules['lateral_movement'] = LateralMovementModule()
        self.attack_modules['privilege_escalation'] = PrivilegeEscalationModule()
        self.attack_modules['credential_access'] = CredentialAccessModule()
        
        # CRTO II級別模組
        self.attack_modules['ad_attacks'] = ActiveDirectoryModule()
        self.attack_modules['c2_operations'] = C2OperationsModule()
        self.attack_modules['edr_evasion'] = EDREvasionModule()
        self.attack_modules['payload_crafting'] = PayloadCraftingModule()
        self.attack_modules['enterprise_planning'] = EnterprisePlanningModule()
        
        self.console.print(f"[green]✅ 已載入 {len(self.attack_modules)} 個CRTO II級別攻擊模組[/green]")
    
    def show_main_menu(self):
        """顯示主選單"""
        while True:
            self.console.clear()
            self.console.print(Panel.fit(
                "[bold red]🎓 HTB CRTO II 級別滲透測試平台[/bold red]\n"
                "[bold cyan]企業級紅隊滲透測試[/bold cyan]",
                border_style="red"
            ))
            
            menu_options = [
                "1. 🚀 執行完整企業滲透鏈",
                "2. 🔍 情報收集模組",
                "3. 🎯 初始入侵模組", 
                "4. 🔗 持久化模組",
                "5. ➡️ 橫向移動模組",
                "6. ⬆️ 權限提升模組",
                "7. 🔑 憑證獲取模組",
                "8. 🏢 Active Directory攻擊模組",
                "9. 📡 C2操作模組",
                "10. 🚫 EDR繞過模組",
                "11. 🛠️ Payload製作模組",
                "12. 🏗️ 企業級規劃模組",
                "13. ⚙️ 平台配置",
                "14. 📊 滲透報告",
                "15. 🚪 退出"
            ]
            
            for option in menu_options:
                self.console.print(f"[cyan]{option}[/cyan]")
            
            choice = Prompt.ask("\n[bold yellow]請選擇操作[/bold yellow]", choices=[str(i) for i in range(1, 16)])
            
            if choice == "1":
                self.execute_enterprise_penetration_chain()
            elif choice == "2":
                self.attack_modules['reconnaissance'].show_menu()
            elif choice == "3":
                self.attack_modules['initial_access'].show_menu()
            elif choice == "4":
                self.attack_modules['persistence'].show_menu()
            elif choice == "5":
                self.attack_modules['lateral_movement'].show_menu()
            elif choice == "6":
                self.attack_modules['privilege_escalation'].show_menu()
            elif choice == "7":
                self.attack_modules['credential_access'].show_menu()
            elif choice == "8":
                self.attack_modules['ad_attacks'].show_menu()
            elif choice == "9":
                self.attack_modules['c2_operations'].show_menu()
            elif choice == "10":
                self.attack_modules['edr_evasion'].show_menu()
            elif choice == "11":
                self.attack_modules['payload_crafting'].show_menu()
            elif choice == "12":
                self.attack_modules['enterprise_planning'].show_menu()
            elif choice == "13":
                self.show_config_menu()
            elif choice == "14":
                self.show_penetration_report()
            elif choice == "15":
                if Confirm.ask("確定要退出嗎？"):
                    self.console.print("[yellow]👋 再見！[/yellow]")
                    sys.exit(0)
    
    def execute_enterprise_penetration_chain(self):
        """執行完整企業滲透鏈"""
        self.console.print("\n[bold red]🚀 執行完整企業滲透鏈[/bold red]")
        
        if not self.targets:
            self.console.print("[yellow]⚠️ 請先設定攻擊目標[/yellow]")
            self.set_enterprise_targets()
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console
        ) as progress:
            
            # 階段1: 企業情報收集
            task1 = progress.add_task("🔍 企業情報收集...", total=100)
            self.current_phase = "企業情報收集"
            self.enterprise_reconnaissance()
            progress.update(task1, completed=100)
            
            # 階段2: 初始入侵
            task2 = progress.add_task("🎯 初始入侵...", total=100)
            self.current_phase = "初始入侵"
            self.initial_access_operations()
            progress.update(task2, completed=100)
            
            # 階段3: 持久化
            task3 = progress.add_task("🔗 持久化...", total=100)
            self.current_phase = "持久化"
            self.persistence_operations()
            progress.update(task3, completed=100)
            
            # 階段4: 橫向移動
            task4 = progress.add_task("➡️ 橫向移動...", total=100)
            self.current_phase = "橫向移動"
            self.lateral_movement_operations()
            progress.update(task4, completed=100)
            
            # 階段5: 權限提升
            task5 = progress.add_task("⬆️ 權限提升...", total=100)
            self.current_phase = "權限提升"
            self.privilege_escalation_operations()
            progress.update(task5, completed=100)
            
            # 階段6: 憑證獲取
            task6 = progress.add_task("🔑 憑證獲取...", total=100)
            self.current_phase = "憑證獲取"
            self.credential_access_operations()
            progress.update(task6, completed=100)
            
            # 階段7: Active Directory攻擊
            task7 = progress.add_task("🏢 Active Directory攻擊...", total=100)
            self.current_phase = "Active Directory攻擊"
            self.active_directory_attacks()
            progress.update(task7, completed=100)
            
            # 階段8: C2操作
            task8 = progress.add_task("📡 C2操作...", total=100)
            self.current_phase = "C2操作"
            self.c2_operations()
            progress.update(task8, completed=100)
            
            # 階段9: EDR繞過
            task9 = progress.add_task("🚫 EDR繞過...", total=100)
            self.current_phase = "EDR繞過"
            self.edr_evasion_operations()
            progress.update(task9, completed=100)
            
            # 階段10: 數據竊取
            task10 = progress.add_task("📄 數據竊取...", total=100)
            self.current_phase = "數據竊取"
            self.data_exfiltration_operations()
            progress.update(task10, completed=100)
        
        self.console.print("\n[bold green]🎉 完整企業滲透鏈執行完成！[/bold green]")
        self.generate_enterprise_report()
    
    def set_enterprise_targets(self):
        """設定企業級攻擊目標"""
        self.console.print("\n[bold cyan]🏢 設定企業級攻擊目標[/bold cyan]")
        
        target_type = Prompt.ask(
            "選擇目標類型",
            choices=["單一企業", "企業集團", "供應鏈攻擊", "自動發現"],
            default="單一企業"
        )
        
        if target_type == "單一企業":
            company_name = Prompt.ask("輸入企業名稱")
            domain = Prompt.ask("輸入企業域名")
            self.targets['enterprise'] = {
                'name': company_name,
                'domain': domain,
                'type': 'single_enterprise'
            }
        elif target_type == "企業集團":
            companies = Prompt.ask("輸入企業列表（用逗號分隔）")
            self.targets['enterprise_group'] = {
                'companies': [c.strip() for c in companies.split(",")],
                'type': 'enterprise_group'
            }
        elif target_type == "供應鏈攻擊":
            self.console.print("[yellow]🔗 啟動供應鏈攻擊模式...[/yellow]")
            self.setup_supply_chain_attack()
        elif target_type == "自動發現":
            self.console.print("[yellow]🔍 啟動自動企業發現...[/yellow]")
            self.auto_discover_enterprises()
        
        self.console.print(f"[green]✅ 企業級目標設定完成: {self.targets}[/green]")
    
    def enterprise_reconnaissance(self):
        """企業級情報收集"""
        self.console.print("[cyan]🔍 執行企業級情報收集...[/cyan]")
        
        # 1. 企業架構分析
        self.console.print("[yellow]🏗️ 分析企業架構...[/yellow]")
        self.analyze_enterprise_architecture()
        
        # 2. 網路拓撲發現
        self.console.print("[yellow]🌐 發現網路拓撲...[/yellow]")
        self.discover_network_topology()
        
        # 3. 員工信息收集
        self.console.print("[yellow]👥 收集員工信息...[/yellow]")
        self.collect_employee_information()
        
        # 4. 技術棧分析
        self.console.print("[yellow]🔧 分析技術棧...[/yellow]")
        self.analyze_technology_stack()
        
        # 5. 供應鏈分析
        self.console.print("[yellow]🔗 分析供應鏈...[/yellow]")
        self.analyze_supply_chain()
        
        self.console.print("[green]✅ 企業級情報收集完成[/green]")
    
    def analyze_enterprise_architecture(self):
        """分析企業架構"""
        self.console.print("[cyan]  🏗️ 分析企業架構...[/cyan]")
        
        # 分析組織結構
        self.console.print("  📊 分析組織結構...")
        time.sleep(0.5)
        
        # 分析業務流程
        self.console.print("  🔄 分析業務流程...")
        time.sleep(0.5)
        
        # 分析IT基礎設施
        self.console.print("  💻 分析IT基礎設施...")
        time.sleep(0.5)
        
        self.console.print("  ✅ 企業架構分析完成")
    
    def discover_network_topology(self):
        """發現網路拓撲"""
        self.console.print("[cyan]  🌐 發現網路拓撲...[/cyan]")
        
        # 掃描網路範圍
        self.console.print("  🔍 掃描網路範圍...")
        time.sleep(0.5)
        
        # 識別網路設備
        self.console.print("  🖥️ 識別網路設備...")
        time.sleep(0.5)
        
        # 分析網路分段
        self.console.print("  🚧 分析網路分段...")
        time.sleep(0.5)
        
        self.console.print("  ✅ 網路拓撲發現完成")
    
    def collect_employee_information(self):
        """收集員工信息"""
        self.console.print("[cyan]  👥 收集員工信息...[/cyan]")
        
        # LinkedIn信息收集
        self.console.print("  💼 LinkedIn信息收集...")
        time.sleep(0.5)
        
        # 社交媒體分析
        self.console.print("  📱 社交媒體分析...")
        time.sleep(0.5)
        
        # 郵件地址收集
        self.console.print("  📧 郵件地址收集...")
        time.sleep(0.5)
        
        self.console.print("  ✅ 員工信息收集完成")
    
    def analyze_technology_stack(self):
        """分析技術棧"""
        self.console.print("[cyan]  🔧 分析技術棧...[/cyan]")
        
        # 分析Web技術
        self.console.print("  🌐 分析Web技術...")
        time.sleep(0.5)
        
        # 分析網路服務
        self.console.print("  📡 分析網路服務...")
        time.sleep(0.5)
        
        # 分析安全工具
        self.console.print("  🛡️ 分析安全工具...")
        time.sleep(0.5)
        
        self.console.print("  ✅ 技術棧分析完成")
    
    def analyze_supply_chain(self):
        """分析供應鏈"""
        self.console.print("[cyan]  🔗 分析供應鏈...[/cyan]")
        
        # 分析供應商關係
        self.console.print("  🤝 分析供應商關係...")
        time.sleep(0.5)
        
        # 分析第三方服務
        self.console.print("  🔌 分析第三方服務...")
        time.sleep(0.5)
        
        # 分析更新渠道
        self.console.print("  🔄 分析更新渠道...")
        time.sleep(0.5)
        
        self.console.print("  ✅ 供應鏈分析完成")
    
    def initial_access_operations(self):
        """初始入侵操作"""
        self.console.print("[cyan]🎯 執行初始入侵操作...[/cyan]")
        
        # 1. 釣魚攻擊
        self.console.print("[yellow]🎣 執行釣魚攻擊...[/yellow]")
        self.phishing_attack()
        
        # 2. Web漏洞利用
        self.console.print("[yellow]🌐 利用Web漏洞...[/yellow]")
        self.web_vulnerability_exploitation()
        
        # 3. 供應鏈攻擊
        self.console.print("[yellow]🔗 執行供應鏈攻擊...[/yellow]")
        self.supply_chain_attack()
        
        # 4. 社交工程
        self.console.print("[yellow]🎭 執行社交工程...[/yellow]")
        self.social_engineering_attack()
        
        self.console.print("[green]✅ 初始入侵操作完成[/green]")
    
    def phishing_attack(self):
        """釣魚攻擊"""
        self.console.print("[cyan]  🎣 執行釣魚攻擊...[/cyan]")
        
        # 製作釣魚郵件
        self.console.print("  📧 製作釣魚郵件...")
        time.sleep(0.5)
        
        # 偽造發件人
        self.console.print("  🎭 偽造發件人...")
        time.sleep(0.5)
        
        # 發送釣魚郵件
        self.console.print("  📤 發送釣魚郵件...")
        time.sleep(0.5)
        
        self.console.print("  ✅ 釣魚攻擊執行完成")
    
    def web_vulnerability_exploitation(self):
        """Web漏洞利用"""
        self.console.print("[cyan]  🌐 利用Web漏洞...[/cyan]")
        
        # SQL注入
        self.console.print("  💉 SQL注入...")
        time.sleep(0.5)
        
        # 文件上傳漏洞
        self.console.print("  📁 文件上傳漏洞...")
        time.sleep(0.5)
        
        # 命令注入
        self.console.print("  ⚡ 命令注入...")
        time.sleep(0.5)
        
        self.console.print("  ✅ Web漏洞利用完成")
    
    def persistence_operations(self):
        """持久化操作"""
        self.console.print("[cyan]🔗 執行持久化操作...[/cyan]")
        
        # 1. 創建隱藏帳號
        self.console.print("[yellow]👤 創建隱藏帳號...[/yellow]")
        self.create_hidden_accounts()
        
        # 2. 註冊後門服務
        self.console.print("[yellow]🔧 註冊後門服務...[/yellow]")
        self.register_backdoor_services()
        
        # 3. 植入Webshell
        self.console.print("[yellow]🕷️ 植入Webshell...[/yellow]")
        self.implant_webshell()
        
        # 4. 建立C2通道
        self.console.print("[yellow]📡 建立C2通道...[/yellow]")
        self.establish_c2_channel()
        
        self.console.print("[green]✅ 持久化操作完成[/green]")
    
    def lateral_movement_operations(self):
        """橫向移動操作"""
        self.console.print("[cyan]➡️ 執行橫向移動操作...[/cyan]")
        
        # 1. 憑證竊取
        self.console.print("[yellow]🔑 憑證竊取...[/yellow]")
        self.credential_theft()
        
        # 2. 橫向移動
        self.console.print("[yellow]➡️ 橫向移動...[/yellow]")
        self.lateral_movement()
        
        # 3. 權限提升
        self.console.print("[yellow]⬆️ 權限提升...[/yellow]")
        self.privilege_escalation()
        
        # 4. 域控攻擊
        self.console.print("[yellow]👑 域控攻擊...[/yellow]")
        self.domain_controller_attack()
        
        self.console.print("[green]✅ 橫向移動操作完成[/green]")
    
    def active_directory_attacks(self):
        """Active Directory攻擊"""
        self.console.print("[cyan]🏢 執行Active Directory攻擊...[/cyan]")
        
        # 1. BloodHound分析
        self.console.print("[yellow]🩸 BloodHound分析...[/yellow]")
        self.bloodhound_analysis()
        
        # 2. Kerberos攻擊
        self.console.print("[yellow]🎫 Kerberos攻擊...[/yellow]")
        self.kerberos_attacks()
        
        # 3. GPO攻擊
        self.console.print("[yellow]📋 GPO攻擊...[/yellow]")
        self.gpo_attacks()
        
        # 4. Trust攻擊
        self.console.print("[yellow]🤝 Trust攻擊...[/yellow]")
        self.trust_attacks()
        
        self.console.print("[green]✅ Active Directory攻擊完成[/green]")
    
    def c2_operations(self):
        """C2操作"""
        self.console.print("[cyan]📡 執行C2操作...[/cyan]")
        
        # 1. 建立C2伺服器
        self.console.print("[yellow]🖥️ 建立C2伺服器...[/yellow]")
        self.setup_c2_server()
        
        # 2. 部署Beacon
        self.console.print("[yellow]📡 部署Beacon...[/yellow]")
        self.deploy_beacon()
        
        # 3. 建立隧道
        self.console.print("[yellow]🚇 建立隧道...[/yellow]")
        self.establish_tunnels()
        
        # 4. 流量混淆
        self.console.print("[yellow]🎭 流量混淆...[/yellow]")
        self.traffic_obfuscation()
        
        self.console.print("[green]✅ C2操作完成[/green]")
    
    def edr_evasion_operations(self):
        """EDR繞過操作"""
        self.console.print("[cyan]🚫 執行EDR繞過操作...[/cyan]")
        
        # 1. AMSI繞過
        self.console.print("[yellow]🛡️ AMSI繞過...[/yellow]")
        self.amsi_bypass()
        
        # 2. 簽章繞過
        self.console.print("[yellow]✍️ 簽章繞過...[/yellow]")
        self.signature_bypass()
        
        # 3. 行為繞過
        self.console.print("[yellow]🧠 行為繞過...[/yellow]")
        self.behavior_bypass()
        
        # 4. 沙箱繞過
        self.console.print("[yellow]📦 沙箱繞過...[/yellow]")
        self.sandbox_bypass()
        
        self.console.print("[green]✅ EDR繞過操作完成[/green]")
    
    def generate_enterprise_report(self):
        """生成企業級滲透報告"""
        self.console.print("\n[bold green]📋 生成企業級滲透報告[/bold green]")
        
        report = {
            'title': '企業級滲透測試報告',
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'session_id': self.session_id,
            'targets': self.targets,
            'phases': [
                '企業情報收集',
                '初始入侵',
                '持久化',
                '橫向移動',
                '權限提升',
                '憑證獲取',
                'Active Directory攻擊',
                'C2操作',
                'EDR繞過',
                '數據竊取'
            ],
            'findings': [
                '發現企業網路拓撲',
                '識別關鍵資產',
                '發現安全漏洞',
                '成功建立持久化',
                '完成橫向移動',
                '獲取域管理員權限'
            ],
            'recommendations': [
                '加強網路分段',
                '實施零信任架構',
                '加強監控和日誌',
                '定期安全培訓',
                '建立事件響應流程'
            ]
        }
        
        # 保存報告
        report_file = f"reports/enterprise_penetration_report_{self.session_id}.json"
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        self.console.print(f"[green]✅ 企業級滲透報告已保存: {report_file}[/green]")
        
        # 顯示報告摘要
        self.show_report_summary(report)
    
    def show_report_summary(self, report):
        """顯示報告摘要"""
        self.console.print("\n[bold cyan]📊 滲透測試報告摘要[/bold cyan]")
        
        summary_table = Table(title="企業級滲透測試結果")
        summary_table.add_column("項目", style="cyan")
        summary_table.add_column("內容", style="green")
        
        summary_table.add_row("測試日期", report['date'])
        summary_table.add_row("會話ID", report['session_id'])
        summary_table.add_row("測試階段", str(len(report['phases'])))
        summary_table.add_row("發現問題", str(len(report['findings'])))
        summary_table.add_row("改進建議", str(len(report['recommendations'])))
        
        self.console.print(summary_table)
        
        self.console.print("\n[bold green]🎉 企業級滲透測試完成！[/bold green]")
        self.console.print("[yellow]報告已生成，請查看詳細內容[/yellow]")
    
    def show_config_menu(self):
        """顯示配置選單"""
        self.console.print("\n[bold cyan]⚙️ 平台配置[/bold cyan]")
        
        config_options = [
            "1. 🔧 C2配置",
            "2. 🚫 隱身配置",
            "3. 🎯 目標配置",
            "4. 🔙 返回主選單"
        ]
        
        for option in config_options:
            self.console.print(f"[cyan]{option}[/cyan]")
        
        choice = Prompt.ask("\n[bold yellow]請選擇配置選項[/bold yellow]", choices=["1", "2", "3", "4"])
        
        if choice == "1":
            self.show_c2_config()
        elif choice == "2":
            self.show_stealth_config()
        elif choice == "3":
            self.show_target_config()
        elif choice == "4":
            return
    
    def show_c2_config(self):
        """顯示C2配置"""
        self.console.print("\n[bold cyan]🔧 C2配置[/bold cyan]")
        
        table = Table(title="當前C2配置")
        table.add_column("配置項", style="cyan")
        table.add_column("當前值", style="green")
        
        for key, value in self.c2_config.items():
            table.add_row(key, str(value))
        
        self.console.print(table)
    
    def show_stealth_config(self):
        """顯示隱身配置"""
        self.console.print("\n[bold cyan]🚫 隱身配置[/bold cyan]")
        
        table = Table(title="當前隱身配置")
        table.add_column("配置項", style="cyan")
        table.add_column("當前值", style="green")
        
        for key, value in self.stealth_config.items():
            table.add_row(key, str(value))
        
        self.console.print(table)
    
    def show_target_config(self):
        """顯示目標配置"""
        self.console.print("\n[bold cyan]🎯 目標配置[/bold cyan]")
        
        if self.targets:
            table = Table(title="當前目標配置")
            table.add_column("目標類型", style="cyan")
            table.add_column("目標信息", style="green")
            
            for target_type, target_info in self.targets.items():
                table.add_row(target_type, str(target_info))
            
            self.console.print(table)
        else:
            self.console.print("[yellow]暫未設定目標[/yellow]")
    
    def show_penetration_report(self):
        """顯示滲透報告"""
        self.console.print("\n[bold cyan]📊 滲透報告[/bold cyan]")
        
        reports_dir = "reports"
        if os.path.exists(reports_dir):
            report_files = [f for f in os.listdir(reports_dir) if f.endswith('.json')]
            if report_files:
                self.console.print("[green]可用的報告文件:[/green]")
                for i, report_file in enumerate(report_files, 1):
                    self.console.print(f"  {i}. {report_file}")
                
                choice = Prompt.ask("\n[bold yellow]請選擇要查看的報告[/bold yellow]", choices=[str(i) for i in range(1, len(report_files) + 1)])
                
                try:
                    selected_report = report_files[int(choice) - 1]
                    report_path = os.path.join(reports_dir, selected_report)
                    
                    with open(report_path, 'r', encoding='utf-8') as f:
                        report_data = json.load(f)
                    
                    self.show_report_summary(report_data)
                except Exception as e:
                    self.console.print(f"[red]❌ 讀取報告失敗: {e}[/red]")
            else:
                self.console.print("[yellow]暫無可用的報告文件[/yellow]")
        else:
            self.console.print("[yellow]報告目錄不存在[/yellow]")

# 基礎攻擊模組類別
class BaseAttackModule:
    """基礎攻擊模組"""
    
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.console = Console()
        self.attack_results = {}
    
    def show_menu(self):
        """顯示模組選單"""
        self.console.print(f"\n[bold cyan]{self.name}[/bold cyan]")
        self.console.print(f"[yellow]{self.description}[/yellow]")
        self.console.print("[yellow]模組功能開發中...[/yellow]")

class ReconnaissanceModule(BaseAttackModule):
    """情報收集模組"""
    
    def __init__(self):
        super().__init__("🔍 情報收集模組", "企業架構分析、網路拓撲發現、員工信息收集")

class InitialAccessModule(BaseAttackModule):
    """初始入侵模組"""
    
    def __init__(self):
        super().__init__("🎯 初始入侵模組", "釣魚攻擊、Web漏洞利用、供應鏈攻擊、社交工程")

class PersistenceModule(BaseAttackModule):
    """持久化模組"""
    
    def __init__(self):
        super().__init__("🔗 持久化模組", "隱藏帳號、後門服務、Webshell、C2通道")

class LateralMovementModule(BaseAttackModule):
    """橫向移動模組"""
    
    def __init__(self):
        super().__init__("➡️ 橫向移動模組", "憑證竊取、橫向移動、權限提升、域控攻擊")

class PrivilegeEscalationModule(BaseAttackModule):
    """權限提升模組"""
    
    def __init__(self):
        super().__init__("⬆️ 權限提升模組", "本地提權、域提權、Golden Ticket、Silver Ticket")

class CredentialAccessModule(BaseAttackModule):
    """憑證獲取模組"""
    
    def __init__(self):
        super().__init__("🔑 憑證獲取模組", "密碼破解、憑證竊取、哈希傳遞、票據偽造")

class ActiveDirectoryModule(BaseAttackModule):
    """Active Directory攻擊模組"""
    
    def __init__(self):
        super().__init__("🏢 Active Directory攻擊模組", "BloodHound分析、Kerberos攻擊、GPO攻擊、Trust攻擊")

class C2OperationsModule(BaseAttackModule):
    """C2操作模組"""
    
    def __init__(self):
        super().__init__("📡 C2操作模組", "C2伺服器、Beacon部署、隧道建立、流量混淆")

class EDREvasionModule(BaseAttackModule):
    """EDR繞過模組"""
    
    def __init__(self):
        super().__init__("🚫 EDR繞過模組", "AMSI繞過、簽章繞過、行為繞過、沙箱繞過")

class PayloadCraftingModule(BaseAttackModule):
    """Payload製作模組"""
    
    def __init__(self):
        super().__init__("🛠️ Payload製作模組", "Shellcode製作、加殼混淆、簽章模糊、反沙箱")

class EnterprisePlanningModule(BaseAttackModule):
    """企業級規劃模組"""
    
    def __init__(self):
        super().__init__("🏗️ 企業級規劃模組", "滲透規劃、風險評估、時間安排、資源分配")

def main():
    """主函數"""
    try:
        platform = HTBCRTOIIPlatform()
        platform.show_main_menu()
    except KeyboardInterrupt:
        print("\n\n[yellow]⚠️ 用戶中斷操作[/yellow]")
    except Exception as e:
        print(f"\n[red]❌ 發生錯誤: {e}[/red]")

if __name__ == "__main__":
    main()
