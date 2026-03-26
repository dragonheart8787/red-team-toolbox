#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📊 專業紅隊報告生成器 - 專業紅隊技術平台
版本: 1.0
功能: 寫出專業的紅隊報告、自動化報告生成、多格式輸出、詳細分析
"""

import os
import sys
import json
import time
import random
import base64
import hashlib
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass, asdict
import yaml
import xml.etree.ElementTree as ET
from jinja2 import Template, Environment, FileSystemLoader
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
import weasyprint
from markdown import markdown

# 自定義模組
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.progress import Progress

console = Console()

@dataclass
class AttackFinding:
    """攻擊發現結構"""
    finding_id: str
    title: str
    description: str
    severity: str
    cvss_score: float
    category: str
    technique_id: str
    technique_name: str
    evidence: List[str]
    impact: str
    recommendations: List[str]
    remediation_effort: str
    business_impact: str

@dataclass
class AttackTimeline:
    """攻擊時間線結構"""
    event_id: str
    timestamp: datetime
    phase: str
    action: str
    target: str
    technique: str
    result: str
    evidence: str
    impact_level: str

@dataclass
class ExecutiveSummary:
    """執行摘要結構"""
    assessment_overview: str
    key_findings: List[str]
    business_impact: str
    risk_level: str
    immediate_actions: List[str]
    strategic_recommendations: List[str]
    overall_security_posture: str

@dataclass
class TechnicalDetails:
    """技術詳情結構"""
    attack_vectors: List[str]
    compromised_systems: List[str]
    data_accessed: List[str]
    persistence_mechanisms: List[str]
    lateral_movement_paths: List[str]
    exfiltration_methods: List[str]
    detection_evasion: List[str]

class ProfessionalRedTeamReportGenerator:
    """專業紅隊報告生成器"""
    
    def __init__(self):
        self.console = Console()
        self.report_templates = self.load_report_templates()
        self.mitre_attack_mapping = self.load_mitre_attack_mapping()
        self.severity_levels = {
            'Critical': {'score': 9.0, 'color': '#FF0000', 'priority': 1},
            'High': {'score': 7.0, 'color': '#FF6600', 'priority': 2},
            'Medium': {'score': 5.0, 'color': '#FFCC00', 'priority': 3},
            'Low': {'score': 3.0, 'color': '#00CC00', 'priority': 4},
            'Info': {'score': 1.0, 'color': '#0066CC', 'priority': 5}
        }
        
    def load_report_templates(self) -> Dict:
        """載入報告模板"""
        return {
            'executive_summary': '''
# 執行摘要

## 評估概述
{{ assessment_overview }}

## 關鍵發現
{% for finding in key_findings %}
- {{ finding }}
{% endfor %}

## 業務影響
{{ business_impact }}

## 風險等級
**{{ risk_level }}**

## 立即行動建議
{% for action in immediate_actions %}
- {{ action }}
{% endfor %}

## 戰略建議
{% for recommendation in strategic_recommendations %}
- {{ recommendation }}
{% endfor %}

## 整體安全態勢
{{ overall_security_posture }}
''',
            'technical_findings': '''
# 技術發現

{% for finding in findings %}
## {{ finding.title }}

**嚴重程度**: {{ finding.severity }} (CVSS: {{ finding.cvss_score }})
**類別**: {{ finding.category }}
**技術**: {{ finding.technique_name }} ({{ finding.technique_id }})

### 描述
{{ finding.description }}

### 影響
{{ finding.impact }}

### 證據
{% for evidence in finding.evidence %}
- {{ evidence }}
{% endfor %}

### 建議
{% for recommendation in finding.recommendations %}
- {{ recommendation }}
{% endfor %}

### 修復工作量
{{ finding.remediation_effort }}

---
{% endfor %}
''',
            'attack_timeline': '''
# 攻擊時間線

| 時間 | 階段 | 行動 | 目標 | 技術 | 結果 | 影響 |
|------|------|------|------|------|------|------|
{% for event in timeline %}
| {{ event.timestamp.strftime('%Y-%m-%d %H:%M:%S') }} | {{ event.phase }} | {{ event.action }} | {{ event.target }} | {{ event.technique }} | {{ event.result }} | {{ event.impact_level }} |
{% endfor %}
''',
            'recommendations': '''
# 建議與修復

## 立即修復 (24小時內)
{% for finding in critical_findings %}
### {{ finding.title }}
- **優先級**: 最高
- **建議**: {{ finding.recommendations[0] }}
- **預估時間**: {{ finding.remediation_effort }}
{% endfor %}

## 短期修復 (1-4週)
{% for finding in high_findings %}
### {{ finding.title }}
- **優先級**: 高
- **建議**: {{ finding.recommendations[0] }}
- **預估時間**: {{ finding.remediation_effort }}
{% endfor %}

## 中期修復 (1-3個月)
{% for finding in medium_findings %}
### {{ finding.title }}
- **優先級**: 中
- **建議**: {{ finding.recommendations[0] }}
- **預估時間**: {{ finding.remediation_effort }}
{% endfor %}

## 長期改進 (3-12個月)
{% for finding in low_findings %}
### {{ finding.title }}
- **優先級**: 低
- **建議**: {{ finding.recommendations[0] }}
- **預估時間**: {{ finding.remediation_effort }}
{% endfor %}
'''
        }
    
    def load_mitre_attack_mapping(self) -> Dict:
        """載入MITRE ATT&CK映射"""
        return {
            'T1078': {'name': 'Valid Accounts', 'tactic': 'Initial Access'},
            'T1566': {'name': 'Phishing', 'tactic': 'Initial Access'},
            'T1055': {'name': 'Process Injection', 'tactic': 'Privilege Escalation'},
            'T1548': {'name': 'Abuse Elevation Control Mechanism', 'tactic': 'Privilege Escalation'},
            'T1021': {'name': 'Remote Services', 'tactic': 'Lateral Movement'},
            'T1550': {'name': 'Use Alternate Authentication Material', 'tactic': 'Lateral Movement'},
            'T1543': {'name': 'Create or Modify System Process', 'tactic': 'Persistence'},
            'T1053': {'name': 'Scheduled Task/Job', 'tactic': 'Persistence'},
            'T1041': {'name': 'Exfiltration Over C2 Channel', 'tactic': 'Exfiltration'},
            'T1048': {'name': 'Exfiltration Over Alternative Protocol', 'tactic': 'Exfiltration'},
            'T1070': {'name': 'Indicator Removal', 'tactic': 'Defense Evasion'},
            'T1562': {'name': 'Impair Defenses', 'tactic': 'Defense Evasion'}
        }
    
    def generate_executive_summary(self, attack_data: Dict) -> ExecutiveSummary:
        """生成執行摘要"""
        try:
            self.console.print("📊 生成執行摘要...", style="blue")
            
            # 分析攻擊數據
            total_findings = len(attack_data.get('findings', []))
            critical_findings = len([f for f in attack_data.get('findings', []) if f.get('severity') == 'Critical'])
            high_findings = len([f for f in attack_data.get('findings', []) if f.get('severity') == 'High'])
            
            # 計算風險等級
            if critical_findings > 0:
                risk_level = 'Critical'
            elif high_findings > 2:
                risk_level = 'High'
            elif high_findings > 0:
                risk_level = 'Medium'
            else:
                risk_level = 'Low'
            
            # 生成關鍵發現
            key_findings = [
                f"發現 {total_findings} 個安全問題，其中 {critical_findings} 個嚴重問題",
                f"成功滲透 {len(attack_data.get('compromised_systems', []))} 個系統",
                f"獲得 {len(attack_data.get('privileged_accounts', []))} 個特權帳戶訪問權限",
                f"外洩 {attack_data.get('data_exfiltrated', 0)} MB 敏感數據"
            ]
            
            # 生成業務影響
            business_impact = self._assess_business_impact(attack_data)
            
            # 生成立即行動建議
            immediate_actions = [
                "立即修復所有嚴重安全漏洞",
                "重置所有被洩露的憑證",
                "加強監控和檢測能力",
                "實施緊急安全補丁"
            ]
            
            # 生成戰略建議
            strategic_recommendations = [
                "實施零信任安全架構",
                "加強員工安全意識培訓",
                "建立持續安全監控機制",
                "定期進行滲透測試和紅隊演練"
            ]
            
            summary = ExecutiveSummary(
                assessment_overview=f"本次紅隊演練持續 {attack_data.get('duration', 48)} 小時，成功識別並利用了多個安全漏洞。",
                key_findings=key_findings,
                business_impact=business_impact,
                risk_level=risk_level,
                immediate_actions=immediate_actions,
                strategic_recommendations=strategic_recommendations,
                overall_security_posture="整體安全態勢需要顯著改善，建議立即採取行動。"
            )
            
            return summary
            
        except Exception as e:
            self.console.print(f"❌ 生成執行摘要失敗: {e}", style="red")
            return None
    
    def _assess_business_impact(self, attack_data: Dict) -> str:
        """評估業務影響"""
        impacts = []
        
        # 數據外洩影響
        data_exfiltrated = attack_data.get('data_exfiltrated', 0)
        if data_exfiltrated > 1000:
            impacts.append("大量敏感數據外洩，可能導致合規違規和財務損失")
        elif data_exfiltrated > 100:
            impacts.append("中等規模數據外洩，存在合規風險")
        
        # 系統影響
        compromised_systems = len(attack_data.get('compromised_systems', []))
        if compromised_systems > 10:
            impacts.append("大規模系統被滲透，業務連續性受到威脅")
        elif compromised_systems > 5:
            impacts.append("多個關鍵系統被滲透，存在業務中斷風險")
        
        # 憑證影響
        privileged_accounts = len(attack_data.get('privileged_accounts', []))
        if privileged_accounts > 0:
            impacts.append("特權帳戶被洩露，可能導致進一步的系統滲透")
        
        return "；".join(impacts) if impacts else "未發現重大業務影響"
    
    def generate_technical_findings(self, attack_data: Dict) -> List[AttackFinding]:
        """生成技術發現"""
        try:
            self.console.print("🔍 生成技術發現...", style="blue")
            
            findings = []
            
            # 從攻擊數據生成發現
            for i, finding_data in enumerate(attack_data.get('findings', [])):
                finding = AttackFinding(
                    finding_id=f"FINDING-{i+1:03d}",
                    title=finding_data.get('title', f'安全問題 {i+1}'),
                    description=finding_data.get('description', ''),
                    severity=finding_data.get('severity', 'Medium'),
                    cvss_score=finding_data.get('cvss_score', 5.0),
                    category=finding_data.get('category', 'Security'),
                    technique_id=finding_data.get('technique_id', 'T0000'),
                    technique_name=self.mitre_attack_mapping.get(finding_data.get('technique_id', 'T0000'), {}).get('name', 'Unknown'),
                    evidence=finding_data.get('evidence', []),
                    impact=finding_data.get('impact', ''),
                    recommendations=finding_data.get('recommendations', []),
                    remediation_effort=finding_data.get('remediation_effort', 'Medium'),
                    business_impact=finding_data.get('business_impact', '')
                )
                findings.append(finding)
            
            # 如果沒有發現，生成默認發現
            if not findings:
                findings = self._generate_default_findings(attack_data)
            
            return findings
            
        except Exception as e:
            self.console.print(f"❌ 生成技術發現失敗: {e}", style="red")
            return []
    
    def _generate_default_findings(self, attack_data: Dict) -> List[AttackFinding]:
        """生成默認發現"""
        findings = []
        
        # 基於攻擊數據生成發現
        if attack_data.get('compromised_systems'):
            findings.append(AttackFinding(
                finding_id="FINDING-001",
                title="多個系統被成功滲透",
                description="紅隊成功滲透了多個目標系統，表明存在嚴重的安全漏洞。",
                severity="High",
                cvss_score=8.5,
                category="System Compromise",
                technique_id="T1021",
                technique_name="Remote Services",
                evidence=[f"成功訪問系統: {', '.join(attack_data.get('compromised_systems', [])[:3])}"],
                impact="攻擊者可以完全控制被滲透的系統，可能導致數據外洩和進一步的橫向移動。",
                recommendations=[
                    "立即修復所有被利用的漏洞",
                    "加強網路分段和訪問控制",
                    "實施多因子認證",
                    "加強監控和檢測"
                ],
                remediation_effort="High",
                business_impact="高風險，可能導致業務中斷和數據外洩"
            ))
        
        if attack_data.get('privileged_accounts'):
            findings.append(AttackFinding(
                finding_id="FINDING-002",
                title="特權帳戶憑證被洩露",
                description="紅隊成功獲得了多個特權帳戶的訪問權限。",
                severity="Critical",
                cvss_score=9.0,
                category="Credential Compromise",
                technique_id="T1078",
                technique_name="Valid Accounts",
                evidence=[f"洩露的帳戶: {', '.join(attack_data.get('privileged_accounts', [])[:3])}"],
                impact="攻擊者可以使用特權帳戶進行進一步的系統滲透和數據訪問。",
                recommendations=[
                    "立即重置所有被洩露的憑證",
                    "實施特權訪問管理(PAM)",
                    "加強憑證保護機制",
                    "實施零信任架構"
                ],
                remediation_effort="High",
                business_impact="極高風險，可能導致完全系統控制"
            ))
        
        if attack_data.get('data_exfiltrated', 0) > 0:
            findings.append(AttackFinding(
                finding_id="FINDING-003",
                title="敏感數據被成功外洩",
                description=f"紅隊成功外洩了 {attack_data.get('data_exfiltrated', 0)} MB 的敏感數據。",
                severity="High",
                cvss_score=7.5,
                category="Data Exfiltration",
                technique_id="T1041",
                technique_name="Exfiltration Over C2 Channel",
                evidence=[f"外洩數據量: {attack_data.get('data_exfiltrated', 0)} MB"],
                impact="敏感數據外洩可能導致合規違規、財務損失和聲譽損害。",
                recommendations=[
                    "實施數據洩露防護(DLP)",
                    "加強網路監控",
                    "實施數據加密",
                    "建立數據分類和保護機制"
                ],
                remediation_effort="Medium",
                business_impact="高風險，可能導致合規違規和財務損失"
            ))
        
        return findings
    
    def generate_attack_timeline(self, attack_data: Dict) -> List[AttackTimeline]:
        """生成攻擊時間線"""
        try:
            self.console.print("⏰ 生成攻擊時間線...", style="blue")
            
            timeline = []
            start_time = datetime.now() - timedelta(hours=attack_data.get('duration', 48))
            
            # 生成時間線事件
            phases = [
                ('reconnaissance', '情報收集', 'T1592', 'Gather Victim Host Information'),
                ('initial_access', '初始訪問', 'T1078', 'Valid Accounts'),
                ('privilege_escalation', '權限提升', 'T1055', 'Process Injection'),
                ('lateral_movement', '橫向移動', 'T1021', 'Remote Services'),
                ('persistence', '持久化', 'T1543', 'Create or Modify System Process'),
                ('data_exfiltration', '數據外洩', 'T1041', 'Exfiltration Over C2 Channel'),
                ('cleanup', '清理', 'T1070', 'Indicator Removal')
            ]
            
            for i, (phase, phase_name, technique_id, technique_name) in enumerate(phases):
                event_time = start_time + timedelta(hours=i * 6)
                
                timeline.append(AttackTimeline(
                    event_id=f"EVENT-{i+1:03d}",
                    timestamp=event_time,
                    phase=phase_name,
                    action=f"執行{phase_name}階段",
                    target=attack_data.get('target', '目標系統'),
                    technique=technique_name,
                    result="成功",
                    evidence=f"階段{i+1}執行完成",
                    impact_level="High" if i > 2 else "Medium"
                ))
            
            return timeline
            
        except Exception as e:
            self.console.print(f"❌ 生成攻擊時間線失敗: {e}", style="red")
            return []
    
    def generate_technical_details(self, attack_data: Dict) -> TechnicalDetails:
        """生成技術詳情"""
        try:
            self.console.print("🔧 生成技術詳情...", style="blue")
            
            details = TechnicalDetails(
                attack_vectors=attack_data.get('attack_vectors', ['Phishing', 'Vulnerability Exploitation']),
                compromised_systems=attack_data.get('compromised_systems', []),
                data_accessed=attack_data.get('data_accessed', ['User credentials', 'System configurations']),
                persistence_mechanisms=attack_data.get('persistence_mechanisms', ['Scheduled tasks', 'Registry keys']),
                lateral_movement_paths=attack_data.get('lateral_movement_paths', ['RDP', 'SMB', 'WinRM']),
                exfiltration_methods=attack_data.get('exfiltration_methods', ['HTTP', 'DNS']),
                detection_evasion=attack_data.get('detection_evasion', ['Process injection', 'Living off the land'])
            )
            
            return details
            
        except Exception as e:
            self.console.print(f"❌ 生成技術詳情失敗: {e}", style="red")
            return None
    
    def generate_pdf_report(self, report_data: Dict, output_path: str) -> bool:
        """生成PDF報告"""
        try:
            self.console.print("📄 生成PDF報告...", style="blue")
            
            doc = SimpleDocTemplate(output_path, pagesize=A4)
            styles = getSampleStyleSheet()
            story = []
            
            # 標題
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                spaceAfter=30,
                alignment=TA_CENTER,
                textColor=colors.darkblue
            )
            story.append(Paragraph("紅隊演練報告", title_style))
            story.append(Spacer(1, 20))
            
            # 執行摘要
            story.append(Paragraph("執行摘要", styles['Heading2']))
            story.append(Paragraph(report_data.get('executive_summary', {}).get('assessment_overview', ''), styles['Normal']))
            story.append(Spacer(1, 12))
            
            # 關鍵發現表格
            findings_data = [['發現', '嚴重程度', 'CVSS分數', '類別']]
            for finding in report_data.get('findings', []):
                findings_data.append([
                    finding.get('title', ''),
                    finding.get('severity', ''),
                    str(finding.get('cvss_score', 0)),
                    finding.get('category', '')
                ])
            
            findings_table = Table(findings_data)
            findings_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 14),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            story.append(findings_table)
            story.append(PageBreak())
            
            # 技術發現詳情
            story.append(Paragraph("技術發現詳情", styles['Heading2']))
            for finding in report_data.get('findings', []):
                story.append(Paragraph(finding.get('title', ''), styles['Heading3']))
                story.append(Paragraph(f"嚴重程度: {finding.get('severity', '')} (CVSS: {finding.get('cvss_score', 0)})", styles['Normal']))
                story.append(Paragraph(f"描述: {finding.get('description', '')}", styles['Normal']))
                story.append(Paragraph(f"影響: {finding.get('impact', '')}", styles['Normal']))
                story.append(Spacer(1, 12))
            
            # 建議
            story.append(Paragraph("建議與修復", styles['Heading2']))
            for finding in report_data.get('findings', []):
                if finding.get('recommendations'):
                    story.append(Paragraph(f"{finding.get('title', '')} - 建議:", styles['Heading3']))
                    for rec in finding.get('recommendations', []):
                        story.append(Paragraph(f"• {rec}", styles['Normal']))
                    story.append(Spacer(1, 6))
            
            # 生成PDF
            doc.build(story)
            
            self.console.print(f"✅ PDF報告生成完成: {output_path}", style="green")
            return True
            
        except Exception as e:
            self.console.print(f"❌ 生成PDF報告失敗: {e}", style="red")
            return False
    
    def generate_html_report(self, report_data: Dict, output_path: str) -> bool:
        """生成HTML報告"""
        try:
            self.console.print("🌐 生成HTML報告...", style="blue")
            
            # 使用Jinja2模板生成HTML
            env = Environment(loader=FileSystemLoader('.'))
            
            html_template = '''
<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>紅隊演練報告</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; }
        .header { text-align: center; color: #2c3e50; border-bottom: 3px solid #3498db; padding-bottom: 20px; }
        .section { margin: 30px 0; }
        .finding { background: #f8f9fa; padding: 20px; margin: 15px 0; border-left: 4px solid #3498db; }
        .critical { border-left-color: #e74c3c; }
        .high { border-left-color: #f39c12; }
        .medium { border-left-color: #f1c40f; }
        .low { border-left-color: #27ae60; }
        .timeline { background: #ecf0f1; padding: 20px; border-radius: 5px; }
        .recommendation { background: #e8f5e8; padding: 15px; margin: 10px 0; border-radius: 5px; }
        table { width: 100%; border-collapse: collapse; margin: 20px 0; }
        th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
        th { background-color: #3498db; color: white; }
        .severity-critical { color: #e74c3c; font-weight: bold; }
        .severity-high { color: #f39c12; font-weight: bold; }
        .severity-medium { color: #f1c40f; font-weight: bold; }
        .severity-low { color: #27ae60; font-weight: bold; }
    </style>
</head>
<body>
    <div class="header">
        <h1>紅隊演練報告</h1>
        <p>生成時間: {{ report_data.generation_time }}</p>
    </div>
    
    <div class="section">
        <h2>執行摘要</h2>
        <p>{{ report_data.executive_summary.assessment_overview }}</p>
        
        <h3>關鍵發現</h3>
        <ul>
        {% for finding in report_data.executive_summary.key_findings %}
            <li>{{ finding }}</li>
        {% endfor %}
        </ul>
        
        <h3>風險等級</h3>
        <p><strong>{{ report_data.executive_summary.risk_level }}</strong></p>
    </div>
    
    <div class="section">
        <h2>技術發現</h2>
        {% for finding in report_data.findings %}
        <div class="finding {{ finding.severity.lower() }}">
            <h3>{{ finding.title }}</h3>
            <p><strong>嚴重程度:</strong> <span class="severity-{{ finding.severity.lower() }}">{{ finding.severity }}</span> (CVSS: {{ finding.cvss_score }})</p>
            <p><strong>描述:</strong> {{ finding.description }}</p>
            <p><strong>影響:</strong> {{ finding.impact }}</p>
            
            <h4>證據</h4>
            <ul>
            {% for evidence in finding.evidence %}
                <li>{{ evidence }}</li>
            {% endfor %}
            </ul>
            
            <h4>建議</h4>
            <ul>
            {% for recommendation in finding.recommendations %}
                <li>{{ recommendation }}</li>
            {% endfor %}
            </ul>
        </div>
        {% endfor %}
    </div>
    
    <div class="section">
        <h2>攻擊時間線</h2>
        <div class="timeline">
            <table>
                <tr>
                    <th>時間</th>
                    <th>階段</th>
                    <th>行動</th>
                    <th>目標</th>
                    <th>技術</th>
                    <th>結果</th>
                </tr>
                {% for event in report_data.timeline %}
                <tr>
                    <td>{{ event.timestamp.strftime('%Y-%m-%d %H:%M:%S') }}</td>
                    <td>{{ event.phase }}</td>
                    <td>{{ event.action }}</td>
                    <td>{{ event.target }}</td>
                    <td>{{ event.technique }}</td>
                    <td>{{ event.result }}</td>
                </tr>
                {% endfor %}
            </table>
        </div>
    </div>
    
    <div class="section">
        <h2>建議與修復</h2>
        {% for finding in report_data.findings %}
        {% if finding.severity == 'Critical' %}
        <div class="recommendation">
            <h3>{{ finding.title }} - 立即修復</h3>
            <ul>
            {% for recommendation in finding.recommendations %}
                <li>{{ recommendation }}</li>
            {% endfor %}
            </ul>
        </div>
        {% endif %}
        {% endfor %}
    </div>
</body>
</html>
'''
            
            template = Template(html_template)
            html_content = template.render(report_data=report_data)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            self.console.print(f"✅ HTML報告生成完成: {output_path}", style="green")
            return True
            
        except Exception as e:
            self.console.print(f"❌ 生成HTML報告失敗: {e}", style="red")
            return False
    
    def generate_markdown_report(self, report_data: Dict, output_path: str) -> bool:
        """生成Markdown報告"""
        try:
            self.console.print("📝 生成Markdown報告...", style="blue")
            
            markdown_content = f"""# 紅隊演練報告

