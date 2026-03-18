# 🎯 HTB 自動攻擊系統使用說明

## 📋 功能概述

HTB 自動攻擊系統是一個完整的 HackTheBox 滲透測試自動化工具，提供從偵察到旗標收集的全自動攻擊鏈。

## 🚀 快速開始

### 方法 1: 使用啟動器
```bash
# Windows
雙擊運行: 🎯HTB自動攻擊啟動器.bat

# Linux/Mac
python3 crto_red_team_assistant.py
```

### 方法 2: 直接運行
```bash
python crto_red_team_assistant.py
```

然後在主菜單選擇 **選項 14 - HTB自動攻擊**

## 🎯 攻擊模式

### 1. 快速攻擊（推薦新手）
- **特點**: 快速掃描常見端口和漏洞
- **時間**: 約 5-10 分鐘
- **適用**: 初步偵察、快速測試
- **端口**: 掃描 23 個常見端口

### 2. 完整攻擊（推薦專業）
- **特點**: 深度掃描 + 所有已知漏洞
- **時間**: 約 15-30 分鐘
- **適用**: 完整滲透測試
- **端口**: 掃描 1-10000 端口

### 3. 自定義攻擊（高級用戶）
- **特點**: 手動選擇攻擊模組
- **時間**: 視選擇而定
- **適用**: 特定目標、針對性攻擊

## 📊 攻擊階段

### 階段 1: 偵察與掃描 🔍
```
✓ 主機存活檢測 (ICMP Ping)
✓ 端口掃描 (TCP Connect)
✓ 服務識別 (Service Detection)
✓ OS 指紋識別 (OS Fingerprinting)
```

### 階段 2: 漏洞掃描 🎯
```
✓ Web 漏洞 (SQL注入、XSS、文件上傳、路徑遍歷)
✓ SSH 漏洞 (弱密碼、版本漏洞)
✓ SMB 漏洞 (EternalBlue、SMBGhost)
✓ FTP 漏洞 (匿名登錄)
✓ MySQL 漏洞 (弱密碼)
✓ RDP 漏洞 (BlueKeep)
```

### 階段 3: 漏洞利用 💥
```
✓ SQL 注入利用
✓ RCE 遠程命令執行
✓ 文件上傳漏洞利用
✓ 路徑遍歷利用
✓ XXE/SSRF 利用
```

### 階段 4: 後滲透 🔓
```
✓ 系統枚舉
✓ 用戶枚舉
✓ 網路枚舉
✓ 敏感文件搜索
✓ 憑證收集
```

### 階段 5: 權限提升 ⬆️
```
✓ Linux 提權 (SUID、Sudo、Kernel)
✓ Windows 提權 (UAC、服務、DLL劫持)
✓ 自動提權腳本
```

### 階段 6: 旗標收集 🚩
```
✓ 自動搜索 user.txt
✓ 自動搜索 root.txt
✓ 搜索常見旗標位置
```

## 💡 使用示例

### 示例 1: 攻擊 HTB 目標
```
1. 運行程序
2. 選擇選項 14 (HTB自動攻擊)
3. 輸入目標 IP: 10.10.10.100
4. 選擇模式: 1 (快速攻擊)
5. 等待自動完成
```

### 示例 2: 完整攻擊流程
```
目標: 10.10.10.150

階段 1: 偵察
  ✓ 目標在線
  ✓ 發現 4 個開放端口: 22, 80, 443, 3306

階段 2: 漏洞掃描
  🚨 發現 SQL注入 (端口 80)
  🚨 發現 SSH弱密碼 (端口 22)

階段 3: 漏洞利用
  ✅ SQL注入利用成功
  ✅ 獲得數據庫訪問

階段 4: 後滲透
  ✓ 發現用戶: admin, www-data
  ✓ 找到憑證: admin:P@ssw0rd123

階段 5: 權限提升
  ✅ SUID提權成功
  ✅ 獲得 root 權限

階段 6: 旗標收集
  🚩 user.txt: HTB{a1b2c3d4e5f6g7h8}
  🚩 root.txt: HTB{9h8g7f6e5d4c3b2a}
```

