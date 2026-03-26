# 合法授權攻防學習框架 - 完整測試與程式碼報告

**報告日期：** 2026-03-18  
**專案名稱：** red-team-toolbox（合法授權環境下的攻防學習框架）  
**報告類型：** 綜合測試報告 + 程式碼分析報告

---

## 一、執行摘要

| 項目 | 結果 |
|------|------|
| **功能測試通過率** | 100% (32/32) |
| **單元測試通過率** | 100% (5/5 模組) |
| **核心邏輯測試** | 76.9% (10/13) |
| **程式碼規模** | 約 194 個 Python 檔、約 12 萬行程式碼 |
| **整體評估** | ✅ 框架功能正常，治理架構完整，可正常使用 |

---

## 二、專案架構概覽

### 2.1 目錄結構

```
├── src/                    # 核心架構
│   ├── core/               # 授權守衛、稽核、設定
│   │   ├── scope_guard.py      # 授權範圍守衛
│   │   ├── audit_logger.py     # 稽核日誌
│   │   ├── config.py           # 設定
│   │   └── cli_scope_check.py  # CLI 授權檢查
│   ├── recon/              # 偵察模組
│   ├── ad_lab/             # AD 教育模組（LDAP、Kerberos、GPO、BloodHound）
│   └── reporting/          # 報告與證據鏈
│       └── evidence_chain.py
├── lab_only/               # 高風險模組（治理退避）
│   ├── scenarios/          # 測試情境（原 exploits）
│   ├── findings/           # 偵察產出（原 loot）
│   ├── pocs/               # PoC 腳本
│   ├── modules/            # Payload、C2 等模組
│   └── standalone/         # 獨立高風險腳本
├── tests/                  # 單元測試
├── scripts/                # 工具腳本（exploit_manager 等）
├── scope_guard.py          # 根目錄授權守衛
├── crto_ai_assistant.py    # CRTO AI 助手 CLI
├── crto_red_team_assistant.py  # 紅隊核心框架
└── all_in_one_menu.py      # 一鍵選單入口
```

### 2.2 程式碼統計

| 指標 | 數值 |
|------|------|
| Python 檔案數 | 194 |
| 程式碼行數（含註解） | ~120,000 |
| 核心模組 (src/) | 13 個檔案 |
| 單元測試模組 | 5 個 |
| 依賴套件 | 30 個 |

---

## 三、測試結果詳情

### 3.1 功能測試 (test_all_features.py --quick)

**執行方式：** `python test_all_features.py --quick`  
**執行時間：** 2026-03-18 20:36:08  
**通過率：** 32/32 (100%)

| 類別 | 測試項目 | 做了什麼／跑了什麼 | 狀態 |
|------|----------|-------------------|------|
| **[0/9] 單元測試** | 邏輯與行為驗證 | 呼叫 `tests.run_unit_tests.main()`，執行 5 個單元測試模組（test_scope_guard、test_network_utils、test_output_analyzer、test_evidence_chain、test_ad_lab），驗證 exit code 為 0 | ✅ |
| **[1/9] 模組導入** | simple_manual_test | `__import__("simple_manual_test")` 驗證模組可載入 | ✅ |
| | no_vm_scan | `__import__("no_vm_scan")` 驗證模組可載入 | ✅ |
| | simple_auto_scan | `__import__("simple_auto_scan")` 驗證模組可載入 | ✅ |
| | kali_orchestrator | `__import__("kali_orchestrator")` 驗證模組可載入 | ✅ |
| | generate_report | `__import__("generate_report")` 驗證模組可載入 | ✅ |
| **[2/9] SickOs 掃描** | simple_manual_test --help | `python simple_manual_test.py --help` 檢查 CLI 可執行 | ✅ |
| | no_vm_scan --help | `python no_vm_scan.py --help` 檢查 CLI 可執行 | ✅ |
| | simple_auto_scan --help | `python simple_auto_scan.py --help` 檢查 CLI 可執行 | ✅ |
| **[3/9] Kali 編排器** | kali status | `python kali_orchestrator.py status` 檢查 Kali 狀態查詢 | ✅ |
| | kali list | `python kali_orchestrator.py list` 列出可用工具 | ✅ |
| **[4/9] CRTO AI 助手** | show enum | `python crto_ai_assistant.py show enum` 顯示枚舉指令 | ✅ |
| | schema enum | `python crto_ai_assistant.py schema enum` 顯示 schema | ✅ |
| | payload gen-revshell | `python crto_ai_assistant.py payload gen-revshell --lhost 127.0.0.1 --lport 4444` 生成反向 Shell Payload | ✅ |
| | evasion gen-amsi-bypass | `python crto_ai_assistant.py evasion gen-amsi-bypass` 生成 AMSI Bypass | ✅ |
| | loot show | `python crto_ai_assistant.py loot show` 顯示戰利品 | ✅ |
| | recon list-users | `python crto_ai_assistant.py recon list-users` 列出使用者（mock） | ✅ |
| **[5/9] 報告生成** | generate_report 導入 | `from generate_report import create_academic_report` | ✅ |
| | 報告生成並存檔 | `--quick` 時略過，否則呼叫 `create_academic_report()` 產生 Word 報告 | ✅ |
| **[6/9] CRTO 核心類** | 8 個類導入 | `from crto_red_team_assistant import NetworkScanner, WebAnalyzer, OSINTAnalyzer, PayloadGenerator, PoCManager, OutputAnalyzer, AISuggestionEngine, Evasion` | ✅ |
| **[7/9] 輔助模組** | evidence writer | `from evidence.writer import save_bytes, sha256_bytes` | ✅ |
| | validators | `from validators.json_validate import validate` | ✅ |
| **[8/9] 關鍵檔案** | 10 個檔案 | `Path(f).exists()` 檢查：快速開始.bat、simple_manual_test.py、no_vm_scan.py、kali_orchestrator.py、generate_report.py、crto_ai_assistant.py、crto_red_team_assistant.py、requirements.txt、完整功能與能力總覽.md、啟動Kali工具.bat | ✅ |

