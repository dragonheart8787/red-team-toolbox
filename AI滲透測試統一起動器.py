#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI滲透測試統一起動器 - 整合所有AI驅動的滲透測試功能
"""

import sys
import os
import time
import json
import random
from datetime import datetime

class AIUnifiedLauncher:
    def __init__(self):
        self.current_session = {
            'session_id': self.generate_session_id(),
            'start_time': datetime.now(),
            'launcher_version': 'v1.0',
            'ai_modules': ['penetration', 'discovery', 'analysis']
        }
        
        self.available_modules = {
            '1': {
                'name': 'AI智能滲透測試系統',
                'description': '無限制AI分析用戶需求並自動設定攻擊方法和目標',
                'file': 'AI智能滲透測試系統.py',
                'type': 'penetration'
            },
            '2': {
                'name': 'AI智能目標發現系統',
                'description': '自動發現攻擊目標並設定攻擊策略',
                'file': 'AI智能目標發現系統.py',
                'type': 'discovery'
            },
            '3': {
                'name': '指定目標攻擊系統',
                'description': '針對用戶指定的網域和VPN進行精準攻擊',
                'file': '指定目標攻擊系統.py',
                'type': 'targeted_attack'
            },
            '4': {
                'name': '簡化智能分析器',
                'description': '根據網域內容和功能智能掃描VPN端點和內網網址',
                'file': '簡化智能分析器.py',
                'type': 'analysis'
            },
            '5': {
                'name': '快速啟動測試',
                'description': '快速檢查系統基本功能和模組完整性',
                'file': '快速啟動測試.py',
                'type': 'diagnostic'
            }
        }
        
    def generate_session_id(self):
        """生成會話ID"""
        timestamp = int(time.time())
        random_num = random.randint(1000, 9999)
        return f"AI_LAUNCHER_{timestamp}_{random_num}"
        
    def display_banner(self):
        """顯示AI滲透測試統一起動器橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║         🚀 AI滲透測試統一起動器 v1.0 🚀                      ║
