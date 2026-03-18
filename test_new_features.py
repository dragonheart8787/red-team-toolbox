#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
新功能測試腳本
演示AI增強滲透測試、量子密碼破解和社交工程攻擊功能
"""

import sys
import os
import json
from datetime import datetime

def test_ai_enhanced_pentest():
    """測試AI增強滲透測試"""
    print("🧠 測試AI增強滲透測試模組")
    print("=" * 50)
    
    try:
        from ai_enhanced_pentest import AIEnhancedPentest
        
        # 創建AI增強滲透測試實例
        ai_pentest = AIEnhancedPentest()
        
        # 測試目標
        target = "example.com"
        
        print(f"目標: {target}")
        print("開始AI漏洞分析...")
        
        # 執行AI漏洞分析
        vulnerability_analysis = ai_pentest.ai_vulnerability_analysis(target)
        
        print(f"✅ AI漏洞分析完成")
        print(f"AI分數: {vulnerability_analysis.get('ai_score', 0):.2f}")
        print(f"置信度: {vulnerability_analysis.get('confidence', 0):.2f}")
        print(f"發現漏洞數量: {len(vulnerability_analysis.get('vulnerabilities', []))}")
        
        return True
        
    except Exception as e:
        print(f"❌ AI增強滲透測試測試失敗: {e}")
        return False

def test_quantum_crypto_breaker():
    """測試量子密碼破解"""
    print("\n⚛️ 測試量子密碼破解模組")
    print("=" * 50)
    
    try:
        from quantum_crypto_breaker import QuantumCryptoBreaker
        
        # 創建量子密碼破解實例
        quantum_breaker = QuantumCryptoBreaker()
        
        # 初始化量子模擬器
        quantum_breaker.initialize_quantum_simulator()
        
        # 測試目標哈希
        target_hash = "5d41402abc4b2a76b9719d911017c592"
        
        print(f"目標哈希: {target_hash}")
        print("開始量子哈希分析...")
        
        # 執行量子哈希分析
        hash_analysis = quantum_breaker.quantum_hash_analysis(target_hash)
        
        print(f"✅ 量子哈希分析完成")
        print(f"哈希類型: {hash_analysis.get('hash_type', 'Unknown')}")
        print(f"量子抗性: {hash_analysis.get('quantum_resistance', 'Unknown')}")
        print(f"估算破解時間: {hash_analysis.get('estimated_break_time', 0)} 年")
        
        return True
        
    except Exception as e:
        print(f"❌ 量子密碼破解測試失敗: {e}")
        return False

def test_social_engineering_attacks():
    """測試社交工程攻擊"""
    print("\n🎭 測試社交工程攻擊模組")
    print("=" * 50)
    
    try:
        from social_engineering_attacks import SocialEngineeringAttacks
        
        # 創建社交工程攻擊實例
        se_attacks = SocialEngineeringAttacks()
        
        # 測試目標
        target = "test_user"
        
        print(f"目標: {target}")
        print("開始社交檔案分析...")
        
        # 執行社交檔案分析
        profile_analysis = se_attacks.analyze_target_social_profile(target)
        
        print(f"✅ 社交檔案分析完成")
        print(f"漏洞分數: {profile_analysis.get('vulnerability_score', 0)}/100")
        print(f"發現社交平台: {len([p for p in profile_analysis.get('social_platforms', {}).values() if p.get('found', False)])}")
        
        # 創建釣魚活動
        print("開始創建釣魚活動...")
        phishing_campaign = se_attacks.create_phishing_campaign(target, 'email')
        
        print(f"✅ 釣魚活動創建完成")
        print(f"成功概率: {phishing_campaign.get('success_probability', 0)}%")
        
        return True
        
    except Exception as e:
        print(f"❌ 社交工程攻擊測試失敗: {e}")
        return False

def test_web_ui_integration():
    """測試Web UI整合"""
    print("\n🌐 測試Web UI整合")
    print("=" * 50)
    
    try:
        # 檢查Web UI服務器是否運行
        import requests
        
        try:
            response = requests.get("http://localhost:5000/api/tools", timeout=5)
            if response.status_code == 200:
                tools = response.json()
                print("✅ Web UI服務器正在運行")
                print(f"可用工具數量: {len(tools)}")
                
                # 檢查新工具是否已整合
                new_tools = ['ai_enhanced_pentest', 'quantum_crypto_breaker', 'social_engineering_attacks']
                found_tools = []
                
                for tool in tools:
                    if tool.get('id') in new_tools:
                        found_tools.append(tool.get('name'))
                
                print(f"新整合的工具: {', '.join(found_tools)}")
                
                return True
            else:
                print("❌ Web UI服務器響應異常")
                return False
                
        except requests.exceptions.ConnectionError:
            print("❌ Web UI服務器未運行")
            print("請運行: python web_ui_server.py")
            return False
            
    except Exception as e:
        print(f"❌ Web UI整合測試失敗: {e}")
        return False

def main():
    """主測試函數"""
    print("🚀 新功能測試開始")
    print("=" * 60)
    
    test_results = {
        'ai_enhanced_pentest': False,
        'quantum_crypto_breaker': False,
        'social_engineering_attacks': False,
        'web_ui_integration': False
    }
    
    # 測試AI增強滲透測試
    test_results['ai_enhanced_pentest'] = test_ai_enhanced_pentest()
    
    # 測試量子密碼破解
    test_results['quantum_crypto_breaker'] = test_quantum_crypto_breaker()
    
    # 測試社交工程攻擊
    test_results['social_engineering_attacks'] = test_social_engineering_attacks()
    
    # 測試Web UI整合
    test_results['web_ui_integration'] = test_web_ui_integration()
    
    # 生成測試報告
    print("\n📊 測試結果總結")
    print("=" * 60)
    
    passed_tests = sum(test_results.values())
    total_tests = len(test_results)
    
    for test_name, result in test_results.items():
        status = "✅ 通過" if result else "❌ 失敗"
        print(f"{test_name}: {status}")
    
    print(f"\n總體結果: {passed_tests}/{total_tests} 測試通過")
    
    if passed_tests == total_tests:
        print("🎉 所有新功能測試通過！")
    else:
        print("⚠️ 部分功能測試失敗，請檢查相關模組")
    
    # 保存測試報告
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"new_features_test_report_{timestamp}.json"
    
    report_data = {
        'timestamp': datetime.now().isoformat(),
        'test_results': test_results,
        'summary': {
            'passed': passed_tests,
            'total': total_tests,
            'success_rate': (passed_tests / total_tests) * 100
        }
    }
    
    with open(report_file, 'w', encoding='utf-8') as f:
        json.dump(report_data, f, ensure_ascii=False, indent=2)
    
    print(f"\n📄 測試報告已保存至: {report_file}")

if __name__ == "__main__":
    main() 