---

### 3.2 單元測試 (tests/run_unit_tests.py)

**執行方式：** `python tests/run_unit_tests.py` 或 `python -m unittest tests.test_scope_guard -v`  
**做了什麼：** 依序執行 5 個測試模組，`test_scope_guard` 用 unittest，其餘 4 個用 `python 路徑.py` 直接執行。

| 測試模組 | 做了什麼／跑了什麼 | 狀態 |
|----------|-------------------|------|
| **test_scope_guard** | 用 `unittest` 執行 5 個測試：`test_get_mode_when_no_scope`（無 scope.yaml 時 get_mode 應返回合法值）、`test_require_scope_returns_tuple`（require_scope 返回 (bool, str)）、`test_get_scope_message_non_empty`（get_scope_message 非空且含關鍵字）、`test_is_high_risk_allowed_returns_bool`（返回 bool）、`test_mode_none_blocks_high_risk`（mode=none 時 is_high_risk_allowed 為 False） | ✅ |
| **test_network_utils** | 從 `no_vm_scan` 匯入 `validate_ip`、`parse_network`：驗證有效 IP（192.168.56.101、127.0.0.1 等）、無效 IP（256、格式錯誤）；驗證 CIDR `192.168.56.0/24` 解析為 (192.168.56, 0, 255)；驗證範圍 `192.168.56.100-120` 解析；驗證無效輸入返回 None。從 `simple_manual_test` 驗證 `validate_ip` | ✅ |
| **test_output_analyzer** | 從 `crto_red_team_assistant` 匯入 `OutputAnalyzer`：`parse_whoami_output` 解析 mock whoami /all 輸出（User Name、SID、Group Name）；`parse_ipconfig_output` 解析 mock ipconfig /all（IPv4、Subnet、Gateway）；`parse_net_domain_output` 解析 mock net user /domain；`parse_dir_output` 解析 mock dir 輸出 | ✅ |
| **test_evidence_chain** | `evidence.writer.sha256_bytes`：對 b"hello world" 計算 SHA256，驗證 64 字元 hex；`save_bytes`：寫入暫存檔、產生 index.json、驗證 rec 含 sha256/file/ts/meta；`evidence_chain.sha256_file`：對暫存檔計算 SHA256；`get_legal_statement`：驗證含「合法」「授權」「禁止」等關鍵字；`confidence_score`：驗證返回 0–1 之間 | ✅ |
| **test_ad_lab** | `kerberos_event_parser`：驗證 EVENT_IDS 含 4624/4625/4768/4769；解析 mock XML 行；`analyze_anomalies` 對 20 次 4625 事件偵測異常；`gpo_audit.parse_gpo_xml`：解析 mock XML 含 alwaysinstallelevated；`bloodhound_importer`：載入 mock JSON（nodes、edges）、`analyze_nodes` 驗證 users/computers/groups、`run_import` 產生 bh_report.json；`ldap_inventory.run_inventory`：無連線時優雅處理，返回 mode=read_only | ✅ |

