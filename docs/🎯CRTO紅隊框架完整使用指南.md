# 🎯 CRTO紅隊助手框架 v2.0 - 完整使用指南

## 📋 框架概述

CRTO紅隊助手框架是專為CRTO (Certified Red Team Operator) 認證考試和合法紅隊演練設計的專業工具集。經過完整重構，移除了誇大宣稱，提供真實可用的功能。

### 🎯 設計目標
- **考試導向:** 專門針對CRTO認證考試需求
- **實用性:** 所有功能都經過實際測試驗證
- **合規性:** 內建安全檢查，適合合法測試環境
- **專業性:** 基於MITRE ATT&CK框架的技術對應

## 🚀 快速開始

### 1. 環境準備

#### 系統需求
- Python 3.8+
- Windows 10/11 (推薦) 或 Linux
- 至少 2GB 可用記憶體
- 網路連接 (用於目標測試)

#### 安裝依賴
```bash
# 使用清理後的依賴檔案 (僅30個核心依賴)
pip install -r requirements_clean.txt

# 或手動安裝核心依賴
pip install colorama rich requests psutil pyfiglet scapy python-nmap paramiko cryptography beautifulsoup4 selenium numpy pandas flask pefile yara-python pyyaml python-dotenv
```

### 2. 啟動框架

#### 主框架
```bash
python crto_red_team_assistant.py
```

#### AI助手模組
```bash
python crto_ai_assistant.py
```

## 🔧 核心功能詳解

### 1. 網路偵察 (T1046)
**用途:** 發現目標網路中的活動主機和開放端口

**功能特點:**
- 支援單主機和網路段掃描
- 多線程並行掃描
- 服務識別和版本檢測
- 結果自動分類和排序

**使用場景:**
```
選擇功能: 1
輸入目標: 192.168.1.100
或網路段: 192.168.1.0/24
```

**輸出示例:**
```
[+] 192.168.1.100:22 (SSH) - OPEN
[+] 192.168.1.100:80 (HTTP) - OPEN  
[+] 192.168.1.100:443 (HTTPS) - OPEN
```

### 2. Web應用掃描 (T1190)
**用途:** 檢測Web應用程式的安全漏洞

**檢測內容:**
- 缺失的安全標頭
- 伺服器資訊洩露
- 常見漏洞模式
- 技術棧識別

**使用場景:**
```
選擇功能: 2
輸入URL: http://target.com
```

### 3. 域枚舉 (T1087)
**用途:** 收集Active Directory環境資訊

**枚舉內容:**
- DNS記錄查詢
- 子域發現
- 域用戶和組
- 服務帳戶識別

### 4. 憑證測試 (T1110)
**用途:** 測試常見的弱憑證

**支援服務:**
- SSH (端口22)
- FTP (端口21)
- RDP (端口3389)
- SMB (端口445)

**安全特性:**
- 內建請求延遲避免封鎖
- 合規模式限制嘗試次數
- 自動記錄成功憑證

## 🤖 AI助手功能

### 1. 技術指導系統
```python
# 獲取T1190技術的詳細指導
guidance = assistant.get_technique_guidance('T1190')
print(guidance['implementation_steps'])
```

### 2. 腳本自動生成
```python
# 生成PowerShell AD枚舉腳本
script = assistant.generate_attack_script('T1087', 'powershell')
print(script)
```

### 3. 考試策略建議
```python
# 獲取初始訪問階段的考試策略
strategy = assistant.get_exam_strategy('initial_access')
print(strategy['priority_order'])
```

## 📊 報告生成

### 自動報告功能
框架會自動記錄所有操作並生成詳細報告：

```json
{
  "session_info": {
    "start_time": "2025-09-22T20:00:00",
    "duration": "01:30:00",
    "compliance_mode": "training"
  },
  "summary": {
    "total_findings": 15,
    "targets_tested": 3,
    "credentials_found": 2
  },
  "findings": [...],
  "activities": [...],
  "credentials": {...}
}
```

### 證據收集
- 自動截圖保存
- 命令輸出記錄
- 時間戳標記
- 哈希值驗證

## ⚙️ 合規性設置

### 三種合規模式

#### 1. Training Mode (訓練模式)
```python
compliance_mode = "training"
max_threads = 10
request_delay = 0.1
```
- 適合學習和練習
- 較寬鬆的限制
- 完整功能可用

#### 2. Exam Mode (考試模式)  
```python
compliance_mode = "exam"
max_threads = 5
request_delay = 0.5
```
- 適合認證考試
- 嚴格的速率限制
- 重點功能優化

