#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
滲透程式檔案整理腳本
自動整理和分類滲透測試相關檔案
"""

import os
import shutil
import json
from datetime import datetime
from pathlib import Path

class FileOrganizer:
    def __init__(self, base_dir="."):
        self.base_dir = Path(base_dir)
        self.organized_dirs = {
            'core_tools': '核心工具',
            'attack_tools': '攻擊工具',
            'defense_tools': '防禦工具',
            'monitoring_tools': '監控工具',
            'data_tools': '數據工具',
            'reports': '報告文檔',
            'guides': '使用指南',
            'scripts': '腳本檔案',
            'configs': '配置檔案',
            'temp': '臨時檔案'
        }
        
    def create_directories(self):
        """創建整理目錄"""
        print("📁 創建整理目錄...")
        for dir_name, dir_desc in self.organized_dirs.items():
            dir_path = self.base_dir / dir_name
            dir_path.mkdir(exist_ok=True)
            print(f"  ✅ 創建目錄: {dir_name} ({dir_desc})")
    
    def analyze_files(self):
        """分析檔案類型"""
        print("\n🔍 分析檔案類型...")
        
        file_categories = {
            'core_tools': [],
            'attack_tools': [],
            'defense_tools': [],
            'monitoring_tools': [],
            'data_tools': [],
            'reports': [],
            'guides': [],
            'scripts': [],
            'configs': [],
            'temp': []
        }
        
        # 核心工具關鍵詞
        core_keywords = ['firewall_bypass', 'pentest', 'red_team', 'crto', 'professional']
        
        # 攻擊工具關鍵詞
        attack_keywords = ['attack', 'exploit', 'payload', 'malware', 'hack', 'crack']
        
        # 防禦工具關鍵詞
        defense_keywords = ['defense', 'evasion', 'stealth', 'bypass', 'anti']
        
        # 監控工具關鍵詞
        monitoring_keywords = ['monitor', 'tracker', 'analyzer', 'scanner', 'discovery']
        
        # 數據工具關鍵詞
        data_keywords = ['data', 'exfiltration', 'collection', 'extractor', 'intelligence']
        
        # 報告文檔關鍵詞
        report_keywords = ['report', 'analysis', 'summary', 'result', 'json']
        
        # 使用指南關鍵詞
        guide_keywords = ['guide', 'manual', 'usage', '說明', '指南', '使用']
        
        # 腳本檔案關鍵詞
        script_keywords = ['launcher', 'install', 'start', 'run', 'batch', 'sh']
        
        # 配置檔案關鍵詞
        config_keywords = ['config', 'setting', 'conf', 'ini', 'yaml', 'toml']
        
        for file_path in self.base_dir.iterdir():
            if file_path.is_file():
                filename = file_path.name.lower()
                
                # 分類檔案
                if any(keyword in filename for keyword in core_keywords):
                    file_categories['core_tools'].append(file_path)
                elif any(keyword in filename for keyword in attack_keywords):
                    file_categories['attack_tools'].append(file_path)
                elif any(keyword in filename for keyword in defense_keywords):
                    file_categories['defense_tools'].append(file_path)
                elif any(keyword in filename for keyword in monitoring_keywords):
                    file_categories['monitoring_tools'].append(file_path)
                elif any(keyword in filename for keyword in data_keywords):
                    file_categories['data_tools'].append(file_path)
                elif any(keyword in filename for keyword in report_keywords):
                    file_categories['reports'].append(file_path)
                elif any(keyword in filename for keyword in guide_keywords):
                    file_categories['guides'].append(file_path)
                elif any(keyword in filename for keyword in script_keywords):
                    file_categories['scripts'].append(file_path)
                elif any(keyword in filename for keyword in config_keywords):
                    file_categories['configs'].append(file_path)
                else:
                    file_categories['temp'].append(file_path)
        
        return file_categories
    
    def organize_files(self, file_categories):
        """整理檔案到對應目錄"""
        print("\n📦 開始整理檔案...")
        
        total_moved = 0
        for category, files in file_categories.items():
            if files:
                target_dir = self.base_dir / category
                print(f"\n📁 整理 {self.organized_dirs[category]} ({len(files)} 個檔案):")
                
                for file_path in files:
                    try:
                        # 檢查是否為Python檔案
                        if file_path.suffix == '.py':
                            # 創建子目錄存放Python檔案
                            py_dir = target_dir / 'python_files'
                            py_dir.mkdir(exist_ok=True)
                            dest_path = py_dir / file_path.name
                        else:
                            dest_path = target_dir / file_path.name
                        
                        # 移動檔案
                        shutil.move(str(file_path), str(dest_path))
                        print(f"  ✅ {file_path.name} -> {category}/")
                        total_moved += 1
                        
                    except Exception as e:
                        print(f"  ❌ 移動失敗: {file_path.name} - {e}")
        
        print(f"\n📊 整理完成! 共移動 {total_moved} 個檔案")
    
    def create_index(self, file_categories):
        """創建檔案索引"""
        print("\n📋 創建檔案索引...")
        
        index_data = {
            'created_at': datetime.now().isoformat(),
            'total_files': sum(len(files) for files in file_categories.values()),
            'categories': {}
        }
        
        for category, files in file_categories.items():
            if files:
                index_data['categories'][category] = {
                    'name': self.organized_dirs[category],
                    'count': len(files),
                    'files': [f.name for f in files]
                }
        
        # 保存索引檔案
        index_file = self.base_dir / '檔案索引.json'
        with open(index_file, 'w', encoding='utf-8') as f:
            json.dump(index_data, f, ensure_ascii=False, indent=2)
        
        print(f"  ✅ 索引已保存到: {index_file}")
    
    def create_readme(self, file_categories):
        """創建README檔案"""
        print("\n📝 創建README檔案...")
        
        readme_content = f"""# 滲透測試工具集

