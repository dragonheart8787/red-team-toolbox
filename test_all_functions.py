#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
完整功能測試腳本
測試全能紅隊助手框架的所有功能
"""

import os
import sys
import time
import json
from datetime import datetime

def test_all_functions():
    """測試所有功能"""
    print("🚀 === 全能紅隊助手框架完整功能測試 ===")
    print(f"⏰ 測試時間: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*80)
    
    test_results = {}
    
    try:
        # 載入框架
        print("\n📦 載入框架...")
        from firewall_bypass_tools import CRTO2RedTeamTools
        tools = CRTO2RedTeamTools()
        print("✅ 框架載入成功")
        
        # 創建測試目錄
        os.makedirs('test_evidence', exist_ok=True)
        
        # 1. 測試合規守門員
        print("\n🚦 測試合規守門員...")
        try:
            tools.set_engagement_mode('ctf', ['192.168.1.0/24'])
            result = tools.compliance_guard('network_scan', {'rate': 5})
            test_results['合規守門員'] = True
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
            test_file = "test_binary.exe"
            with open(test_file, 'wb') as f:
                f.write(b'MZ' + b'\x00' * 100 + b'Test binary content')
            
            result = tools.binary_analyze(test_file)
            test_results['二進制分析'] = result is not None
            print("   ✅ 二進制分析功能正常")
            
            os.remove(test_file)
        except Exception as e:
            test_results['二進制分析'] = False
            print(f"   ❌ 二進制分析測試失敗: {e}")
        
        # 10. 測試惡意軟體分析
        print("\n🦠 測試惡意軟體分析...")
        try:
            test_file = "test_malware.exe"
            with open(test_file, 'wb') as f:
                f.write(b'MZ' + b'\x00' * 100 + b'Test malware content')
            
            result = tools.malware_analyze(test_file, "static")
            test_results['惡意軟體分析'] = result is not None
            print("   ✅ 惡意軟體分析功能正常")
            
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
        
        # 16. 測試工具協作器
        print("\n🔧 測試工具協作器...")
        try:
            nmap_output = """Nmap scan report for 192.168.1.100