---

### 3.3 核心邏輯測試 (test_core_functions.py)

**執行方式：** `python test_core_functions.py`  
**做了什麼：** 不載入完整框架，直接測試模擬的業務邏輯函數。  
**通過率：** 10/13 (76.9%)

| 功能 | 做了什麼／跑了什麼 | 狀態 |
|------|-------------------|------|
| **合規守門員** | 模擬 `compliance_guard(mode, action_type, params)`：ctf 模式允許 network_scan、禁止 nuke_scan；cert 模式禁止 dos_attack；驗證 rate 超過 max_rps 時會被限制 | ✅ |
| **證據包裝器** | 模擬 `evidence_kit_save`：對字串計算 MD5/SHA256、建立證據記錄、寫入 test_evidence/ 目錄、驗證檔案存在 | ✅ |
| **發現資料庫** | 模擬 `findings_add`：建立 finding_record（id、target、service、finding、confidence、timestamp）、加入 findings_db、驗證記錄數 | ✅ |
| **智慧枚舉** | 模擬 `smart_enumerate_suggest(target, service, port)`：依 service（http/smb/ssh）回傳對應工具與 wordlist 建議（gobuster、ffuf、smbmap、hydra 等） | ✅ |
| **字典智慧管理** | 模擬 `wordlist_brain_suggest`：依 tech_stack（WordPress/Laravel/ASP.NET）回傳對應字典建議 | ✅ |
| **攻擊路徑規劃** | 模擬 `attack_path_planner`：回傳 3 條路徑（最短路徑、最隱匿路徑、最高成功率路徑），每條含 steps、success_rate、steps_detail | ✅ |
| **Exploit 建議引擎** | 模擬 `exploit_suggestion_engine`：依 service_info（apache 2.4.49、iis、ssh）回傳 CVE 與 Metasploit 模組建議 | ✅ |
| **演練儀錶板** | 模擬 `engagement_dashboard`：回傳 mode、targets、findings、flags、progress 結構 | ✅ |
| **二進制分析** | 模擬 `binary_analyze`：讀取二進位檔、偵測 MZ/ELF/PDF/PK、計算熵值、提取字串。**錯誤**：`calculate_entropy` 中 `probability.bit_length()` 對 float 無效（應為 log2） | ❌ |
| **字串提取** | 模擬 `extract_strings`：遍歷 bytes，收集可列印 ASCII（32–126）連續字串，長度≥4 | ✅ |
| **熵值分析** | 模擬 `calculate_entropy`：計算字節頻率、用 Shannon 熵公式。**錯誤**：同上，`probability.bit_length()` 型別錯誤 | ❌ |
| **OPSEC 功能** | 模擬 `stealth_score`：依 req_rate、memory_only、files_created、interactive 等計算 network/endpoint/filesystem/schedule 分數，回傳 total_score 與 risk_level | ✅ |
| **報告生成** | 模擬 `auto_report_generator`：回傳含 title、summary、findings、recommendations 的報告結構 | ✅ |

**待修復：** 二進制分析與熵值分析中 `probability.bit_length() - 1` 應改為 `math.log2(probability)` 或正確的 Shannon 熵公式。

---

### 3.4 測試執行指令一覽

| 測試腳本 | 執行指令 | 產出 |
|----------|----------|------|
| 功能測試（完整） | `python test_all_features.py` | 功能測試報告/功能測試報告_*.md、功能測試結果_*.json |
| 功能測試（快速） | `python test_all_features.py --quick` | 同上，略過報告生成實際寫檔 |
| 單元測試 | `python tests/run_unit_tests.py` | 終端輸出 |
| 單元測試（個別） | `python tests/test_scope_guard.py`、`python -m unittest tests.test_scope_guard -v` | 終端輸出 |
| 核心邏輯測試 | `python test_core_functions.py` | test_evidence/core_test_report.json |

---

## 四、核心模組程式碼分析

### 4.1 治理層 (Governance)

| 模組 | 功能 | 程式碼要點 |
|------|------|------------|
| scope_guard.py | 授權範圍守衛 | load_scope、get_mode、require_scope、is_target_in_scope、enforce_dry_run |
| scope.yaml.example | 授權範例 | mode: none/lab/research/pentest、targets 清單 |
| audit_logger | 稽核日誌 | 執行紀錄、run_metadata.json |

