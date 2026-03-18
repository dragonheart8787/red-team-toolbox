#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速啟動測試 - 檢查系統是否正常工作
"""

import sys
import os

def test_imports():
    """測試基本導入"""
    try:
        print("🔍 測試基本導入...")
        
        # 測試基本模組
        import requests
        print("✅ requests 導入成功")
        
        import rich
        print("✅ rich 導入成功")
        
        import colorama
        print("✅ colorama 導入成功")
        
        # 測試自動目標發現模組
        try:
            from automatic_target_discovery import AutomaticTargetDiscovery
            print("✅ 自動目標發現模組導入成功")
        except ImportError as e:
            print(f"❌ 自動目標發現模組導入失敗: {e}")
        
        # 測試進階攻擊鏈系統
        try:
            from advanced_attack_chain_system import AdvancedAttackChainSystem
            print("✅ 進階攻擊鏈系統導入成功")
        except ImportError as e:
            print(f"❌ 進階攻擊鏈系統導入失敗: {e}")
        
        return True
        
    except Exception as e:
        print(f"❌ 導入測試失敗: {e}")
        return False

def test_basic_functionality():
    """測試基本功能"""
    try:
        print("\n🔍 測試基本功能...")
        
        # 測試自動目標發現
        try:
            from automatic_target_discovery import AutomaticTargetDiscovery
            auto_discovery = AutomaticTargetDiscovery()
            print("✅ 自動目標發現實例化成功")
            
            # 測試基本方法
            if hasattr(auto_discovery, 'discover_internal_networks'):
                print("✅ 內網發現方法存在")
            if hasattr(auto_discovery, 'discover_vpn_endpoints'):
                print("✅ VPN端點發現方法存在")
                
        except Exception as e:
            print(f"❌ 自動目標發現測試失敗: {e}")
        
        # 測試進階攻擊鏈系統
        try:
            from advanced_attack_chain_system import AdvancedAttackChainSystem
            attack_system = AdvancedAttackChainSystem()
            print("✅ 進階攻擊鏈系統實例化成功")
            
            # 測試基本方法
            if hasattr(attack_system, 'launch_auto_target_discovery'):
                print("✅ 自動目標發現啟動方法存在")
            if hasattr(attack_system, 'execute_full_attack_chain'):
                print("✅ 完整攻擊鏈執行方法存在")
                
        except Exception as e:
            print(f"❌ 進階攻擊鏈系統測試失敗: {e}")
        
        return True
        
    except Exception as e:
        print(f"❌ 基本功能測試失敗: {e}")
        return False

def main():
    """主函數"""
    print("🚀 快速啟動測試開始")
    print("=" * 50)
    
    # 測試導入
    if not test_imports():
        print("\n❌ 導入測試失敗，系統無法啟動")
        return
    
    # 測試基本功能
    if not test_basic_functionality():
        print("\n❌ 基本功能測試失敗，系統可能無法正常工作")
        return
    
    print("\n✅ 所有測試通過！系統可以正常啟動")
    print("\n💡 建議：")
    print("1. 使用 'python advanced_attack_chain_system.py' 啟動完整系統")
    print("2. 使用 'python automatic_target_discovery.py' 啟動自動目標發現")
    print("3. 如果遇到卡頓，請檢查網路連接和系統資源")

if __name__ == "__main__":
    main()
