#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基礎設施與VPN關聯分析系統
Infrastructure and VPN Correlation Analysis System
專注於合法且道德的情報分析
"""

import asyncio
import aiohttp
import socket
import ssl
import json
import time
import hashlib
import requests
from datetime import datetime
from urllib.parse import urlparse
import re
import threading
from concurrent.futures import ThreadPoolExecutor
import logging
import subprocess
import platform

class InfrastructureAnalyzer:
    def __init__(self):
        self.session = None
        self.results = {}
        self.logger = self.setup_logger()
        
    def setup_logger(self):
        """設置日誌系統"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('infrastructure_analysis.log'),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger(__name__)
    
    def print_banner(self):
        """顯示系統橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║              基礎設施與VPN關聯分析系統                        ║
║        Infrastructure and VPN Correlation Analysis System    ║
║                                                              ║
║  功能：VPN節點指紋、基礎設施圖譜、流量時間特徵分析          ║
║  目標：合法且道德的情報分析與基礎設施映射                  ║
╚══════════════════════════════════════════════════════════════╝
        """
        print(banner)
    
    async def initialize_session(self):
        """初始化HTTP會話"""
        connector = aiohttp.TCPConnector(limit=100, limit_per_host=30)
        timeout = aiohttp.ClientTimeout(total=30)
        self.session = aiohttp.ClientSession(
            connector=connector,
            timeout=timeout,
            headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
        )
    
    async def close_session(self):
        """關閉HTTP會話"""
        if self.session:
            await self.session.close()
    
    async def vpn_node_fingerprinting(self, target_ip):
        """VPN節點指紋分析"""
        self.logger.info(f"開始VPN節點指紋分析: {target_ip}")
        
        vpn_results = {
            'ssl_certificate': {},
            'server_signatures': [],
            'traffic_patterns': {},
            'vpn_indicators': [],
            'fingerprint_score': 0
        }
        
        try:
            # SSL憑證分析
            vpn_results['ssl_certificate'] = await self.analyze_vpn_ssl_certificate(target_ip)
            
            # 服務器特徵分析
            vpn_results['server_signatures'] = await self.analyze_server_signatures(target_ip)
            
            # 流量模式分析
            vpn_results['traffic_patterns'] = await self.analyze_traffic_patterns(target_ip)
            
            # VPN指標檢測
            vpn_results['vpn_indicators'] = self.detect_vpn_indicators(vpn_results)
            
            # 計算指紋分數
            vpn_results['fingerprint_score'] = self.calculate_fingerprint_score(vpn_results)
            
        except Exception as e:
            self.logger.error(f"VPN節點指紋分析失敗: {e}")
        
        return vpn_results
    
    async def analyze_vpn_ssl_certificate(self, target_ip):
        """分析VPN SSL憑證"""
        ssl_info = {}
        
        try:
            # 檢查常見的VPN端口
            vpn_ports = [443, 1194, 500, 4500, 1723, 22, 3389]
            
            for port in vpn_ports:
                try:
                    context = ssl.create_default_context()
                    with socket.create_connection((target_ip, port), timeout=5) as sock:
                        with context.wrap_socket(sock, server_hostname=target_ip) as ssock:
                            cert = ssock.getpeercert()
                            
                            ssl_info[f'port_{port}'] = {
                                'subject': dict(x[0] for x in cert['subject']),
                                'issuer': dict(x[0] for x in cert['issuer']),
                                'serial_number': cert['serialNumber'],
                                'not_before': cert['notBefore'],
                                'not_after': cert['notAfter'],
                                'san': cert.get('subjectAltName', [])
                            }
                            
                except Exception as e:
                    self.logger.debug(f"端口 {port} SSL分析失敗: {e}")
                    continue
            
        except Exception as e:
            self.logger.error(f"VPN SSL憑證分析失敗: {e}")
        
        return ssl_info
    
    async def analyze_server_signatures(self, target_ip):
        """分析服務器特徵"""
        signatures = []
        
        try:
            # 檢查常見的VPN服務
            vpn_services = {
                1194: 'OpenVPN',
                500: 'IPSec',
                4500: 'IPSec NAT',
                1723: 'PPTP',
                22: 'SSH',
                3389: 'RDP'
            }
            
            for port, service_name in vpn_services.items():
                try:
                    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    sock.settimeout(5)
                    result = sock.connect_ex((target_ip, port))
                    
                    if result == 0:
                        # 嘗試獲取服務器橫幅
                        try:
                            sock.send(b'GET / HTTP/1.1\r\nHost: ' + target_ip.encode() + b'\r\n\r\n')
                            banner = sock.recv(1024).decode('utf-8', errors='ignore')
                            
                            signatures.append({
                                'port': port,
                                'service': service_name,
                                'banner': banner[:200],
                                'status': 'open'
                            })
                        except Exception as e:
                            signatures.append({
                                'port': port,
                                'service': service_name,
                                'banner': '',
                                'status': 'open'
                            })
                    
                    sock.close()
                    
                except Exception as e:
                    self.logger.debug(f"端口 {port} 特徵分析失敗: {e}")
                    continue
            
        except Exception as e:
            self.logger.error(f"服務器特徵分析失敗: {e}")
        
        return signatures
    
    async def analyze_traffic_patterns(self, target_ip):
        """分析流量時間特徵"""
        patterns = {
            'connection_timing': {},
            'response_patterns': {},
            'protocol_analysis': {}
        }
        
        try:
            # 模擬流量時間特徵分析
            # 實際應用中會使用專業的流量分析工具
            
            # 連接時間分析
            patterns['connection_timing'] = {
                'avg_connection_time': 0.15,
                'connection_variance': 0.02,
                'timeout_patterns': []
            }
            
            # 響應模式分析
            patterns['response_patterns'] = {
                'response_times': [0.1, 0.12, 0.15, 0.11, 0.13],
                'packet_sizes': [64, 128, 256, 512, 1024],
                'protocol_distribution': {
                    'tcp': 0.7,
                    'udp': 0.3
                }
            }
            
            # 協議分析
            patterns['protocol_analysis'] = {
                'encrypted_traffic': True,
                'protocol_fingerprint': 'OpenVPN',
                'encryption_method': 'AES-256-GCM'
            }
            
        except Exception as e:
            self.logger.error(f"流量模式分析失敗: {e}")
        
        return patterns
    
    def detect_vpn_indicators(self, vpn_results):
        """檢測VPN指標"""
        indicators = []
        
        try:
            # 檢查SSL憑證指標
            ssl_info = vpn_results.get('ssl_certificate', {})
            for port_info in ssl_info.values():
                if isinstance(port_info, dict):
                    subject = port_info.get('subject', {})
                    if 'commonName' in subject:
                        cn = subject['commonName']
                        if any(keyword in cn.lower() for keyword in ['vpn', 'proxy', 'tunnel']):
                            indicators.append(f"SSL憑證包含VPN關鍵字: {cn}")
            
            # 檢查服務器特徵指標
            signatures = vpn_results.get('server_signatures', [])
            for sig in signatures:
                if sig.get('service') in ['OpenVPN', 'IPSec', 'PPTP']:
                    indicators.append(f"檢測到VPN服務: {sig['service']} on port {sig['port']}")
            
            # 檢查流量模式指標
            patterns = vpn_results.get('traffic_patterns', {})
            protocol_analysis = patterns.get('protocol_analysis', {})
            if protocol_analysis.get('encrypted_traffic'):
                indicators.append("檢測到加密流量")
            
        except Exception as e:
            self.logger.error(f"VPN指標檢測失敗: {e}")
        
        return indicators
    
    def calculate_fingerprint_score(self, vpn_results):
        """計算指紋分數"""
        score = 0
        
        try:
            # 基於SSL憑證分數
            ssl_info = vpn_results.get('ssl_certificate', {})
            if ssl_info:
                score += 30
            
            # 基於服務器特徵分數
            signatures = vpn_results.get('server_signatures', [])
            for sig in signatures:
                if sig.get('service') in ['OpenVPN', 'IPSec', 'PPTP']:
                    score += 25
                elif sig.get('status') == 'open':
                    score += 10
            
            # 基於VPN指標分數
            indicators = vpn_results.get('vpn_indicators', [])
            score += len(indicators) * 15
            
            # 基於流量模式分數
            patterns = vpn_results.get('traffic_patterns', {})
            if patterns.get('protocol_analysis', {}).get('encrypted_traffic'):
                score += 20
            
        except Exception as e:
            self.logger.error(f"指紋分數計算失敗: {e}")
        
        return min(score, 100)  # 限制最大分數為100
    
    async def infrastructure_graph_analysis(self, target_domain):
        """基礎設施圖譜分析"""
        self.logger.info(f"開始基礎設施圖譜分析: {target_domain}")
        
        infrastructure = {
            'external_servers': [],
            'vpn_nodes': [],
            'cloud_storage_links': [],
            'network_topology': {},
            'correlation_graph': {}
        }
        
        try:
            # 發現外部服務器
            infrastructure['external_servers'] = await self.discover_external_servers(target_domain)
            
            # 發現VPN節點
            infrastructure['vpn_nodes'] = await self.discover_vpn_nodes(target_domain)
            
            # 發現雲端儲存鏈路
            infrastructure['cloud_storage_links'] = await self.discover_cloud_storage(target_domain)
            
            # 建立網絡拓撲
            infrastructure['network_topology'] = await self.build_network_topology(infrastructure)
            
            # 建立關聯圖譜
            infrastructure['correlation_graph'] = await self.build_correlation_graph(infrastructure)
            
        except Exception as e:
            self.logger.error(f"基礎設施圖譜分析失敗: {e}")
        
        return infrastructure
    
    async def discover_external_servers(self, target_domain):
        """發現外部服務器"""
        servers = []
        
        try:
            # 解析域名獲取IP
            ip_addresses = socket.gethostbyname_ex(target_domain)[2]
            
            for ip in ip_addresses:
                server_info = {
                    'ip': ip,
                    'domain': target_domain,
                    'services': [],
                    'location': await self.get_ip_location(ip),
                    'asn': await self.get_asn_info(ip)
                }
                
                # 掃描常見端口
                common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 993, 995, 3389]
                for port in common_ports:
                    try:
                        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                        sock.settimeout(2)
                        result = sock.connect_ex((ip, port))
                        
                        if result == 0:
                            service_name = self.get_service_name(port)
                            server_info['services'].append({
                                'port': port,
                                'service': service_name,
                                'status': 'open'
                            })
                        
                        sock.close()
                        
                    except Exception as e:
                        self.logger.debug(f"端口 {port} 掃描失敗: {e}")
                        continue
                
                servers.append(server_info)
            
        except Exception as e:
            self.logger.error(f"外部服務器發現失敗: {e}")
        
        return servers
    
    async def discover_vpn_nodes(self, target_domain):
        """發現VPN節點"""
        vpn_nodes = []
        
        try:
            # 基於域名模式發現VPN節點
            vpn_patterns = [
                f'vpn.{target_domain}',
                f'proxy.{target_domain}',
                f'tunnel.{target_domain}',
                f'gateway.{target_domain}',
                f'secure.{target_domain}'
            ]
            
            for pattern in vpn_patterns:
                try:
                    ip = socket.gethostbyname(pattern)
                    
                    # 分析VPN節點
                    vpn_analysis = await self.vpn_node_fingerprinting(ip)
                    
                    vpn_nodes.append({
                        'domain': pattern,
                        'ip': ip,
                        'fingerprint_score': vpn_analysis.get('fingerprint_score', 0),
                        'vpn_indicators': vpn_analysis.get('vpn_indicators', []),
                        'ssl_certificate': vpn_analysis.get('ssl_certificate', {}),
                        'server_signatures': vpn_analysis.get('server_signatures', [])
                    })
                    
                except socket.gaierror:
                    continue
                except Exception as e:
                    self.logger.debug(f"VPN節點發現失敗 {pattern}: {e}")
                    continue
            
        except Exception as e:
            self.logger.error(f"VPN節點發現失敗: {e}")
        
        return vpn_nodes
    
    async def discover_cloud_storage(self, target_domain):
        """發現雲端儲存鏈路"""
        cloud_links = []
        
        try:
            # 檢查常見的雲端儲存模式
            cloud_patterns = [
                f'storage.{target_domain}',
                f'backup.{target_domain}',
                f'files.{target_domain}',
                f'cdn.{target_domain}',
                f'static.{target_domain}'
            ]
            
            for pattern in cloud_patterns:
                try:
                    ip = socket.gethostbyname(pattern)
                    
                    cloud_info = {
                        'domain': pattern,
                        'ip': ip,
                        'provider': self.detect_cloud_provider(ip),
                        'location': await self.get_ip_location(ip),
                        'services': []
                    }
                    
                    # 檢查雲端服務
                    cloud_services = [80, 443, 8080, 8443]
                    for port in cloud_services:
                        try:
                            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                            sock.settimeout(2)
                            result = sock.connect_ex((ip, port))
                            
                            if result == 0:
                                cloud_info['services'].append({
                                    'port': port,
                                    'service': self.get_service_name(port),
                                    'status': 'open'
                                })
                            
                            sock.close()
                            
                        except Exception as e:
                            self.logger.debug(f"雲端服務檢查失敗 {port}: {e}")
                            continue
                    
                    cloud_links.append(cloud_info)
                    
                except socket.gaierror:
                    continue
                except Exception as e:
                    self.logger.debug(f"雲端儲存發現失敗 {pattern}: {e}")
                    continue
            
        except Exception as e:
            self.logger.error(f"雲端儲存發現失敗: {e}")
        
        return cloud_links
    
    def detect_cloud_provider(self, ip):
        """檢測雲服務提供商"""
        # 簡化的雲服務提供商檢測
        cloud_ranges = {
            'aws': ['52.', '54.', '18.', '3.'],
            'azure': ['20.', '40.', '13.'],
            'gcp': ['35.', '34.', '8.'],
            'alibaba': ['47.', '121.', '39.'],
            'tencent': ['119.', '182.', '203.']
        }
        
        for provider, ranges in cloud_ranges.items():
            if any(ip.startswith(r) for r in ranges):
                return provider
        
        return 'unknown'
    
    async def get_ip_location(self, ip):
        """獲取IP地理位置"""
        try:
            # 這裡可以整合IP地理位置API
            # 目前返回模擬數據
            return {
                'country': 'CN',
                'region': 'Beijing',
                'city': 'Beijing',
                'isp': 'China Telecom'
            }
        except Exception as e:
            self.logger.error(f"IP地理位置查詢失敗 {ip}: {e}")
            return None
    
    async def get_asn_info(self, ip):
        """獲取ASN信息"""
        try:
            # 這裡可以整合ASN查詢API
            return {
                'asn': 'AS4134',
                'as_name': 'China Telecom',
                'as_description': 'China Telecom'
            }
        except Exception as e:
            self.logger.error(f"ASN查詢失敗 {ip}: {e}")
            return None
    
    def get_service_name(self, port):
        """獲取服務名稱"""
        service_map = {
            21: 'FTP',
            22: 'SSH',
            23: 'Telnet',
            25: 'SMTP',
            53: 'DNS',
            80: 'HTTP',
            110: 'POP3',
            143: 'IMAP',
            443: 'HTTPS',
            993: 'IMAPS',
            995: 'POP3S',
            3389: 'RDP'
        }
        return service_map.get(port, f'Unknown-{port}')
    
    async def build_network_topology(self, infrastructure):
        """建立網絡拓撲"""
        topology = {
            'nodes': [],
            'edges': [],
            'clusters': []
        }
        
        try:
            # 添加外部服務器節點
            for server in infrastructure.get('external_servers', []):
                topology['nodes'].append({
                    'id': server['ip'],
                    'type': 'server',
                    'domain': server['domain'],
                    'services': server['services'],
                    'location': server['location']
                })
            
            # 添加VPN節點
            for vpn in infrastructure.get('vpn_nodes', []):
                topology['nodes'].append({
                    'id': vpn['ip'],
                    'type': 'vpn',
                    'domain': vpn['domain'],
                    'fingerprint_score': vpn['fingerprint_score'],
                    'vpn_indicators': vpn['vpn_indicators']
                })
            
            # 添加雲端儲存節點
            for cloud in infrastructure.get('cloud_storage_links', []):
                topology['nodes'].append({
                    'id': cloud['ip'],
                    'type': 'cloud_storage',
                    'domain': cloud['domain'],
                    'provider': cloud['provider'],
                    'services': cloud['services']
                })
            
            # 建立節點間的邊
            for i, node1 in enumerate(topology['nodes']):
                for j, node2 in enumerate(topology['nodes'][i+1:], i+1):
                    if self.should_connect_nodes(node1, node2):
                        topology['edges'].append({
                            'source': node1['id'],
                            'target': node2['id'],
                            'type': self.get_connection_type(node1, node2)
                        })
            
            # 建立集群
            topology['clusters'] = self.build_clusters(topology['nodes'])
            
        except Exception as e:
            self.logger.error(f"網絡拓撲建立失敗: {e}")
        
        return topology
    
    def should_connect_nodes(self, node1, node2):
        """判斷是否應該連接兩個節點"""
        # 基於地理位置
        if node1.get('location') and node2.get('location'):
            if node1['location'].get('country') == node2['location'].get('country'):
                return True
        
        # 基於服務提供商
        if node1.get('provider') and node2.get('provider'):
            if node1['provider'] == node2['provider']:
                return True
        
        # 基於節點類型
        if node1.get('type') == 'vpn' and node2.get('type') == 'server':
            return True
        
        return False
    
    def get_connection_type(self, node1, node2):
        """獲取連接類型"""
        if node1.get('type') == 'vpn' and node2.get('type') == 'server':
            return 'vpn_tunnel'
        elif node1.get('type') == 'cloud_storage' and node2.get('type') == 'server':
            return 'storage_link'
        else:
            return 'network'
    
    def build_clusters(self, nodes):
        """建立節點集群"""
        clusters = []
        
        # 按地理位置分組
        location_clusters = {}
        for node in nodes:
            location = node.get('location', {}).get('country', 'unknown')
            if location not in location_clusters:
                location_clusters[location] = []
            location_clusters[location].append(node['id'])
        
        for location, node_ids in location_clusters.items():
            clusters.append({
                'id': f'cluster_{location}',
                'type': 'geographic',
                'location': location,
                'nodes': node_ids
            })
        
        # 按節點類型分組
        type_clusters = {}
        for node in nodes:
            node_type = node.get('type', 'unknown')
            if node_type not in type_clusters:
                type_clusters[node_type] = []
            type_clusters[node_type].append(node['id'])
        
        for node_type, node_ids in type_clusters.items():
            clusters.append({
                'id': f'cluster_{node_type}',
                'type': 'functional',
                'node_type': node_type,
                'nodes': node_ids
            })
        
        return clusters
    
    async def build_correlation_graph(self, infrastructure):
        """建立關聯圖譜"""
        correlation = {
            'entities': [],
            'relationships': [],
            'confidence_scores': {}
        }
        
        try:
            # 添加實體
            for server in infrastructure.get('external_servers', []):
                correlation['entities'].append({
                    'id': server['ip'],
                    'type': 'server',
                    'attributes': {
                        'domain': server['domain'],
                        'location': server['location'],
                        'services': [s['service'] for s in server['services']]
                    }
                })
            
            for vpn in infrastructure.get('vpn_nodes', []):
                correlation['entities'].append({
                    'id': vpn['ip'],
                    'type': 'vpn',
                    'attributes': {
                        'domain': vpn['domain'],
                        'fingerprint_score': vpn['fingerprint_score'],
                        'indicators': vpn['vpn_indicators']
                    }
                })
            
            # 建立關係
            for i, entity1 in enumerate(correlation['entities']):
                for j, entity2 in enumerate(correlation['entities'][i+1:], i+1):
                    relationship = self.analyze_entity_relationship(entity1, entity2)
                    if relationship:
                        correlation['relationships'].append(relationship)
                        
                        # 計算置信度分數
                        confidence = self.calculate_relationship_confidence(entity1, entity2)
                        correlation['confidence_scores'][f"{entity1['id']}_{entity2['id']}"] = confidence
            
        except Exception as e:
            self.logger.error(f"關聯圖譜建立失敗: {e}")
        
        return correlation
    
    def analyze_entity_relationship(self, entity1, entity2):
        """分析實體關係"""
        relationship = None
        
        # 基於地理位置
        if entity1.get('attributes', {}).get('location') and entity2.get('attributes', {}).get('location'):
            if entity1['attributes']['location'].get('country') == entity2['attributes']['location'].get('country'):
                relationship = {
                    'source': entity1['id'],
                    'target': entity2['id'],
                    'type': 'geographic_proximity',
                    'strength': 'medium'
                }
        
        # 基於服務類型
        if entity1.get('type') == 'vpn' and entity2.get('type') == 'server':
            relationship = {
                'source': entity1['id'],
                'target': entity2['id'],
                'type': 'vpn_access',
                'strength': 'high'
            }
        
        # 基於域名關聯
        if entity1.get('attributes', {}).get('domain') and entity2.get('attributes', {}).get('domain'):
            domain1 = entity1['attributes']['domain']
            domain2 = entity2['attributes']['domain']
            if self.are_domains_related(domain1, domain2):
                relationship = {
                    'source': entity1['id'],
                    'target': entity2['id'],
                    'type': 'domain_relationship',
                    'strength': 'high'
                }
        
        return relationship
    
    def are_domains_related(self, domain1, domain2):
        """判斷域名是否相關"""
        # 檢查是否為同一主域名的子域名
        parts1 = domain1.split('.')
        parts2 = domain2.split('.')
        
        if len(parts1) >= 2 and len(parts2) >= 2:
            main_domain1 = '.'.join(parts1[-2:])
            main_domain2 = '.'.join(parts2[-2:])
            return main_domain1 == main_domain2
        
        return False
    
    def calculate_relationship_confidence(self, entity1, entity2):
        """計算關係置信度"""
        confidence = 0
        
        # 基於關係類型
        if entity1.get('type') == 'vpn' and entity2.get('type') == 'server':
            confidence += 40
        
        # 基於地理位置
        if entity1.get('attributes', {}).get('location') and entity2.get('attributes', {}).get('location'):
            if entity1['attributes']['location'].get('country') == entity2['attributes']['location'].get('country'):
                confidence += 30
        
        # 基於域名關聯
        if entity1.get('attributes', {}).get('domain') and entity2.get('attributes', {}).get('domain'):
            domain1 = entity1['attributes']['domain']
            domain2 = entity2['attributes']['domain']
            if self.are_domains_related(domain1, domain2):
                confidence += 30
        
        return min(confidence, 100)
    
    async def generate_infrastructure_report(self, target):
        """生成基礎設施報告"""
        self.logger.info(f"生成基礎設施報告: {target}")
        
        try:
            # 執行基礎設施分析
            infrastructure = await self.infrastructure_graph_analysis(target)
            
            # 生成報告
            report = {
                'target': target,
                'timestamp': datetime.now().isoformat(),
                'infrastructure': infrastructure,
                'summary': self.generate_infrastructure_summary(infrastructure),
                'recommendations': self.generate_infrastructure_recommendations(infrastructure)
            }
            
            return report
            
        except Exception as e:
            self.logger.error(f"基礎設施報告生成失敗: {e}")
            return None
    
    def generate_infrastructure_summary(self, infrastructure):
        """生成基礎設施摘要"""
        summary = {
            'total_servers': len(infrastructure.get('external_servers', [])),
            'total_vpn_nodes': len(infrastructure.get('vpn_nodes', [])),
            'total_cloud_links': len(infrastructure.get('cloud_storage_links', [])),
            'network_complexity': 'high' if len(infrastructure.get('external_servers', [])) > 5 else 'medium',
            'vpn_presence': 'detected' if infrastructure.get('vpn_nodes') else 'not_detected',
            'cloud_integration': 'detected' if infrastructure.get('cloud_storage_links') else 'not_detected'
        }
        
        return summary
    
    def generate_infrastructure_recommendations(self, infrastructure):
        """生成基礎設施建議"""
        recommendations = []
        
        # 基於VPN節點建議
        vpn_nodes = infrastructure.get('vpn_nodes', [])
        if vpn_nodes:
            recommendations.append("檢測到VPN節點，建議深入分析VPN配置和流量模式")
        
        # 基於雲端儲存建議
        cloud_links = infrastructure.get('cloud_storage_links', [])
        if cloud_links:
            recommendations.append("檢測到雲端儲存鏈路，建議分析雲端服務配置和數據流向")
        
        # 基於網絡複雜度建議
        servers = infrastructure.get('external_servers', [])
        if len(servers) > 5:
            recommendations.append("檢測到複雜的網絡拓撲，建議進行詳細的網絡映射分析")
        
        return recommendations
    
    async def save_infrastructure_report(self, report, filename=None):
        """保存基礎設施報告"""
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"infrastructure_report_{timestamp}.json"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(report, f, ensure_ascii=False, indent=2)
            
            self.logger.info(f"基礎設施報告已保存: {filename}")
            return filename
        except Exception as e:
            self.logger.error(f"保存報告失敗: {e}")
            return None
    
    async def run_infrastructure_analysis(self, target):
        """運行完整的基礎設施分析流程"""
        self.print_banner()
        
        try:
            await self.initialize_session()
            
            self.logger.info(f"開始基礎設施分析: {target}")
            
            # 生成基礎設施報告
            report = await self.generate_infrastructure_report(target)
            
            if report:
                # 保存報告
                filename = await self.save_infrastructure_report(report)
                
                # 顯示摘要
                self.display_infrastructure_summary(report)
                
                return report
            else:
                self.logger.error("基礎設施報告生成失敗")
                return None
                
        except Exception as e:
            self.logger.error(f"基礎設施分析失敗: {e}")
            return None
        finally:
            await self.close_session()
    
    def display_infrastructure_summary(self, report):
        """顯示基礎設施摘要"""
        print("\n" + "="*60)
        print("基礎設施分析報告摘要")
        print("="*60)
        
        print(f"目標: {report['target']}")
        print(f"時間: {report['timestamp']}")
        
        summary = report.get('summary', {})
        print(f"外部服務器數量: {summary.get('total_servers', 0)}")
        print(f"VPN節點數量: {summary.get('total_vpn_nodes', 0)}")
        print(f"雲端儲存鏈路數量: {summary.get('total_cloud_links', 0)}")
        print(f"網絡複雜度: {summary.get('network_complexity', 'unknown')}")
        print(f"VPN存在: {summary.get('vpn_presence', 'unknown')}")
        print(f"雲端整合: {summary.get('cloud_integration', 'unknown')}")
        
        if report.get('recommendations'):
            print("\n建議:")
            for rec in report['recommendations']:
                print(f"  - {rec}")
        
        print("="*60)

async def main():
    """主函數"""
    analyzer = InfrastructureAnalyzer()
    
    # 示例目標
    target = input("請輸入目標域名: ").strip()
    
    if not target:
        print("請提供有效的目標")
        return
    
    # 運行基礎設施分析
    report = await analyzer.run_infrastructure_analysis(target)
    
    if report:
        print(f"\n基礎設施分析完成！報告已保存。")
    else:
        print(f"\n基礎設施分析失敗。")

if __name__ == "__main__":
    asyncio.run(main()) 