#### 3. Lab Mode (實驗室模式)
```python
compliance_mode = "lab"
max_threads = 20
request_delay = 0.05
```
- 適合受控環境
- 高性能設置
- 進階功能開放

## 🎓 CRTO考試應用指南

### 考試階段對應

#### 初始訪問 (30-45分鐘)
1. **網路偵察**
   ```bash
   # 快速端口掃描
   選擇功能: 1 → 輸入目標IP
   ```

2. **Web應用測試**
   ```bash
   # Web漏洞掃描
   選擇功能: 2 → 輸入Web URL
   ```

3. **憑證測試**
   ```bash
   # 弱憑證檢測
   選擇功能: 5 → 輸入服務資訊
   ```

#### 後利用階段 (45-60分鐘)
1. **域枚舉**
   ```bash
   # AD資訊收集
   選擇功能: 3 → 輸入域名
   ```

2. **橫向移動**
   - 使用AI助手生成PowerShell腳本
   - 實施WMI遠程執行
   - 記錄移動路徑

3. **權限提升**
   - 檢查本地管理員組
   - 分析服務權限
   - 利用配置錯誤

### 時間管理建議
- **偵察階段:** 20% 時間
- **初始訪問:** 30% 時間  
- **後利用:** 40% 時間
- **報告整理:** 10% 時間

## 🛡️ 安全與合規

### 使用限制
- ✅ 僅用於授權的測試環境
- ✅ 教育和培訓目的
- ✅ 合法的紅隊演練
- ❌ 禁止未經授權的攻擊
- ❌ 禁止惡意用途

### 內建安全檢查
- 合規模式驗證
- 速率限制控制
- 操作日誌記錄
- 證據鏈保護

## 🔧 故障排除

### 常見問題

#### 1. 依賴安裝失敗
```bash
# 升級pip
python -m pip install --upgrade pip

# 使用國內鏡像
pip install -r requirements_clean.txt -i https://pypi.tuna.tsinghua.edu.cn/simple/
```

#### 2. 權限不足錯誤
```bash
# Windows: 以管理員身份運行
# Linux: 使用sudo (僅在必要時)
sudo python crto_red_team_assistant.py
```

#### 3. 網路連接問題
- 檢查防火牆設置
- 確認目標主機可達性
- 驗證DNS解析

### 日誌檢查
```bash
# 查看詳細日誌
tail -f logs/crto_session_*.log
```

## 📈 進階使用

### 1. 自定義腳本模板
```python
# 添加新的腳本模板
assistant.script_templates['powershell']['custom_recon'] = """
# 自定義偵查腳本
Get-WmiObject -Class Win32_ComputerSystem
"""
```

### 2. 擴展目標分析
```python
# 分析目標資訊
target_data = {
    'open_ports': [{'port': 80, 'service': 'HTTP'}],
    'web_info': {'cms': 'WordPress', 'version': '5.8'}
}
analysis = assistant.analyze_target_info(target_data)
```

### 3. 批量操作
```python
# 批量掃描多個目標
targets = ['192.168.1.100', '192.168.1.101', '192.168.1.102']
for target in targets:
    results = network_scanner.scan_target(target)
```

## 📚 學習資源

### 相關認證
- **CRTO:** Certified Red Team Operator
- **CRTP:** Certified Red Team Professional  
- **OSCP:** Offensive Security Certified Professional

### 技術參考
- **MITRE ATT&CK:** https://attack.mitre.org/
- **NIST Cybersecurity Framework**
- **OWASP Testing Guide**

### 推薦工具整合
- **Nmap:** 網路掃描
- **Burp Suite:** Web應用測試
- **BloodHound:** AD環境分析
- **Mimikatz:** 憑證提取

## 🤝 社群支援

### 獲取幫助
- 📖 查看詳細文檔
- 🐛 提交問題回報
- 💡 功能建議
- 🔄 版本更新

### 貢獻指南
- 代碼貢獻
- 文檔改進
- 測試反饋
- 安全回報

---

## ⚠️ 重要聲明

**本工具僅用於合法的安全測試和教育目的。使用者必須：**
- 獲得明確的書面授權
- 遵守相關法律法規
- 承擔使用責任
- 保護測試數據

**禁止用於：**
- 未經授權的系統攻擊
- 惡意破壞活動  
- 非法數據竊取
- 其他違法行為

使用本工具即表示您同意遵守上述條款和適用的法律法規。

---

*CRTO紅隊助手框架 v2.0 - 專業、實用、合規的紅隊測試工具*