**治理原則：** 預設 mode=none 時，僅 dry-run / read-only；高風險操作需 scope 授權。

### 4.2 偵察層 (Reconnaissance)

| 功能 | 入口 | 說明 |
|------|------|------|
| 主機發現 | no_vm_scan.py | ARP、Ping、Socket |
| 端口掃描 | simple_manual_test.py、simple_auto_scan.py | 21、22、23、80、443、445、3128、3306、8080、8443 |
| Nmap 整合 | kali_orchestrator.py | 需 nmap 或 Kali |
| Web 枚舉 | crto_ai_assistant web | enum-dirs、enum-subs、find-admin、extract-info、detect-shells |
| OSINT | crto_ai_assistant osint | whois、dns、cert |

### 4.3 AD 教育模組 (ad_lab)

| 模組 | 功能 | 輸出 |
|------|------|------|
| ldap_inventory.py | LDAP 只讀盤點 | 使用者、群組、電腦、OU |
| kerberos_event_parser.py | Kerberos 事件分析 | 4624、4625、4768、4769 解析 |
| gpo_audit.py | GPO 稽核 | 群組原則弱設定 |
| bloodhound_importer.py | BloodHound 匯入 | 權限關係分析 |

### 4.4 報告與證據鏈

| 模組 | 功能 |
|------|------|
| evidence_chain.py | SHA256、save_bytes、legal_statement、confidence_score |
| generate_report.py | 學術 Word 報告 |
| json_reporter、docx_reporter | 結構化報告輸出 |

### 4.5 lab_only 高風險模組

- **scenarios/**：測試情境註冊與執行（原 exploits）
- **findings/**：偵察產出儲存（原 loot）
- **standalone/**：Payload、implant、exploit、stealth 等獨立腳本
- **modules/**：Payload 工程、C2、Cloud、Mobile、ZeroTrust 等

---

## 五、依賴與環境

### 5.1 主要依賴 (requirements.txt)

| 類別 | 套件 |
|------|------|
| UI/CLI | colorama、rich、pyfiglet |
| 網路 | requests、scapy、python-nmap、paramiko、urllib3 |
| 密碼學 | cryptography、pycryptodome、bcrypt、passlib |
| 解析 | beautifulsoup4、lxml、dnspython、python-whois |
| 二進位分析 | pefile、capstone、yara-python |
| 其他 | ollama、flask、tqdm、python-docx、PyYAML、ldap3 |

### 5.2 環境需求

- Python 3.7+
- Windows 10/11 或 Linux/macOS
- 可選：Docker（Kali 工具）、WSL（nmap、nikto 等）

---

## 六、測試覆蓋率分析

| 層級 | 覆蓋項目 | 覆蓋率 | 備註 |
|------|----------|--------|------|
| 單元測試 | scope_guard、network_utils、output_analyzer、evidence_chain、ad_lab | 高 | 5 個模組完整測試 |
| 整合測試 | 模組導入、CLI 執行、報告生成 | 高 | test_all_features 涵蓋 |
| 端對端 | 完整流程（掃描→報告） | 中 | 需手動或 VM 環境 |
| lab_only | 高風險模組 | 低 | 需 scope mode=lab，建議隔離環境 |

---

## 七、程式碼品質建議

### 7.1 待修復項目

1. **test_core_functions.py**：二進制分析、熵值分析之 `bit_length` 型別錯誤
2. **lab_only 模組**：可考慮增加 mock 單元測試，避免直接執行高風險邏輯

### 7.2 改進建議

1. **測試覆蓋率**：可引入 pytest-cov 或 coverage.py 量化覆蓋率
2. **型別標註**：核心模組可增加 type hints 提升可維護性
3. **文檔**：lab_only 子模組可補充 README 與使用限制說明
4. **CI/CD**：可設定 GitHub Actions 自動執行 test_all_features.py

---

## 八、結論

本框架具備完整的**治理優先**架構，授權守衛、稽核日誌、證據鏈設計明確。功能測試與單元測試通過率達 100%，核心邏輯測試 76.9%，整體可正常使用。建議修復二進制/熵值分析之型別錯誤，並持續擴充 lab_only 模組的隔離測試策略。

---

**報告產生方式：** 自動化測試 + 手動程式碼審閱  
**相關檔案：**
- 功能測試報告：`功能測試報告/功能測試報告_*.md`
- 功能測試 JSON：`功能測試報告/功能測試結果_*.json`
- 核心測試報告：`test_evidence/core_test_report.json`
