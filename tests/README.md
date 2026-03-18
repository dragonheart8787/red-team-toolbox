# 單元測試 - 不只測 CLI 能不能跑

本目錄包含**邏輯與行為驗證**的單元測試，而非僅檢查 CLI 能否執行。

## 測試模組

| 檔案 | 測試內容 |
|------|----------|
| `test_scope_guard.py` | scope_guard：get_mode、require_scope、get_scope_message、is_high_risk_allowed |
| `test_network_utils.py` | validate_ip、parse_network（CIDR、範圍格式） |
| `test_output_analyzer.py` | OutputAnalyzer：parse_whoami、parse_ipconfig、parse_net_domain、parse_dir |
| `test_evidence_chain.py` | evidence.writer、evidence_chain：sha256、save_bytes、legal_statement、confidence_score |
| `test_ad_lab.py` | AD 教育模組：kerberos_event_parser、gpo_audit、bloodhound_importer、ldap_inventory |

## 執行方式

```bash
# 執行全部單元測試
python tests/run_unit_tests.py

# 或個別執行
python tests/test_network_utils.py
python tests/test_output_analyzer.py
python -m unittest tests.test_scope_guard -v
```

## 整合

`test_all_features.py --quick` 會自動執行單元測試套件作為第 0 項。
