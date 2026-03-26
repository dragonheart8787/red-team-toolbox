# 合法授權環境下的攻防學習框架

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> 專為**合法授權環境**設計的攻防學習與滲透測試教育框架。  
> 預設 dry-run / simulation / read-only，須配置 scope.yaml 授權範圍後方可執行高風險操作。

---

## 專案定位

本框架以**治理優先**為原則：

- **預設安全**：未配置 scope.yaml 時，僅以 dry-run、simulation、read-only 模式運行
- **授權驅動**：啟動前須讀取 scope.yaml，無授權範圍不執行高風險操作
- **分層治理**：高風險模組置於 `lab_only/`、`research_only/`，不置於首頁展示
- **證據鏈**：每次執行生成 run_metadata.json、輸出檔 SHA256、合法授權聲明

---

## Repo 根目錄（第一印象）

訪客進入 repo 時，根目錄呈現**治理優先**的結構，而非 offensive toolkit 展示：

```
├── README.md           # 本文件：合法授權、治理原則
├── scope.yaml.example  # 授權範圍範例
├── scope_guard.py      # 授權守衛
├── requirements.txt
├── src/                # 核心架構：core、recon、ad_lab、reporting
├── tests/              # 單元測試
├── tools/              # 掃描／Kali 編排／學術報告產生腳本
├── docs/               # 說明與報告（含完整功能總覽）
├── launchers/          # 其餘啟動用 .bat（根目錄僅保留常用捷徑）
├── lab_only/           # 高風險模組（scenarios、findings、standalone）
├── research_only/
├── 一鍵使用全部功能.bat
├── 快速開始.bat
├── install.bat
├── 啟動Kali工具.bat
├── 測試全部功能.bat
└── all_in_one_menu.py  # 一鍵選單入口
```

高風險名稱（Payload、C2、exploits、loot、implant、stealth、CLASSIFIED 等）**不出現在根目錄**，已退至 `lab_only/`。

---

## 架構概覽

```
├── src/
│   ├── core/           # 核心：config、scope_guard、audit_logger
│   ├── recon/          # 偵察：host_discovery、port_scan、web_enum、osint
│   ├── ad_lab/         # AD 教育模組（只讀、可展示）
│   │   ├── ldap_inventory.py      # LDAP 只讀盤點
│   │   ├── kerberos_event_parser.py  # Kerberos 事件分析
│   │   ├── gpo_audit.py           # GPO 稽核
│   │   └── bloodhound_importer.py # BloodHound 匯入分析
│   ├── defense/        # 防禦：ioc_matcher、log_detector、pcap_analyzer
│   ├── reporting/      # 報告：json_reporter、docx_reporter、evidence_chain
│   └── labs/           # 攻擊模擬（僅 lab 模式）
├── lab_only/           # 高風險模組（需 scope mode=lab）
├── research_only/      # 研究專用模組（需 scope mode=research）
├── scope.yaml          # 授權範圍（必須配置）
├── scope.yaml.example  # 範例
└── audit_logs/         # 稽核日誌、run_metadata
```

---

## 快速開始

### 1. 安裝依賴

```bash
pip install -r requirements.txt
```

### 2. 配置授權範圍

```bash
# 複製範例
cp scope.yaml.example scope.yaml

# 編輯 scope.yaml，設定 mode 與 targets
# mode: none | lab | research | pentest
# none = 僅 dry-run，不執行任何寫入或攻擊
```

### 3. 預設行為（mode=none）

- 網路掃描：可執行（read-only）
- OSINT、Web 偵察：可執行（read-only）
- AD 教育模組：可執行（LDAP 盤點、Kerberos 事件、GPO 稽核、BloodHound 匯入）
- 報告生成：可執行
- **Payload、持久化、橫向移動、Kerberos 攻擊等**：**拒絕執行**

### 4. 啟動

```bash
# 一鍵選單（會顯示當前 scope 狀態）
python all_in_one_menu.py

# 或使用既有 BAT
一鍵使用全部功能.bat
```

---

## AD 教育模組（可展示、低風險）

| 模組 | 說明 | 輸出 |
|------|------|------|
| **LDAP 只讀盤點器** | 用 ldap3 讀使用者、群組、電腦、OU | JSON、CSV |
| **Kerberos 事件分析器** | 解析 4624、4625、4768、4769 等事件 | 登入與票證異常偵測 |
| **GPO 稽核器** | 比對群組原則，找出弱設定 | JSON 報告 |
| **BloodHound 匯入分析器** | 讀取 BloodHound JSON，分析權限關係 | 風險節點報告 |

---

## 證據鏈與稽核

- **run_metadata.json**：每次掃描/執行生成，紀錄時間、目標、scope、工具版本、hash、執行者
- **輸出檔 SHA256**：所有報告與輸出自動計算並寫入 metadata
- **合法授權聲明**：報告內自動插入
- **confidence score**：各模組可標註信心分數

---

## 適用場景

| 場景 | 適合度 |
|------|--------|
| 滲透測試學習（SickOs 等靶機） | ★★★★★ |
| 學術報告與畢業專題 | ★★★★★ |
| CRTO 認證準備 | ★★★★☆ |
| AD/DC 環境學習 | ★★★★★ |
| 企業紅隊演練（需授權） | ★★★☆☆ |

---

## 重要聲明

- 本框架**僅供合法授權**的安全測試與教育用途
- 使用者須對使用行為負全部責任
- 禁止用於未經授權的系統攻擊

---

## 治理原則

> 不是在閹割能力，而是在做治理。  
> 這比多寫 500 行攻擊碼更有含金量。

- 高風險功能退到 lab_only / research_only
- 預設 dry-run、simulation、read-only
- 啟動前強制讀取 scope.yaml
- 強化證據鏈與可驗證性
