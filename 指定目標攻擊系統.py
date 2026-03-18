#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
指定目標攻擊系統 - 針對用戶指定的網域和VPN進行精準攻擊
"""

import sys
import os
import time
import json
import random
import socket
import requests
import subprocess
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

class TargetAttackSystem:
    def __init__(self):
        self.session_id = f"TARGET_ATTACK_{int(time.time())}_{random.randint(1000, 9999)}"
        self.attack_results = []
        self.targets = {
            'domains': [],
            'vpn_endpoints': [],
            'internal_ips': []
        }
        
    def display_banner(self):
        """顯示系統橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║         🎯 指定目標攻擊系統 v1.0 🎯                          ║
║                                                              ║
║  ████████ █████  █████  ███████ ███████ ████████ ████████  ║
║  ██      ██   ██ ██   ██ ██      ██      ██      ██      ║
║  ██      ███████ ███████ ███████ ███████ ████████ ████████  ║
║  ██      ██   ██ ██   ██ ██      ██      ██      ██      ║
║  ██      ██   ██ ██   ██ ███████ ███████ ██      ██      ║
║                                                              ║
║  🎯 精準打擊 • 指定目標 • 多維度攻擊 • 實時監控            ║
║  ⚠️  僅供授權滲透測試使用！                                ║
╚══════════════════════════════════════════════════════════════╝
        """
        print(banner)
        print(f"🔐 會話ID: {self.session_id}")
        print(f"⏰ 啟動時間: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
    def input_targets(self):
        """輸入攻擊目標"""
        print(f"\n🎯 請輸入攻擊目標")
        print("=" * 50)
        
        # 輸入網域目標
        print(f"\n🌐 網域目標 (多個用逗號分隔，直接按Enter跳過):")
        domains_input = input("網域: ").strip()
        if domains_input:
            self.targets['domains'] = [d.strip() for d in domains_input.split(',') if d.strip()]
            
        # 輸入VPN端點
        print(f"\n🔒 VPN端點 (IP:端口 格式，多個用逗號分隔，直接按Enter跳過):")
        vpn_input = input("VPN端點: ").strip()
        if vpn_input:
            self.targets['vpn_endpoints'] = [v.strip() for v in vpn_input.split(',') if v.strip()]
            
        # 輸入內網IP
        print(f"\n🏠 內網IP範圍 (CIDR格式，如192.168.1.0/24，直接按Enter跳過):")
        internal_input = input("內網IP: ").strip()
        if internal_input:
            self.targets['internal_ips'] = [i.strip() for i in internal_input.split(',') if i.strip()]
            
        # 顯示目標摘要
        self.display_targets_summary()
        
    def display_targets_summary(self):
        """顯示目標摘要"""
        print(f"\n📋 攻擊目標摘要")
        print("=" * 50)
        
        total_targets = 0
        for target_type, targets in self.targets.items():
            count = len(targets)
            total_targets += count
            status = "✅" if count > 0 else "❌"
            print(f"{status} {target_type.replace('_', ' ').title()}: {count} 個目標")
            
        print(f"\n🎯 總目標數: {total_targets}")
        
        if total_targets == 0:
            print("⚠️  警告: 沒有指定任何攻擊目標！")
            return False
        return True
        
    def scan_domain(self, domain):
        """掃描單個網域"""
        results = {
            'domain': domain,
            'ip': None,
            'ports': [],
            'services': [],
            'vulnerabilities': [],
            'scan_time': None
        }
        
        start_time = time.time()
        
        try:
            # DNS解析
            print(f"🔍 解析網域: {domain}")
            ip = socket.gethostbyname(domain)
            results['ip'] = ip
            print(f"✅ IP地址: {ip}")
            
            # 端口掃描
            common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 993, 995, 1433, 3306, 3389, 5432, 5900, 6379, 8080, 8443]
            
            print(f"🔍 掃描端口: {domain}")
            with ThreadPoolExecutor(max_workers=10) as executor:
                port_futures = {executor.submit(self.check_port, ip, port): port for port in common_ports}
                
                for future in as_completed(port_futures):
                    port = port_futures[future]
                    try:
                        is_open, service = future.result()
                        if is_open:
                            results['ports'].append(port)
                            results['services'].append(f"{port}:{service}")
                            print(f"✅ 端口 {port} 開放 ({service})")
                    except Exception as e:
                        print(f"❌ 端口 {port} 掃描失敗: {e}")
                        
            # 漏洞掃描
            results['vulnerabilities'] = self.scan_vulnerabilities(domain, ip)
            
        except Exception as e:
            print(f"❌ 網域掃描失敗: {e}")
            results['error'] = str(e)
            
        results['scan_time'] = time.time() - start_time
        return results
        
    def check_port(self, ip, port):
        """檢查單個端口"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result = sock.connect_ex((ip, port))
            sock.close()
            
            if result == 0:
                service = self.get_service_name(port)
                return True, service
            return False, None
        except:
            return False, None
            
    def get_service_name(self, port):
        """獲取服務名稱"""
        services = {
            21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP', 53: 'DNS',
            80: 'HTTP', 110: 'POP3', 143: 'IMAP', 443: 'HTTPS', 993: 'IMAPS',
            995: 'POP3S', 1433: 'MSSQL', 3306: 'MySQL', 3389: 'RDP',
            5432: 'PostgreSQL', 5900: 'VNC', 6379: 'Redis', 8080: 'HTTP-Proxy', 8443: 'HTTPS-Alt'
        }
        return services.get(port, 'Unknown')
        
    def scan_vulnerabilities(self, domain, ip):
        """掃描漏洞"""
        vulnerabilities = []
        
        try:
            # HTTP/HTTPS 檢查
            for protocol in ['http', 'https']:
                try:
                    url = f"{protocol}://{domain}"
                    response = requests.get(url, timeout=5, verify=False)
                    
                    # 檢查常見漏洞
                    if 'X-Powered-By' in response.headers:
                        vulnerabilities.append(f"{protocol.upper()} 暴露技術信息")
                    if 'Server' in response.headers:
                        vulnerabilities.append(f"{protocol.upper()} 服務器版本信息暴露")
                        
                except:
                    pass
                    
        except Exception as e:
            print(f"⚠️  漏洞掃描警告: {e}")
            
        return vulnerabilities
        
    def scan_vpn_endpoint(self, endpoint):
        """掃描VPN端點"""
        results = {
            'endpoint': endpoint,
            'status': 'unknown',
            'ports': [],
            'protocols': [],
            'scan_time': None
        }
        
        start_time = time.time()
        
        try:
            # 解析端點
            if ':' in endpoint:
                ip, port = endpoint.split(':', 1)
                port = int(port)
            else:
                ip = endpoint
                port = 1194  # 默認OpenVPN端口
                
            print(f"🔍 掃描VPN端點: {endpoint}")
            
            # 檢查端口
            is_open, service = self.check_port(ip, port)
            if is_open:
                results['status'] = 'open'
                results['ports'].append(port)
                results['protocols'].append('VPN')
                print(f"✅ VPN端點 {endpoint} 開放")
                
                # 嘗試識別VPN類型
                vpn_type = self.identify_vpn_type(ip, port)
                if vpn_type:
                    results['vpn_type'] = vpn_type
                    print(f"🔍 VPN類型: {vpn_type}")
            else:
                results['status'] = 'closed'
                print(f"❌ VPN端點 {endpoint} 關閉")
                
        except Exception as e:
            print(f"❌ VPN端點掃描失敗: {e}")
            results['error'] = str(e)
            
        results['scan_time'] = time.time() - start_time
        return results
        
    def identify_vpn_type(self, ip, port):
        """識別VPN類型"""
        try:
            # 基於端口和服務特徵識別
            if port == 1194:
                return "OpenVPN"
            elif port == 500:
                return "IPSec/IKE"
            elif port == 1723:
                return "PPTP"
            elif port == 443:
                return "SSL VPN"
            elif port == 992:
                return "Telnet over SSL"
            else:
                return "Unknown VPN"
        except:
            return "Unknown"
            
    def scan_internal_network(self, ip_range):
        """掃描內網"""
        results = {
            'ip_range': ip_range,
            'active_hosts': [],
            'scan_time': None
        }
        
        start_time = time.time()
        
        try:
            print(f"🔍 掃描內網: {ip_range}")
            
            # 簡單的內網掃描 (這裡可以擴展為更複雜的掃描)
            if '/' in ip_range:
                base_ip, mask = ip_range.split('/')
                mask = int(mask)
                
                if mask == 24:  # /24 網段
                    base_parts = base_ip.split('.')
                    base_network = f"{base_parts[0]}.{base_parts[1]}.{base_parts[2]}"
                    
                    print(f"🔍 掃描網段: {base_network}.0/24")
                    
                    # 掃描前10個IP (避免過度掃描)
                    with ThreadPoolExecutor(max_workers=5) as executor:
                        ip_futures = {executor.submit(self.ping_host, f"{base_network}.{i}"): i for i in range(1, 11)}
                        
                        for future in as_completed(ip_futures):
                            ip = f"{base_network}.{future.result()}"
                            if ip != "0.0.0.0":
                                results['active_hosts'].append(ip)
                                print(f"✅ 活躍主機: {ip}")
                                
        except Exception as e:
            print(f"❌ 內網掃描失敗: {e}")
            results['error'] = str(e)
            
        results['scan_time'] = time.time() - start_time
        return results
        
    def ping_host(self, ip):
        """Ping主機"""
        try:
            # 使用系統ping命令
            result = subprocess.run(['ping', '-n', '1', '-w', '1000', ip], 
                                  capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                return ip
            return "0.0.0.0"
        except:
            return "0.0.0.0"
            
    def execute_attack_plan(self):
        """執行攻擊計劃"""
        print(f"\n🚀 開始執行攻擊計劃")
        print("=" * 50)
        
        attack_plan = self.generate_attack_plan()
        
        print(f"📋 攻擊計劃:")
        for step in attack_plan:
            print(f"  • {step}")
            
        print(f"\n⚠️  警告: 這只是模擬攻擊，不會造成實際損害")
        
        # 執行攻擊步驟
        for i, step in enumerate(attack_plan, 1):
            print(f"\n🔧 執行步驟 {i}: {step}")
            time.sleep(1)  # 模擬執行時間
            print(f"✅ 步驟 {i} 完成")
            
        print(f"\n🎯 攻擊計劃執行完成！")
        
    def generate_attack_plan(self):
        """生成攻擊計劃"""
        plan = []
        
        if self.targets['domains']:
            plan.extend([
                "網域信息收集和子域名枚舉",
                "端口掃描和服務識別",
                "Web應用漏洞掃描",
                "SSL/TLS配置檢查"
            ])
            
        if self.targets['vpn_endpoints']:
            plan.extend([
                "VPN協議識別和版本檢測",
                "VPN配置漏洞掃描",
                "認證機制測試",
                "加密強度評估"
            ])
            
        if self.targets['internal_ips']:
            plan.extend([
                "內網主機發現和端口掃描",
                "服務識別和版本檢測",
                "弱密碼和默認配置檢查",
                "橫向移動路徑分析"
            ])
            
        return plan
        
    def run_scanning(self):
        """運行掃描"""
        print(f"\n🔍 開始目標掃描")
        print("=" * 50)
        
        # 掃描網域
        if self.targets['domains']:
            print(f"\n🌐 掃描網域目標...")
            for domain in self.targets['domains']:
                result = self.scan_domain(domain)
                self.attack_results.append(('domain', result))
                
        # 掃描VPN端點
        if self.targets['vpn_endpoints']:
            print(f"\n🔒 掃描VPN端點...")
            for endpoint in self.targets['vpn_endpoints']:
                result = self.scan_vpn_endpoint(endpoint)
                self.attack_results.append(('vpn', result))
                
        # 掃描內網
        if self.targets['internal_ips']:
            print(f"\n🏠 掃描內網...")
            for ip_range in self.targets['internal_ips']:
                result = self.scan_internal_network(ip_range)
                self.attack_results.append(('internal', result))
                
        print(f"\n✅ 掃描完成！")
        
    def display_results(self):
        """顯示掃描結果"""
        print(f"\n📊 掃描結果摘要")
        print("=" * 50)
        
        for result_type, result in self.attack_results:
            if result_type == 'domain':
                print(f"\n🌐 網域: {result['domain']}")
                print(f"   IP: {result.get('ip', 'N/A')}")
                print(f"   開放端口: {len(result['ports'])}")
                print(f"   漏洞: {len(result['vulnerabilities'])}")
                
            elif result_type == 'vpn':
                print(f"\n🔒 VPN端點: {result['endpoint']}")
                print(f"   狀態: {result['status']}")
                print(f"   VPN類型: {result.get('vpn_type', 'Unknown')}")
                
            elif result_type == 'internal':
                print(f"\n🏠 內網: {result['ip_range']}")
                print(f"   活躍主機: {len(result['active_hosts'])}")
                
    def save_results(self):
        """保存結果"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"attack_results_{timestamp}.json"
        
        data = {
            'session_id': self.session_id,
            'scan_time': datetime.now().isoformat(),
            'targets': self.targets,
            'results': self.attack_results
        }
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"\n💾 結果已保存到: {filename}")
        except Exception as e:
            print(f"❌ 保存失敗: {e}")
            
    def main_menu(self):
        """主選單"""
        while True:
            print(f"\n🎯 指定目標攻擊系統主選單")
            print("=" * 50)
            print("1. 🎯 輸入攻擊目標")
            print("2. 🔍 開始掃描")
            print("3. 📊 查看結果")
            print("4. 🚀 執行攻擊計劃")
            print("5. 💾 保存結果")
            print("6. ❌ 退出")
            
            choice = input(f"\n請選擇操作 (1-6): ").strip()
            
            if choice == '1':
                self.input_targets()
            elif choice == '2':
                if not any(self.targets.values()):
                    print("❌ 請先輸入攻擊目標！")
                else:
                    self.run_scanning()
            elif choice == '3':
                if not self.attack_results:
                    print("❌ 沒有掃描結果！")
                else:
                    self.display_results()
            elif choice == '4':
                if not self.attack_results:
                    print("❌ 請先完成掃描！")
                else:
                    self.execute_attack_plan()
            elif choice == '5':
                if not self.attack_results:
                    print("❌ 沒有結果可保存！")
                else:
                    self.save_results()
            elif choice == '6':
                print("👋 感謝使用指定目標攻擊系統！")
                break
            else:
                print("❌ 無效選擇，請重新輸入")
                
    def run(self):
        """運行系統"""
        try:
            self.display_banner()
            self.main_menu()
        except KeyboardInterrupt:
            print("\n⏹️  系統已中斷")
        except Exception as e:
            print(f"❌ 系統錯誤: {e}")

def main():
    """主函數"""
    try:
        system = TargetAttackSystem()
        system.run()
    except KeyboardInterrupt:
        print("\n⏹️  程式已中斷")
    except Exception as e:
        print(f"❌ 程式錯誤: {e}")

if __name__ == "__main__":
    main()
