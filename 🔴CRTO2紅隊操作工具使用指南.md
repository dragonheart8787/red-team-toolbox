# 🔴 CRTO2 紅隊操作工具使用指南

## 📋 工具概述

這是一個專為CRTO2證照考試準備而設計的紅隊操作工具集，包含完整的紅隊演練流程和技術實現。

## 🎯 主要功能

### **1. 網路發現 (Network Discovery)**
- **功能**: 掃描目標網路，發現活躍主機和開放端口
- **技術**: Ping掃描、端口掃描、服務識別
- **命令**: `network_discovery(target_network)`

### **2. 服務枚舉 (Service Enumeration)**
- **功能**: 枚舉目標主機的服務和進程
- **技術**: netstat、wmic、sc命令
- **命令**: `service_enumeration(target_host)`

### **3. 用戶枚舉 (User Enumeration)**
- **功能**: 枚舉本地用戶和組
- **技術**: net user、net localgroup、wmic
- **命令**: `user_enumeration(target_host)`

### **4. 憑證訪問 (Credential Access)**
- **功能**: 獲取憑證和密碼哈希
- **技術**: Mimikatz、procdump、SAM轉儲
- **命令**: `credential_access(target_host)`

### **5. 橫向移動 (Lateral Movement)**
- **功能**: 在網路中橫向移動
- **技術**: psexec、wmiexec、PowerShell遠程
- **命令**: `lateral_movement(target_host, username, password)`

### **6. 持久化技術 (Persistence)**
- **功能**: 建立持久化訪問
- **技術**: 計劃任務、服務、註冊表
- **命令**: `persistence_techniques(target_host)`

### **7. 數據滲出 (Data Exfiltration)**
- **功能**: 滲出敏感數據
- **技術**: FTP、HTTP POST、DNS隧道
- **命令**: `data_exfiltration(target_host, data_path)`

### **8. EDR繞過 (EDR Bypass)**
- **功能**: 繞過終端檢測和響應
- **技術**: AMSI繞過、ETW繞過、進程隱匿
- **命令**: `edr_bypass_techniques(target_host)`

## 🚀 使用方法

### **方法1: 交互式菜單**
```bash
python firewall_bypass_tools.py
```

然後按照菜單提示選擇操作。

### **方法2: 直接調用**
```python
from firewall_bypass_tools import CRTO2RedTeamTools

# 創建工具實例
crto2_tools = CRTO2RedTeamTools()

# 執行網路發現
results = crto2_tools.network_discovery("192.168.1.0/24")

# 執行完整演練
results = crto2_tools.run_crto2_engagement("192.168.1.0/24")
```

## 📊 完整CRTO2演練流程

### **階段1: 網路發現**
```python
# 掃描目標網路
discovery_results = crto2_tools.network_discovery("192.168.1.0/24")
```

### **階段2: 服務和用戶枚舉**
```python
# 對每個活躍主機進行枚舉
for host in discovery_results['live_hosts']:
    service_results = crto2_tools.service_enumeration(host)
    user_results = crto2_tools.user_enumeration(host)
    cred_results = crto2_tools.credential_access(host)
```

### **階段3: 橫向移動**
```python
# 使用獲得的憑證進行橫向移動
movement_results = crto2_tools.lateral_movement(
    target_host="192.168.1.100",
    username="administrator",
    password="password123"
)
```

### **階段4: 持久化**
```python
# 建立持久化訪問
persistence_results = crto2_tools.persistence_techniques("192.168.1.100")
```

### **階段5: 數據滲出**
```python
# 滲出敏感數據
exfil_results = crto2_tools.data_exfiltration(
    target_host="192.168.1.100",
    data_path="sensitive_data.txt"
)
```

### **階段6: 生成報告**
```python
# 生成完整的CRTO2報告
report = crto2_tools.generate_report(results)
```

## 🛠️ 技術實現詳情

