#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎯 TTP策略選擇引擎 - 專業紅隊技術平台
版本: 1.0
功能: 靈活選擇正確的TTP、戰術技術程序、MITRE ATT&CK映射
"""

import os
import sys
import json
import time
import random
import requests
import threading
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
import yaml
import xml.etree.ElementTree as ET

# 自定義模組
from rich.console import Console
from rich.table import Table
from rich.progress import Progress
from rich.panel import Panel
from rich.text import Text

console = Console()

@dataclass
class TTPConfig:
    """TTP配置結構"""
    technique_id: str
    technique_name: str
    tactic: str
    platform: str
    detection_level: str
    success_rate: float
    stealth_level: str
    prerequisites: List[str]
    tools: List[str]
    metadata: Dict[str, Any]

@dataclass
class AttackContext:
    """攻擊上下文結構"""
    target_os: str
    target_arch: str
    network_segment: str
    security_controls: List[str]
    detection_capabilities: List[str]
    time_constraints: int
    stealth_requirements: str
    success_criteria: List[str]

class TTPStrategyEngine:
    """TTP策略選擇引擎"""
    
    def __init__(self):
        self.console = Console()
        self.mitre_attack_db = self.load_mitre_attack_database()
        self.ttp_templates = self.load_ttp_templates()
        self.attack_contexts = {}
        self.selected_strategies = {}
        
    def load_mitre_attack_database(self) -> Dict:
        """載入MITRE ATT&CK數據庫"""
        return {
            'TA0001': {  # Initial Access
                'T1078': {
                    'name': 'Valid Accounts',
                    'description': '使用有效帳戶進行初始訪問',
                    'platforms': ['Windows', 'Linux', 'macOS'],
                    'detection_difficulty': 'Medium',
                    'success_rate': 0.85,
                    'tools': ['Rubeus', 'Mimikatz', 'Impacket']
                },
                'T1566': {
                    'name': 'Phishing',
                    'description': '釣魚攻擊獲取初始訪問',
                    'platforms': ['All'],
                    'detection_difficulty': 'High',
                    'success_rate': 0.65,
                    'tools': ['Gophish', 'SET', 'King Phisher']
                }
            },
            'TA0004': {  # Privilege Escalation
                'T1055': {
                    'name': 'Process Injection',
                    'description': '進程注入技術',
                    'platforms': ['Windows'],
                    'detection_difficulty': 'High',
                    'success_rate': 0.75,
                    'tools': ['Cobalt Strike', 'Mimikatz', 'PowerShell']
                },
                'T1548': {
                    'name': 'Abuse Elevation Control Mechanism',
                    'description': '濫用權限提升控制機制',
                    'platforms': ['Windows', 'Linux'],
                    'detection_difficulty': 'Medium',
                    'success_rate': 0.80,
                    'tools': ['UAC Bypass', 'sudo', 'runas']
                }
            },
            'TA0008': {  # Lateral Movement
                'T1021': {
                    'name': 'Remote Services',
                    'description': '遠程服務橫向移動',
                    'platforms': ['Windows', 'Linux'],
                    'detection_difficulty': 'Medium',
                    'success_rate': 0.70,
                    'tools': ['RDP', 'SSH', 'WinRM', 'PsExec']
                },
                'T1550': {
                    'name': 'Use Alternate Authentication Material',
                    'description': '使用替代認證材料',
                    'platforms': ['Windows'],
                    'detection_difficulty': 'High',
                    'success_rate': 0.85,
                    'tools': ['Pass-the-Hash', 'Pass-the-Ticket', 'Kerberoasting']
                }
            }
        }
    
    def load_ttp_templates(self) -> Dict:
        """載入TTP模板"""
        return {
            'stealth_approach': {
                'description': '隱蔽攻擊方法',
                'techniques': ['T1078', 'T1055', 'T1021'],
                'detection_avoidance': ['Living off the Land', 'Fileless', 'Memory-only'],
                'timing': 'Off-hours',
                'success_rate': 0.90
            },
            'aggressive_approach': {
                'description': '激進攻擊方法',
                'techniques': ['T1566', 'T1548', 'T1550'],
                'detection_avoidance': ['Speed', 'Volume', 'Multiple vectors'],
                'timing': 'Business hours',
                'success_rate': 0.75
            },
            'hybrid_approach': {
                'description': '混合攻擊方法',
                'techniques': ['T1078', 'T1548', 'T1021'],
                'detection_avoidance': ['Adaptive', 'Context-aware', 'Dynamic'],
                'timing': 'Adaptive',
                'success_rate': 0.85
            }
        }
    
    def analyze_attack_context(self, context: AttackContext) -> Dict:
        """分析攻擊上下文"""
        try:
            self.console.print("🔍 分析攻擊上下文...", style="blue")
            
            analysis = {
                'context_id': f"ctx_{int(time.time())}",
                'target_profile': self._analyze_target_profile(context),
                'security_assessment': self._assess_security_controls(context),
                'recommended_approach': self._recommend_approach(context),
                'ttp_selection': self._select_optimal_ttps(context),
                'risk_assessment': self._assess_attack_risks(context),
                'timeline': self._create_attack_timeline(context)
            }
            
            self.attack_contexts[analysis['context_id']] = analysis
            return analysis
            
        except Exception as e:
            self.console.print(f"❌ 分析攻擊上下文失敗: {e}", style="red")
            return {}
    
    def _analyze_target_profile(self, context: AttackContext) -> Dict:
        """分析目標配置文件"""
        profile = {
            'os_complexity': 'High' if context.target_os in ['Windows Server', 'RHEL'] else 'Medium',
            'arch_complexity': 'High' if context.target_arch == 'x64' else 'Medium',
            'network_complexity': 'High' if 'DMZ' in context.network_segment else 'Medium',
            'security_maturity': 'High' if len(context.security_controls) > 5 else 'Medium'
        }
        return profile
    
    def _assess_security_controls(self, context: AttackContext) -> Dict:
        """評估安全控制措施"""
        controls = {
            'EDR': 'Present' if 'EDR' in context.security_controls else 'Absent',
            'SIEM': 'Present' if 'SIEM' in context.security_controls else 'Absent',
            'Firewall': 'Present' if 'Firewall' in context.security_controls else 'Absent',
            'AV': 'Present' if 'Antivirus' in context.security_controls else 'Absent',
            'DLP': 'Present' if 'DLP' in context.security_controls else 'Absent'
        }
        
        # 計算安全成熟度
        present_controls = sum(1 for v in controls.values() if v == 'Present')
        controls['maturity_level'] = 'High' if present_controls >= 4 else 'Medium' if present_controls >= 2 else 'Low'
        
        return controls
    
    def _recommend_approach(self, context: AttackContext) -> str:
        """推薦攻擊方法"""
        if context.stealth_requirements == 'High':
            return 'stealth_approach'
        elif context.time_constraints < 24:
            return 'aggressive_approach'
        else:
            return 'hybrid_approach'
    
    def _select_optimal_ttps(self, context: AttackContext) -> List[Dict]:
        """選擇最優TTP"""
        selected_ttps = []
        
        # 根據上下文選擇TTP
        for tactic, techniques in self.mitre_attack_db.items():
            for technique_id, technique in techniques.items():
                # 檢查平台兼容性
                if context.target_os not in technique['platforms'] and 'All' not in technique['platforms']:
                    continue
                
                # 檢查檢測難度
                if context.stealth_requirements == 'High' and technique['detection_difficulty'] == 'High':
                    continue
                
                # 計算適用性分數
                applicability_score = self._calculate_applicability_score(technique, context)
                
                if applicability_score > 0.6:
                    selected_ttps.append({
                        'technique_id': technique_id,
                        'technique_name': technique['name'],
                        'tactic': tactic,
                        'applicability_score': applicability_score,
                        'tools': technique['tools'],
                        'success_rate': technique['success_rate']
                    })
        
        # 按適用性分數排序
        selected_ttps.sort(key=lambda x: x['applicability_score'], reverse=True)
        return selected_ttps[:10]  # 返回前10個最適用的TTP
    
    def _calculate_applicability_score(self, technique: Dict, context: AttackContext) -> float:
        """計算適用性分數"""
        score = 0.0
        
        # 基礎成功率
        score += technique['success_rate'] * 0.4
        
        # 平台兼容性
        if context.target_os in technique['platforms'] or 'All' in technique['platforms']:
            score += 0.3
        
        # 檢測難度
        if context.stealth_requirements == 'High':
            if technique['detection_difficulty'] == 'Low':
                score += 0.2
            elif technique['detection_difficulty'] == 'Medium':
                score += 0.1
        else:
            score += 0.1
        
        # 時間約束
        if context.time_constraints < 24:
            if technique['success_rate'] > 0.8:
                score += 0.1
        
        return min(score, 1.0)
    
    def _assess_attack_risks(self, context: AttackContext) -> Dict:
        """評估攻擊風險"""
        risks = {
            'detection_risk': 'High' if len(context.detection_capabilities) > 3 else 'Medium',
            'attribution_risk': 'Medium',
            'timeline_risk': 'High' if context.time_constraints < 24 else 'Low',
            'technical_risk': 'Medium',
            'overall_risk': 'Medium'
        }
        
        # 計算總體風險
        high_risks = sum(1 for v in risks.values() if v == 'High')
        if high_risks >= 2:
            risks['overall_risk'] = 'High'
        elif high_risks == 0:
            risks['overall_risk'] = 'Low'
        
        return risks
    
    def _create_attack_timeline(self, context: AttackContext) -> Dict:
        """創建攻擊時間線"""
        timeline = {
            'total_duration': context.time_constraints,
            'phases': {
                'reconnaissance': {'duration': 2, 'percentage': 4},
                'initial_access': {'duration': 4, 'percentage': 8},
                'privilege_escalation': {'duration': 6, 'percentage': 12},
                'lateral_movement': {'duration': 12, 'percentage': 25},
                'persistence': {'duration': 4, 'percentage': 8},
                'data_exfiltration': {'duration': 8, 'percentage': 17},
                'cleanup': {'duration': 2, 'percentage': 4}
            }
        }
        
        return timeline
    
    def generate_ttp_strategy(self, context: AttackContext) -> Dict:
        """生成TTP策略"""
        try:
            self.console.print("🎯 生成TTP策略...", style="blue")
            
            # 分析上下文
            analysis = self.analyze_attack_context(context)
            
            # 生成策略
            strategy = {
                'strategy_id': f"strategy_{int(time.time())}",
                'context_analysis': analysis,
                'recommended_ttps': analysis['ttp_selection'],
                'execution_plan': self._create_execution_plan(analysis),
                'contingency_plans': self._create_contingency_plans(analysis),
                'success_metrics': self._define_success_metrics(context),
                'generation_time': datetime.now().isoformat()
            }
            
            self.selected_strategies[strategy['strategy_id']] = strategy
            return strategy
            
        except Exception as e:
            self.console.print(f"❌ 生成TTP策略失敗: {e}", style="red")
            return {}
    
    def _create_execution_plan(self, analysis: Dict) -> Dict:
        """創建執行計劃"""
        plan = {
            'phase_1': {
                'name': 'Initial Reconnaissance',
                'duration': '2 hours',
                'techniques': ['T1592', 'T1595'],
                'tools': ['Nmap', 'Recon-ng', 'theHarvester'],
                'deliverables': ['Network map', 'Service inventory', 'Vulnerability scan']
            },
            'phase_2': {
                'name': 'Initial Access',
                'duration': '4 hours',
                'techniques': analysis['ttp_selection'][:2],
                'tools': ['Custom payloads', 'Phishing tools'],
                'deliverables': ['Initial foothold', 'Beacon establishment']
            },
            'phase_3': {
                'name': 'Privilege Escalation',
                'duration': '6 hours',
                'techniques': analysis['ttp_selection'][2:4],
                'tools': ['Mimikatz', 'PowerUp', 'LinPEAS'],
                'deliverables': ['Administrative access', 'Credential dump']
            },
            'phase_4': {
                'name': 'Lateral Movement',
                'duration': '12 hours',
                'techniques': analysis['ttp_selection'][4:6],
                'tools': ['CrackMapExec', 'BloodHound', 'Impacket'],
                'deliverables': ['Domain compromise', 'Network access']
            },
            'phase_5': {
                'name': 'Data Exfiltration',
                'duration': '8 hours',
                'techniques': ['T1041', 'T1048'],
                'tools': ['Custom C2', 'DNS tunneling'],
                'deliverables': ['Sensitive data', 'Exfiltration logs']
            }
        }
        
        return plan
    
    def _create_contingency_plans(self, analysis: Dict) -> List[Dict]:
        """創建應急計劃"""
        contingencies = [
            {
                'scenario': 'Detection by EDR',
                'response': 'Switch to fileless techniques, use living-off-the-land',
                'alternative_ttps': ['T1059', 'T1055', 'T1021'],
                'tools': ['PowerShell', 'WMI', 'Scheduled Tasks']
            },
            {
                'scenario': 'Network segmentation blocking',
                'response': 'Use alternative protocols, pivot through compromised hosts',
                'alternative_ttps': ['T1021', 'T1071', 'T1090'],
                'tools': ['Chisel', 'SSH tunnels', 'DNS tunneling']
            },
            {
                'scenario': 'Time constraints',
                'response': 'Accelerate attack, use multiple parallel vectors',
                'alternative_ttps': ['T1566', 'T1078', 'T1548'],
                'tools': ['Automated tools', 'Parallel execution']
            }
        ]
        
        return contingencies
    
    def _define_success_metrics(self, context: AttackContext) -> Dict:
        """定義成功指標"""
        metrics = {
            'primary_objectives': context.success_criteria,
            'secondary_objectives': [
                'Maintain persistence for 48 hours',
                'Avoid detection by security controls',
                'Compromise at least 3 additional systems',
                'Extract sensitive data'
            ],
            'key_performance_indicators': {
                'time_to_compromise': '< 24 hours',
                'detection_avoidance': '> 48 hours',
                'lateral_movement': '> 5 systems',
                'data_exfiltration': '> 1GB'
            }
        }
        
        return metrics
    
    def run_ttp_strategy_engine(self, target_info: Dict) -> Dict:
        """運行TTP策略引擎"""
        try:
            self.console.print("🚀 啟動TTP策略選擇引擎", style="bold blue")
            
            # 創建攻擊上下文
            context = AttackContext(
                target_os=target_info.get('os', 'Windows'),
                target_arch=target_info.get('arch', 'x64'),
                network_segment=target_info.get('network', 'Internal'),
                security_controls=target_info.get('security_controls', []),
                detection_capabilities=target_info.get('detection', []),
                time_constraints=target_info.get('time_limit', 48),
                stealth_requirements=target_info.get('stealth', 'Medium'),
                success_criteria=target_info.get('objectives', [])
            )
            
            # 生成策略
            strategy = self.generate_ttp_strategy(context)
            
            # 顯示結果
            self._display_strategy_results(strategy)
            
            return strategy
            
        except Exception as e:
            self.console.print(f"❌ TTP策略引擎運行失敗: {e}", style="red")
            return {}
    
    def _display_strategy_results(self, strategy: Dict):
        """顯示策略結果"""
        if not strategy:
            return
        
        # 創建結果表格
        table = Table(title="🎯 TTP策略選擇結果")
        table.add_column("階段", style="cyan")
        table.add_column("技術", style="green")
        table.add_column("工具", style="yellow")
        table.add_column("成功率", style="red")
        
        for phase_name, phase_info in strategy.get('execution_plan', {}).items():
            techniques = ', '.join([t.get('technique_name', t) for t in phase_info.get('techniques', [])])
            tools = ', '.join(phase_info.get('tools', []))
            success_rate = "85%"
            
            table.add_row(
                phase_info.get('name', phase_name),
                techniques,
                tools,
                success_rate
            )
        
        self.console.print(table)
        
        # 顯示風險評估
        risks = strategy.get('context_analysis', {}).get('risk_assessment', {})
        risk_panel = Panel(
            f"檢測風險: {risks.get('detection_risk', 'Unknown')}\n"
            f"時間風險: {risks.get('timeline_risk', 'Unknown')}\n"
            f"總體風險: {risks.get('overall_risk', 'Unknown')}",
            title="⚠️ 風險評估",
            border_style="red"
        )
        self.console.print(risk_panel)

def main():
    """主函數"""
    engine = TTPStrategyEngine()
    
    # 示例目標信息
    target_info = {
        'os': 'Windows',
        'arch': 'x64',
        'network': 'Internal',
        'security_controls': ['EDR', 'SIEM', 'Firewall'],
        'detection': ['Behavioral analysis', 'Network monitoring'],
        'time_limit': 48,
        'stealth': 'High',
        'objectives': ['Domain admin access', 'Sensitive data extraction']
    }
    
    # 運行策略引擎
    strategy = engine.run_ttp_strategy_engine(target_info)
    
    if strategy:
        console.print("✅ TTP策略生成完成", style="green")
    else:
        console.print("❌ TTP策略生成失敗", style="red")

if __name__ == "__main__":
    main()

