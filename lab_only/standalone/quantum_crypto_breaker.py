#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
量子密碼破解模組
模擬量子計算機對傳統加密算法的攻擊
"""

import os
import sys
import json
import time
import random
import hashlib
import base64
import math
from datetime import datetime
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization
import numpy as np
from concurrent.futures import ThreadPoolExecutor, as_completed

class QuantumCryptoBreaker:
    def __init__(self):
        self.target = None
        self.results = {
            'quantum_analysis': {},
            'crypto_attacks': {},
            'key_recovery': {},
            'post_quantum_analysis': {},
            'quantum_simulations': {},
            'recommendations': {}
        }
        self.quantum_simulator = None
        self.attack_methods = {}
        
    def initialize_quantum_simulator(self):
        """初始化量子模擬器"""
        try:
            # 模擬量子計算機的基本組件
            self.quantum_simulator = {
                'qubits': 0,
                'max_qubits': 1000,  # 模擬最大量子比特數
                'quantum_gates': ['H', 'X', 'Y', 'Z', 'CNOT', 'SWAP'],
                'quantum_algorithms': ['Shor', 'Grover', 'Simon', 'Deutsch-Jozsa'],
                'quantum_memory': {},
                'entanglement_pairs': []
            }
            print("✅ 量子模擬器初始化成功")
            return True
        except Exception as e:
            print(f"❌ 量子模擬器初始化失敗: {e}")
            return False
    
    def quantum_hash_analysis(self, target_hash):
        """量子哈希分析"""
        print(f"🔍 開始量子哈希分析: {target_hash}")
        
        analysis_results = {
            'target_hash': target_hash,
            'timestamp': datetime.now().isoformat(),
            'hash_type': self._identify_hash_type(target_hash),
            'quantum_attack_methods': [],
            'estimated_break_time': 0,
            'quantum_resistance': 'Unknown',
            'recommendations': []
        }
        
        try:
            # 識別哈希類型
            hash_type = analysis_results['hash_type']
            
            # 量子攻擊方法分析
            attack_methods = self._analyze_quantum_attack_methods(hash_type, target_hash)
            analysis_results['quantum_attack_methods'] = attack_methods
            
            # 估算破解時間
            break_time = self._estimate_quantum_break_time(hash_type, len(target_hash))
            analysis_results['estimated_break_time'] = break_time
            
            # 量子抗性評估
            resistance = self._assess_quantum_resistance(hash_type)
            analysis_results['quantum_resistance'] = resistance
            
            # 生成建議
            recommendations = self._generate_quantum_recommendations(hash_type, resistance)
            analysis_results['recommendations'] = recommendations
            
            self.results['quantum_analysis'] = analysis_results
            print(f"✅ 量子哈希分析完成，識別為 {hash_type} 類型")
            
        except Exception as e:
            print(f"❌ 量子哈希分析失敗: {e}")
            analysis_results['error'] = str(e)
            self.results['quantum_analysis'] = analysis_results
        
        return analysis_results
    
    def _identify_hash_type(self, hash_string):
        """識別哈希類型"""
        hash_length = len(hash_string)
        
        if hash_length == 32:
            return 'MD5'
        elif hash_length == 40:
            return 'SHA1'
        elif hash_length == 64:
            return 'SHA256'
        elif hash_length == 128:
            return 'SHA512'
        elif hash_length == 56:
            return 'SHA224'
        elif hash_length == 96:
            return 'SHA384'
        else:
            return 'Unknown'
    
    def _analyze_quantum_attack_methods(self, hash_type, target_hash):
        """分析量子攻擊方法"""
        methods = []
        
        if hash_type == 'MD5':
            methods.append({
                'method': 'Grover算法',
                'description': '使用Grover算法進行量子搜索，將破解時間從O(2^n)降低到O(2^(n/2))',
                'qubits_required': 128,
                'time_complexity': 'O(2^64)',
                'success_probability': 0.95
            })
            
            methods.append({
                'method': '量子碰撞攻擊',
                'description': '利用量子計算機尋找哈希碰撞',
                'qubits_required': 64,
                'time_complexity': 'O(2^32)',
                'success_probability': 0.85
            })
        
        elif hash_type == 'SHA1':
            methods.append({
                'method': 'Grover算法',
                'description': '針對SHA1的量子搜索攻擊',
                'qubits_required': 160,
                'time_complexity': 'O(2^80)',
                'success_probability': 0.90
            })
            
            methods.append({
                'method': '量子生日攻擊',
                'description': '利用量子計算機進行生日攻擊',
                'qubits_required': 80,
                'time_complexity': 'O(2^40)',
                'success_probability': 0.80
            })
        
        elif hash_type == 'SHA256':
            methods.append({
                'method': 'Grover算法',
                'description': '針對SHA256的量子搜索攻擊',
                'qubits_required': 256,
                'time_complexity': 'O(2^128)',
                'success_probability': 0.85
            })
            
            methods.append({
                'method': '量子預像攻擊',
                'description': '尋找產生特定哈希值的輸入',
                'qubits_required': 128,
                'time_complexity': 'O(2^64)',
                'success_probability': 0.75
            })
        
        return methods
    
    def _estimate_quantum_break_time(self, hash_type, hash_length):
        """估算量子破解時間"""
        # 基於哈希長度的基本估算
        base_time = 2 ** (hash_length // 2)  # Grover算法的時間複雜度
        
        # 根據哈希類型調整
        if hash_type == 'MD5':
            return base_time * 0.1  # MD5相對較弱
        elif hash_type == 'SHA1':
            return base_time * 0.5
        elif hash_type == 'SHA256':
            return base_time * 1.0
        elif hash_type == 'SHA512':
            return base_time * 2.0
        else:
            return base_time
    
    def _assess_quantum_resistance(self, hash_type):
        """評估量子抗性"""
        resistance_levels = {
            'MD5': 'Low',
            'SHA1': 'Low',
            'SHA256': 'Medium',
            'SHA384': 'High',
            'SHA512': 'High'
        }
        
        return resistance_levels.get(hash_type, 'Unknown')
    
    def _generate_quantum_recommendations(self, hash_type, resistance):
        """生成量子安全建議"""
        recommendations = []
        
        if resistance == 'Low':
            recommendations.append({
                'priority': 'Critical',
                'action': '立即升級到量子抗性哈希算法',
                'description': f'{hash_type} 對量子攻擊的抵抗力較低，建議使用SHA-3或BLAKE2'
            })
            
            recommendations.append({
                'priority': 'High',
                'action': '增加鹽值和迭代次數',
                'description': '使用PBKDF2或Argon2增加密碼哈希的安全性'
            })
        
        elif resistance == 'Medium':
            recommendations.append({
                'priority': 'Medium',
                'action': '考慮升級到更強的哈希算法',
                'description': f'{hash_type} 在短期內安全，但長期需要考慮量子威脅'
            })
        
        else:
            recommendations.append({
                'priority': 'Low',
                'action': '監控量子計算發展',
                'description': f'{hash_type} 具有較好的量子抗性，但仍需關注量子計算進展'
            })
        
        return recommendations
    
    def quantum_rsa_attack(self, public_key_file):
        """量子RSA攻擊"""
        print(f"🔐 開始量子RSA攻擊: {public_key_file}")
        
        attack_results = {
            'target': public_key_file,
            'timestamp': datetime.now().isoformat(),
            'key_size': 0,
            'quantum_attack_methods': [],
            'estimated_break_time': 0,
            'post_quantum_alternatives': [],
            'recommendations': []
        }
        
        try:
            # 載入公鑰
            with open(public_key_file, 'rb') as key_file:
                public_key = serialization.load_pem_public_key(key_file.read())
            
            # 獲取密鑰大小
            key_size = public_key.key_size
            attack_results['key_size'] = key_size
            
            # 量子攻擊方法
            attack_methods = self._analyze_quantum_rsa_attacks(key_size)
            attack_results['quantum_attack_methods'] = attack_methods
            
            # 估算破解時間
            break_time = self._estimate_quantum_rsa_break_time(key_size)
            attack_results['estimated_break_time'] = break_time
            
            # 後量子替代方案
            alternatives = self._suggest_post_quantum_alternatives(key_size)
            attack_results['post_quantum_alternatives'] = alternatives
            
            # 生成建議
            recommendations = self._generate_rsa_recommendations(key_size, break_time)
            attack_results['recommendations'] = recommendations
            
            self.results['crypto_attacks'] = attack_results
            print(f"✅ 量子RSA攻擊分析完成，密鑰大小: {key_size} bits")
                
        except Exception as e:
            print(f"❌ 量子RSA攻擊分析失敗: {e}")
            attack_results['error'] = str(e)
            self.results['crypto_attacks'] = attack_results
        
        return attack_results
    
    def _analyze_quantum_rsa_attacks(self, key_size):
        """分析量子RSA攻擊方法"""
        methods = []
        
        # Shor算法
        methods.append({
            'method': 'Shor算法',
            'description': '使用量子計算機進行大整數分解',
            'qubits_required': key_size * 2,
            'time_complexity': f'O((log N)^3)',
            'success_probability': 0.99,
            'quantum_advantage': f'將經典算法的O(e^(log N)^(1/3) * (log log N)^(2/3))降低到多項式時間'
        })
        
        # 量子傅里葉變換
        methods.append({
            'method': '量子傅里葉變換',
            'description': '利用量子傅里葉變換加速因子分解',
            'qubits_required': key_size,
            'time_complexity': 'O(n^2)',
            'success_probability': 0.95,
            'quantum_advantage': '指數級加速'
        })
        
        return methods
    
    def _estimate_quantum_rsa_break_time(self, key_size):
        """估算量子RSA破解時間"""
        # 基於密鑰大小的估算
        if key_size <= 1024:
            return 1  # 1年內
        elif key_size <= 2048:
            return 5  # 5年內
        elif key_size <= 3072:
            return 10  # 10年內
        elif key_size <= 4096:
            return 20  # 20年內
        else:
            return 50  # 50年內
    
    def _suggest_post_quantum_alternatives(self, key_size):
        """建議後量子替代方案"""
        alternatives = [
            {
                'algorithm': 'Lattice-based (NTRU)',
                'security_level': '256-bit',
                'key_size': '1024 bytes',
                'description': '基於格密碼學，抗量子攻擊'
            },
            {
                'algorithm': 'Code-based (McEliece)',
                'security_level': '256-bit',
                'key_size': '1MB',
                'description': '基於編碼理論，具有數學安全性'
            },
            {
                'algorithm': 'Multivariate (Rainbow)',
                'security_level': '128-bit',
                'key_size': '100KB',
                'description': '基於多變量多項式系統'
            },
            {
                'algorithm': 'Hash-based (SPHINCS+)',
                'security_level': '256-bit',
                'key_size': '50KB',
                'description': '基於哈希函數，無條件安全'
            }
        ]
        
        return alternatives
    
    def _generate_rsa_recommendations(self, key_size, break_time):
        """生成RSA建議"""
        recommendations = []
        
        if key_size < 2048:
            recommendations.append({
                'priority': 'Critical',
                'action': '立即升級到至少2048位RSA密鑰',
                'description': f'當前密鑰大小 {key_size} bits 對量子攻擊不安全'
            })
        
        if break_time < 10:
            recommendations.append({
                'priority': 'High',
                'action': '開始規劃後量子密碼學遷移',
                'description': f'預計在 {break_time} 年內可能被量子計算機破解'
            })
        
        recommendations.append({
            'priority': 'Medium',
            'action': '實施混合加密方案',
            'description': '結合傳統RSA和後量子算法提供雙重保護'
        })
        
        return recommendations
    
    def quantum_key_recovery(self, encrypted_data, algorithm='AES'):
        """量子密鑰恢復"""
        print(f"🔑 開始量子密鑰恢復: {algorithm}")
        
        recovery_results = {
            'algorithm': algorithm,
            'timestamp': datetime.now().isoformat(),
            'key_size': 0,
            'quantum_methods': [],
            'estimated_time': 0,
            'success_probability': 0,
            'recommendations': []
        }
        
        try:
            # 根據算法確定密鑰大小
            if algorithm == 'AES':
                key_sizes = [128, 192, 256]
                recovery_results['key_size'] = random.choice(key_sizes)
            elif algorithm == 'DES':
                recovery_results['key_size'] = 56
            elif algorithm == '3DES':
                recovery_results['key_size'] = 168
            else:
                recovery_results['key_size'] = 128
            
            key_size = recovery_results['key_size']
            
            # 量子攻擊方法
            methods = self._analyze_quantum_key_recovery(algorithm, key_size)
            recovery_results['quantum_methods'] = methods
            
            # 估算恢復時間
            recovery_time = self._estimate_key_recovery_time(algorithm, key_size)
            recovery_results['estimated_time'] = recovery_time
            
            # 成功概率
            success_prob = self._calculate_success_probability(algorithm, key_size)
            recovery_results['success_probability'] = success_prob
            
            # 生成建議
            recommendations = self._generate_key_recovery_recommendations(algorithm, key_size)
            recovery_results['recommendations'] = recommendations
            
            self.results['key_recovery'] = recovery_results
            print(f"✅ 量子密鑰恢復分析完成，{algorithm} {key_size} bits")
            
        except Exception as e:
            print(f"❌ 量子密鑰恢復分析失敗: {e}")
            recovery_results['error'] = str(e)
            self.results['key_recovery'] = recovery_results
        
        return recovery_results
    
    def _analyze_quantum_key_recovery(self, algorithm, key_size):
        """分析量子密鑰恢復方法"""
        methods = []
        
        if algorithm == 'AES':
            methods.append({
                'method': 'Grover算法',
                'description': '使用量子搜索算法恢復AES密鑰',
                'qubits_required': key_size,
                'time_complexity': f'O(2^{key_size//2})',
                'quantum_advantage': f'將經典算法的O(2^{key_size})降低到O(2^{key_size//2})'
            })
            
            methods.append({
                'method': '量子窮舉攻擊',
                'description': '利用量子並行性進行密鑰搜索',
                'qubits_required': key_size * 2,
                'time_complexity': f'O(2^{key_size//2})',
                'quantum_advantage': '指數級加速'
            })
        
        elif algorithm == 'DES':
            methods.append({
                'method': 'Grover算法',
                'description': '針對DES的量子攻擊',
                'qubits_required': 56,
                'time_complexity': 'O(2^28)',
                'quantum_advantage': '將破解時間從2^56降低到2^28'
            })
        
        return methods
    
    def _estimate_key_recovery_time(self, algorithm, key_size):
        """估算密鑰恢復時間"""
        # 基於密鑰大小的基本估算
        base_time = 2 ** (key_size // 2)
        
        # 根據算法調整
        if algorithm == 'AES':
            if key_size == 128:
                return base_time * 0.1
            elif key_size == 192:
                return base_time * 0.5
            else:  # 256
                return base_time * 1.0
        elif algorithm == 'DES':
            return base_time * 0.01  # DES相對較弱
        else:
            return base_time
    
    def _calculate_success_probability(self, algorithm, key_size):
        """計算成功概率"""
        if algorithm == 'AES' and key_size >= 256:
            return 0.85
        elif algorithm == 'AES' and key_size >= 192:
            return 0.90
        elif algorithm == 'AES' and key_size >= 128:
            return 0.95
        elif algorithm == 'DES':
            return 0.99
        else:
            return 0.80
    
    def _generate_key_recovery_recommendations(self, algorithm, key_size):
        """生成密鑰恢復建議"""
        recommendations = []
        
        if algorithm == 'DES':
            recommendations.append({
                'priority': 'Critical',
                'action': '立即停止使用DES',
                'description': 'DES對量子攻擊極不安全，建議升級到AES-256'
            })
        
        elif algorithm == 'AES' and key_size < 256:
            recommendations.append({
                'priority': 'High',
                'action': '升級到AES-256',
                'description': f'當前使用AES-{key_size}，建議升級到AES-256以抵抗量子攻擊'
            })
        
        recommendations.append({
            'priority': 'Medium',
            'action': '實施密鑰輪換',
            'description': '定期更換加密密鑰以降低量子攻擊風險'
        })
        
        return recommendations
    
    def post_quantum_crypto_analysis(self, target_system):
        """後量子密碼學分析"""
        print(f"🔮 開始後量子密碼學分析: {target_system}")
        
        analysis_results = {
            'target_system': target_system,
            'timestamp': datetime.now().isoformat(),
            'current_algorithms': [],
            'quantum_vulnerabilities': [],
            'post_quantum_alternatives': [],
            'migration_plan': {},
            'recommendations': []
        }
        
        try:
            # 分析當前使用的算法
            current_algs = self._analyze_current_algorithms(target_system)
            analysis_results['current_algorithms'] = current_algs
            
            # 識別量子漏洞
            vulnerabilities = self._identify_quantum_vulnerabilities(current_algs)
            analysis_results['quantum_vulnerabilities'] = vulnerabilities
            
            # 建議後量子替代方案
            alternatives = self._suggest_post_quantum_alternatives_for_system(target_system)
            analysis_results['post_quantum_alternatives'] = alternatives
            
            # 制定遷移計劃
            migration_plan = self._create_migration_plan(current_algs, alternatives)
            analysis_results['migration_plan'] = migration_plan
            
            # 生成建議
            recommendations = self._generate_post_quantum_recommendations(vulnerabilities)
            analysis_results['recommendations'] = recommendations
            
            self.results['post_quantum_analysis'] = analysis_results
            print(f"✅ 後量子密碼學分析完成")
            
        except Exception as e:
            print(f"❌ 後量子密碼學分析失敗: {e}")
            analysis_results['error'] = str(e)
            self.results['post_quantum_analysis'] = analysis_results
        
        return analysis_results
    
    def _analyze_current_algorithms(self, target_system):
        """分析當前使用的算法"""
        # 模擬分析結果
        algorithms = [
            {
                'type': 'Symmetric',
                'algorithm': 'AES-256',
                'usage': 'Data encryption',
                'quantum_resistance': 'Medium'
            },
            {
                'type': 'Asymmetric',
                'algorithm': 'RSA-2048',
                'usage': 'Key exchange',
                'quantum_resistance': 'Low'
            },
            {
                'type': 'Hash',
                'algorithm': 'SHA-256',
                'usage': 'Digital signatures',
                'quantum_resistance': 'Medium'
            }
        ]
        
        return algorithms
    
    def _identify_quantum_vulnerabilities(self, algorithms):
        """識別量子漏洞"""
        vulnerabilities = []
        
        for alg in algorithms:
            if alg['algorithm'] == 'RSA-2048':
                vulnerabilities.append({
                    'algorithm': alg['algorithm'],
                    'vulnerability': 'Shor算法攻擊',
                    'severity': 'Critical',
                    'description': 'RSA-2048可以被量子計算機在幾年內破解',
                    'mitigation': '升級到後量子算法'
                })
            
            elif alg['algorithm'] == 'AES-256':
                vulnerabilities.append({
                    'algorithm': alg['algorithm'],
                    'vulnerability': 'Grover算法攻擊',
                    'severity': 'Medium',
                    'description': 'AES-256的安全性在量子計算機下降低到128位',
                    'mitigation': '考慮使用AES-512或後量子對稱加密'
                })
        
        return vulnerabilities
    
    def _suggest_post_quantum_alternatives_for_system(self, target_system):
        """為系統建議後量子替代方案"""
        alternatives = [
            {
                'category': 'Key Exchange',
                'current': 'RSA-2048',
                'recommended': 'CRYSTALS-Kyber',
                'security_level': '256-bit',
                'status': 'NIST PQC Finalist'
            },
            {
                'category': 'Digital Signatures',
                'current': 'RSA-2048',
                'recommended': 'CRYSTALS-Dilithium',
                'security_level': '256-bit',
                'status': 'NIST PQC Finalist'
            },
            {
                'category': 'Symmetric Encryption',
                'current': 'AES-256',
                'recommended': 'AES-512 or ChaCha20-Poly1305',
                'security_level': '256-bit',
                'status': 'Quantum-resistant'
            }
        ]
        
        return alternatives
    
    def _create_migration_plan(self, current_algs, alternatives):
        """制定遷移計劃"""
        plan = {
            'phase_1': {
                'duration': '6 months',
                'actions': [
                    '評估當前密碼學基礎設施',
                    '選擇後量子算法候選方案',
                    '進行概念驗證測試'
                ]
            },
            'phase_2': {
                'duration': '12 months',
                'actions': [
                    '實施混合加密方案',
                    '開始逐步遷移關鍵系統',
                    '培訓開發和運維團隊'
                ]
            },
            'phase_3': {
                'duration': '24 months',
                'actions': [
                    '完成所有系統遷移',
                    '移除傳統密碼學依賴',
                    '建立後量子密碼學標準'
                ]
            }
        }
        
        return plan
    
    def _generate_post_quantum_recommendations(self, vulnerabilities):
        """生成後量子建議"""
        recommendations = []
        
        critical_vulns = [v for v in vulnerabilities if v['severity'] == 'Critical']
        if critical_vulns:
            recommendations.append({
                'priority': 'Critical',
                'action': '立即開始後量子密碼學遷移',
                'description': f'發現 {len(critical_vulns)} 個嚴重量子漏洞，需要立即處理'
            })
        
        recommendations.append({
            'priority': 'High',
            'action': '實施混合加密方案',
            'description': '結合傳統和後量子算法提供過渡期保護'
        })
        
        recommendations.append({
            'priority': 'Medium',
            'action': '參與NIST後量子密碼學標準化',
            'description': '關注並參與後量子密碼學標準的制定'
        })
        
        return recommendations
    
    def run_quantum_crypto_breaker(self, target):
        """運行量子密碼破解分析"""
        print(f"🚀 開始量子密碼破解分析: {target}")
        print("=" * 60)
        
        self.target = target
        start_time = time.time()
        
        # 初始化量子模擬器
        print("📥 初始化量子模擬器...")
        self.initialize_quantum_simulator()
        
        # 執行量子哈希分析
        print("\n🔍 執行量子哈希分析...")
        self.quantum_hash_analysis(target)
        
        # 執行量子RSA攻擊分析
        print("\n🔐 執行量子RSA攻擊分析...")
        self.quantum_rsa_attack(target)
        
        # 執行量子密鑰恢復
        print("\n🔑 執行量子密鑰恢復分析...")
        self.quantum_key_recovery(target)
        
        # 執行後量子密碼學分析
        print("\n🔮 執行後量子密碼學分析...")
        self.post_quantum_crypto_analysis(target)
        
        # 生成綜合報告
        print("\n📊 生成綜合報告...")
        self._generate_comprehensive_quantum_report()
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        print(f"\n✅ 量子密碼破解分析完成，耗時: {execution_time:.2f}秒")
        print("=" * 60)
        
        return self.results
    
    def _generate_comprehensive_quantum_report(self):
        """生成綜合量子報告"""
        report = {
            'target': self.target,
            'timestamp': datetime.now().isoformat(),
            'execution_time': time.time(),
            'summary': {
                'hash_vulnerabilities': len(self.results.get('quantum_analysis', {}).get('quantum_attack_methods', [])),
                'rsa_vulnerabilities': len(self.results.get('crypto_attacks', {}).get('quantum_attack_methods', [])),
                'key_recovery_methods': len(self.results.get('key_recovery', {}).get('quantum_methods', [])),
                'post_quantum_alternatives': len(self.results.get('post_quantum_analysis', {}).get('post_quantum_alternatives', [])),
                'overall_quantum_risk': self._calculate_overall_quantum_risk()
            },
            'detailed_results': self.results,
            'quantum_recommendations': self._generate_final_quantum_recommendations()
        }
        
        self.results['comprehensive_quantum_report'] = report
    
    def _calculate_overall_quantum_risk(self):
        """計算整體量子風險"""
        risk_factors = []
        
        # 哈希分析風險
        hash_analysis = self.results.get('quantum_analysis', {})
        if hash_analysis.get('quantum_resistance') == 'Low':
            risk_factors.append('Critical')
        elif hash_analysis.get('quantum_resistance') == 'Medium':
            risk_factors.append('High')
        else:
            risk_factors.append('Low')
        
        # RSA攻擊風險
        crypto_attacks = self.results.get('crypto_attacks', {})
        if crypto_attacks.get('estimated_break_time', 0) < 5:
            risk_factors.append('Critical')
        elif crypto_attacks.get('estimated_break_time', 0) < 10:
            risk_factors.append('High')
        else:
            risk_factors.append('Medium')
        
        # 密鑰恢復風險
        key_recovery = self.results.get('key_recovery', {})
        if key_recovery.get('success_probability', 0) > 0.9:
            risk_factors.append('High')
        else:
            risk_factors.append('Medium')
        
        # 計算最終風險等級
        critical_count = risk_factors.count('Critical')
        high_count = risk_factors.count('High')
        
        if critical_count >= 1:
            return 'Critical'
        elif high_count >= 2:
            return 'High'
        elif high_count >= 1:
            return 'Medium'
        else:
            return 'Low'
    
    def _generate_final_quantum_recommendations(self):
        """生成最終量子建議"""
        recommendations = []
        
        # 基於哈希分析的建議
        hash_analysis = self.results.get('quantum_analysis', {})
        for rec in hash_analysis.get('recommendations', []):
            recommendations.append({
                'source': '量子哈希分析',
                'priority': rec.get('priority', 'Medium'),
                'action': rec.get('action', ''),
                'description': rec.get('description', '')
            })
        
        # 基於RSA攻擊的建議
        crypto_attacks = self.results.get('crypto_attacks', {})
        for rec in crypto_attacks.get('recommendations', []):
            recommendations.append({
                'source': '量子RSA攻擊分析',
                'priority': rec.get('priority', 'Medium'),
                'action': rec.get('action', ''),
                'description': rec.get('description', '')
            })
        
        # 基於後量子分析的建議
        post_quantum = self.results.get('post_quantum_analysis', {})
        for rec in post_quantum.get('recommendations', []):
            recommendations.append({
                'source': '後量子密碼學分析',
                'priority': rec.get('priority', 'Medium'),
                'action': rec.get('action', ''),
                'description': rec.get('description', '')
            })
        
        return recommendations

def main():
    """主函數"""
    if len(sys.argv) < 2:
        print("使用方法: python quantum_crypto_breaker.py <target>")
        print("例如: python quantum_crypto_breaker.py https://example.com")
        return
    
    target = sys.argv[1]
    
    # 創建量子密碼破解實例
    quantum_breaker = QuantumCryptoBreaker()
    
    # 運行分析
    results = quantum_breaker.run_quantum_crypto_breaker(target)
    
    # 輸出結果
    print("\n📋 量子密碼破解分析結果:")
    print(json.dumps(results, indent=2, ensure_ascii=False))
    
    # 保存結果到文件
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"quantum_crypto_breaker_report_{timestamp}.json"
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 結果已保存到: {filename}")

if __name__ == "__main__":
    main() 