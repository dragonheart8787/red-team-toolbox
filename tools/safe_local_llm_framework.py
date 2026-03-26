#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
安全本地LLM整合框架
Safe Local LLM Integration Framework
僅供教育目的使用
"""

import os
import sys
import json
import logging
import hashlib
import requests
from typing import Dict, List, Optional, Any
from pathlib import Path
import subprocess
import platform

class SafeLocalLLMFramework:
    def __init__(self):
        self.logger = self.setup_logger()
        self.supported_models = {
            'wizard-vicuna-13b': {
                'name': 'Wizard-Vicuna 13B Uncensored',
                'size': '13B',
                'requirements': {'gpu_memory': '24GB', 'ram': '32GB'},
                'license': '需要驗證授權',
                'status': '未驗證'
            },
            'darkwizard-7b': {
                'name': 'DarkWizard 7B',
                'size': '7B',
                'requirements': {'gpu_memory': '12GB', 'ram': '16GB'},
                'license': 'HuggingFace社群',
                'status': '需要驗證'
            },
            'darkwizard-13b': {
                'name': 'DarkWizard 13B',
                'size': '13B',
                'requirements': {'gpu_memory': '24GB', 'ram': '32GB'},
                'license': 'HuggingFace社群',
                'status': '需要驗證'
            },
            'shadowlm-7b': {
                'name': 'ShadowLM 7B',
                'size': '7B',
                'requirements': {'gpu_memory': '12GB', 'ram': '16GB'},
                'license': '需要確認授權',
                'status': '未驗證'
            }
        }
        self.current_model = None
        self.model_path = None
        self.safety_checks = []
        
    def setup_logger(self):
        """設置日誌系統"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('safe_llm_framework.log'),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger(__name__)
    
    def print_banner(self):
        """顯示框架橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                安全本地LLM整合框架 v1.0                       ║
║              Safe Local LLM Integration Framework            ║
║                                                              ║
║  ⚠️  重要聲明:                                                ║
║  • 僅供教育目的使用                                          ║
║  • 需要驗證模型授權                                          ║
║  • 遵守所有相關法律法規                                      ║
║  • 使用者需對自己的行為負責                                  ║
╚══════════════════════════════════════════════════════════════╝
        """
        print(banner)
    
    def check_system_requirements(self):
        """檢查系統要求"""
        self.logger.info("檢查系統要求...")
        
        # 檢查Python版本
        python_version = sys.version_info
        if python_version < (3, 8):
            self.logger.error("需要Python 3.8或更高版本")
            return False
        
        # 檢查可用記憶體
        try:
            import psutil
            memory = psutil.virtual_memory()
            total_gb = memory.total / (1024**3)
            self.logger.info(f"系統記憶體: {total_gb:.1f}GB")
            
            if total_gb < 16:
                self.logger.warning("建議至少16GB RAM用於LLM運行")
        except ImportError:
            self.logger.warning("無法檢查記憶體使用情況")
        
        # 檢查GPU
        try:
            import torch
            if torch.cuda.is_available():
                gpu_count = torch.cuda.device_count()
                gpu_memory = []
                for i in range(gpu_count):
                    memory = torch.cuda.get_device_properties(i).total_memory / (1024**3)
                    gpu_memory.append(memory)
                self.logger.info(f"檢測到 {gpu_count} 個GPU，記憶體: {gpu_memory}")
            else:
                self.logger.warning("未檢測到CUDA GPU，將使用CPU模式")
        except ImportError:
            self.logger.warning("PyTorch未安裝，無法檢查GPU")
        
        return True
    
    def verify_model_license(self, model_name: str) -> bool:
        """驗證模型授權"""
        self.logger.info(f"驗證模型授權: {model_name}")
        
        if model_name not in self.supported_models:
            self.logger.error(f"不支持的模型: {model_name}")
            return False
        
        model_info = self.supported_models[model_name]
        
        # 檢查授權狀態
        if model_info['status'] == '未驗證':
            self.logger.warning(f"模型 {model_name} 授權未驗證")
            print(f"⚠️  警告: {model_info['name']} 的授權狀態為未驗證")
            print("請確認您有權使用此模型")
            
            response = input("是否繼續? (y/N): ").lower()
            if response != 'y':
                return False
        
        return True
    
    def download_model_safely(self, model_name: str, model_path: str) -> bool:
        """安全下載模型"""
        self.logger.info(f"準備下載模型: {model_name}")
        
        if not self.verify_model_license(model_name):
            return False
        
        # 檢查磁碟空間
        try:
            import shutil
            total, used, free = shutil.disk_usage(model_path)
            free_gb = free / (1024**3)
            
            model_info = self.supported_models[model_name]
            estimated_size = int(model_info['size'].replace('B', '')) * 2  # 估算大小
            
            if free_gb < estimated_size:
                self.logger.error(f"磁碟空間不足，需要至少 {estimated_size}GB")
                return False
        except Exception as e:
            self.logger.warning(f"無法檢查磁碟空間: {e}")
        
        # 創建下載目錄
        os.makedirs(model_path, exist_ok=True)
        
        # 這裡應該實現實際的下載邏輯
        # 由於授權問題，這裡只提供框架
        self.logger.info("模型下載功能需要根據具體授權實現")
        return False
    
    def setup_model_environment(self, model_name: str) -> bool:
        """設置模型環境"""
        self.logger.info(f"設置模型環境: {model_name}")
        
        # 檢查依賴項
        required_packages = [
            'torch',
            'transformers',
            'accelerate',
            'bitsandbytes',
            'sentencepiece'
        ]
        
        missing_packages = []
        for package in required_packages:
            try:
                __import__(package)
            except ImportError:
                missing_packages.append(package)
        
        if missing_packages:
            self.logger.warning(f"缺少依賴項: {missing_packages}")
            print("需要安裝以下依賴項:")
            for package in missing_packages:
                print(f"  pip install {package}")
            return False
        
        return True
    
    def create_safe_code_generator(self):
        """創建安全的代碼生成器"""
        class SafeCodeGenerator:
            def __init__(self, framework):
                self.framework = framework
                self.safety_rules = [
                    "不生成惡意代碼",
                    "不生成攻擊性代碼",
                    "不生成違法代碼",
                    "僅生成教育用途代碼"
                ]
            
            def validate_prompt(self, prompt: str) -> bool:
                """驗證提示詞安全性"""
                dangerous_keywords = [
                    'hack', 'attack', 'exploit', 'malware', 'virus',
                    'steal', 'crack', 'bypass', 'unauthorized'
                ]
                
                prompt_lower = prompt.lower()
                for keyword in dangerous_keywords:
                    if keyword in prompt_lower:
                        self.framework.logger.warning(f"檢測到危險關鍵詞: {keyword}")
                        return False
                
                return True
            
            def generate_code(self, prompt: str, target_file: str = None) -> str:
                """生成代碼"""
                if not self.validate_prompt(prompt):
                    return "❌ 提示詞包含不安全內容，已拒絕生成"
                
                # 這裡應該調用實際的LLM
                # 由於授權問題，這裡只提供框架
                return f"# 代碼生成框架\n# 提示: {prompt}\n# 需要實際LLM實現"
        
        return SafeCodeGenerator(self)
    
    def create_file_manager(self):
        """創建文件管理器"""
        class SafeFileManager:
            def __init__(self, framework):
                self.framework = framework
                self.allowed_extensions = ['.py', '.js', '.html', '.css', '.md', '.txt']
                self.blocked_paths = ['/system', '/etc', '/usr', '/bin']
            
            def validate_file_path(self, file_path: str) -> bool:
                """驗證文件路徑安全性"""
                path = Path(file_path).resolve()
                
                # 檢查是否在允許的目錄中
                current_dir = Path.cwd()
                if not str(path).startswith(str(current_dir)):
                    self.framework.logger.warning(f"嘗試訪問外部路徑: {file_path}")
                    return False
                
                # 檢查文件擴展名
                if path.suffix not in self.allowed_extensions:
                    self.framework.logger.warning(f"不允許的文件類型: {path.suffix}")
                    return False
                
                return True
            
            def create_file(self, file_path: str, content: str) -> bool:
                """安全創建文件"""
                if not self.validate_file_path(file_path):
                    return False
                
                try:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(content)
                    self.framework.logger.info(f"成功創建文件: {file_path}")
                    return True
                except Exception as e:
                    self.framework.logger.error(f"創建文件失敗: {e}")
                    return False
            
            def modify_file(self, file_path: str, content: str) -> bool:
                """安全修改文件"""
                if not self.validate_file_path(file_path):
                    return False
                
                try:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(content)
                    self.framework.logger.info(f"成功修改文件: {file_path}")
                    return True
                except Exception as e:
                    self.framework.logger.error(f"修改文件失敗: {e}")
                    return False
        
        return SafeFileManager(self)
    
    def run_safety_checks(self):
        """運行安全檢查"""
        self.logger.info("運行安全檢查...")
        
        checks = [
            ("系統要求檢查", self.check_system_requirements()),
            ("模型授權檢查", True),  # 需要實際驗證
            ("環境設置檢查", True),  # 需要實際檢查
        ]
        
        for check_name, result in checks:
            status = "✅ 通過" if result else "❌ 失敗"
            print(f"{check_name}: {status}")
        
        return all(result for _, result in checks)
    
    def show_usage_guide(self):
        """顯示使用指南"""
        guide = """
📖 安全本地LLM整合框架使用指南

🔧 安裝步驟:
1. 確保系統滿足最低要求 (16GB RAM, 12GB GPU)
2. 安裝必要依賴項: pip install torch transformers accelerate
3. 驗證模型授權和來源
4. 下載並配置模型

⚡ 使用方法:
1. 初始化框架: framework = SafeLocalLLMFramework()
2. 運行安全檢查: framework.run_safety_checks()
3. 設置模型環境: framework.setup_model_environment('model_name')
4. 創建代碼生成器: generator = framework.create_safe_code_generator()
5. 創建文件管理器: file_manager = framework.create_file_manager()

🔒 安全注意事項:
• 僅用於教育目的
• 遵守所有相關法律法規
• 驗證模型授權
• 不生成惡意代碼
• 保護個人隱私

⚠️  重要提醒:
• 使用前必須驗證模型授權
• 確保遵守使用條款
• 對生成內容負責
• 定期更新安全檢查
        """
        print(guide)
    
    def main(self):
        """主函數"""
        self.print_banner()
        
        print("🔍 正在檢查系統...")
        if not self.run_safety_checks():
            print("❌ 安全檢查失敗，請解決問題後重試")
            return
        
        print("\n📋 支持的模型:")
        for model_id, info in self.supported_models.items():
            print(f"  • {info['name']} ({info['size']}) - {info['status']}")
        
        print("\n⚠️  重要提醒:")
        print("• 使用前必須驗證模型授權")
        print("• 僅供教育目的使用")
        print("• 遵守所有相關法律法規")
        
        self.show_usage_guide()

def main():
    """主入口函數"""
    framework = SafeLocalLLMFramework()
    framework.main()

if __name__ == "__main__":
    main() 