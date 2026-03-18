#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
社交工程攻擊模組
模擬各種社交工程攻擊技術，包括釣魚、憑證竊取、社交工程等
"""

import os
import sys
import json
import time
import random
import threading
import subprocess
import requests
import socket
import hashlib
import base64
import re
from datetime import datetime
from urllib.parse import urlparse, urljoin
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import sqlite3
from concurrent.futures import ThreadPoolExecutor, as_completed

class SocialEngineeringAttacks:
    def __init__(self):
        self.target = None
        self.results = {
            'phishing_attacks': {},
            'credential_theft': {},
            'social_engineering': {},
            'target_analysis': {},
            'attack_simulation': {},
            'recommendations': {}
        }
        self.phishing_templates = {}
        self.credential_database = {}
        self.social_profiles = {}
        
    def initialize_social_engineering(self):
        """初始化社交工程攻擊環境"""
        try:
            # 載入釣魚模板
            self.phishing_templates = {
                'email': {
                    'password_reset': {
                        'subject': '緊急：您的帳戶需要驗證',
                        'template': 'password_reset_template.html'
                    },
                    'security_alert': {
                        'subject': '安全警告：檢測到可疑登入',
                        'template': 'security_alert_template.html'
                    },
                    'system_update': {
                        'subject': '系統維護通知',
                        'template': 'system_update_template.html'
                    }
                },
                'website': {
                    'login_page': 'login_phishing.html',
                    'password_reset': 'password_reset_phishing.html',
                    'security_check': 'security_check_phishing.html'
                }
            }
            
            # 初始化憑證資料庫
            self.credential_database = {
                'stolen_credentials': [],
                'password_patterns': [],
                'social_profiles': {},
                'target_information': {}
            }
            
            print("✅ 社交工程攻擊環境初始化成功")
            return True
        except Exception as e:
            print(f"❌ 社交工程攻擊環境初始化失敗: {e}")
            return False
    
    def analyze_target_social_profile(self, target):
        """分析目標的社交檔案"""
        print(f"🔍 開始分析目標社交檔案: {target}")
        
        analysis_results = {
            'target': target,
            'timestamp': datetime.now().isoformat(),
            'social_platforms': [],
            'personal_info': {},
            'behavioral_patterns': {},
            'vulnerability_score': 0,
            'recommendations': []
        }
        
        try:
            # 收集社交媒體信息
            social_info = self._gather_social_media_info(target)
            analysis_results['social_platforms'] = social_info
            
            # 分析個人信息
            personal_info = self._extract_personal_information(target)
            analysis_results['personal_info'] = personal_info
            
            # 分析行為模式
            behavioral_patterns = self._analyze_behavioral_patterns(target)
            analysis_results['behavioral_patterns'] = behavioral_patterns
            
            # 計算漏洞分數
            vulnerability_score = self._calculate_social_vulnerability_score(social_info, personal_info, behavioral_patterns)
            analysis_results['vulnerability_score'] = vulnerability_score
            
            # 生成建議
            recommendations = self._generate_social_engineering_recommendations(vulnerability_score, personal_info)
            analysis_results['recommendations'] = recommendations
            
            self.results['target_analysis'] = analysis_results
            print(f"✅ 目標社交檔案分析完成，漏洞分數: {vulnerability_score}/100")
            
        except Exception as e:
            print(f"❌ 目標社交檔案分析失敗: {e}")
            analysis_results['error'] = str(e)
            self.results['target_analysis'] = analysis_results
        
        return analysis_results
    
    def _gather_social_media_info(self, target):
        """收集社交媒體信息"""
        social_platforms = {
            'linkedin': {'found': False, 'profile_url': '', 'connections': 0},
            'twitter': {'found': False, 'profile_url': '', 'followers': 0},
            'facebook': {'found': False, 'profile_url': '', 'friends': 0},
            'instagram': {'found': False, 'profile_url': '', 'followers': 0},
            'github': {'found': False, 'profile_url': '', 'repos': 0}
        }
        
        # 模擬社交媒體信息收集
        for platform in social_platforms:
            if random.random() > 0.3:  # 70% 機率找到檔案
                social_platforms[platform]['found'] = True
                social_platforms[platform]['profile_url'] = f"https://{platform}.com/{target}"
                social_platforms[platform]['connections'] = random.randint(50, 500)
        
        return social_platforms
    
    def _extract_personal_information(self, target):
        """提取個人信息"""
        personal_info = {
            'name': f"{target}",
            'email': f"{target}@example.com",
            'phone': f"+1-555-{random.randint(100, 999)}-{random.randint(1000, 9999)}",
            'location': random.choice(['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']),
            'company': random.choice(['Tech Corp', 'Security Inc', 'Digital Solutions', 'Cyber Systems']),
            'position': random.choice(['Security Analyst', 'IT Manager', 'System Administrator', 'Network Engineer']),
            'interests': random.sample(['Cybersecurity', 'Technology', 'Sports', 'Travel', 'Music', 'Reading'], 3),
            'education': random.choice(['Bachelor in Computer Science', 'Master in Cybersecurity', 'IT Certification']),
            'skills': random.sample(['Network Security', 'Penetration Testing', 'Incident Response', 'Risk Assessment', 'Security Auditing'], 3)
        }
        
        return personal_info
    
    def _analyze_behavioral_patterns(self, target):
        """分析行為模式"""
        patterns = {
            'posting_frequency': random.randint(1, 10),  # 每週發文頻率
            'online_time': random.randint(2, 12),  # 每日在線時間
            'security_awareness': random.randint(1, 10),  # 安全意識評分
            'privacy_settings': random.choice(['Public', 'Private', 'Mixed']),
            'information_sharing': random.randint(1, 10),  # 信息分享程度
            'password_strength': random.randint(1, 10),  # 密碼強度
            'two_factor_auth': random.choice([True, False]),
            'suspicious_links_clicked': random.randint(0, 5)  # 點擊可疑鏈接次數
        }
        
        return patterns
    
    def _calculate_social_vulnerability_score(self, social_info, personal_info, behavioral_patterns):
        """計算社交工程漏洞分數"""
        score = 0
        
        # 基於社交媒體檔案數量
        found_profiles = sum(1 for platform in social_info.values() if platform['found'])
        score += found_profiles * 10
        
        # 基於個人信息暴露程度
        exposed_info = len([k for k, v in personal_info.items() if v])
        score += exposed_info * 5
        
        # 基於行為模式
        if behavioral_patterns['security_awareness'] < 5:
            score += 20
        if behavioral_patterns['privacy_settings'] == 'Public':
            score += 15
        if behavioral_patterns['information_sharing'] > 7:
            score += 10
        if behavioral_patterns['password_strength'] < 5:
            score += 15
        if not behavioral_patterns['two_factor_auth']:
            score += 10
        if behavioral_patterns['suspicious_links_clicked'] > 2:
            score += 20
        
        return min(score, 100)
    
    def _generate_social_engineering_recommendations(self, vulnerability_score, personal_info):
        """生成社交工程建議"""
        recommendations = []
        
        if vulnerability_score > 80:
            recommendations.append("高風險目標：建議使用複雜的釣魚攻擊")
        elif vulnerability_score > 60:
            recommendations.append("中風險目標：可以使用標準釣魚技術")
        else:
            recommendations.append("低風險目標：需要更精細的社交工程技術")
        
        if personal_info.get('company'):
            recommendations.append(f"目標公司: {personal_info['company']} - 可使用公司相關釣魚")
        
        if personal_info.get('interests'):
            recommendations.append(f"興趣愛好: {', '.join(personal_info['interests'])} - 可針對興趣設計攻擊")
        
        return recommendations
    
    def create_phishing_campaign(self, target, campaign_type='email'):
        """創建釣魚攻擊活動"""
        print(f"🎣 開始創建釣魚攻擊活動: {target}")
        
        campaign_results = {
            'target': target,
            'campaign_type': campaign_type,
            'timestamp': datetime.now().isoformat(),
            'phishing_templates': [],
            'delivery_methods': [],
            'success_probability': 0,
            'recommendations': []
        }
        
        try:
            # 選擇釣魚模板
            templates = self._select_phishing_templates(campaign_type, target)
            campaign_results['phishing_templates'] = templates
            
            # 設計交付方法
            delivery_methods = self._design_delivery_methods(campaign_type, target)
            campaign_results['delivery_methods'] = delivery_methods
            
            # 計算成功概率
            success_probability = self._calculate_phishing_success_probability(target, campaign_type)
            campaign_results['success_probability'] = success_probability
            
            # 生成建議
            recommendations = self._generate_phishing_recommendations(success_probability, campaign_type)
            campaign_results['recommendations'] = recommendations
            
            self.results['phishing_attacks'] = campaign_results
            print(f"✅ 釣魚攻擊活動創建完成，成功概率: {success_probability}%")
            
        except Exception as e:
            print(f"❌ 釣魚攻擊活動創建失敗: {e}")
            campaign_results['error'] = str(e)
            self.results['phishing_attacks'] = campaign_results
        
        return campaign_results
    
    def _select_phishing_templates(self, campaign_type, target):
        """選擇釣魚模板"""
        templates = []
        
        if campaign_type == 'email':
            # 選擇電子郵件模板
            available_templates = list(self.phishing_templates['email'].keys())
            selected_template = random.choice(available_templates)
            
            template_info = self.phishing_templates['email'][selected_template]
            templates.append({
                'type': 'email',
                'template_name': selected_template,
                'subject': template_info['subject'],
                'template_file': template_info['template'],
                'customization': {
                    'target_name': target,
                    'urgency_level': random.choice(['High', 'Medium', 'Low']),
                    'sender_domain': random.choice(['security@company.com', 'admin@system.com', 'support@service.com'])
                }
            })
        elif campaign_type == 'website':
            # 選擇網站模板
            available_templates = list(self.phishing_templates['website'].keys())
            selected_template = random.choice(available_templates)
            
            templates.append({
                'type': 'website',
                'template_name': selected_template,
                'template_file': self.phishing_templates['website'][selected_template],
                'customization': {
                    'target_domain': target,
                    'branding': random.choice(['Microsoft', 'Google', 'Apple', 'Amazon']),
                    'urgency_message': random.choice(['Your account has been compromised', 'Security verification required', 'Suspicious activity detected'])
                }
            })
        
        return templates
    
    def _design_delivery_methods(self, campaign_type, target):
        """設計交付方法"""
        delivery_methods = []
        
        if campaign_type == 'email':
            delivery_methods.append({
                'method': 'email',
                'sender': f"security@{random.choice(['company.com', 'system.com', 'service.com'])}",
                'subject': f"緊急：{target} 的帳戶安全通知",
                'urgency': random.choice(['High', 'Medium']),
                'personalization': True,
                'tracking_enabled': True
            })
        elif campaign_type == 'website':
            delivery_methods.append({
                'method': 'website',
                'url': f"https://{random.choice(['secure', 'login', 'verify'])}-{target}.com",
                'ssl_certificate': True,
                'branding': random.choice(['Microsoft', 'Google', 'Apple']),
                'redirect_after_capture': True
            })
        
        return delivery_methods
    
    def _calculate_phishing_success_probability(self, target, campaign_type):
        """計算釣魚攻擊成功概率"""
        base_probability = 30
        
        # 基於目標分析調整概率
        target_analysis = self.results.get('target_analysis', {})
        vulnerability_score = target_analysis.get('vulnerability_score', 50)
        
        # 基於漏洞分數調整
        if vulnerability_score > 80:
            base_probability += 30
        elif vulnerability_score > 60:
            base_probability += 15
        else:
            base_probability -= 10
        
        # 基於活動類型調整
        if campaign_type == 'email':
            base_probability += 10
        elif campaign_type == 'website':
            base_probability += 5
        
        # 隨機因素
        base_probability += random.randint(-10, 10)
        
        return max(0, min(100, base_probability))
    
    def _generate_phishing_recommendations(self, success_probability, campaign_type):
        """生成釣魚攻擊建議"""
        recommendations = []
        
        if success_probability > 80:
            recommendations.append("高成功概率：建議立即執行攻擊")
        elif success_probability > 60:
            recommendations.append("中等成功概率：建議優化後再執行")
        else:
            recommendations.append("低成功概率：建議重新設計攻擊策略")
        
        if campaign_type == 'email':
            recommendations.append("使用緊急主題和個人化內容")
            recommendations.append("包含可信的發件人域名")
        elif campaign_type == 'website':
            recommendations.append("使用SSL證書和可信品牌")
            recommendations.append("設計專業的登錄頁面")
        
        return recommendations
    
    def simulate_credential_theft(self, target):
        """模擬憑證竊取"""
        print(f"🔑 開始模擬憑證竊取: {target}")
        
        theft_results = {
            'target': target,
            'timestamp': datetime.now().isoformat(),
            'stolen_credentials': [],
            'password_patterns': [],
            'security_vulnerabilities': [],
            'recommendations': []
        }
        
        try:
            # 模擬竊取的憑證
            stolen_creds = self._simulate_stolen_credentials(target)
            theft_results['stolen_credentials'] = stolen_creds
            
            # 分析密碼模式
            password_patterns = self._analyze_password_patterns(stolen_creds)
            theft_results['password_patterns'] = password_patterns
            
            # 識別安全漏洞
            security_vulnerabilities = self._identify_security_vulnerabilities(target, stolen_creds)
            theft_results['security_vulnerabilities'] = security_vulnerabilities
            
            # 生成建議
            recommendations = self._generate_credential_theft_recommendations(stolen_creds, password_patterns)
            theft_results['recommendations'] = recommendations
            
            self.results['credential_theft'] = theft_results
            print(f"✅ 憑證竊取模擬完成，發現 {len(stolen_creds)} 個憑證")
            
        except Exception as e:
            print(f"❌ 憑證竊取模擬失敗: {e}")
            theft_results['error'] = str(e)
            self.results['credential_theft'] = theft_results
        
        return theft_results
    
    def _simulate_stolen_credentials(self, target):
        """模擬竊取的憑證"""
        credentials = []
        
        # 模擬不同類型的憑證
        credential_types = [
            {'type': 'email', 'username': f"{target}@company.com", 'password': f"{target}123!"},
            {'type': 'system', 'username': target, 'password': 'Admin2024!'},
            {'type': 'database', 'username': 'db_user', 'password': 'SecurePass123'},
            {'type': 'network', 'username': 'network_admin', 'password': 'Network2024!'},
            {'type': 'application', 'username': f"{target}_app", 'password': 'AppSecure456!'}
        ]
        
        for cred_type in credential_types:
            if random.random() > 0.3:  # 70% 機率成功竊取
                credentials.append({
                    'type': cred_type['type'],
                    'username': cred_type['username'],
                    'password': cred_type['password'],
                    'hash': hashlib.md5(cred_type['password'].encode()).hexdigest(),
                    'stolen_date': datetime.now().isoformat(),
                    'source': random.choice(['phishing', 'keylogger', 'database_dump', 'social_engineering'])
                })
        
        return credentials
    
    def _analyze_password_patterns(self, stolen_credentials):
        """分析密碼模式"""
        patterns = {
            'common_patterns': [],
            'weak_passwords': [],
            'password_reuse': [],
            'complexity_score': 0
        }
        
        for cred in stolen_credentials:
            password = cred['password']
            
            # 檢查常見模式
            if password.lower() in ['password', '123456', 'admin', 'qwerty']:
                patterns['common_patterns'].append(password)
            
            # 檢查弱密碼
            if len(password) < 8:
                patterns['weak_passwords'].append(password)
            
            # 檢查複雜度
            complexity = 0
            if any(c.isupper() for c in password):
                complexity += 1
            if any(c.islower() for c in password):
                complexity += 1
            if any(c.isdigit() for c in password):
                complexity += 1
            if any(c in '!@#$%^&*()' for c in password):
                complexity += 1
            
            patterns['complexity_score'] += complexity
        
        patterns['complexity_score'] = patterns['complexity_score'] / len(stolen_credentials) if stolen_credentials else 0
        
        return patterns
    
    def _identify_security_vulnerabilities(self, target, stolen_credentials):
        """識別安全漏洞"""
        vulnerabilities = []
        
        for cred in stolen_credentials:
            password = cred['password']
            
            # 檢查密碼強度
            if len(password) < 8:
                vulnerabilities.append({
                    'type': 'weak_password',
                    'description': f"密碼長度不足: {password}",
                    'severity': 'High'
                })
            
            # 檢查常見密碼
            if password.lower() in ['password', '123456', 'admin']:
                vulnerabilities.append({
                    'type': 'common_password',
                    'description': f"使用常見密碼: {password}",
                    'severity': 'High'
                })
            
            # 檢查密碼複雜度
            if not any(c.isupper() for c in password) or not any(c.islower() for c in password):
                vulnerabilities.append({
                    'type': 'poor_complexity',
                    'description': f"密碼複雜度不足: {password}",
                    'severity': 'Medium'
                })
        
        return vulnerabilities
    
    def _generate_credential_theft_recommendations(self, stolen_credentials, password_patterns):
        """生成憑證竊取建議"""
        recommendations = []
        
        if len(stolen_credentials) > 3:
            recommendations.append("發現多個憑證：建議進行橫向移動攻擊")
        
        if password_patterns['complexity_score'] < 3:
            recommendations.append("密碼複雜度低：容易進行暴力破解")
        
        if password_patterns['weak_passwords']:
            recommendations.append("發現弱密碼：建議進行密碼破解攻擊")
        
        recommendations.append("建議使用竊取的憑證進行後續攻擊")
        
        return recommendations
    
    def run_social_engineering_attacks(self, target):
        """執行社交工程攻擊"""
        print(f"🎭 開始執行社交工程攻擊: {target}")
        
        self.target = target
        
        # 初始化
        if not self.initialize_social_engineering():
            return None
        
        # 分析目標
        target_analysis = self.analyze_target_social_profile(target)
        
        # 創建釣魚活動
        phishing_campaign = self.create_phishing_campaign(target, 'email')
        
        # 模擬憑證竊取
        credential_theft = self.simulate_credential_theft(target)
        
        # 生成綜合報告
        comprehensive_report = self._generate_comprehensive_social_engineering_report()
        
        # 保存結果
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"social_engineering_attack_report_{timestamp}.json"
        
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 社交工程攻擊完成，報告已保存至: {report_file}")
        
        return self.results
    
    def _generate_comprehensive_social_engineering_report(self):
        """生成綜合社交工程報告"""
        report = {
            'summary': {
                'target': self.target,
                'timestamp': datetime.now().isoformat(),
                'total_attacks': 3,
                'success_rate': 0,
                'risk_level': 'Medium'
            },
            'detailed_results': self.results,
            'recommendations': []
        }
        
        # 計算成功率
        phishing_success = self.results.get('phishing_attacks', {}).get('success_probability', 0)
        credential_count = len(self.results.get('credential_theft', {}).get('stolen_credentials', []))
        
        if phishing_success > 70 and credential_count > 2:
            report['summary']['risk_level'] = 'High'
            report['summary']['success_rate'] = 85
        elif phishing_success > 50 and credential_count > 1:
            report['summary']['risk_level'] = 'Medium'
            report['summary']['success_rate'] = 65
        else:
            report['summary']['risk_level'] = 'Low'
            report['summary']['success_rate'] = 35
        
        # 生成建議
        recommendations = []
        if report['summary']['risk_level'] == 'High':
            recommendations.append("目標極易受到社交工程攻擊，建議立即加強安全培訓")
        elif report['summary']['risk_level'] == 'Medium':
            recommendations.append("目標存在中等風險，建議定期安全意識培訓")
        else:
            recommendations.append("目標安全意識較好，但仍需持續改進")
        
        recommendations.append("建議實施多因素認證")
        recommendations.append("建議定期更換密碼")
        recommendations.append("建議進行社交工程安全測試")
        
        report['recommendations'] = recommendations
        
        return report

def main():
    """主函數"""
    print("🎭 社交工程攻擊模組")
    print("=" * 50)
    
    # 獲取目標
    target = input("請輸入目標 (用戶名/郵箱): ").strip()
    if not target:
        print("❌ 請提供有效的目標")
        return
    
    # 創建攻擊實例
    se_attacks = SocialEngineeringAttacks()
    
    # 執行攻擊
    results = se_attacks.run_social_engineering_attacks(target)
    
    if results:
        print("\n📊 攻擊結果摘要:")
        print(f"目標: {target}")
        print(f"漏洞分數: {results.get('target_analysis', {}).get('vulnerability_score', 0)}/100")
        print(f"釣魚成功概率: {results.get('phishing_attacks', {}).get('success_probability', 0)}%")
        print(f"竊取憑證數量: {len(results.get('credential_theft', {}).get('stolen_credentials', []))}")
        
        print("\n✅ 社交工程攻擊模擬完成！")

if __name__ == "__main__":
    main() 