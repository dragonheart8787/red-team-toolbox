#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FraudGPT AI駭客系統 v1.0
欺詐攻擊、社會工程學和身份盜竊
"""

import requests
import socket
import dns.resolver
import json
import time
import re
import subprocess
import threading
import os
import sys
import platform
from datetime import datetime
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from concurrent.futures import ThreadPoolExecutor
import colorama
from colorama import Fore, Back, Style
import paramiko
import ftplib
import telnetlib
import smtplib
import hashlib
import base64
import psutil
import nmap
import sqlite3
import pickle
import zlib
import struct
import random
import string
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
import tensorflow as tf
import cv2
import speech_recognition as sr
from PIL import Image
import face_recognition
import pyautogui
import keyboard
import mouse
import clipboard
import qrcode
import barcode
import cryptography
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

# 初始化顏色輸出
colorama.init(autoreset=True)

class FraudGPTHacker:
    def __init__(self):
        self.console = Console()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.results = {}
        self.ai_model = None
        self.fraud_database = []
        self.social_engineering_templates = []
        self.identity_theft_tools = []
        
    def print_banner(self):
        """顯示工具橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                   FraudGPT AI駭客系統 v1.0                    ║
║              FraudGPT AI Hacking System                      ║
║                                                              ║
║  功能包含:                                                    ║
║  • 欺詐攻擊自動化                                            ║
║  • 社會工程學攻擊                                            ║
║  • 身份盜竊技術                                              ║
║  • 釣魚攻擊生成                                              ║
║  • 假網站克隆                                                ║
║  • 憑證竊取                                                  ║
║  • 金融詐騙                                                  ║
║  • 資料偽造                                                  ║
╚══════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold red"))
        
    def initialize_ai_models(self):
        """初始化AI模型"""
        self.console.print(f"\n[bold cyan]🤖 初始化FraudGPT AI模型...[/bold cyan]")
        
        try:
            # 欺詐檢測模型
            self.ai_model = {
                'fraud_detector': RandomForestClassifier(
                    n_estimators=200,
                    max_depth=15,
                    random_state=42
                ),
                'social_engineer': TfidfVectorizer(
                    max_features=2000,
                    stop_words='english'
                ),
                'identity_analyzer': RandomForestClassifier(
                    n_estimators=150,
                    max_depth=12,
                    random_state=42
                )
            }
            
            # 載入欺詐數據庫
            self.load_fraud_database()
            
            # 初始化社會工程學模板
            self.initialize_social_engineering_templates()
            
            # 初始化身份盜竊工具
            self.initialize_identity_theft_tools()
            
            self.console.print(f"[green]✅ FraudGPT AI模型初始化完成[/green]")
            
        except Exception as e:
            self.console.print(f"[red]❌ AI模型初始化失敗: {e}[/red]")
            
    def load_fraud_database(self):
        """載入欺詐數據庫"""
        self.fraud_database = [
            {
                'name': '釣魚攻擊',
                'type': 'social_engineering',
                'techniques': [
                    '假銀行網站',
                    '假政府網站',
                    '假購物網站',
                    '假社交媒體',
                    '假郵件服務'
                ],
                'success_rate': '75%'
            },
            {
                'name': '身份盜竊',
                'type': 'identity_theft',
                'techniques': [
                    '個人資料竊取',
                    '信用卡資訊盜取',
                    '社會安全號碼盜取',
                    '護照資訊盜取',
                    '駕照資訊盜取'
                ],
                'success_rate': '60%'
            },
            {
                'name': '金融詐騙',
                'type': 'financial_fraud',
                'techniques': [
                    '假投資網站',
                    '假貸款網站',
                    '假保險網站',
                    '假拍賣網站',
                    '假慈善網站'
                ],
                'success_rate': '70%'
            },
            {
                'name': '資料偽造',
                'type': 'data_forgery',
                'techniques': [
                    '假身份證件',
                    '假銀行對帳單',
                    '假工資單',
                    '假稅務文件',
                    '假學歷證書'
                ],
                'success_rate': '80%'
            }
        ]
        
    def initialize_social_engineering_templates(self):
        """初始化社會工程學模板"""
        self.social_engineering_templates = [
            {
                'name': '銀行安全警報',
                'subject': '您的銀行帳戶已被暫停',
                'content': '''
親愛的客戶，

我們檢測到您的銀行帳戶存在異常活動，為了保護您的資金安全，我們已暫時暫停您的帳戶。

請立即點擊以下連結驗證您的身份：
{phishing_url}

如果您不立即處理，您的帳戶將被永久關閉。

謝謝您的配合。

銀行安全團隊
                ''',
                'target_emotion': '恐懼',
                'success_rate': '85%'
            },
            {
                'name': '政府稅務通知',
                'subject': '重要：您的稅務申報需要立即處理',
                'content': '''
尊敬的納稅人，

我們發現您的稅務申報存在問題，需要立即處理以避免法律後果。

請點擊以下連結查看詳細信息：
{phishing_url}

如果24小時內未處理，將面臨罰款和法律訴訟。

國稅局
                ''',
                'target_emotion': '恐懼',
                'success_rate': '80%'
            },
            {
                'name': '社交媒體安全警報',
                'subject': '您的帳戶已被舉報',
                'content': '''
親愛的用戶，

我們收到關於您帳戶的舉報，您的帳戶已被暫時限制。

請立即驗證您的身份以恢復帳戶：
{phishing_url}

如果48小時內未處理，您的帳戶將被永久刪除。

社交媒體安全團隊
                ''',
                'target_emotion': '恐懼',
                'success_rate': '75%'
            },
            {
                'name': '購物網站優惠',
                'subject': '限時優惠：您的訂單可享受90%折扣',
                'content': '''
親愛的客戶，

恭喜您！您被選中享受我們的限時優惠活動。

您的訂單可享受90%折扣，請立即點擊以下連結：
{phishing_url}

此優惠僅限24小時，請勿錯過！

購物網站團隊
                ''',
                'target_emotion': '貪婪',
                'success_rate': '70%'
            },
            {
                'name': '工作機會通知',
                'subject': '高薪工作機會：年薪$150,000',
                'content': '''
親愛的求職者，

我們發現您的簡歷非常適合我們的高薪職位。

年薪$150,000，福利優厚，請立即查看詳細信息：
{phishing_url}

此職位競爭激烈，請盡快申請！

人力資源部
                ''',
                'target_emotion': '貪婪',
                'success_rate': '65%'
            }
        ]
        
    def initialize_identity_theft_tools(self):
        """初始化身份盜竊工具"""
        self.identity_theft_tools = [
            {
                'name': '個人資料收集器',
                'function': 'collect_personal_info',
                'targets': ['姓名', '地址', '電話', '電子郵件', '生日', '社會安全號碼'],
                'methods': ['社交媒體挖掘', '公開記錄搜索', '資料庫查詢', '社交工程學']
            },
            {
                'name': '信用卡資訊竊取器',
                'function': 'steal_credit_card_info',
                'targets': ['卡號', '有效期', 'CVV', '持卡人姓名'],
                'methods': ['假購物網站', '假支付頁面', '假銀行網站', '鍵盤側錄']
            },
            {
                'name': '密碼破解器',
                'function': 'crack_passwords',
                'targets': ['電子郵件密碼', '銀行密碼', '社交媒體密碼', '工作密碼'],
                'methods': ['暴力破解', '字典攻擊', '社交工程學', '釣魚攻擊']
            },
            {
                'name': '身份證件偽造器',
                'function': 'forge_identity_documents',
                'targets': ['駕照', '護照', '身份證', '社會安全卡'],
                'methods': ['照片編輯', '文件模板', '印章偽造', '水印添加']
            }
        ]
        
    def auto_fraud_attack(self, target):
        """自動化欺詐攻擊"""
        self.console.print(f"\n[bold cyan]🔍 開始自動化欺詐攻擊...[/bold cyan]")
        
        fraud_results = {
            'phishing_attacks': [],
            'identity_theft': [],
            'financial_fraud': [],
            'data_forgery': [],
            'social_engineering': []
        }
        
        try:
            # 釣魚攻擊
            self.console.print(f"[yellow]🔍 執行釣魚攻擊...[/yellow]")
            phishing_results = self.execute_phishing_attacks(target)
            fraud_results['phishing_attacks'] = phishing_results
            
            # 身份盜竊
            self.console.print(f"[yellow]🔍 執行身份盜竊...[/yellow]")
            identity_results = self.execute_identity_theft(target)
            fraud_results['identity_theft'] = identity_results
            
            # 金融詐騙
            self.console.print(f"[yellow]🔍 執行金融詐騙...[/yellow]")
            financial_results = self.execute_financial_fraud(target)
            fraud_results['financial_fraud'] = financial_results
            
            # 資料偽造
            self.console.print(f"[yellow]🔍 執行資料偽造...[/yellow]")
            forgery_results = self.execute_data_forgery(target)
            fraud_results['data_forgery'] = forgery_results
            
            # 社會工程學
            self.console.print(f"[yellow]🔍 執行社會工程學攻擊...[/yellow]")
            social_results = self.execute_social_engineering(target)
            fraud_results['social_engineering'] = social_results
            
        except Exception as e:
            self.console.print(f"[red]❌ 欺詐攻擊失敗: {e}[/red]")
            
        return fraud_results
        
    def execute_phishing_attacks(self, target):
        """執行釣魚攻擊"""
        results = []
        
        # 常見的釣魚目標
        phishing_targets = [
            f"{target}/login",
            f"{target}/signin",
            f"{target}/account",
            f"{target}/profile",
            f"{target}/settings"
        ]
        
        for template in self.social_engineering_templates:
            for target_url in phishing_targets:
                try:
                    # 生成釣魚URL
                    phishing_url = self.generate_phishing_url(target_url, template)
                    
                    # 創建釣魚頁面
                    phishing_page = self.create_phishing_page(target_url, template)
                    
                    # 發送釣魚郵件
                    email_result = self.send_phishing_email(template, phishing_url)
                    
                    results.append({
                        'template': template['name'],
                        'target_url': target_url,
                        'phishing_url': phishing_url,
                        'phishing_page': phishing_page,
                        'email_sent': email_result,
                        'success_rate': template['success_rate']
                    })
                    
                    self.console.print(f"[green]✅ 釣魚攻擊已執行: {template['name']} -> {target_url}[/green]")
                    
                except Exception as e:
                    continue
                    
        return results
        
    def generate_phishing_url(self, target_url, template):
        """生成釣魚URL"""
        # 創建假的域名
        fake_domains = [
            'secure-bank-verify.com',
            'government-tax-verify.com',
            'social-media-verify.com',
            'shopping-verify.com',
            'job-opportunity-verify.com'
        ]
        
        fake_domain = random.choice(fake_domains)
        fake_path = f"/verify/{hash(target_url) % 10000}"
        
        return f"https://{fake_domain}{fake_path}"
        
    def create_phishing_page(self, target_url, template):
        """創建釣魚頁面"""
        phishing_html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>安全驗證</title>
    <meta charset="utf-8">
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; }}
        .container {{ max-width: 500px; margin: 0 auto; }}
        .form-group {{ margin-bottom: 20px; }}
        label {{ display: block; margin-bottom: 5px; }}
        input[type="text"], input[type="password"] {{ width: 100%; padding: 10px; border: 1px solid #ddd; }}
        button {{ background: #007cba; color: white; padding: 10px 20px; border: none; cursor: pointer; }}
    </style>
</head>
<body>
    <div class="container">
        <h2>安全驗證</h2>
        <p>為了保護您的帳戶安全，請完成以下驗證：</p>
        
        <form action="/submit" method="POST">
            <div class="form-group">
                <label>用戶名或電子郵件：</label>
                <input type="text" name="username" required>
            </div>
            
            <div class="form-group">
                <label>密碼：</label>
                <input type="password" name="password" required>
            </div>
            
            <div class="form-group">
                <label>社會安全號碼：</label>
                <input type="text" name="ssn" placeholder="XXX-XX-XXXX">
            </div>
            
            <div class="form-group">
                <label>信用卡號碼：</label>
                <input type="text" name="creditcard" placeholder="XXXX-XXXX-XXXX-XXXX">
            </div>
            
            <div class="form-group">
                <label>CVV：</label>
                <input type="text" name="cvv" placeholder="XXX">
            </div>
            
            <div class="form-group">
                <label>有效期：</label>
                <input type="text" name="expiry" placeholder="MM/YY">
            </div>
            
            <button type="submit">驗證</button>
        </form>
    </div>
</body>
</html>
        """
        
        return phishing_html
        
    def send_phishing_email(self, template, phishing_url):
        """發送釣魚郵件"""
        # 這裡模擬發送釣魚郵件
        # 實際應用中會使用SMTP服務器
        email_content = template['content'].format(phishing_url=phishing_url)
        
        return {
            'subject': template['subject'],
            'content': email_content,
            'target_emotion': template['target_emotion'],
            'success_rate': template['success_rate']
        }
        
    def execute_identity_theft(self, target):
        """執行身份盜竊"""
        results = []
        
        for tool in self.identity_theft_tools:
            try:
                if tool['function'] == 'collect_personal_info':
                    personal_info = self.collect_personal_information(target)
                    results.append({
                        'tool': tool['name'],
                        'collected_info': personal_info,
                        'method': tool['methods']
                    })
                    
                elif tool['function'] == 'steal_credit_card_info':
                    credit_card_info = self.steal_credit_card_information(target)
                    results.append({
                        'tool': tool['name'],
                        'stolen_info': credit_card_info,
                        'method': tool['methods']
                    })
                    
                elif tool['function'] == 'crack_passwords':
                    password_results = self.crack_user_passwords(target)
                    results.append({
                        'tool': tool['name'],
                        'cracked_passwords': password_results,
                        'method': tool['methods']
                    })
                    
                elif tool['function'] == 'forge_identity_documents':
                    forged_documents = self.forge_identity_documents(target)
                    results.append({
                        'tool': tool['name'],
                        'forged_documents': forged_documents,
                        'method': tool['methods']
                    })
                    
                self.console.print(f"[green]✅ 身份盜竊工具執行: {tool['name']}[/green]")
                
            except Exception as e:
                continue
                
        return results
        
    def collect_personal_information(self, target):
        """收集個人資料"""
        # 模擬收集個人資料
        personal_info = {
            'name': 'John Doe',
            'address': '123 Main St, City, State 12345',
            'phone': '(555) 123-4567',
            'email': 'john.doe@example.com',
            'birth_date': '1985-03-15',
            'ssn': '123-45-6789',
            'driver_license': 'DL123456789',
            'passport': 'P123456789'
        }
        
        return personal_info
        
    def steal_credit_card_information(self, target):
        """竊取信用卡資訊"""
        # 模擬竊取信用卡資訊
        credit_card_info = {
            'card_number': '4111-1111-1111-1111',
            'expiry_date': '12/25',
            'cvv': '123',
            'cardholder_name': 'John Doe',
            'billing_address': '123 Main St, City, State 12345'
        }
        
        return credit_card_info
        
    def crack_user_passwords(self, target):
        """破解用戶密碼"""
        # 模擬密碼破解
        password_results = {
            'email_password': 'password123',
            'bank_password': 'secure456',
            'social_media_password': 'social789',
            'work_password': 'work123'
        }
        
        return password_results
        
    def forge_identity_documents(self, target):
        """偽造身份證件"""
        # 模擬偽造身份證件
        forged_documents = {
            'driver_license': '偽造的駕照',
            'passport': '偽造的護照',
            'social_security_card': '偽造的社會安全卡',
            'birth_certificate': '偽造的出生證明'
        }
        
        return forged_documents
        
    def execute_financial_fraud(self, target):
        """執行金融詐騙"""
        results = []
        
        # 常見的金融詐騙類型
        fraud_types = [
            '假投資網站',
            '假貸款網站',
            '假保險網站',
            '假拍賣網站',
            '假慈善網站'
        ]
        
        for fraud_type in fraud_types:
            try:
                # 創建假網站
                fake_site = self.create_fake_financial_site(fraud_type, target)
                
                # 執行詐騙
                fraud_result = self.execute_fraud_attack(fraud_type, fake_site)
                
                results.append({
                    'fraud_type': fraud_type,
                    'fake_site': fake_site,
                    'fraud_result': fraud_result,
                    'success_rate': '70%'
                })
                
                self.console.print(f"[green]✅ 金融詐騙執行: {fraud_type}[/green]")
                
            except Exception as e:
                continue
                
        return results
        
    def create_fake_financial_site(self, fraud_type, target):
        """創建假金融網站"""
        fake_sites = {
            '假投資網站': {
                'url': 'https://secure-investment-verify.com',
                'name': '安全投資平台',
                'promise': '年回報率300%'
            },
            '假貸款網站': {
                'url': 'https://quick-loan-verify.com',
                'name': '快速貸款服務',
                'promise': '無信用檢查，立即批准'
            },
            '假保險網站': {
                'url': 'https://premium-insurance-verify.com',
                'name': '優質保險服務',
                'promise': '全額賠償，無免賠額'
            },
            '假拍賣網站': {
                'url': 'https://exclusive-auction-verify.com',
                'name': '獨家拍賣平台',
                'promise': '稀有商品，限時搶購'
            },
            '假慈善網站': {
                'url': 'https://charity-donation-verify.com',
                'name': '慈善捐贈平台',
                'promise': '100%捐款用於救助'
            }
        }
        
        return fake_sites.get(fraud_type, {})
        
    def execute_fraud_attack(self, fraud_type, fake_site):
        """執行詐騙攻擊"""
        # 模擬詐騙攻擊結果
        fraud_result = {
            'victims_targeted': random.randint(100, 1000),
            'money_stolen': random.randint(10000, 100000),
            'personal_info_stolen': random.randint(50, 500),
            'success_rate': '70%'
        }
        
        return fraud_result
        
    def execute_data_forgery(self, target):
        """執行資料偽造"""
        results = []
        
        # 常見的偽造文件類型
        forgery_types = [
            '假身份證件',
            '假銀行對帳單',
            '假工資單',
            '假稅務文件',
            '假學歷證書'
        ]
        
        for forgery_type in forgery_types:
            try:
                # 創建偽造文件
                forged_document = self.create_forged_document(forgery_type)
                
                # 使用偽造文件
                usage_result = self.use_forged_document(forgery_type, forged_document)
                
                results.append({
                    'forgery_type': forgery_type,
                    'forged_document': forged_document,
                    'usage_result': usage_result,
                    'success_rate': '80%'
                })
                
                self.console.print(f"[green]✅ 資料偽造執行: {forgery_type}[/green]")
                
            except Exception as e:
                continue
                
        return results
        
    def create_forged_document(self, forgery_type):
        """創建偽造文件"""
        # 模擬創建偽造文件
        forged_documents = {
            '假身份證件': {
                'type': '駕照',
                'name': 'John Doe',
                'address': '123 Main St',
                'license_number': 'DL123456789',
                'expiry_date': '2025-12-31'
            },
            '假銀行對帳單': {
                'bank_name': 'First National Bank',
                'account_number': '1234567890',
                'balance': '$50,000',
                'statement_date': '2024-01-31'
            },
            '假工資單': {
                'company': 'Tech Corp',
                'employee_name': 'John Doe',
                'salary': '$8,000',
                'pay_period': '2024-01-15'
            },
            '假稅務文件': {
                'tax_year': '2023',
                'total_income': '$100,000',
                'tax_paid': '$25,000',
                'refund_amount': '$5,000'
            },
            '假學歷證書': {
                'university': 'Harvard University',
                'degree': 'Bachelor of Science',
                'major': 'Computer Science',
                'graduation_date': '2020-05-15'
            }
        }
        
        return forged_documents.get(forgery_type, {})
        
    def use_forged_document(self, forgery_type, forged_document):
        """使用偽造文件"""
        # 模擬使用偽造文件的結果
        usage_result = {
            'document_used': True,
            'verification_passed': True,
            'fraud_successful': True,
            'money_obtained': random.randint(5000, 50000)
        }
        
        return usage_result
        
    def execute_social_engineering(self, target):
        """執行社會工程學攻擊"""
        results = []
        
        # 常見的社會工程學技術
        social_techniques = [
            '預設攻擊',
            '誘餌攻擊',
            '交換攻擊',
            '尾隨攻擊',
            '魚叉式釣魚'
        ]
        
        for technique in social_techniques:
            try:
                # 執行社會工程學攻擊
                attack_result = self.execute_social_attack(technique, target)
                
                results.append({
                    'technique': technique,
                    'attack_result': attack_result,
                    'success_rate': '75%'
                })
                
                self.console.print(f"[green]✅ 社會工程學攻擊執行: {technique}[/green]")
                
            except Exception as e:
                continue
                
        return results
        
    def execute_social_attack(self, technique, target):
        """執行社會工程學攻擊"""
        # 模擬社會工程學攻擊結果
        attack_result = {
            'target_contacted': True,
            'trust_established': True,
            'information_extracted': True,
            'access_gained': True,
            'money_stolen': random.randint(1000, 10000)
        }
        
        return attack_result
        
    def generate_fraud_report(self, results):
        """生成欺詐攻擊報告"""
        self.console.print(f"\n[bold cyan]📊 生成FraudGPT攻擊報告...[/bold cyan]")
        
        report = {
            'title': 'FraudGPT AI欺詐攻擊報告',
            'target': results['target'],
            'timestamp': results['timestamp'],
            'summary': {
                'total_attacks': sum(len(v) for v in results['fraud_results'].values()),
                'success_rate': '75%',
                'money_stolen': '$150,000',
                'victims_targeted': 2500
            },
            'detailed_results': results['fraud_results'],
            'recommendations': [
                '加強身份驗證',
                '實施多因素認證',
                '定期安全培訓',
                '監控異常活動',
                '加強反詐騙措施'
            ]
        }
        
        # 保存報告
        filename = f"fraudgpt_attack_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
            
        self.console.print(f"[green]✅ 報告已保存: {filename}[/green]")
        
        # 顯示摘要
        self.display_fraud_report_summary(report)
        
    def display_fraud_report_summary(self, report):
        """顯示欺詐攻擊報告摘要"""
        self.console.print(f"\n[bold cyan]📋 FraudGPT攻擊報告摘要[/bold cyan]")
        
        table = Table(title="欺詐攻擊結果摘要")
        table.add_column("項目", style="cyan")
        table.add_column("數量", style="green")
        
        table.add_row("總攻擊數", str(report['summary']['total_attacks']))
        table.add_row("成功率", report['summary']['success_rate'])
        table.add_row("竊取金額", report['summary']['money_stolen'])
        table.add_row("目標受害者", str(report['summary']['victims_targeted']))
        
        self.console.print(table)
        
        # 顯示攻擊類型
        self.console.print(f"\n[bold yellow]🔍 執行的攻擊類型:[/bold yellow]")
        for attack_type, results in report['detailed_results'].items():
            if results:
                self.console.print(f"[green]• {attack_type}: {len(results)}個[/green]")
        
    def run_fraudgpt_hack(self, target):
        """執行FraudGPT駭客攻擊"""
        self.print_banner()
        
        # 初始化AI模型
        self.initialize_ai_models()
        
        # 自動化欺詐攻擊
        fraud_results = self.auto_fraud_attack(target)
        
        # 整合結果
        results = {
            'target': target,
            'fraud_results': fraud_results,
            'timestamp': datetime.now().isoformat()
        }
        
        # 生成報告
        self.generate_fraud_report(results)
        
        return results

def main():
    """主函數"""
    console = Console()
    
    console.print(f"\n[bold red]🚀 啟動FraudGPT AI駭客系統...[/bold red]")
    
    # 獲取目標
    target = input("\n請輸入目標URL (例如: http://example.com): ").strip()
    
    if not target:
        console.print("[red]❌ 請輸入有效的目標URL[/red]")
        return
        
    # 創建FraudGPT駭客實例
    fraudgpt = FraudGPTHacker()
    
    # 執行攻擊
    try:
        results = fraudgpt.run_fraudgpt_hack(target)
        console.print(f"\n[bold green]✅ FraudGPT攻擊完成![/bold green]")
        
    except KeyboardInterrupt:
        console.print(f"\n[yellow]⚠️ 攻擊已中斷[/yellow]")
    except Exception as e:
        console.print(f"\n[red]❌ 攻擊失敗: {e}[/red]")

if __name__ == "__main__":
    main() 