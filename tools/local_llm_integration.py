#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
本地LLM整合模組 - 僅供教育目的
用於合法的滲透測試學習和漏洞研究
"""

import json
import os
import subprocess
import requests
from datetime import datetime
from typing import Dict, List, Optional
import logging

class LocalLLMIntegration:
    def __init__(self):
        self.logger = self.setup_logger()
        self.llm_models = {}
        self.vulnerability_database = {}
        self.attack_patterns = {}
        
    def setup_logger(self):
        """設置日誌記錄"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('local_llm.log'),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger(__name__)
    
    def check_local_llm_availability(self):
        """檢查本地LLM模型可用性"""
        available_models = []
        
        # 檢查常見的本地LLM路徑
        llm_paths = [
            "~/llama.cpp/main",
            "~/llama.cpp/llama",
            "~/mistral/mistral",
            "~/wizardlm/wizard"
        ]
        
        for path in llm_paths:
            expanded_path = os.path.expanduser(path)
            if os.path.exists(expanded_path):
                available_models.append(expanded_path)
                self.logger.info(f"發現本地LLM: {expanded_path}")
        
        return available_models
    
    def load_vulnerability_database(self):
        """載入漏洞資料庫（僅包含公開資訊）"""
        self.vulnerability_database = {
            "sql_injection": {
                "description": "SQL注入攻擊",
                "patterns": [
                    "' OR '1'='1",
                    "'; DROP TABLE users; --",
                    "' UNION SELECT * FROM users --"
                ],
                "mitigation": "使用參數化查詢，輸入驗證"
            },
            "xss": {
                "description": "跨站腳本攻擊",
                "patterns": [
                    "<script>alert('XSS')</script>",
                    "javascript:alert('XSS')",
                    "<img src=x onerror=alert('XSS')>"
                ],
                "mitigation": "輸出編碼，CSP策略"
            },
            "command_injection": {
                "description": "命令注入攻擊",
                "patterns": [
                    "; ls -la",
                    "| cat /etc/passwd",
                    "&& whoami"
                ],
                "mitigation": "避免使用system()，使用白名單"
            }
        }
        
        self.logger.info("已載入漏洞資料庫")
    
    def generate_attack_scenario(self, target_info: Dict, attack_type: str):
        """生成攻擊場景（僅供教育）"""
        if attack_type not in self.vulnerability_database:
            return None
            
        vuln_info = self.vulnerability_database[attack_type]
        
        scenario = {
            "target": target_info,
            "attack_type": attack_type,
            "description": vuln_info["description"],
            "test_payloads": vuln_info["patterns"],
            "mitigation": vuln_info["mitigation"],
            "risk_level": "HIGH",
            "educational_purpose": True
        }
        
        return scenario
    
    def analyze_vulnerability_patterns(self, target_data: Dict):
        """分析漏洞模式（教育目的）"""
        analysis_results = []
        
        for vuln_type, vuln_info in self.vulnerability_database.items():
            # 模擬漏洞分析
            analysis = {
                "vulnerability_type": vuln_type,
                "description": vuln_info["description"],
                "detected_patterns": vuln_info["patterns"],
                "confidence_score": 0.85,
                "recommended_tests": [
                    f"測試{len(vuln_info['patterns'])}個{attack_type}載荷",
                    "檢查輸入驗證機制",
                    "驗證輸出編碼"
                ],
                "mitigation_strategy": vuln_info["mitigation"]
            }
            analysis_results.append(analysis)
        
        return analysis_results
    
    def create_educational_report(self, target: str, analysis_results: List[Dict]):
        """創建教育報告"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "target": target,
            "purpose": "教育性安全測試",
            "disclaimer": "本報告僅供學習目的，請勿用於未授權的攻擊",
            "analysis_results": analysis_results,
            "recommendations": [
                "定期進行安全審計",
                "實施防禦深度策略",
                "培訓開發人員安全編程",
                "建立安全響應流程"
            ]
        }
        
        return report
    
    def save_educational_report(self, report: Dict, filename: str = None):
        """保存教育報告"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"educational_security_report_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        self.logger.info(f"教育報告已保存: {filename}")
        return filename
    
    def run_educational_analysis(self, target: str):
        """運行教育性安全分析"""
        self.logger.info(f"開始教育性安全分析: {target}")
        
        # 載入漏洞資料庫
        self.load_vulnerability_database()
        
        # 模擬目標資訊收集
        target_info = {
            "url": target,
            "technologies": ["PHP", "MySQL", "Apache"],
            "security_headers": ["X-Frame-Options", "X-XSS-Protection"],
            "analysis_timestamp": datetime.now().isoformat()
        }
        
        # 分析漏洞模式
        analysis_results = self.analyze_vulnerability_patterns(target_info)
        
        # 生成教育報告
        report = self.create_educational_report(target, analysis_results)
        
        # 保存報告
        report_file = self.save_educational_report(report)
        
        self.logger.info("教育性安全分析完成")
        return report_file

def main():
    """主函數 - 僅供教育目的"""
    print("🔒 本地LLM整合模組 - 教育版本")
    print("⚠️  僅供合法的安全學習使用")
    print("=" * 50)
    
    llm_integration = LocalLLMIntegration()
    
    # 檢查本地LLM可用性
    available_models = llm_integration.check_local_llm_availability()
    
    if available_models:
        print(f"✅ 發現 {len(available_models)} 個本地LLM模型")
    else:
        print("⚠️  未發現本地LLM模型")
        print("💡 建議安裝: LLaMA, Mistral, 或 WizardLM")
    
    # 運行教育性分析
    target = input("請輸入目標URL（僅供教育目的）: ")
    
    if target:
        try:
            report_file = llm_integration.run_educational_analysis(target)
            print(f"📊 教育報告已生成: {report_file}")
        except Exception as e:
            print(f"❌ 分析過程中發生錯誤: {e}")
    else:
        print("❌ 未提供目標URL")

if __name__ == "__main__":
    main() 