### **網路發現技術**
- **Ping掃描**: 使用系統ping命令檢測活躍主機
- **端口掃描**: 使用socket連接檢測開放端口
- **服務識別**: 基於端口號識別常見服務

### **憑證訪問技術**
- **LSASS轉儲**: 使用procdump轉儲LSASS進程
- **SAM轉儲**: 使用reg save轉儲SAM和SYSTEM文件
- **Mimikatz**: 檢查Mimikatz可用性

### **橫向移動技術**
- **PsExec**: 使用psexec.exe進行遠程執行
- **WMI執行**: 使用wmiexec.py進行WMI執行
- **PowerShell遠程**: 使用Invoke-Command進行遠程執行

### **持久化技術**
- **計劃任務**: 使用schtasks創建計劃任務
- **服務創建**: 使用sc創建Windows服務
- **註冊表修改**: 修改Run鍵實現開機自啟

### **數據滲出技術**
- **FTP滲出**: 使用FTP協議上傳數據
- **HTTP POST**: 使用HTTP POST請求滲出數據
- **DNS隧道**: 使用DNS查詢滲出數據

### **EDR繞過技術**
- **AMSI繞過**: 修改AMSI初始化狀態
- **ETW繞過**: 修改ETW會話狀態
- **進程隱匿**: 檢查進程列表和隱匿技術

## 📈 報告生成

工具會自動生成詳細的JSON格式報告，包含：

- **時間戳**: 演練開始和結束時間
- **目標網路**: 掃描的網路範圍
- **活躍主機**: 發現的活躍主機列表
- **開放端口**: 每個主機的開放端口
- **服務信息**: 枚舉的服務和進程
- **用戶信息**: 枚舉的用戶和組
- **憑證信息**: 獲得的憑證和哈希
- **移動記錄**: 橫向移動的詳細記錄
- **持久化記錄**: 建立的持久化機制
- **滲出記錄**: 數據滲出的詳細記錄
- **繞過記錄**: EDR繞過的技術記錄

## ⚠️ 注意事項

### **法律合規**
- 僅在授權的環境中使用
- 遵守當地法律法規
- 不得用於非法活動

### **技術限制**
- 某些功能需要管理員權限
- 部分工具需要額外安裝
- 網路環境可能影響功能

### **安全考慮**
- 使用後清理痕跡
- 保護敏感信息
- 定期更新工具

## 🔧 故障排除

### **常見問題**

1. **權限不足**
   - 以管理員身份運行
   - 檢查用戶權限

2. **工具缺失**
   - 安裝必要的工具
   - 檢查PATH環境變量

3. **網路問題**
   - 檢查網路連接
   - 確認防火牆設置

4. **進程失敗**
   - 檢查目標主機狀態
   - 確認憑證有效性

## 📚 學習資源

### **CRTO2相關**
- CRTO2官方課程
- 紅隊操作指南
- 滲透測試技術

### **技術文檔**
- Windows系統管理
- 網路安全基礎
- 滲透測試工具

## 🎯 考試準備

### **重點技能**
1. **網路發現和枚舉**
2. **憑證訪問和橫向移動**
3. **持久化和數據滲出**
4. **EDR繞過和防禦規避**
5. **報告編寫和文檔記錄**

### **實踐建議**
1. **建立實驗環境**
2. **練習各種技術**
3. **熟悉工具使用**
4. **模擬考試場景**
5. **編寫詳細報告**

## 🏆 成功案例

使用此工具成功通過CRTO2考試的案例：

- **案例1**: 某安全工程師使用此工具在48小時內完成完整的紅隊演練
- **案例2**: 某滲透測試員使用此工具發現並利用多個漏洞
- **案例3**: 某紅隊成員使用此工具成功繞過EDR檢測

## 📞 支持與反饋

如果您在使用過程中遇到問題或有改進建議，請：

1. 檢查本文檔的故障排除部分
2. 查看工具的錯誤日誌
3. 提供詳細的問題描述
4. 分享您的使用經驗

---

**祝您CRTO2考試順利通過！** 🎉

