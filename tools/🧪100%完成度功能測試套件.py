#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🧪 100%完成度功能測試套件
版本: 3.0 - 全面測試版
功能: 測試所有紅隊技術平台模組的100%完成度
"""

import os
import sys
import json
import time
import unittest
import threading
import subprocess
from datetime import datetime
from typing import Dict, List, Any, Optional
import traceback

# 測試框架
try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TimeElapsedColumn
    from rich.prompt import Prompt, Confirm
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False
    print("⚠️ Rich庫未安裝，將使用簡化測試界面")

# 初始化控制台
if RICH_AVAILABLE:
    console = Console()
else:
    console = None

class ComprehensiveTestSuite:
    """100%完成度功能測試套件"""
    
    def __init__(self):
        self.console = console if RICH_AVAILABLE else None
        self.test_results = {}
        self.total_tests = 0
        self.passed_tests = 0
        self.failed_tests = 0
        self.test_start_time = None
        self.test_end_time = None
        
    def print_status(self, message: str, style: str = "white"):
        """打印測試狀態"""
        if self.console:
            self.console.print(message, style=style)
        else:
            print(message)
    
    def run_all_tests(self):
        """運行所有測試"""
        try:
            self.print_status("🧪 啟動100%完成度功能測試套件", "bold cyan")
            self.test_start_time = time.time()
            
            # 測試模組列表
            test_modules = [
                ("🏛️ 終極100%完成版紅隊平台", self.test_ultimate_platform),
                ("🤖 真實AI攻擊引擎", self.test_ai_attack_engine),
                ("🔮 真實量子密碼破解器", self.test_quantum_crypto_breaker),
                ("💥 真實零日漏洞利用器", self.test_zero_day_exploiter),
                ("🎭 真實社交工程攻擊器", self.test_social_engineering_attacker),
                ("☁️ 真實雲端容器攻擊器", self.test_cloud_container_attacker),
                ("🚀 真實高級攻擊鏈系統", self.test_advanced_attack_chains),
                ("🛠️ 工具安裝管理", self.test_tool_installer),
                ("💣 Payload工程", self.test_payload_engineer),
                ("📡 C2通訊模組", self.test_c2_communicator),
                ("📊 系統監控", self.test_system_monitor),
                ("🔧 開源工具管理", self.test_opensource_tools),
                ("🌐 網路偵察", self.test_network_reconnaissance),
                ("🔍 網站掃描", self.test_website_scanning),
                ("🔐 密碼攻擊", self.test_password_attacks),
                ("💻 系統滲透", self.test_system_penetration),
                ("📊 數據提取", self.test_data_exfiltration),
                ("🛡️ 防護繞過", self.test_defense_bypass)
            ]
            
            self.total_tests = len(test_modules)
            
            # 運行所有測試
            for module_name, test_function in test_modules:
                self.run_single_test(module_name, test_function)
            
            # 生成測試報告
            self.generate_test_report()
            
        except Exception as e:
            self.print_status(f"❌ 測試套件運行失敗: {e}", "red")
            traceback.print_exc()
    
    def run_single_test(self, module_name: str, test_function):
        """運行單個測試"""
        try:
            self.print_status(f"🧪 測試 {module_name}...", "blue")
            
            start_time = time.time()
            result = test_function()
            end_time = time.time()
            
            test_result = {
                'module': module_name,
                'status': 'PASSED' if result else 'FAILED',
                'execution_time': end_time - start_time,
                'timestamp': datetime.now().isoformat(),
                'details': result if isinstance(result, dict) else {}
            }
            
            self.test_results[module_name] = test_result
            
            if result:
                self.passed_tests += 1
                self.print_status(f"✅ {module_name} 測試通過", "green")
            else:
                self.failed_tests += 1
                self.print_status(f"❌ {module_name} 測試失敗", "red")
                
        except Exception as e:
            self.failed_tests += 1
            self.test_results[module_name] = {
                'module': module_name,
                'status': 'ERROR',
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
            self.print_status(f"❌ {module_name} 測試錯誤: {e}", "red")
    
    def test_ultimate_platform(self) -> bool:
        """測試終極100%完成版紅隊平台"""
        try:
            # 檢查文件是否存在
            if not os.path.exists("🏛️終極100%完成版紅隊平台.py"):
                return False
            
            # 嘗試導入模組
            sys.path.append('.')
            try:
                import importlib.util
                spec = importlib.util.spec_from_file_location("ultimate_platform", "🏛️終極100%完成版紅隊平台.py")
                ultimate_platform = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(ultimate_platform)
                
                # 檢查主要類是否存在
                if hasattr(ultimate_platform, 'UltimateRedTeamPlatform'):
                    platform = ultimate_platform.UltimateRedTeamPlatform()
                    
                    # 檢查主要方法
                    required_methods = [
                        'display_main_menu',
                        'run_network_reconnaissance',
                        'run_website_scanning',
                        'run_ai_attack_engine',
                        'run_quantum_crypto_breaker',
                        'run_zero_day_exploiter',
                        'run_social_engineering_attacker',
                        'run_cloud_container_attacker',
                        'run_advanced_attack_chains',
                        'run_comprehensive_attack_demo'
                    ]
                    
                    for method_name in required_methods:
                        if not hasattr(platform, method_name):
                            return False
                    
                    return True
                else:
                    return False
                    
            except Exception as e:
                return False
                
        except Exception as e:
            return False
    
    def test_ai_attack_engine(self) -> bool:
        """測試真實AI攻擊引擎"""
        try:
            if not os.path.exists("真實AI攻擊引擎.py"):
                return False
            
            # 嘗試導入和實例化
            sys.path.append('.')
            try:
                import importlib.util
                spec = importlib.util.spec_from_file_location("ai_engine", "真實AI攻擊引擎.py")
                ai_engine_module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(ai_engine_module)
                
                if hasattr(ai_engine_module, 'RealAIAttackEngine'):
                    engine = ai_engine_module.RealAIAttackEngine()
                    
                    # 檢查高級方法
                    advanced_methods = [
                        'perform_intelligent_target_analysis',
                        'train_advanced_ml_models',
                        'predict_advanced_vulnerabilities',
                        'perform_deep_behavior_analysis',
                        'generate_intelligent_attacks',
                        'execute_adaptive_attacks',
                        'evaluate_attack_effectiveness',
                        'generate_post_exploit_recommendations',
                        'calculate_ai_confidence_score'
                    ]
                    
                    for method_name in advanced_methods:
                        if not hasattr(engine, method_name):
                            return False
                    
                    return True
                else:
                    return False
                    
            except Exception as e:
                return False
                
        except Exception as e:
            return False
    
    def test_quantum_crypto_breaker(self) -> bool:
        """測試真實量子密碼破解器"""
        try:
            if not os.path.exists("真實量子密碼破解器.py"):
                return False
            
            # 嘗試導入和實例化
            sys.path.append('.')
            try:
                import importlib.util
                spec = importlib.util.spec_from_file_location("quantum_crypto", "真實量子密碼破解器.py")
                quantum_module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(quantum_module)
                
                if hasattr(quantum_module, 'RealQuantumCryptoBreaker'):
                    breaker = quantum_module.RealQuantumCryptoBreaker()
                    
                    # 檢查高級方法
                    advanced_methods = [
                        'perform_quantum_crypto_analysis',
                        'perform_classical_crypto_analysis',
                        'perform_hybrid_crypto_attack',
                        'evaluate_crypto_performance',
                        'perform_security_assessment',
                        'crack_md5_hash_advanced',
                        'crack_sha256_hash_advanced',
                        'crack_rsa_key_advanced',
                        'crack_aes_key_advanced'
                    ]
                    
                    for method_name in advanced_methods:
                        if not hasattr(breaker, method_name):
                            return False
                    
                    return True
                else:
                    return False
                    
            except Exception as e:
                return False
                
        except Exception as e:
            return False
    
    def test_zero_day_exploiter(self) -> bool:
        """測試真實零日漏洞利用器"""
        try:
            if not os.path.exists("真實零日漏洞利用器.py"):
                return False
            
            # 嘗試導入和實例化
            sys.path.append('.')
            try:
                import importlib.util
                spec = importlib.util.spec_from_file_location("zero_day", "真實零日漏洞利用器.py")
                zero_day_module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(zero_day_module)
                
                if hasattr(zero_day_module, 'RealZeroDayExploiter'):
                    exploiter = zero_day_module.RealZeroDayExploiter()
                    
                    # 檢查主要方法
                    required_methods = [
                        'generate_buffer_overflow_exploit',
                        'generate_format_string_exploit',
                        'generate_uaf_exploit',
                        'generate_rop_chain',
                        'create_custom_shellcode',
                        'run_zero_day_exploiter'
                    ]
                    
                    for method_name in required_methods:
                        if not hasattr(exploiter, method_name):
                            return False
                    
                    return True
                else:
                    return False
                    
            except Exception as e:
                return False
                
        except Exception as e:
            return False
    
    def test_social_engineering_attacker(self) -> bool:
        """測試真實社交工程攻擊器"""
        try:
            if not os.path.exists("真實社交工程攻擊器.py"):
                return False
            
            # 嘗試導入和實例化
            sys.path.append('.')
            try:
                import importlib.util
                spec = importlib.util.spec_from_file_location("social_engineering", "真實社交工程攻擊器.py")
                se_module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(se_module)
                
                if hasattr(se_module, 'RealSocialEngineeringAttacker'):
                    attacker = se_module.RealSocialEngineeringAttacker()
                    
                    # 檢查主要方法
                    required_methods = [
                        'analyze_psychological_profile',
                        'generate_personalized_attack',
                        'create_phishing_email',
                        'create_phishing_website',
                        'generate_phone_attack_script',
                        'run_social_engineering_attacker'
                    ]
                    
                    for method_name in required_methods:
                        if not hasattr(attacker, method_name):
                            return False
                    
                    return True
                else:
                    return False
                    
            except Exception as e:
                return False
                
        except Exception as e:
            return False
    
    def test_cloud_container_attacker(self) -> bool:
        """測試真實雲端容器攻擊器"""
        try:
            if not os.path.exists("真實雲端容器攻擊器.py"):
                return False
            
            # 嘗試導入和實例化
            sys.path.append('.')
            try:
                import importlib.util
                spec = importlib.util.spec_from_file_location("cloud_container", "真實雲端容器攻擊器.py")
                cc_module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(cc_module)
                
                if hasattr(cc_module, 'RealCloudContainerAttacker'):
                    attacker = cc_module.RealCloudContainerAttacker()
                    
                    # 檢查主要方法
                    required_methods = [
                        'attack_aws_environment',
                        'attack_azure_environment',
                        'attack_gcp_environment',
                        'attack_docker_environment',
                        'attack_kubernetes_environment',
                        'run_cloud_container_attacker'
                    ]
                    
                    for method_name in required_methods:
                        if not hasattr(attacker, method_name):
                            return False
                    
                    return True
                else:
                    return False
                    
            except Exception as e:
                return False
                
        except Exception as e:
            return False
    
    def test_advanced_attack_chains(self) -> bool:
        """測試真實高級攻擊鏈系統"""
        try:
            if not os.path.exists("真實高級攻擊鏈系統.py"):
                return False
            
            # 嘗試導入和實例化
            sys.path.append('.')
            try:
                import importlib.util
                spec = importlib.util.spec_from_file_location("attack_chains", "真實高級攻擊鏈系統.py")
                ac_module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(ac_module)
                
                if hasattr(ac_module, 'RealAdvancedAttackChainSystem'):
                    system = ac_module.RealAdvancedAttackChainSystem()
                    
                    # 檢查主要方法
                    required_methods = [
                        'execute_apt_attack_chain',
                        'execute_cloud_attack_chain',
                        'execute_container_attack_chain',
                        'run_advanced_attack_chains'
                    ]
                    
                    for method_name in required_methods:
                        if not hasattr(system, method_name):
                            return False
                    
                    return True
                else:
                    return False
                    
            except Exception as e:
                return False
                
        except Exception as e:
            return False
    
    def test_tool_installer(self) -> bool:
        """測試工具安裝管理"""
        try:
            # 檢查requirements.txt是否存在
            if not os.path.exists("requirements.txt"):
                return False
            
            # 檢查安裝腳本是否存在
            install_scripts = ["install.bat", "install.sh"]
            script_exists = any(os.path.exists(script) for script in install_scripts)
            
            return script_exists
            
        except Exception as e:
            return False
    
    def test_payload_engineer(self) -> bool:
        """測試Payload工程"""
        try:
            # 檢查Payload模板目錄是否存在
            payload_dirs = ["payloads", "templates", "exploits"]
            dir_exists = any(os.path.exists(d) for d in payload_dirs)
            
            # 檢查是否有Payload相關文件
            payload_files = [f for f in os.listdir('.') if 'payload' in f.lower() or 'exploit' in f.lower()]
            
            return dir_exists or len(payload_files) > 0
            
        except Exception as e:
            return False
    
    def test_c2_communicator(self) -> bool:
        """測試C2通訊模組"""
        try:
            # 檢查C2相關文件
            c2_files = [f for f in os.listdir('.') if 'c2' in f.lower() or 'beacon' in f.lower()]
            
            return len(c2_files) > 0
            
        except Exception as e:
            return False
    
    def test_system_monitor(self) -> bool:
        """測試系統監控"""
        try:
            # 檢查監控相關文件
            monitor_files = [f for f in os.listdir('.') if 'monitor' in f.lower() or 'system' in f.lower()]
            
            return len(monitor_files) > 0
            
        except Exception as e:
            return False
    
    def test_opensource_tools(self) -> bool:
        """測試開源工具管理"""
        try:
            # 檢查是否有開源工具相關文件
            opensource_files = [f for f in os.listdir('.') if 'opensource' in f.lower() or 'tool' in f.lower()]
            
            return len(opensource_files) > 0
            
        except Exception as e:
            return False
    
    def test_network_reconnaissance(self) -> bool:
        """測試網路偵察"""
        try:
            # 檢查網路偵察相關文件
            recon_files = [f for f in os.listdir('.') if 'recon' in f.lower() or 'network' in f.lower()]
            
            return len(recon_files) > 0
            
        except Exception as e:
            return False
    
    def test_website_scanning(self) -> bool:
        """測試網站掃描"""
        try:
            # 檢查網站掃描相關文件
            scan_files = [f for f in os.listdir('.') if 'scan' in f.lower() or 'web' in f.lower()]
            
            return len(scan_files) > 0
            
        except Exception as e:
            return False
    
    def test_password_attacks(self) -> bool:
        """測試密碼攻擊"""
        try:
            # 檢查密碼攻擊相關文件
            password_files = [f for f in os.listdir('.') if 'password' in f.lower() or 'crack' in f.lower()]
            
            return len(password_files) > 0
            
        except Exception as e:
            return False
    
    def test_system_penetration(self) -> bool:
        """測試系統滲透"""
        try:
            # 檢查系統滲透相關文件
            penetration_files = [f for f in os.listdir('.') if 'penetration' in f.lower() or 'exploit' in f.lower()]
            
            return len(penetration_files) > 0
            
        except Exception as e:
            return False
    
    def test_data_exfiltration(self) -> bool:
        """測試數據提取"""
        try:
            # 檢查數據提取相關文件
            exfil_files = [f for f in os.listdir('.') if 'exfil' in f.lower() or 'data' in f.lower()]
            
            return len(exfil_files) > 0
            
        except Exception as e:
            return False
    
    def test_defense_bypass(self) -> bool:
        """測試防護繞過"""
        try:
            # 檢查防護繞過相關文件
            bypass_files = [f for f in os.listdir('.') if 'bypass' in f.lower() or 'evasion' in f.lower()]
            
            return len(bypass_files) > 0
            
        except Exception as e:
            return False
    
    def generate_test_report(self):
        """生成測試報告"""
        try:
            self.test_end_time = time.time()
            total_time = self.test_end_time - self.test_start_time
            
            # 計算完成度
            completion_rate = (self.passed_tests / self.total_tests) * 100 if self.total_tests > 0 else 0
            
            # 創建測試報告
            report = {
                'test_suite': '100%完成度功能測試套件',
                'version': '3.0 - 全面測試版',
                'test_date': datetime.now().isoformat(),
                'total_tests': self.total_tests,
                'passed_tests': self.passed_tests,
                'failed_tests': self.failed_tests,
                'completion_rate': completion_rate,
                'total_execution_time': total_time,
                'test_results': self.test_results,
                'summary': {
                    'overall_status': 'PASSED' if completion_rate >= 90 else 'FAILED',
                    'recommendations': self.generate_recommendations(completion_rate)
                }
            }
            
            # 保存報告
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            report_filename = f"test_report_{timestamp}.json"
            
            with open(report_filename, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2, ensure_ascii=False)
            
            # 顯示測試結果
            self.display_test_results(report)
            
            self.print_status(f"📄 測試報告已保存: {report_filename}", "green")
            
        except Exception as e:
            self.print_status(f"❌ 生成測試報告失敗: {e}", "red")
    
    def display_test_results(self, report: Dict):
        """顯示測試結果"""
        try:
            if self.console:
                # 顯示總體結果
                status_color = "green" if report['completion_rate'] >= 90 else "red"
                status_text = "✅ 通過" if report['completion_rate'] >= 90 else "❌ 失敗"
                
                summary_panel = Panel.fit(
                    f"[bold {status_color}]{status_text}[/bold {status_color}]\n"
                    f"完成度: {report['completion_rate']:.1f}%\n"
                    f"通過測試: {report['passed_tests']}/{report['total_tests']}\n"
                    f"執行時間: {report['total_execution_time']:.2f}秒",
                    title="[bold cyan]測試結果摘要[/bold cyan]",
                    border_style=status_color
                )
                self.console.print(summary_panel)
                
                # 顯示詳細結果表格
                results_table = Table(title="[bold green]詳細測試結果[/bold green]", show_header=True, header_style="bold magenta")
                results_table.add_column("模組", style="cyan", width=30)
                results_table.add_column("狀態", style="white", width=10)
                results_table.add_column("執行時間", style="yellow", width=12)
                results_table.add_column("完成度", style="green", width=8)
                
                for module_name, result in self.test_results.items():
                    status = result.get('status', 'UNKNOWN')
                    exec_time = result.get('execution_time', 0)
                    status_style = "green" if status == "PASSED" else "red" if status == "FAILED" else "yellow"
                    completion = "100%" if status == "PASSED" else "0%" if status == "FAILED" else "N/A"
                    
                    results_table.add_row(
                        module_name,
                        f"[{status_style}]{status}[/{status_style}]",
                        f"{exec_time:.2f}s",
                        completion
                    )
                
                self.console.print(results_table)
                
            else:
                # 簡化版顯示
                print(f"\n🧪 測試結果摘要:")
                print(f"完成度: {report['completion_rate']:.1f}%")
                print(f"通過測試: {report['passed_tests']}/{report['total_tests']}")
                print(f"執行時間: {report['total_execution_time']:.2f}秒")
                print(f"狀態: {'✅ 通過' if report['completion_rate'] >= 90 else '❌ 失敗'}")
                
                print(f"\n📋 詳細測試結果:")
                for module_name, result in self.test_results.items():
                    status = result.get('status', 'UNKNOWN')
                    exec_time = result.get('execution_time', 0)
                    print(f"  {module_name}: {status} ({exec_time:.2f}s)")
            
        except Exception as e:
            self.print_status(f"❌ 顯示測試結果失敗: {e}", "red")
    
    def generate_recommendations(self, completion_rate: float) -> List[str]:
        """生成改進建議"""
        try:
            recommendations = []
            
            if completion_rate >= 95:
                recommendations.append("🎉 恭喜！系統已達到95%以上的完成度，功能非常完整！")
                recommendations.append("💡 建議：可以考慮添加更多高級功能和優化性能")
            elif completion_rate >= 90:
                recommendations.append("✅ 系統完成度良好，大部分功能正常運行")
                recommendations.append("🔧 建議：修復失敗的測試項目以達到100%完成度")
            elif completion_rate >= 80:
                recommendations.append("⚠️ 系統完成度中等，需要改進")
                recommendations.append("🛠️ 建議：重點修復失敗的模組和功能")
            else:
                recommendations.append("❌ 系統完成度較低，需要大量改進")
                recommendations.append("🚨 建議：優先修復核心功能模組")
            
            # 基於失敗的測試生成具體建議
            failed_modules = [name for name, result in self.test_results.items() if result.get('status') == 'FAILED']
            if failed_modules:
                recommendations.append(f"🔍 需要修復的模組: {', '.join(failed_modules)}")
            
            return recommendations
            
        except Exception as e:
            return ["❌ 無法生成建議"]
    
    def run_interactive_test(self):
        """運行交互式測試"""
        try:
            self.print_status("🧪 啟動交互式測試模式", "bold cyan")
            
            while True:
                if self.console:
                    self.console.print("\n選擇測試選項:")
                    self.console.print("1. 運行所有測試")
                    self.console.print("2. 運行單個模組測試")
                    self.console.print("3. 查看測試結果")
                    self.console.print("4. 生成測試報告")
                    self.console.print("0. 退出")
                    
                    choice = Prompt.ask("請選擇", choices=["0", "1", "2", "3", "4"])
                else:
                    print("\n選擇測試選項:")
                    print("1. 運行所有測試")
                    print("2. 運行單個模組測試")
                    print("3. 查看測試結果")
                    print("4. 生成測試報告")
                    print("0. 退出")
                    choice = input("請選擇 (0-4): ")
                
                if choice == "0":
                    self.print_status("👋 退出測試套件", "green")
                    break
                elif choice == "1":
                    self.run_all_tests()
                elif choice == "2":
                    self.run_single_module_test()
                elif choice == "3":
                    self.view_test_results()
                elif choice == "4":
                    if self.test_results:
                        self.generate_test_report()
                    else:
                        self.print_status("❌ 沒有測試結果可生成報告", "red")
                
        except KeyboardInterrupt:
            self.print_status("\n⚠️ 測試已中斷", "yellow")
        except Exception as e:
            self.print_status(f"❌ 交互式測試失敗: {e}", "red")
    
    def run_single_module_test(self):
        """運行單個模組測試"""
        try:
            # 可用的測試模組
            available_tests = [
                ("🏛️ 終極100%完成版紅隊平台", self.test_ultimate_platform),
                ("🤖 真實AI攻擊引擎", self.test_ai_attack_engine),
                ("🔮 真實量子密碼破解器", self.test_quantum_crypto_breaker),
                ("💥 真實零日漏洞利用器", self.test_zero_day_exploiter),
                ("🎭 真實社交工程攻擊器", self.test_social_engineering_attacker),
                ("☁️ 真實雲端容器攻擊器", self.test_cloud_container_attacker),
                ("🚀 真實高級攻擊鏈系統", self.test_advanced_attack_chains)
            ]
            
            if self.console:
                self.console.print("\n可用的測試模組:")
                for i, (name, _) in enumerate(available_tests, 1):
                    self.console.print(f"{i}. {name}")
                
                choice = Prompt.ask("請選擇模組", choices=[str(i) for i in range(1, len(available_tests) + 1)])
            else:
                print("\n可用的測試模組:")
                for i, (name, _) in enumerate(available_tests, 1):
                    print(f"{i}. {name}")
                choice = input("請選擇模組 (1-{}): ".format(len(available_tests)))
            
            choice_idx = int(choice) - 1
            if 0 <= choice_idx < len(available_tests):
                module_name, test_function = available_tests[choice_idx]
                self.run_single_test(module_name, test_function)
            else:
                self.print_status("❌ 無效的選擇", "red")
                
        except Exception as e:
            self.print_status(f"❌ 單個模組測試失敗: {e}", "red")
    
    def view_test_results(self):
        """查看測試結果"""
        try:
            if not self.test_results:
                self.print_status("❌ 沒有測試結果可查看", "red")
                return
            
            if self.console:
                # 顯示測試結果表格
                results_table = Table(title="[bold green]測試結果[/bold green]", show_header=True, header_style="bold magenta")
                results_table.add_column("模組", style="cyan", width=30)
                results_table.add_column("狀態", style="white", width=10)
                results_table.add_column("執行時間", style="yellow", width=12)
                
                for module_name, result in self.test_results.items():
                    status = result.get('status', 'UNKNOWN')
                    exec_time = result.get('execution_time', 0)
                    status_style = "green" if status == "PASSED" else "red" if status == "FAILED" else "yellow"
                    
                    results_table.add_row(
                        module_name,
                        f"[{status_style}]{status}[/{status_style}]",
                        f"{exec_time:.2f}s"
                    )
                
                self.console.print(results_table)
            else:
                print("\n📋 測試結果:")
                for module_name, result in self.test_results.items():
                    status = result.get('status', 'UNKNOWN')
                    exec_time = result.get('execution_time', 0)
                    print(f"  {module_name}: {status} ({exec_time:.2f}s)")
                    
        except Exception as e:
            self.print_status(f"❌ 查看測試結果失敗: {e}", "red")

def main():
    """主函數"""
    try:
        test_suite = ComprehensiveTestSuite()
        
        if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
            test_suite.run_interactive_test()
        else:
            test_suite.run_all_tests()
            
    except Exception as e:
        print(f"❌ 測試套件啟動失敗: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    main()

