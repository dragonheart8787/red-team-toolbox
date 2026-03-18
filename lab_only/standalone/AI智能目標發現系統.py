#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI智能目標發現系統 - 自動發現攻擊目標並設定攻擊策略
"""

import sys
import os
import socket
import time
import json
import random
import re
import threading
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

class AITargetDiscoverySystem:
    def __init__(self):
        self.discovered_targets = []
        self.attack_strategies = []
        self.current_session = {
            'session_id': self.generate_session_id(),
            'start_time': datetime.now(),
            'discovery_mode': 'intelligent',
            'target_count': 0
        }
        
        # 目標數據庫
        self.target_database = {
            'enterprise': {
                'keywords': ['企業', '公司', '集團', '組織', '商業', 'corp', 'inc', 'ltd'],
                'subdomains': ['www', 'mail', 'ftp', 'admin', 'portal', 'vpn', 'internal', 'corp'],
                'attack_methods': ['內網滲透', '員工釣魚', '供應鏈攻擊', '社會工程學']
            },
            'government': {
                'keywords': ['政府', '機構', '部門', '機關', '公務', 'gov', 'org', 'official'],
                'subdomains': ['www', 'gov', 'admin', 'portal', 'service', 'public', 'internal'],
                'attack_methods': ['APT攻擊', '零日漏洞利用', '內部威脅', '數據竊取']
            },
            'financial': {
                'keywords': ['銀行', '金融', '支付', '證券', '保險', 'bank', 'finance', 'pay'],
                'subdomains': ['www', 'online', 'secure', 'banking', 'pay', 'api', 'mobile'],
                'attack_methods': ['ATM攻擊', 'SWIFT攻擊', '信用卡盜刷', '銀行系統滲透']
            },
            'healthcare': {
                'keywords': ['醫院', '醫療', '健康', '診所', '藥房', 'hospital', 'medical', 'health'],
                'subdomains': ['www', 'patient', 'doctor', 'hospital', 'clinic', 'medical'],
                'attack_methods': ['醫療設備攻擊', '患者數據竊取', '勒索軟件', '系統破壞']
            },
            'education': {
                'keywords': ['學校', '大學', '教育', '學院', '研究', 'edu', 'school', 'university'],
                'subdomains': ['www', 'student', 'teacher', 'library', 'research', 'edu'],
                'attack_methods': ['學生信息竊取', '研究數據盜取', '網絡釣魚', 'DDoS攻擊']
            }
        }
        
    def generate_session_id(self):
        """生成會話ID"""
        timestamp = int(time.time())
        random_num = random.randint(1000, 9999)
        return f"AI_DISCOVERY_{timestamp}_{random_num}"
        
    def display_banner(self):
        """顯示AI智能目標發現系統橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║         🔍 AI智能目標發現系統 v2.0 🔍                        ║
