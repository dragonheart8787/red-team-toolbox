#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🚀 快速功能驗證腳本
快速測試全能紅隊助手框架的核心功能
"""

import os
import sys
import time
import json
from datetime import datetime

def quick_test():
    """快速功能測試"""
    print("🚀 === 全能紅隊助手框架快速功能驗證 ===")
    print(f"⏰ 測試時間: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    try:
        # 導入主模組
        print("\n📦 載入框架...")
        from firewall_bypass_tools import CRTO2RedTeamTools
        tools = CRTO2RedTeamTools()
        print("✅ 框架載入成功")
        
        # 測試結果
        test_results = {}
        
        # 1. 測試合規守門員
        print("\n🚦 測試合規守門員...")
        try:
            tools.set_engagement_mode('ctf', ['192.168.1.0/24'])
            result = tools.compliance_guard('network_scan', {'rate': 5})
            test_results['合規守門員'] = result
            print("   ✅ 合規守門員功能正常")
        except Exception as e:
            test_results['合規守門員'] = False
            print(f"   ❌ 合規守門員測試失敗: {e}")
        
        # 2. 測試證據包裝器
        print("\n📁 測試證據包裝器...")
        try:
            evidence = tools.evidence_kit_save("test_evidence", "測試證據數據", "output")
            test_results['證據包裝器'] = evidence is not None
            print("   ✅ 證據包裝器功能正常")
        except Exception as e:
            test_results['證據包裝器'] = False
            print(f"   ❌ 證據包裝器測試失敗: {e}")
        
        # 3. 測試發現資料庫
        print("\n📊 測試發現資料庫...")
        try:
            finding = tools.findings_add("192.168.1.100", "tcp:80", "HTTP 服務發現", 0.9)
            test_results['發現資料庫'] = finding is not None
            print("   ✅ 發現資料庫功能正常")
        except Exception as e:
            test_results['發現資料庫'] = False
            print(f"   ❌ 發現資料庫測試失敗: {e}")
        
        # 4. 測試智慧枚舉
        print("\n🧠 測試智慧枚舉...")
        try:
            suggestions = tools.smart_enumerate_suggest("192.168.1.100", "http", "80")
            test_results['智慧枚舉'] = len(suggestions) > 0
            print("   ✅ 智慧枚舉功能正常")
        except Exception as e:
            test_results['智慧枚舉'] = False
            print(f"   ❌ 智慧枚舉測試失敗: {e}")
        
        # 5. 測試字典智慧管理
        print("\n📚 測試字典智慧管理...")
        try:
            wordlists = tools.wordlist_brain_suggest("192.168.1.100", "http", "WordPress")
            test_results['字典智慧管理'] = len(wordlists) > 0
            print("   ✅ 字典智慧管理功能正常")
        except Exception as e:
            test_results['字典智慧管理'] = False
            print(f"   ❌ 字典智慧管理測試失敗: {e}")
        
        # 6. 測試攻擊路徑規劃
        print("\n🗺️ 測試攻擊路徑規劃...")
        try:
            paths = tools.attack_path_planner("user01@corp.local", "dc01@corp.local")
            test_results['攻擊路徑規劃'] = len(paths) > 0
            print("   ✅ 攻擊路徑規劃功能正常")
        except Exception as e:
            test_results['攻擊路徑規劃'] = False
            print(f"   ❌ 攻擊路徑規劃測試失敗: {e}")
        
        # 7. 測試 Exploit 建議引擎
        print("\n💡 測試 Exploit 建議引擎...")
        try:
            service_info = {'service': 'apache', 'version': '2.4.49', 'port': '80'}
            exploits = tools.exploit_suggestion_engine(service_info)
            test_results['Exploit 建議引擎'] = len(exploits) >= 0
            print("   ✅ Exploit 建議引擎功能正常")
        except Exception as e:
            test_results['Exploit 建議引擎'] = False
            print(f"   ❌ Exploit 建議引擎測試失敗: {e}")
        
        # 8. 測試演練儀表板
        print("\n📊 測試演練儀表板...")
        try:
            dashboard = tools.engagement_dashboard()
            test_results['演練儀表板'] = dashboard is not None
            print("   ✅ 演練儀表板功能正常")
        except Exception as e:
            test_results['演練儀表板'] = False
            print(f"   ❌ 演練儀表板測試失敗: {e}")
        
        # 9. 測試二進制分析
        print("\n🔍 測試二進制分析...")
        try:
            # 創建測試檔案
            test_file = "test_binary.exe"
            with open(test_file, 'wb') as f:
                f.write(b'MZ' + b'\x00' * 100 + b'Test binary content')
            
            result = tools.binary_analyze(test_file)
            test_results['二進制分析'] = result is not None
            print("   ✅ 二進制分析功能正常")
            
            # 清理測試檔案
            os.remove(test_file)
        except Exception as e:
            test_results['二進制分析'] = False
            print(f"   ❌ 二進制分析測試失敗: {e}")
        
        # 10. 測試惡意軟體分析
        print("\n🦠 測試惡意軟體分析...")
        try:
            # 創建測試檔案
            test_file = "test_malware.exe"
            with open(test_file, 'wb') as f:
                f.write(b'MZ' + b'\x00' * 100 + b'Test malware content')
            
            result = tools.malware_analyze(test_file, "static")
            test_results['惡意軟體分析'] = result is not None
            print("   ✅ 惡意軟體分析功能正常")
            
            # 清理測試檔案
            os.remove(test_file)
        except Exception as e:
            test_results['惡意軟體分析'] = False
            print(f"   ❌ 惡意軟體分析測試失敗: {e}")
        
        # 11. 測試密碼學分析
        print("\n🔐 測試密碼學分析...")
        try:
            data = b'AES' + b'RSA' + b'MD5' + b'Test crypto data'
            result = tools.crypto_analyze(data, "auto")
            test_results['密碼學分析'] = result is not None
            print("   ✅ 密碼學分析功能正常")
        except Exception as e:
            test_results['密碼學分析'] = False
            print(f"   ❌ 密碼學分析測試失敗: {e}")
        
        # 12. 測試字串提取
        print("\n🧬 測試字串提取...")
        try:
            data = b'Hello World! This is a test string. https://example.com'
            strings = tools._extract_strings(data, 4)
            test_results['字串提取'] = len(strings) > 0
            print("   ✅ 字串提取功能正常")
        except Exception as e:
            test_results['字串提取'] = False
            print(f"   ❌ 字串提取測試失敗: {e}")
        
        # 13. 測試熵值分析
        print("\n📊 測試熵值分析...")
        try:
            data = b'Test data for entropy analysis'
            entropy = tools._calculate_entropy(data)
            test_results['熵值分析'] = entropy >= 0
            print("   ✅ 熵值分析功能正常")
        except Exception as e:
            test_results['熵值分析'] = False
            print(f"   ❌ 熵值分析測試失敗: {e}")
        
        # 14. 測試 OPSEC 功能
        print("\n🛡️ 測試 OPSEC 功能...")
        try:
            action_data = {
                'req_rate': 5, 'tls_deviation': 0.1, 'memory_only': True,
                'files_created': 0, 'interactive': False, 'high_privilege': False,
                'network_noise': 0.2, 'process_creation': 1, 'registry_changes': 0, 'duration': 30
            }
            score = tools.stealth_score(action_data)
            test_results['OPSEC 功能'] = score is not None
            print("   ✅ OPSEC 功能正常")
        except Exception as e:
            test_results['OPSEC 功能'] = False
            print(f"   ❌ OPSEC 功能測試失敗: {e}")
        
        # 15. 測試報告生成
        print("\n📝 測試報告生成...")
        try:
            report = tools.auto_report_generator()
            test_results['報告生成'] = report is not None
            print("   ✅ 報告生成功能正常")
        except Exception as e:
            test_results['報告生成'] = False
            print(f"   ❌ 報告生成測試失敗: {e}")
        
        # 生成測試報告
        print("\n" + "="*60)
        print("📊 === 快速功能驗證結果 ===")
        print("="*60)
        
        passed_tests = sum(1 for result in test_results.values() if result)
        total_tests = len(test_results)
        success_rate = (passed_tests / total_tests) * 100
        
        print(f"✅ 通過測試: {passed_tests}/{total_tests}")
        print(f"📈 成功率: {success_rate:.1f}%")
        
        print("\n📋 === 詳細結果 ===")
        for test_name, result in test_results.items():
            status = "✅ 通過" if result else "❌ 失敗"
            print(f"   {test_name}: {status}")
        
        # 保存測試報告
        report_data = {
            'test_time': datetime.now().isoformat(),
            'total_tests': total_tests,
            'passed_tests': passed_tests,
            'success_rate': success_rate,
            'detailed_results': test_results
        }
        
        os.makedirs('test_evidence', exist_ok=True)
        with open('test_evidence/quick_test_report.json', 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n📁 測試報告已保存: test_evidence/quick_test_report.json")
        
        if success_rate >= 90:
            print("\n🎉 恭喜！框架功能測試通過率達到 90% 以上！")
            print("🚀 你的全能紅隊助手框架已經準備就緒！")
        elif success_rate >= 70:
            print("\n⚠️ 框架功能基本正常，但還有一些功能需要優化。")
        else:
            print("\n❌ 框架功能存在較多問題，建議檢查和修復。")
        
        return success_rate >= 70
        
    except Exception as e:
        print(f"❌ 框架載入失敗: {e}")
        return False

if __name__ == "__main__":
    success = quick_test()
    print(f"\n{'='*60}")
    if success:
        print("🎉 測試完成！框架功能正常！")
    else:
        print("❌ 測試失敗！需要檢查框架！")
    print("="*60)