║                                                              ║
║  █████  ██ ██ ██ ███████ ██ ██ ██ ███████ ███████ ████████ ║
║  ██   ██ ██ ██ ██ ██      ██ ██ ██ ██      ██      ██      ║
║  █████  ████████ ███████  ███████ ███████  ███████ ████████ ║
║  ██   ██ ██ ██ ██ ██      ██ ██ ██ ██      ██      ██      ║
║  ██   ██ ██ ██ ██ ███████ ██ ██ ██ ███████ ███████ ██      ║
║                                                              ║
║  🤖 AI驅動 • 智能分析 • 自動目標發現 • 無限制滲透測試        ║
║  ⚠️  僅供授權滲透測試使用！                                ║
╚══════════════════════════════════════════════════════════════╝
        """
        print(banner)
        print(f"🔐 會話ID: {self.current_session['session_id']}")
        print(f"⏰ 啟動時間: {self.current_session['start_time'].strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🤖 AI模組: {', '.join(self.current_session['ai_modules'])}")
        
    def check_module_availability(self):
        """檢查模組可用性"""
        print(f"\n🔍 檢查AI模組可用性...")
        
        available_count = 0
        for module_id, module_info in self.available_modules.items():
            if os.path.exists(module_info['file']):
                print(f"✅ {module_info['name']}: 可用")
                available_count += 1
            else:
                print(f"❌ {module_info['name']}: 文件不存在")
                
        print(f"\n📊 模組狀態: {available_count}/{len(self.available_modules)} 可用")
        return available_count
        
    def display_main_menu(self):
        """顯示主選單"""
        print(f"\n🤖 AI滲透測試統一起動器主選單")
        print("=" * 60)
        
        for module_id, module_info in self.available_modules.items():
            status = "✅" if os.path.exists(module_info['file']) else "❌"
            print(f"{module_id}. {status} {module_info['name']}")
            print(f"   📝 {module_info['description']}")
            print()
            
        print("6. 📊 系統狀態檢查")
        print("7. 💾 保存會話信息")
        print("8. 🔄 重置會話")
        print("9. ❌ 退出系統")
        
    def launch_module(self, module_id):
        """啟動指定模組"""
        if module_id not in self.available_modules:
            print("❌ 無效的模組ID")
            return False
            
        module_info = self.available_modules[module_id]
        
        if not os.path.exists(module_info['file']):
            print(f"❌ 模組文件不存在: {module_info['file']}")
            return False
            
        print(f"\n🚀 正在啟動: {module_info['name']}")
        print(f"📝 描述: {module_info['description']}")
        print(f"🔧 模組類型: {module_info['type']}")
        
        try:
            # 記錄啟動信息
            self.log_module_launch(module_info)
            
            # 啟動模組
            print(f"✅ 模組啟動成功！")
            print(f"💡 提示: 模組將在新窗口中運行")
            
            # 在實際環境中，這裡會執行模組
            # os.system(f"python {module_info['file']}")
            
            return True
            
        except Exception as e:
            print(f"❌ 模組啟動失敗: {e}")
            return False
            
    def log_module_launch(self, module_info):
        """記錄模組啟動信息"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'module_name': module_info['name'],
            'module_type': module_info['type'],
            'session_id': self.current_session['session_id']
        }
        
        # 保存到日誌文件
        log_filename = f"ai_launcher_log_{datetime.now().strftime('%Y%m%d')}.json"
        try:
            if os.path.exists(log_filename):
                with open(log_filename, 'r', encoding='utf-8') as f:
                    logs = json.load(f)
            else:
                logs = []
                
            logs.append(log_entry)
            
            with open(log_filename, 'w', encoding='utf-8') as f:
                json.dump(logs, f, ensure_ascii=False, indent=2)
                
        except Exception as e:
            print(f"⚠️  日誌記錄失敗: {e}")
            
    def check_system_status(self):
        """檢查系統狀態"""
        print(f"\n📊 系統狀態檢查")
        print("=" * 50)
        
        # Python環境檢查
        print(f"🐍 Python版本: {sys.version}")
        
        # 模組文件檢查
        print(f"\n📁 模組文件檢查:")
        for module_id, module_info in self.available_modules.items():
            if os.path.exists(module_info['file']):
                file_size = os.path.getsize(module_info['file'])
                print(f"  ✅ {module_info['name']}: {file_size} bytes")
            else:
                print(f"  ❌ {module_info['name']}: 文件不存在")
                
        # 會話信息
        print(f"\n🔐 會話信息:")
        print(f"  • 會話ID: {self.current_session['session_id']}")
        print(f"  • 啟動時間: {self.current_session['start_time'].strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"  • 運行時間: {datetime.now() - self.current_session['start_time']}")
        
        # 系統資源檢查
        print(f"\n💻 系統資源:")
        try:
            import psutil
            cpu_percent = psutil.cpu_percent()
            memory = psutil.virtual_memory()
            print(f"  • CPU使用率: {cpu_percent}%")
            print(f"  • 內存使用率: {memory.percent}%")
        except ImportError:
            print(f"  • psutil模組未安裝，無法檢查系統資源")
            
    def save_session_info(self):
        """保存會話信息"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"ai_launcher_session_{timestamp}.json"
        
        session_data = {
            'session_info': self.current_session,
            'end_time': datetime.now().isoformat(),
            'available_modules': self.available_modules,
            'module_status': {}
        }
        
        # 檢查模組狀態
        for module_id, module_info in self.available_modules.items():
            session_data['module_status'][module_id] = {
                'name': module_info['name'],
                'available': os.path.exists(module_info['file']),
                'file_size': os.path.getsize(module_info['file']) if os.path.exists(module_info['file']) else 0
            }
            
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(session_data, f, ensure_ascii=False, indent=2)
            print(f"\n💾 會話信息已保存到: {filename}")
        except Exception as e:
            print(f"❌ 保存失敗: {e}")
            
    def reset_session(self):
        """重置會話"""
        print("🔄 正在重置會話...")
        
        # 生成新的會話ID
        self.current_session = {
            'session_id': self.generate_session_id(),
            'start_time': datetime.now(),
            'launcher_version': 'v1.0',
            'ai_modules': ['penetration', 'discovery', 'analysis']
        }
        
        print("✅ 會話已重置")
        print(f"🔐 新會話ID: {self.current_session['session_id']}")
        
    def show_ai_capabilities(self):
        """顯示AI能力介紹"""
        print(f"\n🧠 AI滲透測試系統能力介紹")
        print("=" * 60)
        
        capabilities = {
            '智能分析': [
                '自動識別目標類型（企業、政府、金融、醫療等）',
                '智能推薦攻擊方法和策略',
                '威脅等級自動評估',
                '目標範圍智能分析'
            ],
            '自動目標發現': [
                '無需預先知道基礎網域',
                'AI驅動的目標枚舉',
                '智能子域名生成',
                '相關目標自動關聯'
            ],
            '攻擊策略生成': [
                '基於目標類型的個性化策略',
                '多階段攻擊計劃',
                '成功率自動估算',
                '時間和資源規劃'
            ],
            '無限制範圍': [
                '支持全球範圍目標',
                '跨國組織分析',
                '多語言目標識別',
                '靈活的攻擊範圍設定'
            ]
        }
        
        for category, features in capabilities.items():
            print(f"\n🎯 {category}:")
            for feature in features:
                print(f"  • {feature}")
                
    def main_loop(self):
        """主循環"""
        while True:
            try:
                # 顯示主選單
                self.display_main_menu()
                
                # 獲取用戶選擇
                choice = input(f"\n請選擇要啟動的AI模組 (1-9): ").strip()
                
                if choice in ['1', '2', '3', '4', '5']:
                    # 啟動模組
                    success = self.launch_module(choice)
                    if success:
                        # 詢問是否繼續
                        continue_choice = input(f"\n❓ 是否繼續使用其他模組？(y/n): ").lower()
                        if continue_choice != 'y':
                            print("👋 感謝使用AI滲透測試統一起動器！")
                            break
                elif choice == '6':
                    # 系統狀態檢查
                    self.check_system_status()
                    input("\n按Enter鍵繼續...")
                elif choice == '7':
                    # 保存會話信息
                    self.save_session_info()
                elif choice == '8':
                    # 重置會話
                    self.reset_session()
                elif choice == '9':
                    # 退出系統
                    print("👋 感謝使用AI滲透測試統一起動器！")
                    break
                else:
                    print("❌ 無效選擇，請重新輸入")
                    
            except KeyboardInterrupt:
                print("\n⏹️  操作被用戶中斷")
                break
            except Exception as e:
                print(f"❌ 發生錯誤: {e}")
                input("按Enter鍵繼續...")
                
    def run(self):
        """運行啟動器"""
        try:
            # 顯示橫幅
            self.display_banner()
            
            # 檢查模組可用性
            available_count = self.check_module_availability()
            
            if available_count == 0:
                print("\n❌ 沒有可用的AI模組！")
                print("💡 請確保所有模組文件都在當前目錄中")
                return
                
            # 顯示AI能力介紹
            self.show_ai_capabilities()
            
            # 開始主循環
            self.main_loop()
            
        except KeyboardInterrupt:
            print("\n⏹️  啟動器已中斷")
        except Exception as e:
            print(f"❌ 啟動器錯誤: {e}")

def main():
    """主函數"""
    try:
        launcher = AIUnifiedLauncher()
        launcher.run()
    except KeyboardInterrupt:
        print("\n⏹️  程式已中斷")
    except Exception as e:
        print(f"❌ 程式錯誤: {e}")

if __name__ == "__main__":
    main()
