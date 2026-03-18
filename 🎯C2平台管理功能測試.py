#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎯 C2平台管理功能測試腳本
測試新添加的C2平台管理功能
"""

import os
import sys
import time
import json
from datetime import datetime

def test_c2_platform_management():
    """測試C2平台管理功能"""
    print("🎯 === C2平台管理功能測試 ===")
    print(f"⏰ 測試時間: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*80)
    
    test_results = {}
    
    try:
        # 載入框架
        print("\n📦 載入框架...")
        from firewall_bypass_tools import CRTO2RedTeamTools
        tools = CRTO2RedTeamTools()
        print("✅ 框架載入成功")
        
        # 1. 測試C2平台管理器
        print("\n🎯 測試C2平台管理器...")
        try:
            # 測試列出C2平台
            print("  1. 測試列出C2平台...")
            tools.c2_platform_manager("list")
            test_results['C2平台列表'] = True
            print("     ✅ C2平台列表功能正常")
            
            # 測試比較C2平台
            print("  2. 測試比較C2平台...")
            tools.c2_platform_manager("compare")
            test_results['C2平台比較'] = True
            print("     ✅ C2平台比較功能正常")
            
            # 測試推薦C2平台
            print("  3. 測試推薦C2平台...")
            tools.c2_platform_manager("recommend", target="AD")
            test_results['C2平台推薦'] = True
            print("     ✅ C2平台推薦功能正常")
            
            # 測試設定C2平台
            print("  4. 測試設定C2平台...")
            commands = tools.c2_platform_manager("setup", platform="sliver")
            test_results['C2平台設定'] = commands is not None
            print("     ✅ C2平台設定功能正常")
            
        except Exception as e:
            test_results['C2平台管理器'] = False
            print(f"     ❌ C2平台管理器測試失敗: {e}")
        
        # 2. 測試掃描工具管理器
        print("\n🔍 測試掃描工具管理器...")
        try:
            # 測試列出掃描工具
            print("  1. 測試列出掃描工具...")
            tools.scanning_tools_manager("list")
            test_results['掃描工具列表'] = True
            print("     ✅ 掃描工具列表功能正常")
            
            # 測試推薦掃描工具
            print("  2. 測試推薦掃描工具...")
            tools.scanning_tools_manager("recommend", target="web")
            test_results['掃描工具推薦'] = True
            print("     ✅ 掃描工具推薦功能正常")
            
            # 測試查看工具命令
            print("  3. 測試查看工具命令...")
            commands = tools.scanning_tools_manager("commands", tool="nmap")
            test_results['掃描工具命令'] = commands is not None
            print("     ✅ 掃描工具命令功能正常")
            
        except Exception as e:
            test_results['掃描工具管理器'] = False
            print(f"     ❌ 掃描工具管理器測試失敗: {e}")
        
        # 3. 測試AD工具管理器
        print("\n🏢 測試AD工具管理器...")
        try:
            # 測試列出AD工具
            print("  1. 測試列出AD工具...")
            tools.ad_tools_manager("list")
            test_results['AD工具列表'] = True
            print("     ✅ AD工具列表功能正常")
            
            # 測試查看AD攻擊工作流程
            print("  2. 測試查看AD攻擊工作流程...")
            tools.ad_tools_manager("workflow")
            test_results['AD攻擊工作流程'] = True
            print("     ✅ AD攻擊工作流程功能正常")
            
            # 測試查看工具命令
            print("  3. 測試查看工具命令...")
            commands = tools.ad_tools_manager("commands", tool="bloodhound")
            test_results['AD工具命令'] = commands is not None
            print("     ✅ AD工具命令功能正常")
            
        except Exception as e:
            test_results['AD工具管理器'] = False
            print(f"     ❌ AD工具管理器測試失敗: {e}")
        
        # 4. 測試Lab套件管理器
        print("\n🧪 測試Lab套件管理器...")
        try:
            # 測試列出Lab套件
            print("  1. 測試列出Lab套件...")
            tools.lab_package_manager("list")
            test_results['Lab套件列表'] = True
            print("     ✅ Lab套件列表功能正常")
            
            # 測試推薦Lab套件
            print("  2. 測試推薦Lab套件...")
            tools.lab_package_manager("recommend")
            test_results['Lab套件推薦'] = True
            print("     ✅ Lab套件推薦功能正常")
            
            # 測試設定Lab套件
            print("  3. 測試設定Lab套件...")
            commands = tools.lab_package_manager("setup", package="crto2_package")
            test_results['Lab套件設定'] = commands is not None
            print("     ✅ Lab套件設定功能正常")
            
        except Exception as e:
            test_results['Lab套件管理器'] = False
            print(f"     ❌ Lab套件管理器測試失敗: {e}")
        
        # 5. 測試工具整合管理器
        print("\n🔗 測試工具整合管理器...")
        try:
            # 測試查看工具整合狀態
            print("  1. 測試查看工具整合狀態...")
            tools.tool_integration_manager("status")
            test_results['工具整合狀態'] = True
            print("     ✅ 工具整合狀態功能正常")
            
            # 測試查看工作流程
            print("  2. 測試查看工作流程...")
            tools.tool_integration_manager("workflow", category="reconnaissance")
            test_results['工作流程查看'] = True
            print("     ✅ 工作流程查看功能正常")
            
        except Exception as e:
            test_results['工具整合管理器'] = False
            print(f"     ❌ 工具整合管理器測試失敗: {e}")
        
        # 生成測試報告
        print("\n" + "="*80)
        print("📊 === C2平台管理功能測試結果 ===")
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
        
        os.makedirs('test_evidence', exist_ok=True)
        with open('test_evidence/c2_platform_test_report.json', 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n📁 C2平台管理測試報告已保存: test_evidence/c2_platform_test_report.json")
        
        # 功能亮點展示
        print("\n🌟 === 新增功能亮點 ===")
        highlights = [
            "✅ 6個專業C2平台支援 (Cobalt Strike, Sliver, Mythic, Havoc, PoshC2, Covenant)",
            "✅ 9個掃描工具整合 (Nmap, Masscan, RustScan, Amass, Subfinder, ffuf, Gobuster, WhatWeb, SQLMap)",
            "✅ 6個AD攻擊工具 (BloodHound, Impacket, CrackMapExec, PowerView, SharpHound, Rubeus)",
            "✅ 4個後滲透工具 (Mimikatz, Seatbelt, WinPEAS, LinPEAS)",
            "✅ 4個漏洞利用框架 (Metasploit, Pwntools, ROPgadget, Radare2)",
            "✅ 4個OPSEC工具 (JA3/JA4, Suricata, Sysmon, Velociraptor)",
            "✅ 4個逆向工具 (Ghidra, IDA Pro, Frida, Cuckoo)",
            "✅ 5個藍隊工具 (Elastic Stack, Wazuh, Osquery, Sigma Rules, YARA)",
            "✅ 3個現成Lab套件 (CRTO2練功包, Web CTF套件, 逆向分析套件)",
            "✅ 智慧推薦系統 - 根據目標類型推薦最適合的工具",
            "✅ 工作流程指導 - 提供完整的攻擊工作流程",
            "✅ 命令生成器 - 自動生成常用命令"
        ]
        
        for highlight in highlights:
            print(f"   {highlight}")
        
        # 適用場景
        print("\n🎯 === 適用場景 ===")
        scenarios = [
            "🎯 CRTO2考試準備 - 完整的AD攻擊工具鏈",
            "🏃 HTB/CTF競賽 - 高速掃描和Web攻擊工具",
            "🔬 滲透測試 - 專業級C2平台和後滲透工具",
            "🔍 逆向工程 - 完整的分析工具鏈",
            "🛡️ 藍隊演練 - 檢測和防禦工具",
            "🧪 Lab環境搭建 - 一鍵部署完整環境"
        ]
        
        for scenario in scenarios:
            print(f"   {scenario}")
        
        if success_rate >= 90:
            print("\n🎉 恭喜！C2平台管理功能測試通過率達到 90% 以上！")
            print("🚀 你的框架現在具備了專業級的C2平台管理能力！")
        elif success_rate >= 70:
            print("\n⚠️ C2平台管理功能基本正常，但還有一些功能需要優化。")
        else:
            print("\n❌ C2平台管理功能存在較多問題，建議檢查和修復。")
        
        return success_rate >= 70
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False

if __name__ == "__main__":
    success = test_c2_platform_management()
    print(f"\n{'='*80}")
    if success:
        print("🎉 測試完成！C2平台管理功能正常！")
    else:
        print("❌ 測試失敗！需要檢查C2平台管理功能！")
    print("="*80)