║                                                              ║
║  █████  ██ ██ ██ ███████ ██ ██ ██ ███████ ███████ ████████ ║
║  ██   ██ ██ ██ ██ ██      ██ ██ ██ ██      ██      ██      ║
║  █████  ████████ ███████  ███████ ███████  ███████ ████████ ║
║  ██   ██ ██ ██ ██ ██      ██ ██ ██ ██      ██      ██      ║
║  ██   ██ ██ ██ ██ ███████ ██ ██ ██ ███████ ███████ ██      ║
║                                                              ║
║  🧠 AI驅動 • 自動目標發現 • 智能攻擊策略 • 無限制範圍        ║
║  ⚠️  僅供授權滲透測試使用！                                ║
╚══════════════════════════════════════════════════════════════╝
        """
        print(banner)
        print(f"🔐 會話ID: {self.current_session['session_id']}")
        print(f"⏰ 開始時間: {self.current_session['start_time'].strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🔍 發現模式: {self.current_session['discovery_mode']}")
        
    def ai_analyze_requirements(self, user_description):
        """AI分析用戶需求"""
        print(f"\n🧠 AI正在分析您的需求...")
        print(f"📝 用戶描述: {user_description}")
        
        # AI分析結果
        analysis_result = self.perform_ai_analysis(user_description)
        
        print(f"\n✅ AI分析完成！")
        print(f"🎯 識別目標類型: {analysis_result['target_type']}")
        print(f"🔍 建議發現方法: {', '.join(analysis_result['discovery_methods'])}")
        print(f"🌐 目標範圍: {analysis_result['target_scope']}")
        print(f"⚠️  威脅等級: {analysis_result['threat_level']}")
        
        return analysis_result
        
    def perform_ai_analysis(self, description):
        """執行AI分析"""
        description_lower = description.lower()
        
        # 目標類型識別
        target_type = self.identify_target_type(description)
        
        # 發現方法推薦
        discovery_methods = self.recommend_discovery_methods(description, target_type)
        
        # 目標範圍分析
        target_scope = self.analyze_target_scope(description)
        
        # 威脅等級評估
        threat_level = self.assess_threat_level(description, target_type)
        
        return {
            'target_type': target_type,
            'discovery_methods': discovery_methods,
            'target_scope': target_scope,
            'threat_level': threat_level,
            'description': description
        }
        
    def identify_target_type(self, description):
        """識別目標類型"""
        description_lower = description.lower()
        
        # 檢查各種目標類型
        for target_type, data in self.target_database.items():
            if any(keyword in description_lower for keyword in data['keywords']):
                return target_type
                
        # 基於描述內容的額外識別
        if any(word in description_lower for word in ['電商', '購物', '零售', '商店', '市場']):
            return "ecommerce"
        elif any(word in description_lower for word in ['社交', '媒體', '娛樂', '遊戲', '視頻']):
            return "social_media"
        elif any(word in description_lower for word in ['基礎設施', '能源', '交通', '通信', '水電']):
            return "critical_infrastructure"
        elif any(word in description_lower for word in ['雲', '雲端', '雲服務', '容器', '微服務']):
            return "cloud_services"
        elif any(word in description_lower for word in ['移動', 'app', '手機', '平板', '應用']):
            return "mobile_apps"
        else:
            return "generic_target"
            
    def recommend_discovery_methods(self, description, target_type):
        """推薦發現方法"""
        methods = []
        description_lower = description.lower()
        
        # 基於目標類型的推薦
        if target_type in self.target_database:
            methods.extend(self.target_database[target_type]['attack_methods'])
            
        # 基於描述的動態推薦
        if 'vpn' in description_lower or '遠程' in description_lower:
            methods.extend(['VPN端點發現', '遠程服務掃描', '憑證收集'])
        if '數據庫' in description_lower or '數據' in description_lower:
            methods.extend(['數據庫發現', '備份文件搜索', '數據泄露檢測'])
        if 'web' in description_lower or '網站' in description_lower:
            methods.extend(['Web應用發現', '子域名枚舉', '目錄遍歷'])
        if '移動' in description_lower or 'app' in description_lower:
            methods.extend(['移動應用分析', 'API端點發現', '設備識別'])
        if '雲' in description_lower or '雲端' in description_lower:
            methods.extend(['雲服務發現', '容器掃描', '配置錯誤檢測'])
            
        # 通用發現方法
        methods.extend(['OSINT情報收集', '網絡掃描', '端口掃描', '服務識別'])
        
        return list(set(methods))  # 去重
        
    def analyze_target_scope(self, description):
        """分析目標範圍"""
        description_lower = description.lower()
        
        if any(word in description_lower for word in ['全球', '國際', '跨國', '世界']):
            return "全球範圍"
        elif any(word in description_lower for word in ['全國', '國家', '國內', '本土']):
            return "全國範圍"
        elif any(word in description_lower for word in ['地區', '區域', '城市', '本地']):
            return "地區範圍"
        elif any(word in description_lower for word in ['特定', '單一', '目標', '專注']):
            return "特定目標"
        else:
            return "靈活範圍"
            
    def assess_threat_level(self, description, target_type):
        """評估威脅等級"""
        threat_score = 0
        
        # 基於目標類型
        if target_type == "critical_infrastructure":
            threat_score += 10
        elif target_type == "financial":
            threat_score += 9
        elif target_type == "government":
            threat_score += 8
        elif target_type == "healthcare":
            threat_score += 7
        elif target_type == "enterprise":
            threat_score += 6
            
        # 基於描述內容
        description_lower = description.lower()
        if any(word in description_lower for word in ['破壞', '摧毀', '癱瘓', '停止']):
            threat_score += 5
        if any(word in description_lower for word in ['竊取', '盜取', '泄露', '暴露']):
            threat_score += 4
        if any(word in description_lower for word in ['控制', '劫持', '接管', '操縱']):
            threat_score += 3
            
        # 威脅等級分類
        if threat_score >= 15:
            return "極高威脅"
        elif threat_score >= 12:
            return "高威脅"
        elif threat_score >= 9:
            return "中等威脅"
        elif threat_score >= 6:
            return "低威脅"
        else:
            return "極低威脅"
            
    def start_intelligent_discovery(self, analysis_result):
        """開始智能目標發現"""
        print(f"\n🔍 開始AI智能目標發現...")
        print(f"🎯 目標類型: {analysis_result['target_type']}")
        print(f"🌐 目標範圍: {analysis_result['target_scope']}")
        
        # 根據分析結果選擇發現策略
        discovery_strategy = self.select_discovery_strategy(analysis_result)
        
        # 執行目標發現
        discovered_targets = self.execute_discovery_strategy(discovery_strategy, analysis_result)
        
        # 分析發現的目標
        self.analyze_discovered_targets(discovered_targets)
        
        # 生成攻擊策略
        attack_strategies = self.generate_attack_strategies(discovered_targets, analysis_result)
        
        # 顯示結果
        self.display_discovery_results(discovered_targets, attack_strategies)
        
        return discovered_targets, attack_strategies
        
    def select_discovery_strategy(self, analysis_result):
        """選擇發現策略"""
        target_type = analysis_result['target_type']
        
        if target_type in self.target_database:
            return {
                'type': 'targeted',
                'methods': self.target_database[target_type]['subdomains'],
                'focus': target_type
            }
        else:
            return {
                'type': 'comprehensive',
                'methods': ['generic', 'osint', 'network', 'web'],
                'focus': 'general'
            }
            
    def execute_discovery_strategy(self, strategy, analysis_result):
        """執行發現策略"""
        discovered_targets = []
        
        if strategy['type'] == 'targeted':
            discovered_targets = self.targeted_discovery(strategy, analysis_result)
        else:
            discovered_targets = self.comprehensive_discovery(strategy, analysis_result)
            
        return discovered_targets
        
    def targeted_discovery(self, strategy, analysis_result):
        """針對性目標發現"""
        print(f"\n🎯 執行針對性目標發現...")
        targets = []
        
        # 模擬發現過程
        for method in strategy['methods']:
            print(f"🔍 使用方法: {method}")
            
            # 模擬發現目標
            target = self.simulate_target_discovery(method, strategy['focus'])
            if target:
                targets.append(target)
                print(f"✅ 發現目標: {target['name']} ({target['type']})")
                
        return targets
        
    def comprehensive_discovery(self, strategy, analysis_result):
        """綜合性目標發現"""
        print(f"\n🌐 執行綜合性目標發現...")
        targets = []
        
        # 模擬多種發現方法
        discovery_methods = [
            'OSINT情報收集',
            '網絡掃描',
            '社交媒體分析',
            '公開數據挖掘',
            '技術架構分析'
        ]
        
        for method in discovery_methods:
            print(f"🔍 使用方法: {method}")
            
            # 模擬發現目標
            target = self.simulate_target_discovery(method, 'general')
            if target:
                targets.append(target)
                print(f"✅ 發現目標: {target['name']} ({target['type']})")
                
        return targets
        
    def simulate_target_discovery(self, method, focus):
        """模擬目標發現"""
        # 根據方法和焦點生成模擬目標
        target_types = {
            'www': 'Web服務器',
            'mail': '郵件服務器',
            'vpn': 'VPN服務器',
            'admin': '管理後台',
            'api': 'API服務器',
            'mobile': '移動應用服務器',
            'cloud': '雲服務器',
            'database': '數據庫服務器'
        }
        
        # 隨機選擇目標類型
        target_type = random.choice(list(target_types.keys()))
        
        # 生成模擬IP
        ip = f"192.168.{random.randint(1, 255)}.{random.randint(1, 255)}"
        
        # 生成模擬端口
        ports = [80, 443, 22, 21, 25, 110, 143, 993, 995]
        port = random.choice(ports)
        
        return {
            'name': f"{target_type}.example.com",
            'type': target_types[target_type],
            'ip': ip,
            'port': port,
            'method': method,
            'focus': focus,
            'discovery_time': datetime.now().isoformat()
        }
        
    def analyze_discovered_targets(self, targets):
        """分析發現的目標"""
        print(f"\n📊 分析發現的目標...")
        
        # 按類型分類
        target_categories = {}
        for target in targets:
            target_type = target['type']
            if target_type not in target_categories:
                target_categories[target_type] = []
            target_categories[target_type].append(target)
            
        # 顯示分類結果
        for category, category_targets in target_categories.items():
            print(f"📋 {category}: {len(category_targets)}個目標")
            
        # 更新會話信息
        self.current_session['target_count'] = len(targets)
        
    def generate_attack_strategies(self, targets, analysis_result):
        """生成攻擊策略"""
        print(f"\n⚔️  生成攻擊策略...")
        strategies = []
        
        for target in targets:
            strategy = self.create_attack_strategy(target, analysis_result)
            strategies.append(strategy)
            
        return strategies
        
    def create_attack_strategy(self, target, analysis_result):
        """創建單個攻擊策略"""
        # 根據目標類型和威脅等級生成策略
        threat_level = analysis_result['threat_level']
        target_type = target['type']
        
        # 基礎攻擊方法
        base_methods = ['端口掃描', '服務識別', '漏洞掃描']
        
        # 根據目標類型添加特定方法
        if 'Web' in target_type:
            base_methods.extend(['Web應用掃描', 'SQL注入測試', 'XSS測試'])
        elif '郵件' in target_type:
            base_methods.extend(['郵件服務掃描', '用戶枚舉', '暴力破解'])
        elif 'VPN' in target_type:
            base_methods.extend(['VPN協議分析', '憑證測試', '隧道掃描'])
        elif '數據庫' in target_type:
            base_methods.extend(['數據庫掃描', '認證測試', '權限提升'])
            
        # 根據威脅等級調整策略
        if threat_level in ['極高威脅', '高威脅']:
            base_methods.extend(['零日漏洞利用', 'APT攻擊', '持久化'])
        elif threat_level == '中等威脅':
            base_methods.extend(['漏洞利用', '權限提升', '橫向移動'])
        else:
            base_methods.extend(['基礎掃描', '配置審計', '安全評估'])
            
        return {
            'target': target,
            'methods': base_methods,
            'priority': self.calculate_priority(threat_level, target_type),
            'estimated_time': self.estimate_attack_time(base_methods),
            'success_rate': self.estimate_success_rate(threat_level, target_type)
        }
        
    def calculate_priority(self, threat_level, target_type):
        """計算攻擊優先級"""
        priority_scores = {
            '極高威脅': 10,
            '高威脅': 8,
            '中等威脅': 6,
            '低威脅': 4,
            '極低威脅': 2
        }
        
        target_scores = {
            'Web服務器': 8,
            '郵件服務器': 7,
            'VPN服務器': 9,
            '管理後台': 9,
            'API服務器': 7,
            '數據庫服務器': 9
        }
        
        threat_score = priority_scores.get(threat_level, 5)
        target_score = target_scores.get(target_type, 5)
        
        total_score = threat_score + target_score
        
        if total_score >= 18:
            return "極高"
        elif total_score >= 15:
            return "高"
        elif total_score >= 12:
            return "中"
        else:
            return "低"
            
    def estimate_attack_time(self, methods):
        """估算攻擊時間"""
        method_times = {
            '端口掃描': 0.5,
            '服務識別': 0.5,
            '漏洞掃描': 2,
            'Web應用掃描': 3,
            'SQL注入測試': 1,
            'XSS測試': 1,
            '零日漏洞利用': 8,
            'APT攻擊': 12,
            '持久化': 4
        }
        
        total_time = sum(method_times.get(method, 1) for method in methods)
        return f"{total_time:.1f}小時"
        
    def estimate_success_rate(self, threat_level, target_type):
        """估算成功率"""
        # 基於威脅等級和目標類型的成功率估算
        base_rates = {
            '極高威脅': 0.3,
            '高威脅': 0.5,
            '中等威脅': 0.7,
            '低威脅': 0.8,
            '極低威脅': 0.9
        }
        
        target_modifiers = {
            'Web服務器': 1.1,
            '郵件服務器': 1.0,
            'VPN服務器': 0.9,
            '管理後台': 0.8,
            'API服務器': 1.0,
            '數據庫服務器': 0.7
        }
        
        base_rate = base_rates.get(threat_level, 0.6)
        modifier = target_modifiers.get(target_type, 1.0)
        
        success_rate = base_rate * modifier
        return f"{success_rate * 100:.1f}%"
        
    def display_discovery_results(self, targets, strategies):
        """顯示發現結果"""
        print(f"\n🎯 AI智能目標發現完成！")
        print("=" * 80)
        
        # 目標統計
        print(f"📊 發現統計:")
        print(f"  • 總目標數: {len(targets)}")
        print(f"  • 攻擊策略: {len(strategies)}")
        print(f"  • 會話ID: {self.current_session['session_id']}")
        print(f"  • 發現時間: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # 目標詳情
        print(f"\n📋 發現的目標:")
        for i, target in enumerate(targets, 1):
            print(f"  {i}. {target['name']} ({target['type']})")
            print(f"     IP: {target['ip']}:{target['port']}")
            print(f"     發現方法: {target['method']}")
            
        # 攻擊策略
        print(f"\n⚔️  攻擊策略:")
        for i, strategy in enumerate(strategies, 1):
            target = strategy['target']
            print(f"  {i}. 目標: {target['name']}")
            print(f"     優先級: {strategy['priority']}")
            print(f"     預計時間: {strategy['estimated_time']}")
            print(f"     成功率: {strategy['success_rate']}")
            print(f"     攻擊方法: {', '.join(strategy['methods'][:3])}...")
            
    def save_discovery_results(self, targets, strategies):
        """保存發現結果"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"ai_discovery_results_{timestamp}.json"
        
        results = {
            'session_info': self.current_session,
            'discovery_time': datetime.now().isoformat(),
            'targets': targets,
            'strategies': strategies
        }
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(results, f, ensure_ascii=False, indent=2, default=str)
            print(f"\n💾 發現結果已保存到: {filename}")
        except Exception as e:
            print(f"❌ 保存失敗: {e}")
            
    def start_ai_discovery(self):
        """開始AI發現"""
        print(f"\n🤖 歡迎使用AI智能目標發現系統！")
        print(f"💡 請描述您的目標和需求，AI將自動發現目標並制定攻擊策略")
        
        # 獲取用戶需求
        user_description = input("\n📝 請描述您的目標和需求: ").strip()
        if not user_description:
            print("❌ 描述不能為空")
            return
            
        # AI分析需求
        analysis_result = self.ai_analyze_requirements(user_description)
        
        # 開始智能發現
        targets, strategies = self.start_intelligent_discovery(analysis_result)
        
        # 詢問是否保存結果
        if input("\n❓ 是否保存發現結果？(y/n): ").lower() == 'y':
            self.save_discovery_results(targets, strategies)
            
    def main_menu(self):
        """主選單"""
        while True:
            try:
                print(f"\n🤖 AI智能目標發現系統主選單")
                print("=" * 50)
                print("1. 🔍 開始AI目標發現")
                print("2. 📊 查看會話信息")
                print("3. 💾 保存結果")
                print("4. 🔄 重置會話")
                print("5. ❌ 退出系統")
                
                choice = input("\n請選擇 (1-5): ").strip()
                
                if choice == "1":
                    self.start_ai_discovery()
                elif choice == "2":
                    self.display_session_info()
                elif choice == "3":
                    print("💡 請先執行目標發現以獲得結果")
                elif choice == "4":
                    self.reset_session()
                elif choice == "5":
                    print("👋 感謝使用AI智能目標發現系統！")
                    break
                else:
                    print("❌ 無效選擇，請重新輸入")
                    
            except KeyboardInterrupt:
                print("\n⏹️  操作被用戶中斷")
                break
            except Exception as e:
                print(f"❌ 發生錯誤: {e}")
                
    def display_session_info(self):
        """顯示會話信息"""
        print(f"\n📊 當前會話信息")
        print("=" * 50)
        print(f"🔐 會話ID: {self.current_session['session_id']}")
        print(f"⏰ 開始時間: {self.current_session['start_time'].strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🔍 發現模式: {self.current_session['discovery_mode']}")
        print(f"🎯 目標數量: {self.current_session['target_count']}")
        
        # 計算運行時間
        runtime = datetime.now() - self.current_session['start_time']
        print(f"⏱️  運行時間: {runtime}")
        
    def reset_session(self):
        """重置會話"""
        print("🔄 正在重置會話...")
        
        # 生成新的會話ID
        self.current_session = {
            'session_id': self.generate_session_id(),
            'start_time': datetime.now(),
            'discovery_mode': 'intelligent',
            'target_count': 0
        }
        
        # 清空結果
        self.discovered_targets = []
        self.attack_strategies = []
        
        print("✅ 會話已重置")
        print(f"🔐 新會話ID: {self.current_session['session_id']}")

def main():
    """主函數"""
    try:
        system = AITargetDiscoverySystem()
        system.display_banner()
        system.main_menu()
    except KeyboardInterrupt:
        print("\n⏹️  系統已中斷")
    except Exception as e:
        print(f"❌ 系統錯誤: {e}")

if __name__ == "__main__":
    main()
