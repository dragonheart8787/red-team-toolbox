#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速檔案清理腳本
清理重複和無用檔案
"""

import os
import shutil
from pathlib import Path

def clean_files():
    """清理檔案"""
    print("🧹 開始清理檔案...")
    
    # 要清理的檔案模式
    patterns_to_remove = [
        '*_report_*.json',
        '*_scan_*.json',
        '*_attack_*.json',
        'demo_report_*.json',
        'test_*.py',
        'quick_*.py',
        'simple_*.py',
        'temp_*.py',
        '*.tmp',
        '*.log',
        '*.bak'
    ]
    
    # 要保留的重要檔案
    important_files = [
        'firewall_bypass_tools.py',
        '專業紅隊技術平台啟動器.py',
        'AI智能滲透測試系統.py',
        'advanced_pentest_suite.py',
        'requirements.txt',
        'README.md'
    ]
    
    removed_count = 0
    kept_count = 0
    
    for file_path in Path('.').glob('*'):
        if file_path.is_file():
            filename = file_path.name
            
            # 檢查是否為重要檔案
            if filename in important_files:
                print(f"  ✅ 保留重要檔案: {filename}")
                kept_count += 1
                continue
            
            # 檢查是否匹配清理模式
            should_remove = False
            for pattern in patterns_to_remove:
                if pattern.replace('*', '') in filename:
                    should_remove = True
                    break
            
            if should_remove:
                try:
                    file_path.unlink()
                    print(f"  🗑️ 刪除: {filename}")
                    removed_count += 1
                except Exception as e:
                    print(f"  ❌ 刪除失敗: {filename} - {e}")
            else:
                print(f"  ✅ 保留: {filename}")
                kept_count += 1
    
    print(f"\n📊 清理完成!")
    print(f"  🗑️ 已刪除: {removed_count} 個檔案")
    print(f"  ✅ 已保留: {kept_count} 個檔案")

def create_clean_structure():
    """創建簡潔的目錄結構"""
    print("\n📁 創建簡潔目錄結構...")
    
    directories = {
        'core_tools': '核心工具',
        'attack_modules': '攻擊模組',
        'defense_modules': '防禦模組',
        'monitoring_tools': '監控工具',
        'data_tools': '數據工具',
        'reports': '報告',
        'guides': '指南',
        'scripts': '腳本'
    }
    
    for dir_name, dir_desc in directories.items():
        dir_path = Path(dir_name)
        dir_path.mkdir(exist_ok=True)
        print(f"  ✅ 創建目錄: {dir_name} ({dir_desc})")

def main():
    """主程序"""
    print("🧹 快速檔案清理工具")
    print("=" * 40)
    
    # 確認清理
    confirm = input("是否開始清理檔案? (y/n): ").strip().lower()
    if confirm != 'y':
        print("❌ 取消清理")
        return
    
    # 執行清理
    clean_files()
    create_clean_structure()
    
    print("\n✅ 清理完成!")

if __name__ == "__main__":
    main()

