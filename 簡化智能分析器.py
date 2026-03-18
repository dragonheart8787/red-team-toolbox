#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
簡化智能分析器 - 根據網域內容和功能智能掃描VPN端點和內網網址
"""

import sys
import os
import socket
import time
import json

class SimpleIntelligentAnalyzer:
    def __init__(self):
        self.discovered_targets = {
            'vpn_endpoints': [],
            'internal_networks': [],
            'related_domains': [],
            'subdomains': [],
            'ip_ranges': [],
            'network_services': []
        }
        
    def display_banner(self):
        """顯示簡化智能分析器橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║              🧠 簡化智能分析器 v1.0 🧠                        ║
║                                                              ║
║  ██╗███╗   ██╗████████╗███████╗██╗  ██╗ █████╗ ███╗   ███╗ ║
║  ██║████╗  ██║╚══██╔══╝██╔════╝██║  ██║██╔══██╗████╗ ████║ ║
║  ██║██╔██╗ ██║   ██║   █████╗  ███████║███████║██╔████╔██║ ║
║  ██║██║╚██╗██║   ██║   ██╔══╝  ██╔══██║██╔══██║██║╚██╔╝██║ ║
║  ██║██║ ╚████║   ██║   ███████╗██║  ██║██║  ██║██║ ╚═╝ ██║ ║
║  ╚═╝╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚═╝ ║
║                                                              ║
║  [bold green]🎯 智能分析網域內容 • 自動發現VPN和內網目標[/bold green]        ║
║  [bold red]⚠️  僅供授權滲透測試使用！[/bold red]                        ║
╚══════════════════════════════════════════════════════════════╝
        """
        print(banner)
        
    def analyze_domain_description(self, description):
        """分析用戶描述的網域內容和功能"""
        print(f"\n🔍 分析網域描述: {description}")
        
        # 提取關鍵詞
        keywords = self.extract_keywords(description)
        print(f"📝 提取關鍵詞: {', '.join(keywords)}")
        
        # 分析網域類型
        domain_type = self.classify_domain_type(description, keywords)
        print(f"🏷️  網域類型: {domain_type}")
        
        return keywords, domain_type
        
    def extract_keywords(self, description):
        """從描述中提取關鍵詞"""
        # 常見的VPN、內網、企業相關關鍵詞
        vpn_keywords = ['vpn', '遠程', '遠程辦公', '在家辦公', '虛擬專用網', '企業網', '內網', '外網']
        enterprise_keywords = ['企業', '公司', '集團', '組織', '機構', '政府', '學校', '醫院']
        network_keywords = ['網路', '網絡', '連接', '接入', '登入', '登錄', '門戶', '平台']
        security_keywords = ['安全', '認證', '授權', '登入', '登錄', '密碼', '帳號', '用戶']
        
        all_keywords = vpn_keywords + enterprise_keywords + network_keywords + security_keywords
        
        # 提取匹配的關鍵詞
        found_keywords = []
        description_lower = description.lower()
        
        for keyword in all_keywords:
            if keyword in description_lower:
                found_keywords.append(keyword)
                
        return found_keywords
        
    def classify_domain_type(self, description, keywords):
        """分類網域類型"""
        description_lower = description.lower()
        
        if any(word in description_lower for word in ['vpn', '遠程', '在家辦公']):
            return "VPN服務提供商"
        elif any(word in description_lower for word in ['企業', '公司', '集團']):
            return "企業門戶"
        elif any(word in description_lower for word in ['政府', '機構', '組織']):
            return "政府機構"
        elif any(word in description_lower for word in ['學校', '大學', '教育']):
            return "教育機構"
        elif any(word in description_lower for word in ['醫院', '醫療', '健康']):
            return "醫療機構"
        elif any(word in description_lower for word in ['銀行', '金融', '支付']):
            return "金融機構"
        else:
            return "一般網站"
            
    def intelligent_target_discovery(self, base_domain, description):
        """智能目標發現"""
        print(f"\n🚀 開始智能目標發現")
        print(f"基礎網域: {base_domain}")
        
        try:
            # 分析網域描述
            print("🔍 分析網域描述...")
            keywords, domain_type = self.analyze_domain_description(description)
            
            # 智能子域名枚舉
            print("🔍 智能子域名枚舉...")
            subdomains = self.intelligent_subdomain_enumeration(base_domain, domain_type, keywords)
            
            # VPN端點發現
            print("🔍 VPN端點發現...")
            vpn_targets = self.discover_vpn_endpoints(base_domain, subdomains, domain_type)
            
            # 內網網址發現
            print("🔍 內網網址發現...")
            internal_targets = self.discover_internal_networks(base_domain, subdomains, domain_type)
            
            # 相關網域發現
            print("🔍 相關網域發現...")
            related_domains = self.discover_related_domains(base_domain, domain_type, keywords)
            
            # 整合結果
            self.integrate_discovery_results(subdomains, vpn_targets, internal_targets, related_domains)
            
            # 顯示發現結果
            self.display_discovery_results()
            
        except Exception as e:
            print(f"❌ 智能目標發現失敗: {e}")
            
    def intelligent_subdomain_enumeration(self, base_domain, domain_type, keywords):
        """智能子域名枚舉"""
        print(f"\n🔍 智能子域名枚舉")
        
        # 根據網域類型和關鍵詞生成相關子域名
        relevant_subdomains = self.generate_relevant_subdomains(domain_type, keywords)
        
        # 常見子域名
        common_subdomains = [
            'www', 'mail', 'ftp', 'admin', 'portal', 'login', 'vpn', 'remote',
            'internal', 'intranet', 'extranet', 'corp', 'office', 'work',
            'secure', 'auth', 'sso', 'api', 'app', 'mobile', 'webmail'
        ]
        
        # 合併所有子域名
        all_subdomains = list(set(relevant_subdomains + common_subdomains))
        
        discovered_subdomains = []
        
        print(f"掃描 {len(all_subdomains)} 個子域名...")
        
        for subdomain in all_subdomains:
            try:
                full_domain = f"{subdomain}.{base_domain}"
                ip_address = socket.gethostbyname(full_domain)
                
                discovered_subdomains.append({
                    'subdomain': subdomain,
                    'full_domain': full_domain,
                    'ip_address': ip_address,
                    'type': self.classify_subdomain_type(subdomain, domain_type)
                })
                
                print(f"✅ 發現: {full_domain} -> {ip_address}")
                
            except socket.gaierror:
                pass
            except Exception as e:
                pass
                
        return discovered_subdomains
        
    def generate_relevant_subdomains(self, domain_type, keywords):
        """根據網域類型和關鍵詞生成相關子域名"""
        relevant_subdomains = []
        
        if domain_type == "VPN服務提供商":
            relevant_subdomains.extend(['vpn', 'remote', 'secure', 'client', 'portal'])
        elif domain_type == "企業門戶":
            relevant_subdomains.extend(['corp', 'office', 'work', 'internal', 'intranet'])
        elif domain_type == "政府機構":
            relevant_subdomains.extend(['gov', 'admin', 'portal', 'service', 'public'])
        elif domain_type == "教育機構":
            relevant_subdomains.extend(['edu', 'student', 'teacher', 'library', 'research'])
        elif domain_type == "醫療機構":
            relevant_subdomains.extend(['med', 'patient', 'doctor', 'hospital', 'clinic'])
        elif domain_type == "金融機構":
            relevant_subdomains.extend(['bank', 'finance', 'pay', 'secure', 'online'])
            
        # 根據關鍵詞添加更多子域名
        for keyword in keywords:
            if 'vpn' in keyword.lower():
                relevant_subdomains.extend(['vpn', 'remote', 'secure'])
            elif '企業' in keyword or '公司' in keyword:
                relevant_subdomains.extend(['corp', 'office', 'work'])
            elif '內網' in keyword or '內部' in keyword:
                relevant_subdomains.extend(['internal', 'intranet', 'corp'])
            elif '登入' in keyword or '登錄' in keyword:
                relevant_subdomains.extend(['login', 'auth', 'portal'])
                
        return list(set(relevant_subdomains))
        
    def classify_subdomain_type(self, subdomain, domain_type):
        """分類子域名類型"""
        subdomain_lower = subdomain.lower()
        
        if any(word in subdomain_lower for word in ['vpn', 'remote', 'secure']):
            return "VPN相關"
        elif any(word in subdomain_lower for word in ['admin', 'portal', 'login']):
            return "管理入口"
        elif any(word in subdomain_lower for word in ['internal', 'intranet', 'corp']):
            return "內網服務"
        elif any(word in subdomain_lower for word in ['api', 'app', 'mobile']):
            return "應用服務"
        elif any(word in subdomain_lower for word in ['mail', 'webmail', 'smtp']):
            return "郵件服務"
        else:
            return "一般服務"
            
    def discover_vpn_endpoints(self, base_domain, subdomains, domain_type):
        """發現VPN端點"""
        print(f"\n🔍 VPN端點發現")
        
        vpn_targets = []
        vpn_ports = [443, 1194, 500, 1723, 22, 3389, 5900]
        
        # 檢查主網域
        vpn_targets.extend(self.scan_vpn_ports(base_domain, vpn_ports))
        
        # 檢查子域名
        for subdomain_info in subdomains:
            if subdomain_info['type'] == "VPN相關":
                vpn_targets.extend(self.scan_vpn_ports(subdomain_info['full_domain'], vpn_ports))
                
        return vpn_targets
        
    def scan_vpn_ports(self, hostname, ports):
        """掃描VPN相關端口"""
        vpn_results = []
        
        for port in ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(2)
                result = sock.connect_ex((hostname, port))
                sock.close()
                
                if result == 0:
                    service_info = self.identify_vpn_service(hostname, port)
                    vpn_results.append({
                        'hostname': hostname,
                        'port': port,
                        'service': service_info['service'],
                        'type': service_info['type'],
                        'confidence': service_info['confidence']
                    })
                    
                    print(f"✅ VPN端點: {hostname}:{port} ({service_info['service']})")
                    
            except Exception:
                continue
                
        return vpn_results
        
    def identify_vpn_service(self, hostname, port):
        """識別VPN服務類型"""
        if port == 443:
            return {'service': 'HTTPS VPN', 'type': 'SSL VPN', 'confidence': 'High'}
        elif port == 1194:
            return {'service': 'OpenVPN', 'type': 'OpenVPN', 'confidence': 'Very High'}
        elif port == 500:
            return {'service': 'ISAKMP', 'type': 'IPSec VPN', 'confidence': 'High'}
        elif port == 1723:
            return {'service': 'PPTP', 'type': 'PPTP VPN', 'confidence': 'Medium'}
        elif port == 22:
            return {'service': 'SSH', 'type': 'SSH Tunnel', 'confidence': 'Medium'}
        elif port == 3389:
            return {'service': 'RDP', 'type': 'Remote Desktop', 'confidence': 'Low'}
        elif port == 5900:
            return {'service': 'VNC', 'type': 'VNC Remote', 'confidence': 'Low'}
        else:
            return {'service': 'Unknown', 'type': 'Unknown', 'confidence': 'Low'}
            
    def discover_internal_networks(self, base_domain, subdomains, domain_type):
        """發現內網網址"""
        print(f"\n🔍 內網網址發現")
        
        internal_targets = []
        
        # 檢查內網相關子域名
        for subdomain_info in subdomains:
            if subdomain_info['type'] == "內網服務":
                internal_targets.append({
                    'type': '內網子域名',
                    'domain': subdomain_info['full_domain'],
                    'ip': subdomain_info['ip_address'],
                    'description': f"內網服務: {subdomain_info['subdomain']}"
                })
                
        # 檢查常見內網IP範圍
        internal_ranges = self.get_internal_ip_ranges(domain_type)
        for ip_range in internal_ranges:
            internal_targets.extend(self.scan_internal_range(ip_range))
            
        return internal_targets
        
    def get_internal_ip_ranges(self, domain_type):
        """根據網域類型獲取內網IP範圍"""
        if domain_type == "企業門戶":
            return ['192.168.1.0/24', '10.0.0.0/8', '172.16.0.0/12']
        elif domain_type == "政府機構":
            return ['10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16']
        elif domain_type == "教育機構":
            return ['10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16']
        elif domain_type == "醫療機構":
            return ['10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16']
        else:
            return ['192.168.1.0/24', '10.0.0.0/8']
            
    def scan_internal_range(self, ip_range):
        """掃描內網IP範圍"""
        internal_targets = []
        
        # 簡化掃描，只檢查幾個常見IP
        if '192.168.1.0/24' in ip_range:
            test_ips = ['192.168.1.1', '192.168.1.10', '192.168.1.100']
        elif '10.0.0.0/8' in ip_range:
            test_ips = ['10.0.0.1', '10.0.0.10', '10.0.0.100']
        else:
            test_ips = ['172.16.0.1', '172.16.0.10', '172.16.0.100']
            
        for ip in test_ips:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((ip, 80))
                sock.close()
                
                if result == 0:
                    internal_targets.append({
                        'type': '內網IP',
                        'ip': ip,
                        'description': f"活躍內網主機: {ip}"
                    })
                    
            except Exception:
                continue
                
        return internal_targets
        
    def discover_related_domains(self, base_domain, domain_type, keywords):
        """發現相關網域"""
        print(f"\n🔍 相關網域發現")
        
        related_domains = []
        
        # 根據關鍵詞生成可能的相關網域
        for keyword in keywords:
            if 'vpn' in keyword.lower():
                related_domains.extend([
                    f"vpn.{base_domain}",
                    f"remote.{base_domain}",
                    f"secure.{base_domain}"
                ])
            elif '企業' in keyword or '公司' in keyword:
                related_domains.extend([
                    f"corp.{base_domain}",
                    f"office.{base_domain}",
                    f"work.{base_domain}"
                ])
            elif '內網' in keyword or '內部' in keyword:
                related_domains.extend([
                    f"internal.{base_domain}",
                    f"intranet.{base_domain}",
                    f"corp.{base_domain}"
                ])
                
        # 檢查這些網域是否存在
        existing_domains = []
        for domain in related_domains:
            try:
                ip_address = socket.gethostbyname(domain)
                existing_domains.append({
                    'domain': domain,
                    'ip': ip_address,
                    'type': '相關網域'
                })
                print(f"✅ 相關網域: {domain} -> {ip_address}")
            except socket.gaierror:
                pass
                
        return existing_domains
        
    def integrate_discovery_results(self, subdomains, vpn_targets, internal_targets, related_domains):
        """整合發現結果"""
        self.discovered_targets['subdomains'] = subdomains
        self.discovered_targets['vpn_endpoints'] = vpn_targets
        self.discovered_targets['internal_networks'] = internal_targets
        self.discovered_targets['related_domains'] = related_domains
        
    def display_discovery_results(self):
        """顯示發現結果"""
        print(f"\n🎯 智能目標發現完成！")
        print("=" * 80)
        
        # VPN端點
        vpn_count = len(self.discovered_targets['vpn_endpoints'])
        print(f"🔐 VPN端點: {vpn_count}個")
        
        # 內網網址
        internal_count = len(self.discovered_targets['internal_networks'])
        print(f"🏠 內網網址: {internal_count}個")
        
        # 子域名
        subdomain_count = len(self.discovered_targets['subdomains'])
        print(f"🌐 子域名: {subdomain_count}個")
        
        # 相關網域
        related_count = len(self.discovered_targets['related_domains'])
        print(f"🔗 相關網域: {related_count}個")
        
        # 顯示詳細結果
        self.show_detailed_results()
        
    def show_detailed_results(self):
        """顯示詳細結果"""
        print(f"\n📋 詳細結果")
        
        # VPN端點詳細信息
        if self.discovered_targets['vpn_endpoints']:
            print(f"\n🔐 VPN端點:")
            for vpn in self.discovered_targets['vpn_endpoints']:
                print(f"  • {vpn['hostname']}:{vpn['port']} - {vpn['service']} ({vpn['type']})")
                
        # 內網網址詳細信息
        if self.discovered_targets['internal_networks']:
            print(f"\n🏠 內網網址:")
            for internal in self.discovered_targets['internal_networks']:
                print(f"  • {internal['ip']} - {internal['description']}")
                
        # 子域名詳細信息
        if self.discovered_targets['subdomains']:
            print(f"\n🌐 子域名:")
            for subdomain in self.discovered_targets['subdomains']:
                print(f"  • {subdomain['full_domain']} -> {subdomain['ip_address']} ({subdomain['type']})")
                
    def save_discovery_results(self, filename=None):
        """保存發現結果"""
        if not filename:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"intelligent_discovery_results_{timestamp}.json"
            
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.discovered_targets, f, ensure_ascii=False, indent=2, default=str)
            print(f"\n✅ 結果已保存到: {filename}")
        except Exception as e:
            print(f"❌ 保存失敗: {e}")
            
    def main_menu(self):
        """主選單"""
        while True:
            try:
                print(f"\n選擇操作:")
                print("1. 🎯 開始智能目標發現")
                print("2. 💾 保存發現結果")
                print("3. 📊 查看結果摘要")
                print("4. 🔄 重新分析")
                print("5. ❌ 退出")
                
                choice = input("請選擇 (1-5): ").strip()
                
                if choice == "1":
                    self.start_intelligent_discovery()
                elif choice == "2":
                    self.save_discovery_results()
                elif choice == "3":
                    self.display_discovery_results()
                elif choice == "4":
                    self.discovered_targets = {
                        'vpn_endpoints': [],
                        'internal_networks': [],
                        'related_domains': [],
                        'subdomains': [],
                        'ip_ranges': [],
                        'network_services': []
                    }
                    print("✅ 結果已重置")
                elif choice == "5":
                    print("感謝使用簡化智能分析器！")
                    break
                else:
                    print("❌ 無效選擇，請重新輸入")
                    
            except KeyboardInterrupt:
                print("\n操作被用戶中斷")
                break
            except Exception as e:
                print(f"❌ 發生錯誤: {e}")
                
    def start_intelligent_discovery(self):
        """開始智能目標發現"""
        try:
            # 獲取基礎網域
            base_domain = input("請輸入基礎網域 (例如: example.com): ").strip()
            if not base_domain:
                print("❌ 網域不能為空")
                return
                
            # 獲取網域描述
            description = input("請描述這個網域的主要內容和功能: ").strip()
            if not description:
                print("❌ 描述不能為空")
                return
                
            # 開始智能發現
            self.intelligent_target_discovery(base_domain, description)
            
        except Exception as e:
            print(f"❌ 啟動失敗: {e}")

def main():
    """主函數"""
    try:
        analyzer = SimpleIntelligentAnalyzer()
        analyzer.display_banner()
        analyzer.main_menu()
    except KeyboardInterrupt:
        print("\n程式已中斷")
    except Exception as e:
        print(f"❌ 程式錯誤: {e}")

if __name__ == "__main__":
    main()
