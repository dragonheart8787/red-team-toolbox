#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
威脅分析器
用於分析各種惡意軟體威脅和攻擊模式
"""

import requests
import json
import time
import re
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

class ThreatAnalyzer:
    def __init__(self):
        self.console = Console()
        self.analysis_results = {}
        
    def print_banner(self):
        """顯示工具橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                    威脅分析器 v1.0                            ║
║                    Threat Analyzer                           ║
╚══════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold blue"))
        
    def analyze_spyware_threats(self):
        """分析間諜軟體威脅"""
        self.console.print(f"\n[bold red]🕵️ 間諜軟體威脅分析[/bold red]")
        
        spyware_threats = {
            'penetration_methods': [
                {
                    'method': '捆綁安裝',
                    'description': '附在常見軟體中，趁使用者安裝時偷偷安裝',
                    'risk_level': '高',
                    'examples': ['免費軟體', '工具列', '瀏覽器擴充功能']
                },
                {
                    'method': '惡意網站',
                    'description': '透過不安全網站下載，利用瀏覽器漏洞',
                    'risk_level': '高',
                    'examples': ['破解網站', '盜版軟體', '釣魚網站']
                },
                {
                    'method': '釣魚郵件',
                    'description': '偽裝成合法郵件，誘導下載惡意附件',
                    'risk_level': '中',
                    'examples': ['假發票', '假通知', '假更新']
                }
            ],
            'monitoring_capabilities': [
                {
                    'capability': '鍵盤記錄',
                    'description': '記錄所有按鍵，包括密碼和信用卡號',
                    'data_collected': ['登入憑證', 'PIN碼', '信用卡號', '個人訊息']
                },
                {
                    'capability': '螢幕截圖',
                    'description': '定期截取螢幕畫面，監控使用者活動',
                    'data_collected': ['螢幕內容', '應用程式視窗', '桌面活動']
                },
                {
                    'capability': '瀏覽器監控',
                    'description': '追蹤瀏覽歷史、書籤、下載記錄',
                    'data_collected': ['瀏覽歷史', '搜尋記錄', '下載檔案', 'Cookie']
                },
                {
                    'capability': '檔案監控',
                    'description': '監控檔案系統變化，竊取重要文件',
                    'data_collected': ['文件檔案', '圖片', '影片', '音訊檔案']
                }
            ],
            'data_exfiltration': [
                {
                    'method': '隱密傳輸',
                    'description': '在背景將資料回傳給攻擊者',
                    'destinations': ['C&C伺服器', '第三方買家', '暗網市場']
                },
                {
                    'method': '加密通道',
                    'description': '使用加密通訊避免被偵測',
                    'protocols': ['HTTPS', 'SSL/TLS', 'VPN', '代理伺服器']
                }
            ]
        }
        
        self.analysis_results['spyware_threats'] = spyware_threats
        return spyware_threats
        
    def analyze_rat_threats(self):
        """分析RAT威脅"""
        self.console.print(f"\n[bold orange]🐀 RAT威脅分析[/bold orange]")
        
        rat_threats = {
            'penetration_methods': [
                {
                    'method': '釣魚郵件',
                    'description': '偽裝成合法檔案，誘導執行',
                    'risk_level': '高',
                    'examples': ['假發票', '假履歷', '假文件']
                },
                {
                    'method': '社交工程',
                    'description': '利用人性弱點，誘導下載',
                    'risk_level': '中',
                    'examples': ['假優惠', '假中獎', '假求助']
                },
                {
                    'method': '惡意下載',
                    'description': '透過惡意網站或廣告下載',
                    'risk_level': '高',
                    'examples': ['假更新', '假驅動程式', '假外掛']
                },
                {
                    'method': '漏洞利用',
                    'description': '利用系統或應用程式漏洞',
                    'risk_level': '極高',
                    'examples': ['零日漏洞', '已知漏洞', '配置錯誤']
                }
            ],
            'persistence_techniques': [
                {
                    'technique': '程序注入',
                    'description': '將惡意程式碼注入合法程序',
                    'detection_difficulty': '困難'
                },
                {
                    'technique': '登錄檔修改',
                    'description': '修改系統登錄檔實現開機自啟',
                    'detection_difficulty': '中等'
                },
                {
                    'technique': '自我加密',
                    'description': '加密自身避免被偵測',
                    'detection_difficulty': '困難'
                },
                {
                    'technique': '多形態技術',
                    'description': '動態改變程式碼結構',
                    'detection_difficulty': '極困難'
                }
            ],
            'control_capabilities': [
                {
                    'capability': '遠端控制',
                    'description': '完全控制受害者系統',
                    'functions': ['螢幕監控', '鍵盤控制', '滑鼠控制', '檔案操作']
                },
                {
                    'capability': '資料竊取',
                    'description': '竊取各種敏感資料',
                    'functions': ['檔案下載', '密碼竊取', '憑證收集', '個人資料']
                },
                {
                    'capability': '橫向移動',
                    'description': '在內部網路中擴散',
                    'functions': ['網路掃描', '漏洞利用', '權限提升', '橫向感染']
                },
                {
                    'capability': '安全工具停用',
                    'description': '停用防毒軟體和防火牆',
                    'functions': ['防毒停用', '防火牆停用', 'UAC繞過', '監控停用']
                }
            ]
        }
        
        self.analysis_results['rat_threats'] = rat_threats
        return rat_threats
        
    def analyze_keylogger_threats(self):
        """分析鍵盤側錄器威脅"""
        self.console.print(f"\n[bold purple]⌨️ 鍵盤側錄器威脅分析[/bold purple]")
        
        keylogger_threats = {
            'types': [
                {
                    'type': '軟體型側錄器',
                    'description': '透過軟體實現的鍵盤監控',
                    'installation': ['網頁腳本', '釣魚郵件', '捆綁軟體'],
                    'detection': '相對容易'
                },
                {
                    'type': '硬體型側錄器',
                    'description': '安裝在鍵盤與電腦之間的硬體設備',
                    'installation': ['實體安裝', 'USB設備', 'PS/2轉接器'],
                    'detection': '困難'
                },
                {
                    'type': 'API層側錄器',
                    'description': '利用系統API監控鍵盤輸入',
                    'installation': ['系統鉤子', 'API攔截', '驅動程式'],
                    'detection': '中等'
                }
            ],
            'recording_capabilities': [
                {
                    'capability': '按鍵記錄',
                    'description': '記錄所有按鍵輸入',
                    'data_collected': ['密碼', '信用卡號', '個人訊息', '聊天記錄']
                },
                {
                    'capability': '表單抓取',
                    'description': '直接從表單欄位抓取資料',
                    'data_collected': ['登入表單', '支付表單', '註冊表單']
                },
                {
                    'capability': '螢幕截圖',
                    'description': '配合按鍵記錄截取螢幕',
                    'data_collected': ['應用程式視窗', '對話框', '錯誤訊息']
                },
                {
                    'capability': '剪貼簿監控',
                    'description': '監控剪貼簿內容',
                    'data_collected': ['複製的文字', '圖片', '檔案路徑']
                }
            ],
            'data_transmission': [
                {
                    'method': '即時傳輸',
                    'description': '即時將資料傳送給攻擊者',
                    'advantages': ['即時性高', '資料完整'],
                    'disadvantages': ['容易被偵測', '網路依賴']
                },
                {
                    'method': '批次傳輸',
                    'description': '定期批量傳送資料',
                    'advantages': ['隱密性高', '網路效率好'],
                    'disadvantages': ['延遲性', '資料可能遺失']
                },
                {
                    'method': '本地儲存',
                    'description': '先儲存在本地，後續傳送',
                    'advantages': ['離線工作', '資料完整'],
                    'disadvantages': ['儲存空間', '被發現風險']
                }
            ]
        }
        
        self.analysis_results['keylogger_threats'] = keylogger_threats
        return keylogger_threats
        
    def analyze_packet_sniffer_threats(self):
        """分析網路嗅探器威脅"""
        self.console.print(f"\n[bold cyan]🌐 網路嗅探器威脅分析[/bold cyan]")
        
        sniffer_threats = {
            'types': [
                {
                    'type': '被動嗅探',
                    'description': '監控網路流量，不干擾通訊',
                    'detection': '困難',
                    'examples': ['Wireshark', 'tcpdump', 'Ethereal']
                },
                {
                    'type': '主動嗅探',
                    'description': '主動干擾網路通訊',
                    'detection': '中等',
                    'examples': ['ARP欺騙', 'DNS劫持', '中間人攻擊']
                }
            ],
            'attack_methods': [
                {
                    'method': 'ARP欺騙',
                    'description': '偽造ARP回應，截取網路流量',
                    'target': '區域網路',
                    'countermeasures': ['ARP監控', '靜態ARP表', '網路分段']
                },
                {
                    'method': 'DNS劫持',
                    'description': '修改DNS回應，重定向流量',
                    'target': '網域名稱解析',
                    'countermeasures': ['DNSSEC', 'DNS監控', '安全DNS']
                },
                {
                    'method': '中間人攻擊',
                    'description': '插入攻擊者於通訊雙方之間',
                    'target': '所有網路通訊',
                    'countermeasures': ['加密通訊', '憑證驗證', '網路監控']
                }
            ],
            'data_targets': [
                {
                    'target': '登入憑證',
                    'description': '竊取使用者帳號密碼',
                    'protocols': ['HTTP', 'FTP', 'Telnet', 'SMTP'],
                    'impact': '高'
                },
                {
                    'target': '財務資訊',
                    'description': '竊取信用卡號和銀行資訊',
                    'protocols': ['HTTP', 'HTTPS', '支付協議'],
                    'impact': '極高'
                },
                {
                    'target': '電子郵件',
                    'description': '竊取郵件內容和附件',
                    'protocols': ['SMTP', 'POP3', 'IMAP'],
                    'impact': '高'
                },
                {
                    'target': '即時通訊',
                    'description': '竊取聊天記錄和檔案',
                    'protocols': ['HTTP', 'WebSocket', '專用協議'],
                    'impact': '中'
                }
            ]
        }
        
        self.analysis_results['sniffer_threats'] = sniffer_threats
        return sniffer_threats
        
    def analyze_rootkit_threats(self):
        """分析Rootkit威脅"""
        self.console.print(f"\n[bold green]🔧 Rootkit威脅分析[/bold green]")
        
        rootkit_threats = {
            'implantation_methods': [
                {
                    'method': '惡意驅動程式',
                    'description': '透過驅動程式植入系統核心',
                    'risk_level': '極高',
                    'detection': '困難'
                },
                {
                    'method': '系統更新',
                    'description': '偽裝成系統更新植入',
                    'risk_level': '高',
                    'detection': '中等'
                },
                {
                    'method': '漏洞利用',
                    'description': '利用系統漏洞植入',
                    'risk_level': '極高',
                    'detection': '困難'
                }
            ],
            'hiding_techniques': [
                {
                    'technique': '程式碼修改',
                    'description': '修改系統程式碼隱藏自身',
                    'detection_difficulty': '極困難'
                },
                {
                    'technique': '系統呼叫攔截',
                    'description': '攔截系統呼叫隱藏活動',
                    'detection_difficulty': '困難'
                },
                {
                    'technique': '輸出修改',
                    'description': '修改系統輸出隱藏資訊',
                    'detection_difficulty': '困難'
                }
            ],
            'control_capabilities': [
                {
                    'capability': '持久控制',
                    'description': '長期隱藏在系統中',
                    'functions': ['後門維持', '權限保持', '重新感染']
                },
                {
                    'capability': '資料竊取',
                    'description': '竊取系統敏感資料',
                    'functions': ['檔案竊取', '密碼竊取', '憑證收集']
                },
                {
                    'capability': '其他惡意模組',
                    'description': '搭載其他惡意軟體',
                    'functions': ['鍵盤側錄器', '僵屍網路', '勒索軟體']
                }
            ]
        }
        
        self.analysis_results['rootkit_threats'] = rootkit_threats
        return rootkit_threats
        
    def generate_threat_report(self):
        """生成威脅分析報告"""
        self.console.print(f"\n[bold red]📊 威脅分析報告[/bold red]")
        self.console.print("=" * 60)
        
        # 間諜軟體威脅
        if self.analysis_results.get('spyware_threats'):
            spyware = self.analysis_results['spyware_threats']
            self.console.print(f"\n[bold red]🕵️ 間諜軟體威脅分析[/bold red]")
            self.console.print(f"滲透方法: {len(spyware['penetration_methods'])}種")
            self.console.print(f"監控能力: {len(spyware['monitoring_capabilities'])}種")
            self.console.print(f"資料外洩: {len(spyware['data_exfiltration'])}種")
            
        # RAT威脅
        if self.analysis_results.get('rat_threats'):
            rat = self.analysis_results['rat_threats']
            self.console.print(f"\n[bold orange]🐀 RAT威脅分析[/bold orange]")
            self.console.print(f"滲透方法: {len(rat['penetration_methods'])}種")
            self.console.print(f"持久化技術: {len(rat['persistence_techniques'])}種")
            self.console.print(f"控制能力: {len(rat['control_capabilities'])}種")
            
        # 鍵盤側錄器威脅
        if self.analysis_results.get('keylogger_threats'):
            keylogger = self.analysis_results['keylogger_threats']
            self.console.print(f"\n[bold purple]⌨️ 鍵盤側錄器威脅分析[/bold purple]")
            self.console.print(f"類型: {len(keylogger['types'])}種")
            self.console.print(f"記錄能力: {len(keylogger['recording_capabilities'])}種")
            self.console.print(f"資料傳輸: {len(keylogger['data_transmission'])}種")
            
        # 網路嗅探器威脅
        if self.analysis_results.get('sniffer_threats'):
            sniffer = self.analysis_results['sniffer_threats']
            self.console.print(f"\n[bold cyan]🌐 網路嗅探器威脅分析[/bold cyan]")
            self.console.print(f"類型: {len(sniffer['types'])}種")
            self.console.print(f"攻擊方法: {len(sniffer['attack_methods'])}種")
            self.console.print(f"資料目標: {len(sniffer['data_targets'])}種")
            
        # Rootkit威脅
        if self.analysis_results.get('rootkit_threats'):
            rootkit = self.analysis_results['rootkit_threats']
            self.console.print(f"\n[bold green]🔧 Rootkit威脅分析[/bold green]")
            self.console.print(f"植入方法: {len(rootkit['implantation_methods'])}種")
            self.console.print(f"隱藏技術: {len(rootkit['hiding_techniques'])}種")
            self.console.print(f"控制能力: {len(rootkit['control_capabilities'])}種")
            
        # 總結
        total_threats = len(self.analysis_results)
        self.console.print(f"\n[bold red]🎯 總計分析威脅類型: {total_threats}種[/bold red]")
        self.console.print(f"\n[bold yellow]💡 建議防護措施:[/bold yellow]")
        self.console.print("1. 使用最新防毒軟體")
        self.console.print("2. 定期更新系統和應用程式")
        self.console.print("3. 啟用防火牆和入侵偵測")
        self.console.print("4. 使用加密通訊")
        self.console.print("5. 定期備份重要資料")
        self.console.print("6. 提高安全意識，不點擊可疑連結")
        
    def save_threat_report(self):
        """保存威脅分析報告"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"threat_analysis_report_{timestamp}.json"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.analysis_results, f, ensure_ascii=False, indent=2, default=str)
            self.console.print(f"\n[green]✅ 威脅分析報告已保存到: {filename}[/green]")
        except Exception as e:
            self.console.print(f"[red]❌ 保存報告失敗: {e}[/red]")
            
    def run_threat_analysis(self):
        """執行威脅分析"""
        self.print_banner()
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console
        ) as progress:
            
            # 執行各種分析
            task = progress.add_task("間諜軟體威脅分析...", total=None)
            self.analyze_spyware_threats()
            progress.update(task, completed=True)
            
            task = progress.add_task("RAT威脅分析...", total=None)
            self.analyze_rat_threats()
            progress.update(task, completed=True)
            
            task = progress.add_task("鍵盤側錄器威脅分析...", total=None)
            self.analyze_keylogger_threats()
            progress.update(task, completed=True)
            
            task = progress.add_task("網路嗅探器威脅分析...", total=None)
            self.analyze_packet_sniffer_threats()
            progress.update(task, completed=True)
            
            task = progress.add_task("Rootkit威脅分析...", total=None)
            self.analyze_rootkit_threats()
            progress.update(task, completed=True)
            
        # 生成和保存報告
        self.generate_threat_report()
        self.save_threat_report()

def main():
    """主函數"""
    analyzer = ThreatAnalyzer()
    analyzer.run_threat_analysis()

if __name__ == "__main__":
    main() 