## 📊 報告生成

攻擊完成後，系統會自動生成 JSON 格式的詳細報告：

```json
{
  "session_id": "HTB_1234567890",
  "target": "10.10.10.100",
  "duration": "0:12:34",
  "statistics": {
    "open_ports": 4,
    "vulnerabilities": 5,
    "credentials": 2,
    "shells": 1,
    "flags": 2
  },
  "findings": {
    "scan_results": {...},
    "vulnerabilities": [...],
    "credentials": [...],
    "flags": [...]
  }
}
```

報告文件名格式: `htb_attack_report_HTB_1234567890.json`

## 🔧 高級選項

### 自定義掃描範圍
修改 `HTBAutoAttacker` 類中的 `common_ports` 列表：
```python
common_ports = [21, 22, 80, 443, 3306, 8080]  # 自定義端口
```

### 調整攻擊延遲
```python
sock.settimeout(0.5)  # 修改超時時間
```

### 添加自定義漏洞檢測
```python
def _scan_custom_vulnerability(self, port: int):
    # 添加您的檢測邏輯
    pass
```

## ⚠️ 注意事項

1. **合法授權**: 
   - ⚠️ 僅用於授權的滲透測試
   - ⚠️ 確保有合法的測試許可
   - ⚠️ 遵守相關法律法規

2. **網路環境**:
   - 確保目標網路可達
   - 建議使用 VPN 連接 HTB
   - 注意防火牆規則

3. **系統要求**:
   - Python 3.8+
   - 必需依賴: rich, requests, paramiko
   - 推薦系統: Windows 10/11, Linux, macOS

4. **性能優化**:
   - 快速模式適合快速偵察
   - 完整模式需要更多時間
   - 根據目標調整超時設置

## 🎯 常見 HTB 靶機攻擊策略

### Linux 靶機
1. 掃描常見端口: 22, 80, 443
2. 檢查 Web 應用漏洞
3. 嘗試 SSH 弱密碼
4. Linux 提權技術

### Windows 靶機
1. 掃描: 445, 3389, 80
2. SMB 漏洞掃描
3. RDP 暴力破解
4. Windows 提權

### Web 應用靶機
1. 深度 Web 掃描
2. SQL 注入測試
3. 文件上傳測試
4. Webshell 部署

## 📚 相關資源

- HackTheBox 官網: https://www.hackthebox.com
- CRTO 認證: https://www.zeropointsecurity.co.uk/red-team-ops
- 滲透測試框架: MITRE ATT&CK

## 🆘 故障排除

### 問題 1: 掃描沒有結果
```
解決方案:
1. 檢查目標 IP 是否正確
2. 確認目標主機在線
3. 檢查防火牆設置
4. 嘗試使用完整掃描模式
```

### 問題 2: 漏洞利用失敗
```
解決方案:
1. 漏洞可能已修補
2. 需要特定的利用條件
3. 嘗試其他漏洞
4. 查看詳細錯誤日誌
```

### 問題 3: 無法獲得 Shell
```
解決方案:
1. 檢查防火牆是否阻擋
2. 嘗試其他 Shell 技術
3. 使用 Webshell
4. 手動利用漏洞
```

## 🎉 成功案例

```
[✓] 攻擊統計:
    ├─ 開放端口: 5
    ├─ 發現漏洞: 7
    ├─ 獲取憑證: 3
    ├─ 獲得Shell: 1
    ├─ 收集旗標: 2
    └─ 攻擊時長: 0:15:42

[🚩] 收集到的旗標:
    • /home/user/user.txt: HTB{u53r_fl4g_f0und}
    • /root/root.txt: HTB{r00t_fl4g_pwn3d}

[🎊] HTB 攻擊流程完成！
```

## 📞 技術支持

如有問題，請查看:
1. 程式內建日誌文件
2. 錯誤追蹤信息
3. 詳細攻擊報告

---

**祝您在 HackTheBox 上取得好成績！** 🎯🚀

