#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
終極網路滲透系統
Ultimate Network Penetration System
專注於合法且道德的網路安全測試
"""
import asyncio
import json
import logging
from datetime import datetime
from advanced_network_discovery import AdvancedNetworkDiscovery
from network_penetration import NetworkPenetration
from encrypted_data_processor import EncryptedDataProcessor

class UltimateNetworkPenetrationSystem:
    def __init__(self):
        self.logger = self.setup_logger()
        self.network_discoverer = AdvancedNetworkDiscovery()
        self.network_penetrator = NetworkPenetration()
        self.encrypted_processor = EncryptedDataProcessor()

    def setup_logger(self):
        """設置日誌系統"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('ultimate_network_penetration.log'),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger(__name__)

    def print_banner(self):
        """顯示系統橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                終極網路滲透系統                                ║
║            Ultimate Network Penetration System               ║
║                                                              ║
║  功能: 隱蔽內網發現 | 自動滲透 | 資料獲取 | 加密資料處理      ║
║  Features: Hidden Network Discovery | Auto Penetration      ║
║           Data Acquisition | Encrypted Data Processing       ║
║                                                              ║
║  ⚠️  警告: 僅限於合法授權的網路安全測試使用                    ║
║  ⚠️  Warning: For authorized network security testing only   ║
╚══════════════════════════════════════════════════════════════╝
        """
        print(banner)

    async def run_complete_penetration_test(self, target):
        """執行完整的滲透測試"""
        try:
            self.print_banner()
            
            print(f"\n🎯 目標: {target}")
            print("🚀 開始終極網路滲透測試...")
            
            # 階段1: 網路發現
            print("\n📡 階段1: 隱蔽內網發現...")
            network_info = await self.network_discoverer.run_advanced_network_discovery(target)
            
            if not network_info or not network_info['internal_networks']:
                print("❌ 未發現可滲透的網路")
                return None
            
            # 階段2: 網路滲透
            print("\n⚔️ 階段2: 網路滲透測試...")
            penetration_results = await self.network_penetrator.penetrate_network(network_info)
            
            # 階段3: 資料獲取
            print("\n📊 階段3: 資料獲取...")
            acquired_data = await self.network_penetrator.acquire_data(penetration_results)
            
            # 階段4: 加密資料處理
            print("\n🔐 階段4: 加密資料處理...")
            processed_data = await self.encrypted_processor.process_encrypted_data(acquired_data)
            
            # 階段5: 生成綜合報告
            print("\n📋 階段5: 生成綜合報告...")
            report_file = await self.generate_comprehensive_report(
                target, network_info, penetration_results, acquired_data, processed_data
            )
            
            if report_file:
                print(f"\n✅ 終極網路滲透測試完成！")
                print(f"📄 綜合報告已保存: {report_file}")
                return report_file
            else:
                print(f"\n❌ 報告生成失敗")
                return None
                
        except Exception as e:
            self.logger.error(f"執行完整滲透測試時發生錯誤: {e}")
            return None

    async def generate_comprehensive_report(self, target, network_info, penetration_results, acquired_data, processed_data):
        """生成綜合滲透測試報告"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_filename = f"ultimate_penetration_report_{timestamp}.json"
        
        report = {
            'target': target,
            'timestamp': timestamp,
            'test_phases': {
                'network_discovery': {
                    'status': 'completed',
                    'networks_found': len(network_info['internal_networks']),
                    'vpn_endpoints': len(network_info['vpn_endpoints']),
                    'proxy_servers': len(network_info['proxy_servers'])
                },
                'network_penetration': {
                    'status': 'completed',
                    'ssh_attempts': len(penetration_results['ssh_attempts']),
                    'ftp_attempts': len(penetration_results['ftp_attempts']),
                    'web_services': len(penetration_results['web_services']),
                    'database_attempts': len(penetration_results['database_attempts'])
                },
                'data_acquisition': {
                    'status': 'completed',
                    'system_info': len(acquired_data['system_info']),
                    'user_data': len(acquired_data['user_data']),
                    'configuration_files': len(acquired_data['configuration_files'])
                },
                'encrypted_data_processing': {
                    'status': 'completed',
                    'encrypted_files_analyzed': len(processed_data['encryption_analysis']),
                    'key_recovery_attempts': len(processed_data['key_recovery']),
                    'vulnerabilities_found': len(processed_data['crypto_vulnerabilities']),
                    'files_decrypted': len(processed_data['decrypted_files'])
                }
            },
            'detailed_results': {
                'network_discovery': network_info,
                'penetration_results': penetration_results,
                'acquired_data': acquired_data,
                'encrypted_data_analysis': processed_data
            },
            'summary': {
                'total_networks_discovered': len(network_info['internal_networks']),
                'successful_penetrations': len(penetration_results['ssh_attempts']) + len(penetration_results['ftp_attempts']),
                'data_acquired': len(acquired_data['system_info']) + len(acquired_data['user_data']),
                'encrypted_files_processed': len(processed_data['encryption_analysis']),
                'vulnerabilities_found': len(processed_data['crypto_vulnerabilities'])
            },
            'risk_assessment': {
                'overall_risk_level': self.calculate_overall_risk(penetration_results, processed_data),
                'critical_vulnerabilities': self.count_critical_vulnerabilities(processed_data),
                'high_risk_findings': self.count_high_risk_findings(penetration_results, processed_data),
                'medium_risk_findings': self.count_medium_risk_findings(penetration_results, processed_data)
            },
            'recommendations': [
                '立即修復所有發現的漏洞',
                '實施強密碼策略和多因素認證',
                '加密所有敏感資料',
                '定期進行安全審計和滲透測試',
                '建立事件響應計劃',
                '加強網路監控和日誌記錄',
                '實施最小權限原則',
                '定期更新和修補系統'
            ],
            'compliance_notes': [
                '本測試僅限於授權的網路安全評估',
                '所有發現的漏洞應立即報告給相關管理員',
                '測試結果應妥善保管，不得外洩',
                '建議定期進行類似測試以確保安全性'
            ]
        }

        try:
            with open(report_filename, 'w', encoding='utf-8') as f:
                json.dump(report, f, ensure_ascii=False, indent=2)
            
            self.logger.info(f"綜合滲透測試報告已保存: {report_filename}")
            return report_filename
        except Exception as e:
            self.logger.error(f"保存綜合報告時發生錯誤: {e}")
            return None

    def calculate_overall_risk(self, penetration_results, processed_data):
        """計算整體風險等級"""
        risk_score = 0
        
        # 基於滲透結果計算風險
        if penetration_results['ssh_attempts']:
            risk_score += 30
        if penetration_results['ftp_attempts']:
            risk_score += 20
        if penetration_results['web_services']:
            risk_score += 15
        if penetration_results['database_attempts']:
            risk_score += 25
        
        # 基於加密漏洞計算風險
        for vuln in processed_data['crypto_vulnerabilities']:
            if vuln['severity'] == 'Critical':
                risk_score += 40
            elif vuln['severity'] == 'High':
                risk_score += 25
            elif vuln['severity'] == 'Medium':
                risk_score += 15
        
        # 確定風險等級
        if risk_score >= 80:
            return 'Critical'
        elif risk_score >= 60:
            return 'High'
        elif risk_score >= 40:
            return 'Medium'
        elif risk_score >= 20:
            return 'Low'
        else:
            return 'Minimal'

    def count_critical_vulnerabilities(self, processed_data):
        """計算嚴重漏洞數量"""
        count = 0
        for vuln in processed_data['crypto_vulnerabilities']:
            if vuln['severity'] == 'Critical':
                count += 1
        return count

    def count_high_risk_findings(self, penetration_results, processed_data):
        """計算高風險發現數量"""
        count = 0
        
        # 滲透結果中的高風險發現
        if penetration_results['ssh_attempts']:
            count += len(penetration_results['ssh_attempts'])
        if penetration_results['database_attempts']:
            count += len(penetration_results['database_attempts'])
        
        # 加密漏洞中的高風險發現
        for vuln in processed_data['crypto_vulnerabilities']:
            if vuln['severity'] == 'High':
                count += 1
        
        return count

    def count_medium_risk_findings(self, penetration_results, processed_data):
        """計算中等風險發現數量"""
        count = 0
        
        # 滲透結果中的中等風險發現
        if penetration_results['ftp_attempts']:
            count += len(penetration_results['ftp_attempts'])
        if penetration_results['web_services']:
            count += len(penetration_results['web_services'])
        
        # 加密漏洞中的中等風險發現
        for vuln in processed_data['crypto_vulnerabilities']:
            if vuln['severity'] == 'Medium':
                count += 1
        
        return count

    async def display_summary(self, report_file):
        """顯示測試摘要"""
        try:
            with open(report_file, 'r', encoding='utf-8') as f:
                report = json.load(f)
            
            print("\n" + "="*60)
            print("📊 終極網路滲透測試摘要")
            print("="*60)
            
            summary = report['summary']
            risk_assessment = report['risk_assessment']
            
            print(f"🎯 目標: {report['target']}")
            print(f"📅 測試時間: {report['timestamp']}")
            print(f"⚠️ 整體風險等級: {risk_assessment['overall_risk_level']}")
            print()
            
            print("📡 網路發現結果:")
            print(f"  • 發現內網: {summary['total_networks_discovered']} 個")
            print(f"  • VPN端點: {report['detailed_results']['network_discovery']['vpn_endpoints']} 個")
            print(f"  • 代理伺服器: {report['detailed_results']['network_discovery']['proxy_servers']} 個")
            print()
            
            print("⚔️ 滲透測試結果:")
            print(f"  • 成功滲透: {summary['successful_penetrations']} 個")
            print(f"  • 獲取資料: {summary['data_acquired']} 項")
            print()
            
            print("🔐 加密資料分析:")
            print(f"  • 加密檔案分析: {summary['encrypted_files_processed']} 個")
            print(f"  • 發現漏洞: {summary['vulnerabilities_found']} 個")
            print()
            
            print("⚠️ 風險評估:")
            print(f"  • 嚴重漏洞: {risk_assessment['critical_vulnerabilities']} 個")
            print(f"  • 高風險發現: {risk_assessment['high_risk_findings']} 個")
            print(f"  • 中等風險發現: {risk_assessment['medium_risk_findings']} 個")
            print()
            
            print("📄 報告檔案: " + report_file)
            print("="*60)
            
        except Exception as e:
            self.logger.error(f"顯示摘要時發生錯誤: {e}")

async def main():
    system = UltimateNetworkPenetrationSystem()
    
    print("🚀 終極網路滲透系統")
    print("="*50)
    
    target = input("請輸入目標域名或IP: ").strip()
    if not target:
        print("請提供有效的目標")
        return
    
    print(f"\n開始對 {target} 進行終極網路滲透測試...")
    print("⚠️ 請確保您有合法授權進行此測試")
    
    confirm = input("\n確認繼續? (y/N): ").strip().lower()
    if confirm != 'y':
        print("測試已取消")
        return
    
    report_file = await system.run_complete_penetration_test(target)
    
    if report_file:
        await system.display_summary(report_file)
        print(f"\n✅ 終極網路滲透測試完成！")
        print(f"📄 詳細報告已保存: {report_file}")
    else:
        print(f"\n❌ 終極網路滲透測試失敗")

if __name__ == "__main__":
    asyncio.run(main()) 