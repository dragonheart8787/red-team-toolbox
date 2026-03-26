# tools（掃描與報告腳本）

本目錄包含可獨立執行的網路掃描、Kali 編排與學術報告產生腳本，由根目錄選單與測試套件呼叫。

| 檔案 | 說明 |
|------|------|
| `no_vm_scan.py` | 純網路掃描（無 VM 檢查） |
| `simple_auto_scan.py` | 自動掃描網段 |
| `simple_manual_test.py` | 手動指定 IP 完整測試 |
| `kali_orchestrator.py` | Kali 工具編排（WSL / Docker） |
| `generate_report.py` | 學術 Word 報告產生 |

執行範例（於專案根目錄）：

```bash
python tools/no_vm_scan.py --help
python tools/kali_orchestrator.py status
```
