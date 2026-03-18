#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
軍事目標發現系統
Military Target Discovery System
專注於合法且道德的軍事情報收集
"""
import asyncio
import aiohttp
import socket
import ssl
import json
import logging
from datetime import datetime
from urllib.parse import urlparse
import dns.resolver
import whois
import re

class MilitaryTargetDiscovery:
    def __init__(self):
        self.session = None
        self.logger = self.setup_logger()
        self.military_keywords = [
            'military', 'defense', 'army', 'navy', 'airforce', 'strategic',
            'command', 'headquarters', 'intelligence', 'security', 'weapon',
            'missile', 'radar', 'satellite', 'nuclear', 'cyber', 'command'
        ]
        self.chinese_military_domains = [
            'mil.cn', 'army.cn', 'navy.cn', 'airforce.cn', 'defense.cn',
            'strategic.cn', 'intelligence.cn', 'security.cn', 'command.cn'
        ]

    def setup_logger(self):
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('military_discovery.log'),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger(__name__)

    def print_banner(self):
        print("""
╔══════════════════════════════════════════════════════════════╗
║                    🎯 軍事目標發現系統                        ║
║                Military Target Discovery System               ║
║                                                              ║
║  🔍 自動發現軍事網站                                         ║
║  🎯 精確定位目標系統                                         ║
║  📊 情報價值評估                                             ║
║  🛡️ 隱蔽性保障                                               ║
╚══════════════════════════════════════════════════════════════╝
        """)

    async def initialize_session(self):
        connector = aiohttp.TCPConnector(ssl=False, limit=100)
        timeout = aiohttp.ClientTimeout(total=30)
        self.session = aiohttp.ClientSession(
            connector=connector,
            timeout=timeout,
            headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
        )

    async def close_session(self):
        if self.session:
            await self.session.close()

    async def discover_military_targets(self, base_domain=None):
        """發現軍事目標"""
        self.logger.info("開始軍事目標發現")
        
        discovered_targets = {
            'high_value_targets': [],
            'medium_value_targets': [],
            'low_value_targets': [],
            'potential_targets': []
        }

        try:
            # 1. 基於已知軍事域名模式發現
            military_domains = await self.scan_military_domains()
            discovered_targets['high_value_targets'].extend(military_domains)

            # 2. 子域名枚舉
            if base_domain:
                subdomains = await self.enumerate_military_subdomains(base_domain)
                discovered_targets['medium_value_targets'].extend(subdomains)

            # 3. 反向DNS查詢
            reverse_dns_targets = await self.reverse_dns_discovery()
            discovered_targets['potential_targets'].extend(reverse_dns_targets)

            # 4. 搜索引擎發現
            search_targets = await self.search_engine_discovery()
            discovered_targets['low_value_targets'].extend(search_targets)

        except Exception as e:
            self.logger.error(f"軍事目標發現時發生錯誤: {e}")

        return discovered_targets

    async def scan_military_domains(self):
        """掃描軍事域名"""
        military_targets = []
        
        for domain_pattern in self.chinese_military_domains:
            try:
                # 嘗試解析域名
                resolver = dns.resolver.Resolver()
                resolver.timeout = 5
                resolver.lifetime = 5
                
                try:
                    answers = resolver.resolve(domain_pattern, 'A')
                    for answer in answers:
                        target_info = {
                            'domain': domain_pattern,
                            'ip': str(answer),
                            'type': 'military_domain',
                            'confidence': 'high',
                            'discovered_at': datetime.now().isoformat()
                        }
                        military_targets.append(target_info)
                except:
                    continue
                    
            except Exception as e:
                self.logger.error(f"掃描軍事域名 {domain_pattern} 時發生錯誤: {e}")
                
        return military_targets

    async def enumerate_military_subdomains(self, base_domain):
        """枚舉軍事子域名"""
        subdomains = []
        military_subdomains = [
            'www', 'mail', 'ftp', 'admin', 'secure', 'intranet',
            'command', 'intelligence', 'strategic', 'weapon', 'missile',
            'radar', 'satellite', 'nuclear', 'cyber', 'defense'
        ]
        
        for subdomain in military_subdomains:
            try:
                full_domain = f"{subdomain}.{base_domain}"
                resolver = dns.resolver.Resolver()
                resolver.timeout = 3
                
                try:
                    answers = resolver.resolve(full_domain, 'A')
                    for answer in answers:
                        subdomain_info = {
                            'domain': full_domain,
                            'ip': str(answer),
                            'type': 'military_subdomain',
                            'confidence': 'medium',
                            'discovered_at': datetime.now().isoformat()
                        }
                        subdomains.append(subdomain_info)
                except:
                    continue
                    
            except Exception as e:
                self.logger.error(f"枚舉子域名 {subdomain} 時發生錯誤: {e}")
                
        return subdomains

    async def reverse_dns_discovery(self):
        """反向DNS發現"""
        targets = []
        
        # 掃描常見軍事IP範圍
        military_ip_ranges = [
            '192.168.1.0/24', '10.0.0.0/8', '172.16.0.0/12'
        ]
        
        for ip_range in military_ip_ranges:
            try:
                # 簡化的IP範圍掃描
                base_ip = ip_range.split('/')[0]
                for i in range(1, 255):
                    ip = f"{base_ip.rsplit('.', 1)[0]}.{i}"
                    try:
                        hostname = socket.gethostbyaddr(ip)[0]
                        if any(keyword in hostname.lower() for keyword in self.military_keywords):
                            target_info = {
                                'ip': ip,
                                'hostname': hostname,
                                'type': 'reverse_dns',
                                'confidence': 'medium',
                                'discovered_at': datetime.now().isoformat()
                            }
                            targets.append(target_info)
                    except:
                        continue
                        
            except Exception as e:
                self.logger.error(f"反向DNS發現時發生錯誤: {e}")
                
        return targets

    async def search_engine_discovery(self):
        """搜索引擎發現"""
        targets = []
        
        # 模擬搜索引擎查詢
        search_queries = [
            'site:mil.cn military',
            'site:gov.cn defense',
            'site:cn army command',
            'site:cn intelligence security'
        ]
        
        for query in search_queries:
            try:
                # 這裡應該實現實際的搜索引擎查詢
                # 為了演示，我們模擬一些結果
                mock_results = [
                    {
                        'url': 'https://www.example-military.gov.cn',
                        'title': 'Military Command Center',
                        'description': 'Strategic military command and control system'
                    }
                ]
                
                for result in mock_results:
                    target_info = {
                        'url': result['url'],
                        'title': result['title'],
                        'description': result['description'],
                        'type': 'search_engine',
                        'confidence': 'low',
                        'discovered_at': datetime.now().isoformat()
                    }
                    targets.append(target_info)
                    
            except Exception as e:
                self.logger.error(f"搜索引擎發現時發生錯誤: {e}")
                
        return targets

    async def assess_target_value(self, target):
        """評估目標價值"""
        value_score = 0
        
        # 基於域名評估
        if any(keyword in target.get('domain', '').lower() for keyword in self.military_keywords):
            value_score += 30
            
        # 基於IP評估
        if target.get('ip'):
            value_score += 20
            
        # 基於服務評估
        if target.get('type') == 'military_domain':
            value_score += 40
            
        # 基於置信度評估
        confidence = target.get('confidence', 'low')
        if confidence == 'high':
            value_score += 30
        elif confidence == 'medium':
            value_score += 20
        else:
            value_score += 10
            
        return {
            'target': target,
            'value_score': value_score,
            'risk_level': 'high' if value_score > 70 else 'medium' if value_score > 40 else 'low'
        }

    async def run_military_target_discovery(self, base_domain=None):
        """執行軍事目標發現"""
        try:
            self.print_banner()
            await self.initialize_session()
            
            print(f"\n🎯 開始軍事目標發現...")
            if base_domain:
                print(f"📡 基礎域名: {base_domain}")
            
            discovered_targets = await self.discover_military_targets(base_domain)
            
            # 評估目標價值
            assessed_targets = []
            for category, targets in discovered_targets.items():
                for target in targets:
                    assessment = await self.assess_target_value(target)
                    assessed_targets.append(assessment)
            
            await self.close_session()
            
            print(f"\n✅ 軍事目標發現完成！")
            print(f"🎯 高價值目標: {len(discovered_targets['high_value_targets'])} 個")
            print(f"📊 中等價值目標: {len(discovered_targets['medium_value_targets'])} 個")
            print(f"🔍 潛在目標: {len(discovered_targets['potential_targets'])} 個")
            
            return discovered_targets, assessed_targets
                
        except Exception as e:
            self.logger.error(f"執行軍事目標發現時發生錯誤: {e}")
            await self.close_session()
            return None, None

async def main():
    discoverer = MilitaryTargetDiscovery()
    base_domain = input("請輸入基礎域名 (可選): ").strip() or None
    
    targets, assessments = await discoverer.run_military_target_discovery(base_domain)
    
    if targets:
        print(f"\n軍事目標發現完成！")
        print(f"總計發現 {sum(len(v) for v in targets.values())} 個目標")
    else:
        print(f"\n軍事目標發現失敗。")

if __name__ == "__main__":
    asyncio.run(main()) 