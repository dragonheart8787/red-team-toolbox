#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🚀 全能紅隊助手框架使用示例
演示各種功能的基本用法
"""

# 導入主要模組（實際使用時從 firewall_bypass_tools 導入）
# from firewall_bypass_tools import CRTO2RedTeamTools

def demo_framework_usage():
    """演示框架的基本使用流程"""
    
    print("🚀 === 全能紅隊助手框架演示 ===\n")
    
    # 這裡是使用示例的註釋版本
    # 實際使用時取消註釋並運行
    
    print("1. 🚦 設定演練模式")
    print("   # 創建工具實例")
    print("   # tools = CRTO2RedTeamTools()")
    print("   # ")
    print("   # 設定為 CRTO2 認證模式")
    print("   # tools.set_engagement_mode('cert', ['10.10.10.0/24'])")
    print("   ✅ 模式設定完成 - 自動調整規則和限制\n")
    
    print("2. 🔧 工具輸出解析")
    print("   # 解析 Nmap 掃描結果")
    print("   # nmap_output = '''")
    print("   # Nmap scan report for 10.10.10.100")
    print("   # 80/tcp   open  http    Apache httpd 2.4.49")
    print("   # 445/tcp  open  smb     Microsoft Windows SMB")
    print("   # '''")
    print("   # findings = tools.orchestrator_parse_nmap(nmap_output)")
    print("   ✅ 自動解析並歸類發現\n")
    
    print("3. 🧠 智慧枚舉建議")
    print("   # 獲得針對 HTTP 服務的枚舉建議")
    print("   # suggestions = tools.smart_enumerate_suggest('10.10.10.100', 'http', '80')")
    print("   ✅ 建議: ffuf (高優先級), whatweb (指紋識別), nikto (漏洞掃描)\n")
    
    print("4. 📚 智慧字典建議")
    print("   # 針對 WordPress 網站的字典建議")
    print("   # wordlists = tools.wordlist_brain_suggest('10.10.10.100', 'http', 'WordPress')")
    print("   ✅ 建議: wp-directories.txt, wp-plugins.txt, wp-config.txt\n")
    
    print("5. 💡 Exploit 建議引擎")
    print("   # 基於服務版本建議攻擊向量")
    print("   # service_info = {'service': 'apache', 'version': '2.4.49', 'port': '80'}")
    print("   # exploits = tools.exploit_suggestion_engine(service_info)")
    print("   ✅ 發現: CVE-2021-41773 (Apache Path Traversal) - 高威脅\n")
    
    print("6. 🗺️ 攻擊路徑規劃")
    print("   # AD 環境路徑規劃")
    print("   # paths = tools.attack_path_planner('USER01@corp.local', 'DC01@corp.local')")
    print("   ✅ 提供 3 條路徑: 最短、最隱匿、最高成功率\n")
    
    print("7. 📁 證據收集")
    print("   # 自動保存證據")
    print("   # evidence = tools.evidence_kit_save('lsass_dump', dump_data, 'binary')")
    print("   ✅ 證據已保存: 包含時間戳、雜湊、元數據\n")
    
    print("8. 🚩 旗標追蹤 (CTF 模式)")
    print("   # 在 CTF 模式下追蹤旗標")
    print("   # tools.set_engagement_mode('ctf')")
    print("   # tools.flag_tracker_add('web01', 'user', 'HTB{...}', '透過 SQLi 獲得')")
    print("   ✅ 旗標記錄: web01 (user) - 已記錄\n")
    
    print("9. 📊 演練儀表板")
    print("   # 查看當前進度")
    print("   # dashboard = tools.engagement_dashboard()")
    print("   ✅ 狀態: CERT 模式, 5 個發現, 3 個證據, 已用時間 2:30:15\n")
    
    print("10. 🌐 Web 作戰面板")
    print("    # 啟動現代化 Web 介面")
    print("    # tools.start_web_dashboard(5000)")
    print("    ✅ Web 面板: http://127.0.0.1:5000 - 即時監控和操作\n")
    
    print("🎯 === 不同場景的最佳實踐 ===\n")
    
    print("📚 OSCP/CRTO2 認證考試:")
    print("   1. 設定 'cert' 模式 (低噪音、證據優先)")
    print("   2. 使用智慧枚舉避免無效嘗試")
    print("   3. 自動收集證據用於報告")
    print("   4. 利用路徑規劃選擇隱匿方法")
    print("   5. 生成專業報告\n")
    
    print("🏃 HTB/CTF 競賽:")
    print("   1. 設定 'ctf' 模式 (高速度、大字典)")
    print("   2. 使用旗標追蹤管理進度")
    print("   3. Exploit 引擎快速找到攻擊向量")
    print("   4. Web 面板即時監控")
    print("   5. 智慧字典提高效率\n")
    
    print("🏢 Pro Labs 長期演練:")
    print("   1. 設定 'prolab' 模式 (平衡隱匿與效率)")
    print("   2. 攻擊路徑規劃避免檢測")
    print("   3. 完整證據鏈記錄")
    print("   4. 合規檢查確保不違規")
    print("   5. 定期儀表板檢查\n")
    
    print("🔬 AD 內網滲透:")
    print("   1. 設定 'adlab' 模式 (AD 專注)")
    print("   2. BloodHound 路徑規劃")
    print("   3. 憑證衛生審核")
    print("   4. 隱匿性評分指導")
    print("   5. 自動化報告生成\n")
    
    print("💡 === 核心優勢總結 ===")
    print("✅ 合規性: 自動規則檢查，避免違規失分")
    print("✅ 智慧性: AI 輔助決策，提高成功率")  
    print("✅ 效率性: 統一工具管理，減少重複工作")
    print("✅ 可視性: 現代 Web 介面，即時監控")
    print("✅ 證據性: 完整證據鏈，支援報告")
    print("✅ 通用性: 支援所有主要競賽和認證")
    
    print("\n🚀 框架已準備就緒，開始你的紅隊之旅！")

if __name__ == "__main__":
    demo_framework_usage()