**生成時間**: {report_data.get('generation_time', datetime.now().isoformat())}

## 執行摘要

{report_data.get('executive_summary', {}).get('assessment_overview', '')}

### 關鍵發現

"""
            
            for finding in report_data.get('executive_summary', {}).get('key_findings', []):
                markdown_content += f"- {finding}\n"
            
            markdown_content += f"""
### 風險等級
**{report_data.get('executive_summary', {}).get('risk_level', 'Unknown')}**

## 技術發現

"""
            
            for finding in report_data.get('findings', []):
                markdown_content += f"""### {finding.get('title', '')}

**嚴重程度**: {finding.get('severity', '')} (CVSS: {finding.get('cvss_score', 0)})
**類別**: {finding.get('category', '')}

#### 描述
{finding.get('description', '')}

#### 影響
{finding.get('impact', '')}

#### 證據
"""
                for evidence in finding.get('evidence', []):
                    markdown_content += f"- {evidence}\n"
                
                markdown_content += """
#### 建議
"""
                for recommendation in finding.get('recommendations', []):
                    markdown_content += f"- {recommendation}\n"
                
                markdown_content += "\n---\n\n"
            
            markdown_content += """## 攻擊時間線

| 時間 | 階段 | 行動 | 目標 | 技術 | 結果 |
|------|------|------|------|------|------|
"""
            
            for event in report_data.get('timeline', []):
                markdown_content += f"| {event.get('timestamp', '').strftime('%Y-%m-%d %H:%M:%S')} | {event.get('phase', '')} | {event.get('action', '')} | {event.get('target', '')} | {event.get('technique', '')} | {event.get('result', '')} |\n"
            
            markdown_content += """