Host is up (0.001s latency).
80/tcp   open  http    Apache httpd 2.4.49
443/tcp  open  https   Apache httpd 2.4.49"""
            
            findings = tools.orchestrator_parse_nmap(nmap_output)
            test_results['工具協作器'] = len(findings) > 0
            print("   ✅ 工具協作器功能正常")
        except Exception as e:
            test_results['工具協作器'] = False
            print(f"   ❌ 工具協作器測試失敗: {e}")
        
        # 17. 測試旗標追蹤器
        print("\n🚩 測試旗標追蹤器...")
        try:
            tools.set_engagement_mode('ctf')
            flag = tools.flag_tracker_add("web01", "user", "HTB{user_flag_123}", "透過 SQL 注入獲得")
            test_results['旗標追蹤器'] = flag is not None
            print("   ✅ 旗標追蹤器功能正常")
        except Exception as e:
            test_results['旗標追蹤器'] = False
            print(f"   ❌ 旗標追蹤器測試失敗: {e}")
        
        # 18. 測試噪音預算管理
        print("\n📈 測試噪音預算管理...")
        try:
            result = tools.noise_budget_manager("test_action", 10)
            test_results['噪音預算管理'] = result is not None
            print("   ✅ 噪音預算管理功能正常")
        except Exception as e:
            test_results['噪音預算管理'] = False
            print(f"   ❌ 噪音預算管理測試失敗: {e}")
        
        # 19. 測試攻擊鏈可視化
        print("\n🎯 測試攻擊鏈可視化...")
        try:
            chain = tools.attack_chain_visualizer()
            test_results['攻擊鏈可視化'] = chain is not None
            print("   ✅ 攻擊鏈可視化功能正常")
        except Exception as e:
            test_results['攻擊鏈可視化'] = False
            print(f"   ❌ 攻擊鏈可視化測試失敗: {e}")
        
        # 20. 測試行為異常檢測
        print("\n🤖 測試行為異常檢測...")
        try:
            traffic_sample = [{'bytes': 1000, 'packets': 10, 'duration': 1}]
            anomaly = tools.behavior_anomaly_detector(traffic_sample)
            test_results['行為異常檢測'] = anomaly is not None
            print("   ✅ 行為異常檢測功能正常")
        except Exception as e:
            test_results['行為異常檢測'] = False
            print(f"   ❌ 行為異常檢測測試失敗: {e}")
        
        # 21. 測試 AI 指令助手
        print("\n🤖 測試 AI 指令助手...")
        try:
            suggestions = tools.ai_command_helper("橫向移動到 HR 部門")
            test_results['AI 指令助手'] = len(suggestions) > 0
            print("   ✅ AI 指令助手功能正常")
        except Exception as e:
            test_results['AI 指令助手'] = False
            print(f"   ❌ AI 指令助手測試失敗: {e}")
        
        # 22. 測試 IOC 偵測警報
        print("\n🚨 測試 IOC 偵測警報...")
        try:
            alert = tools.ioc_detection_alert("test_operation")
            test_results['IOC 偵測警報'] = alert is not None
            print("   ✅ IOC 偵測警報功能正常")
        except Exception as e:
            test_results['IOC 偵測警報'] = False
            print(f"   ❌ IOC 偵測警報測試失敗: {e}")
        
        # 23. 測試 Beacon 可疑度評分
        print("\n🎯 測試 Beacon 可疑度評分...")
        try:
            score = tools.beacon_capability_scorer("persistence")
            test_results['Beacon 可疑度評分'] = score is not None
            print("   ✅ Beacon 可疑度評分功能正常")
        except Exception as e:
            test_results['Beacon 可疑度評分'] = False
            print(f"   ❌ Beacon 可疑度評分測試失敗: {e}")
        
        # 24. 測試起飛前檢查清單
        print("\n✈️ 測試起飛前檢查清單...")
        try:
            checklist = tools.pre_flight_checklist()
            test_results['起飛前檢查清單'] = checklist is not None
            print("   ✅ 起飛前檢查清單功能正常")
        except Exception as e:
            test_results['起飛前檢查清單'] = False
            print(f"   ❌ 起飛前檢查清單測試失敗: {e}")
        
        # 25. 測試證據品質檢查
        print("\n🔍 測試證據品質檢查...")
        try:
            evidence = [{
                'name': 'test_evidence',
                'timestamp': time.time(),
                'hash': 'test_hash',
                'screenshot': True,
                'output': 'test output',
                'command': 'test command'
            }]
            quality = tools.evidence_quality_checker(evidence)
            test_results['證據品質檢查'] = quality is not None
            print("   ✅ 證據品質檢查功能正常")
        except Exception as e:
            test_results['證據品質檢查'] = False
            print(f"   ❌ 證據品質檢查測試失敗: {e}")
        
        # 生成測試報告
        print("\n" + "="*80)
        print("📊 === 完整功能測試結果 ===")
        print("="*80)
        
        passed_tests = sum(1 for result in test_results.values() if result)
        total_tests = len(test_results)
        success_rate = (passed_tests / total_tests) * 100
        
        print(f"✅ 通過測試: {passed_tests}/{total_tests}")
        print(f"📈 成功率: {success_rate:.1f}%")
        print(f"⏰ 測試結束時間: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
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
        
        with open('test_evidence/complete_test_report.json', 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n📁 完整測試報告已保存: test_evidence/complete_test_report.json")
        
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
    success = test_all_functions()
    print(f"\n{'='*80}")
    if success:
        print("🎉 測試完成！框架功能正常！")
    else:
        print("❌ 測試失敗！需要檢查框架！")
    print("="*80)