## 📁 目錄結構

"""
        
        for category, files in file_categories.items():
            if files:
                readme_content += f"### {self.organized_dirs[category]} ({len(files)} 個檔案)\n\n"
                for file_path in files:
                    readme_content += f"- `{file_path.name}`\n"
                readme_content += "\n"
        
        readme_content += f"""
## 📊 統計信息

- **總檔案數**: {sum(len(files) for files in file_categories.values())}
- **整理時間**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 🚀 快速開始

1. 查看各目錄下的Python檔案
2. 閱讀對應的使用指南
3. 運行主要工具進行滲透測試

## ⚠️ 注意事項

- 僅在授權環境中使用
- 遵守當地法律法規
- 使用前請閱讀相關文檔

## 📞 支持

如有問題，請查看對應的使用指南或報告檔案。
"""
        
        readme_file = self.base_dir / 'README.md'
        with open(readme_file, 'w', encoding='utf-8') as f:
            f.write(readme_content)
        
        print(f"  ✅ README已保存到: {readme_file}")
    
    def run(self):
        """執行完整整理流程"""
        print("🔧 開始檔案整理...")
        print("=" * 50)
        
        # 1. 創建目錄
        self.create_directories()
        
        # 2. 分析檔案
        file_categories = self.analyze_files()
        
        # 3. 整理檔案
        self.organize_files(file_categories)
        
        # 4. 創建索引
        self.create_index(file_categories)
        
        # 5. 創建README
        self.create_readme(file_categories)
        
        print("\n" + "=" * 50)
        print("✅ 檔案整理完成!")
        print("\n📋 整理結果:")
        for category, files in file_categories.items():
            if files:
                print(f"  {self.organized_dirs[category]}: {len(files)} 個檔案")

def main():
    """主程序"""
    print("🔧 滲透程式檔案整理工具")
    print("=" * 50)
    
    # 確認當前目錄
    current_dir = os.getcwd()
    print(f"📁 當前目錄: {current_dir}")
    
    # 確認是否繼續
    confirm = input("\n是否開始整理檔案? (y/n): ").strip().lower()
    if confirm != 'y':
        print("❌ 取消整理")
        return
    
    # 執行整理
    organizer = FileOrganizer()
    organizer.run()

if __name__ == "__main__":
    main()