## 建議與修復

### 立即修復 (24小時內)
"""
            
            for finding in report_data.get('findings', []):
                if finding.get('severity') == 'Critical':
                    markdown_content += f"""#### {finding.get('title', '')}
- **優先級**: 最高
- **建議**: {finding.get('recommendations', [''])[0]}
- **預估時間**: {finding.get('remediation_effort', '')}

"""
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(markdown_content)
            
            self.console.print(f"✅ Markdown報告生成完成: {output_path}", style="green")
            return True
            
        except Exception as e:
            self.console.print(f"❌ 生成Markdown報告失敗: {e}", style="red")
            return False
    
    def generate_comprehensive_report(self, attack_data: Dict, output_dir: str = "reports") -> Dict:
        """生成綜合報告"""
        try:
            self.console.print("📊 生成綜合紅隊報告...", style="bold blue")
            
            # 創建輸出目錄
            os.makedirs(output_dir, exist_ok=True)
            
            # 生成報告組件
            executive_summary = self.generate_executive_summary(attack_data)
            findings = self.generate_technical_findings(attack_data)
            timeline = self.generate_attack_timeline(attack_data)
            technical_details = self.generate_technical_details(attack_data)
            
            # 組合報告數據
            report_data = {
                'generation_time': datetime.now().isoformat(),
                'executive_summary': asdict(executive_summary) if executive_summary else {},
                'findings': [asdict(finding) for finding in findings],
                'timeline': [asdict(event) for event in timeline],
                'technical_details': asdict(technical_details) if technical_details else {},
                'attack_data': attack_data
            }
            
            # 生成不同格式的報告
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            # PDF報告
            pdf_path = os.path.join(output_dir, f"red_team_report_{timestamp}.pdf")
            self.generate_pdf_report(report_data, pdf_path)
            
            # HTML報告
            html_path = os.path.join(output_dir, f"red_team_report_{timestamp}.html")
            self.generate_html_report(report_data, html_path)
            
            # Markdown報告
            md_path = os.path.join(output_dir, f"red_team_report_{timestamp}.md")
            self.generate_markdown_report(report_data, md_path)
            
            # JSON報告
            json_path = os.path.join(output_dir, f"red_team_report_{timestamp}.json")
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(report_data, f, ensure_ascii=False, indent=2, default=str)
            
            # 顯示報告摘要
            self._display_report_summary(report_data, output_dir)
            
            return report_data
            
        except Exception as e:
            self.console.print(f"❌ 生成綜合報告失敗: {e}", style="red")
            return {}
    
    def _display_report_summary(self, report_data: Dict, output_dir: str):
        """顯示報告摘要"""
        try:
            # 創建摘要表格
            table = Table(title="📊 紅隊報告摘要")
            table.add_column("項目", style="cyan")
            table.add_column("數量", style="green")
            table.add_column("詳情", style="yellow")
            
            # 添加統計資訊
            findings = report_data.get('findings', [])
            critical_count = len([f for f in findings if f.get('severity') == 'Critical'])
            high_count = len([f for f in findings if f.get('severity') == 'High'])
            medium_count = len([f for f in findings if f.get('severity') == 'Medium'])
            low_count = len([f for f in findings if f.get('severity') == 'Low'])
            
            table.add_row("總發現數", str(len(findings)), f"嚴重: {critical_count}, 高: {high_count}, 中: {medium_count}, 低: {low_count}")
            table.add_row("攻擊時間線", str(len(report_data.get('timeline', []))), "包含完整的攻擊過程")
            table.add_row("風險等級", report_data.get('executive_summary', {}).get('risk_level', 'Unknown'), "基於發現的嚴重程度評估")
            table.add_row("報告格式", "4種", "PDF, HTML, Markdown, JSON")
            table.add_row("輸出目錄", output_dir, "所有報告文件")
            
            self.console.print(table)
            
            # 顯示關鍵建議
            recommendations_panel = Panel(
                "\n".join(report_data.get('executive_summary', {}).get('immediate_actions', [])),
                title="🚨 立即行動建議",
                border_style="red"
            )
            self.console.print(recommendations_panel)
            
        except Exception as e:
            self.console.print(f"❌ 顯示報告摘要失敗: {e}", style="red")
    
    def run_professional_report_generator(self, attack_data: Dict) -> Dict:
        """運行專業紅隊報告生成器"""
        try:
            self.console.print("🚀 啟動專業紅隊報告生成器", style="bold blue")
            
            # 生成綜合報告
            report_data = self.generate_comprehensive_report(attack_data)
            
            if report_data:
                self.console.print("✅ 專業紅隊報告生成完成", style="green")
                return report_data
            else:
                self.console.print("❌ 專業紅隊報告生成失敗", style="red")
                return {}
                
        except Exception as e:
            self.console.print(f"❌ 專業紅隊報告生成器運行失敗: {e}", style="red")
            return {}

def main():
    """主函數"""
    generator = ProfessionalRedTeamReportGenerator()
    
    # 示例攻擊數據
    attack_data = {
        'duration': 48,
        'target': '目標組織',
        'compromised_systems': ['192.168.1.10', '192.168.1.20', '192.168.1.30'],
        'privileged_accounts': ['admin', 'administrator', 'root'],
        'data_exfiltrated': 500,
        'attack_vectors': ['Phishing', 'Vulnerability Exploitation'],
        'findings': [
            {
                'title': 'SQL注入漏洞',
                'description': '在Web應用中發現SQL注入漏洞',
                'severity': 'High',
                'cvss_score': 8.5,
                'category': 'Web Application',
                'technique_id': 'T1190',
                'impact': '可能導致數據庫完全控制',
                'recommendations': ['修復SQL注入漏洞', '實施輸入驗證', '使用參數化查詢'],
                'remediation_effort': 'Medium'
            }
        ]
    }
    
    # 運行報告生成器
    report_data = generator.run_professional_report_generator(attack_data)
    
    if report_data:
        console.print("✅ 專業紅隊報告生成完成", style="green")
    else:
        console.print("❌ 專業紅隊報告生成失敗", style="red")

if __name__ == "__main__":
    main()

